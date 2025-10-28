import React from 'react';
import { Clock, Flame, Users } from 'lucide-react';

const ActivityCard = ({ icon, title, difficulty, description, duration, calories, bgColor = "blue" }) => {
  const colorClasses = {
    blue: "bg-blue-100 text-blue-600",
    orange: "bg-orange-100 text-orange-600",
    purple: "bg-purple-100 text-purple-600",
    green: "bg-green-100 text-green-600"
  };

  const difficultyColors = {
    Low: "bg-green-100 text-green-700",
    Medium: "bg-yellow-100 text-yellow-700",
    High: "bg-red-100 text-red-700"
  };

  return (
    <div className="bg-gray-50 rounded-xl shadow-md p-6 hover:shadow-lg transition-all duration-300 hover:-translate-y-1 border border-gray-200">
      <div className="flex gap-4">
        <div className={`w-12 h-12 rounded-full flex items-center justify-center text-2xl shrink-0 ${colorClasses[bgColor]}`}>
          {icon}
        </div>
        <div className="flex-1">
          <div className="flex items-center gap-3 mb-2">
            <h4 className="text-lg font-bold text-gray-700">{title}</h4>
            <span className={`text-xs px-3 py-1 rounded-full font-semibold ${difficultyColors[difficulty]}`}>
              {difficulty}
            </span>
          </div>
          <p className="text-gray-600 mb-4 leading-relaxed">{description}</p>
          <div className="flex gap-6 text-sm text-gray-600 mb-6">
            <span className="flex items-center gap-2">
              <Clock className="w-4 h-4" />
              {duration}
            </span>
            <span className="flex items-center gap-2">
              <Flame className="w-4 h-4 text-orange-500" />
              {calories}
            </span>
          </div>
          <div className="flex gap-3">
            <button className="flex-1 btn btn--pastel-blue py-3 font-semibold flex items-center justify-center gap-2">
              <Users className="w-4 h-4" />
              Invite
            </button>
            <button className="flex-1 btn btn--pastel-purple py-3 font-semibold">
              + Solo
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ActivityCard;