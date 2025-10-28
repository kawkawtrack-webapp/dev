import { ChevronDown, Trophy, Heart, TrendingUp } from 'lucide-react';
import { useState } from 'react';

const ActiveChallengesCard = () => {
  const [isExpanded, setIsExpanded] = useState(true);

  return (
    <div className="bg-gray-50 rounded-xl shadow-sm border border-gray-200 mb-4 hover:shadow-md transition-all duration-300">
      {/* Header */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-4 cursor-pointer hover:bg-gray-100 rounded-t-xl transition-colors"
      >
        <div className="flex items-center gap-3">
          <TrendingUp className="w-6 h-6 text-green-500" />
          <h2 className="text-xl font-bold text-gray-700">Active Challenges</h2>
        </div>
        <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      {/* Content */}
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="p-6">
          <div className="text-center mb-6">
            <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4 shadow-sm">
              <TrendingUp className="w-8 h-8 text-green-500" />
            </div>
            <h3 className="text-2xl font-bold text-gray-700 mb-2">Join Active Challenges</h3>
            <p className="text-gray-600">Compete with the community in these ongoing challenges!</p>
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            {/* Summer Fitness Sprint */}
            <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all duration-300">
              <div className="flex items-center gap-3 mb-4">
                <Trophy className="w-6 h-6 text-orange-500" />
                <h4 className="text-lg font-bold text-gray-700">Summer Fitness Sprint</h4>
                <span className="btn btn--pastel-green text-xs px-2 py-1 rounded-full">Active</span>
              </div>
              <p className="text-gray-700 mb-4">30-day fitness challenge to stay active and healthy this summer!</p>
              <div className="space-y-2 mb-4">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Duration:</span>
                  <span className="font-bold text-gray-700">30 days</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Participants:</span>
                  <span className="font-bold text-gray-700">156 members</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Time Left:</span>
                  <span className="font-bold text-orange-500">12 days</span>
                </div>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2 mb-4 shadow-inner">
                <div className="bg-orange-500 h-2 rounded-full shadow-sm" style={{width: '60%'}}></div>
              </div>
              <div className="flex gap-2">
                <button className="flex-1 btn btn--pastel-orange py-2 font-medium">
                  Join Challenge
                </button>
                <button className="px-4 py-2 btn btn--pastel-blue">
                  Chat
                </button>
              </div>
            </div>

            {/* Mindful December */}
            <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all duration-300">
              <div className="flex items-center gap-3 mb-4">
                <Heart className="w-6 h-6 text-blue-500" />
                <h4 className="text-lg font-bold text-gray-700">Mindful December</h4>
                <span className="btn btn--pastel-green text-xs px-2 py-1 rounded-full">Active</span>
              </div>
              <p className="text-gray-700 mb-4">Daily meditation and mindfulness practice challenge for mental wellness.</p>
              <div className="space-y-2 mb-4">
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Duration:</span>
                  <span className="font-bold text-gray-700">31 days</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Participants:</span>
                  <span className="font-bold text-gray-700">89 members</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-gray-600">Time Left:</span>
                  <span className="font-bold text-blue-500">18 days</span>
                </div>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2 mb-4 shadow-inner">
                <div className="bg-blue-500 h-2 rounded-full shadow-sm" style={{width: '42%'}}></div>
              </div>
              <div className="flex gap-2">
                <button className="flex-1 btn btn--pastel-blue py-2 font-medium">
                  Join Challenge
                </button>
                <button className="px-4 py-2 btn btn--pastel-green">
                  Chat
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ActiveChallengesCard;