import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useClerk, useUser } from '@clerk/clerk-react';
import Navbar from '../components/Navbar';

const Home = () => {
  const navigate = useNavigate();
  const { isSignedIn } = useUser();
  const { openSignIn } = useClerk();

  const handleDashboardClick = () => {
    if (isSignedIn) {
      navigate('/dashboard');
    } else {
      openSignIn(); // Show login if not signed in
    }
  };

  return (
    <>
      <Navbar />
      <div className="flex flex-col items-center justify-center min-h-screen bg-gray-50 text-center px-4">
        <h1 className="text-4xl font-bold mb-4">Research Paper Assistant</h1>
        <p className="text-lg text-gray-600 mb-6 max-w-lg">
          Upload research PDFs and ask AI-powered questions with citations.
        </p>
        <button
          onClick={handleDashboardClick}
          className="px-6 py-3 bg-blue-600 text-white rounded-xl shadow hover:bg-blue-700 transition"
        >
          Go to Dashboard
        </button>
      </div>
    </>
  );
};

export default Home;
