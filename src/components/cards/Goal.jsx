import React from 'react';
import { FaBullseye, FaDumbbell, FaFire } from 'react-icons/fa6';

const Goal = () => {
  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <h3 className="text-lg font-bold text-gray-800 mb-4">Goal</h3>
      <div className="flex items-center mb-2">
        <FaBullseye className="text-red-500 mr-2" />
        <span className="text-gray-600">Weight Loss</span>
      </div>
      <div className="flex items-center mb-2">
        <FaDumbbell className="text-blue-500 mr-2" />
        <span className="text-gray-600">Workout Frequency</span>
      </div>
      <div className="flex items-center">
        <FaFire className="text-yellow-500 mr-2" />
        <span className="text-gray-600">Calorie Burn</span>
      </div>
    </div>
  );
};

export default Goal;
