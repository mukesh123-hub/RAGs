import React from 'react'
import FileUpload from "../components/FileUpload";
import DocsList from "../components/DocsList";
import ChatBox from "../components/ChatBox";
import AnswerCard from "../components/AnswerCard";
import { useState } from 'react'
const Dashboard = () => {
  const [answers,setAnswers]=useState([]);
  const [docs,setDocs]=useState([]);
  return (
    <div className='min-h-screen bg-gray-100 p-6'>
      <h2 className='text-2xl font-bold mb-4 '>Academic Research Assistant</h2>

      <div className='grid grid-cols-1 md:grid-cols-3 gap-6'>
        <div className='md:col-span-1 bg-white p-4 rounded-xl shadow'>
          <FileUpload setDocs={setDocs}/>
          <DocsList docs={docs}/>
        </div>

        <div className='md:col-span-2 bg-white p-4 rounded-xl shadow'>
          <ChatBox setAnswers={setAnswers}/>
          <div className='mt-4 space-y-4'>
            {answers.map((ans,idx)=>(
              <AnswerCard key={idx} answer={ans.text} sources={ans.sources}/>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard