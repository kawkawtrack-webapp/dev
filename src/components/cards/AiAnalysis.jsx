import React from 'react';
import { FaRobot } from 'react-icons/fa6';

const AiAnalysis = () => {
  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <h3 className="text-lg font-bold text-gray-800 mb-4">AI Analysis</h3>
      <div className="flex items-center">
        <FaRobot className="text-indigo-500 mr-2" />
        <p className="text-gray-600">AI-powered insights and recommendations based on your data.</p>
      </div>
    </div>
  );
};

export default AiAnalysis;
