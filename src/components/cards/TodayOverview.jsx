import React from 'react';
import { FaRunning, FaAppleAlt, FaBed, FaBrain } from 'react-icons/fa';

const TodayOverview = () => {
  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <h3 className="text-lg font-bold text-gray-800 mb-4">Today's Overview</h3>
      <div className="grid grid-cols-2 gap-4">
        <div className="flex items-center">
          <FaRunning className="text-orange-500 mr-2" />
          <span className="text-gray-600">Activity</span>
        </div>
        <div className="flex items-center">
          <FaAppleAlt className="text-green-500 mr-2" />
          <span className="text-gray-600">Nutrition</span>
        </div>
        <div className="flex items-center">
          <FaBed className="text-blue-500 mr-2" />
          <span className="text-gray-600">Sleep</span>
        </div>
        <div className="flex items-center">
          <FaBrain className="text-purple-500 mr-2" />
          <span className="text-gray-600">Mindfulness</span>
        </div>
      </div>
    </div>
  );
};

export default TodayOverview;
