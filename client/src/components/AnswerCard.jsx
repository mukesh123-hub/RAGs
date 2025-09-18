import React from 'react'

const AnswerCard = ({answer,sources}) => {
  return (
    <div className='p-4 border rounded-lg bg-gray-50 shadow'>
      <p className='text-gray-800'>{answer}</p>
      {sources && sources.length>0 && (
        <p className='text-sm text-gray-500 mt-2'>
          Sources: {sources.join(" ,")}
        </p>
      )}

    </div>
  )
}

export default AnswerCard