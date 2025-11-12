import React from 'react';
import { FaChartPie, FaLeaf, FaFish } from 'react-icons/fa6';

const NutrientOverview = () => {
  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <h3 className="text-lg font-bold text-gray-800 mb-4">Nutrient Overview</h3>
      <div className="flex items-center mb-2">
        <FaChartPie className="text-green-500 mr-2" />
        <span className="text-gray-600">Carbs</span>
      </div>
      <div className="flex items-center mb-2">
        <FaLeaf className="text-yellow-500 mr-2" />
        <span className="text-gray-600">Protein</span>
      </div>
      <div className="flex items-center">
        <FaFish className="text-blue-500 mr-2" />
        <span className="text-gray-600">Fats</span>
      </div>
    </div>
  );
};

export default NutrientOverview;
