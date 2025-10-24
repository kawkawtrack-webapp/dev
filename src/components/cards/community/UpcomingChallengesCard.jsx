import { ChevronDown, Target, Award, Calendar } from 'lucide-react';
import { useState } from 'react';

const UpcomingChallengesCard = () => {
  const [isExpanded, setIsExpanded] = useState(true);

  return (
    <div className="bg-gray-50 rounded-xl shadow-sm border border-gray-200 mb-4">
      {/* Header */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-4 cursor-pointer hover:bg-gray-100 transition-colors rounded-t-xl"
      >
        <div className="flex items-center gap-3">
          <Calendar className="w-6 h-6 text-purple-500" />
          <h2 className="text-xl font-bold text-gray-700">Upcoming Challenges</h2>
        </div>
        <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      {/* Content */}
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="p-6">
          <div className="text-center mb-6">
            <div className="w-16 h-16 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-4 shadow-sm">
              <Calendar className="w-8 h-8 text-purple-500" />
            </div>
            <h3 className="text-2xl font-bold text-gray-700 mb-2">Get Ready for Upcoming Challenges</h3>
            <p className="text-gray-600">Join the waitlist and be the first to participate!</p>
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            {/* New Year New You */}
            <div className="bg-gray-100 border border-gray-200 rounded-xl p-6 shadow-sm hover:shadow-md transition-all duration-300">
              <div className="flex items-center gap-3 mb-4">
                <Target className="w-6 h-6 text-purple-500" />
                <h4 className="text-lg font-bold text-gray-700">New Year New You</h4>
                <span className="bg-purple-500 text-white text-xs px-2 py-1 rounded-full shadow-sm">Starts Jan 1</span>
              </div>
              <p className="text-gray-600 mb-4">Kick off the new year with a comprehensive wellness transformation challenge!</p>
              <div className="space-y-2 mb-4">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Duration:</span>
                  <span className="font-bold text-gray-700">60 days</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Early Birds:</span>
                  <span className="font-bold text-gray-700">234 members</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Starts In:</span>
                  <span className="font-bold text-purple-500">7 days</span>
                </div>
              </div>
              <div className="flex gap-2">
                <button className="flex-1 bg-purple-500 text-white py-2 rounded-xl font-medium hover:bg-purple-600 transition-colors shadow-sm">
                  Join Waitlist
                </button>
                <button className="px-4 py-2 border-2 border-purple-500 text-purple-500 rounded-xl font-medium hover:bg-purple-50 transition-colors">
                  Share
                </button>
              </div>
            </div>

            {/* Spring Step Challenge */}
            <div className="bg-gray-100 border border-gray-200 rounded-xl p-6 shadow-sm hover:shadow-md transition-all duration-300">
              <div className="flex items-center gap-3 mb-4">
                <Award className="w-6 h-6 text-green-500" />
                <h4 className="text-lg font-bold text-gray-700">Spring Step Challenge</h4>
                <span className="bg-green-500 text-white text-xs px-2 py-1 rounded-full shadow-sm">Starts Mar 15</span>
              </div>
              <p className="text-gray-600 mb-4">Step into spring with a fun walking and activity challenge!</p>
              <div className="space-y-2 mb-4">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Duration:</span>
                  <span className="font-bold text-gray-700">30 days</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Early Birds:</span>
                  <span className="font-bold text-gray-700">167 members</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Starts In:</span>
                  <span className="font-bold text-green-500">45 days</span>
                </div>
              </div>
              <div className="flex gap-2">
                <button className="flex-1 bg-green-500 text-white py-2 rounded-xl font-medium hover:bg-green-600 transition-colors shadow-sm">
                  Join Waitlist
                </button>
                <button className="px-4 py-2 border-2 border-green-500 text-green-500 rounded-xl font-medium hover:bg-green-50 transition-colors">
                  Share
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default UpcomingChallengesCard;