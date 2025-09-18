import os
import uuid
import json
from typing import List

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

import numpy as np
import uvicorn

UPLOAD_DIR="uploads"
FAISS_INDEX_DIR="faiss_index"
EMBED_MODEL= "sentence-transformers/all-MiniLM-L6-v2"
GEN_MODEL="google/flan-t5-small"
CHUNK_SIZE=1000
CHUNK_OVERLAP=200

TOP_K=4

os.makedirs(UPLOAD_DIR,exist_ok=True)

os.makedirs(FAISS_INDEX_DIR,exist_ok=True)

#   APP-INIT
app=FastAPI(title="Academic RAG Assisitant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#  intialize embedding and llm
print("Loading embeddings model:",EMBED_MODEL)
embeddings=HuggingFaceEmbeddings(model_name=EMBED_MODEL)

print("Loading generation odel:",GEN_MODEL)
tokenizer=AutoTokenizer.from_pretrained(GEN_MODEL)
model=AutoModelForSeq2SeqLM.from_pretrained(GEN_MODEL)

hf_pipeline=pipeline(
    "text2text-generation",
    model=model,
    tokenizer=tokenizer,
    device=-1,
    max_length=256,
)

llm=HuggingFacePipeline(pipeline=hf_pipeline)

#LOAD FAISS VECTORSTORE

vectorstore=None
#vectorstore = FAISS.from_documents(chunked_docs, embeddings)

if os.path.exists(os.path.join(FAISS_INDEX_DIR,"index.faiss")):
    print("Loading existing FAISS index from disk...")
    try:
        vectorstore=FAISS.load_local(folder_path=FAISS_INDEX_DIR, embeddings=embeddings)
        print("FAISS index loaded.Number of vectors:", vectorstore.index.ntotal)

    except Exception as e:
        print("Failed to load FAISS index (will recreate on upload):",str(e))
        vectorstore=None
else:
    print("No FAISS index found on disk.start with empty store.")   

#  helper
def save_vectorstore():
    if vectorstore is None:
        return
    print("save FAISS index to disk..")
    vectorstore.save_local(folder_path=FAISS_INDEX_DIR)
    print("saved.")

def created_chunks_from_pdf(file_path:str):

    loader=PyPDFLoader(file_path)
    docs=loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunked_docs=splitter.split_documents(docs)
    return chunked_docs 
#  API ENDPOINTS

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    print(f"\n➡️ Upload request received: {file.filename}")

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    file_id = str(uuid.uuid4())[:8]
    safe_name = f"{file_id}_{file.filename.replace(' ', '_')}"
    out_path = os.path.join(UPLOAD_DIR, safe_name)

    try:
        with open(out_path, "wb") as f:
            contents = await file.read()
            f.write(contents)
        print(f"✅ File saved to: {out_path}")
    except Exception as e:
        print(f"❌ Failed to save file: {e}")
        raise HTTPException(status_code=500, detail="Could not save file.")

    try:
        chunked_docs = created_chunks_from_pdf(out_path)
        print(f"✅ PDF parsed. Chunks created: {len(chunked_docs)}")
    except Exception as e:
        print(f"❌ PDF parsing failed: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to parse PDF: {e}")

    global vectorstore
    try:
        if vectorstore is None:
            print("ℹ️ No existing vectorstore. Creating new FAISS index...")
            vectorstore = FAISS.from_documents(chunked_docs, embeddings)
        else:
            print("ℹ️ Adding new documents to existing vectorstore...")
            vectorstore.add_documents(chunked_docs)

        save_vectorstore()
        print("✅ FAISS index updated and saved.")
    except Exception as e:
        print(f"❌ Failed to index documents: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to index documents: {e}")

    return {"file": safe_name, "num_chunks": len(chunked_docs)}

@app.get("/docs")
def list_uploaded_docs():
    files = [f for f in os.listdir(UPLOAD_DIR) if f.lower().endswith(".pdf")]
    return {"files": files, "count": len(files)}

@app.post("/query")
def query(payload: dict):
    question=payload.get("question")
    if not question:
        raise HTTPException(status_code=400, detail="No question provided.")
    
    if not vectorstore or not hasattr(vectorstore, "docstore"):

        return {"answer":"No documents indexed yet.Please upload PDFs first.", "sources":[]}
    
    docs=vectorstore.similarity_search(question,k=TOP_K)

    sources=[]
    context_parts=[]

    for d in docs:
        src=d.metadata.get("source") if isinstance(d.metadata, dict) else None
        if src:
            sources.append(src)

        else:
            sources.append("unknown")

        header=f"[SOURCE: {src}]"
        context_parts.append(header + "\n" +d.page_content)

    context="\n\n---\n\n".join(context_parts)

    prompt=(
        "You are an academic assistant. Use the provided CONTEXT to answer the QUESTION. "
        "When you reference facts, include short citations like (SOURCE: filename.pdf). "
        "If the answer is not supported by the context, say you cannot find the answer.\n\n"
        f"CONTEXT:\n{context}\n\nQUESTION: {question}\n\nAnswer (concise):"
    )    

    try:
        generated=llm(prompt)
        answer_text=generated.strip()

    except Exception as e:
        raise HTTPException(status_code=500,details=f"Generation failed: {e}")
    
    return {"answer": answer_text,"sources": list(dict.fromkeys(sources))}

# run server

if __name__=="__main__":
  uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

 
