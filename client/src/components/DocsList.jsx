import React from 'react'

const DocsList = ({docs}) => {
  return (
    <div className='mt-4'>
      <h3 className='font-semibold mb-2'>Uploaded Documents</h3>
      <ul className='list-disc list-inside text-gray-700'>
        {docs.map((docs,idx)=>(
          <li key={idx}>{docs}</li>
        ))}
      </ul>
    </div>
  )
}

export default DocsList