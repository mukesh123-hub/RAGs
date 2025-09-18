# RAGs: Retrieval-Augmented Generation Assistant

[![Python](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0-green)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.2.0-blue)](https://reactjs.org/)

Welcome to the **RAGs** repository! This project demonstrates a Retrieval-Augmented Generation (RAG) system that combines document retrieval with language model-based text generation. It's designed to assist in answering questions based on the content of uploaded PDF documents.

---

## 🚀 Features

- **PDF Upload**: Upload academic or technical PDFs to the system.
- **Document Parsing**: Automatically extracts and chunks text from PDFs.
- **Vector Store**: Utilizes FAISS for efficient similarity search.
- **Question Answering**: Leverages Hugging Face's Flan-T5 model for generating answers.
- **Frontend Interface**: A user-friendly interface built with React for seamless interaction.

---

## 🧰 Technologies Used

- **Backend**: FastAPI
- **Frontend**: React
- **Document Processing**: LangChain, PyPDFLoader
- **Vector Store**: FAISS
- **Embeddings**: HuggingFace Embeddings
- **Language Model**: Hugging Face's Flan-T5
- **Deployment**: Docker (optional)

---

## 📁 Project Structure

