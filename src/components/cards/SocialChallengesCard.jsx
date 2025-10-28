import React, { useState } from 'react';
import { Users } from 'lucide-react';
import CollapsibleCard from '../CollapsibleCard';

const SocialChallengesCard = () => {
  const [activeTab, setActiveTab] = useState('Active');

  const TabButton = ({ active, onClick, children }) => (
    <button
      onClick={onClick}
      className={`px-4 py-2 rounded-lg font-medium transition-all duration-200 ${
        active 
          ? 'btn btn--pastel-orange' 
          : 'btn btn--pastel-blue'
      }`}
    >
      {children}
    </button>
  );

  const StatCard = ({ title, value, color = 'bg-gray-100' }) => (
    <div className={`${color} p-4 rounded-xl shadow-sm hover:shadow-md transition-all duration-300 border border-gray-200`}>
      <div className="text-2xl font-bold text-gray-700">{value}</div>
      <div className="text-sm text-gray-600">{title}</div>
    </div>
  );

  const ProgressBar = ({ percentage, color = 'bg-orange-500' }) => (
    <div className="w-full bg-gray-200 rounded-full h-2">
      <div 
        className={`${color} h-2 rounded-full transition-all duration-500`}
        style={{ width: `${percentage}%` }}
      ></div>
    </div>
  );

  const CircularProgress = ({ percentage, size = 60 }) => (
    <div className="relative" style={{ width: size, height: size }}>
      <svg className="transform -rotate-90" width={size} height={size}>
        <circle
          cx={size/2}
          cy={size/2}
          r={size/2 - 4}
          stroke="currentColor"
          strokeWidth="4"
          fill="transparent"
          className="text-gray-200"
        />
        <circle
          cx={size/2}
          cy={size/2}
          r={size/2 - 4}
          stroke="currentColor"
          strokeWidth="4"
          fill="transparent"
          strokeDasharray={`${2 * Math.PI * (size/2 - 4)}`}
          strokeDashoffset={`${2 * Math.PI * (size/2 - 4) * (1 - percentage/100)}`}
          className="text-orange-500 transition-all duration-500"
        />
      </svg>
      <div className="absolute inset-0 flex items-center justify-center">
        <span className="text-sm font-bold text-gray-700">{percentage}%</span>
      </div>
    </div>
  );

  return (
    <CollapsibleCard
      title="Social Challenges"
      icon={
        <div className="p-3 bg-orange-100 rounded-xl mr-3">
          <Users className="w-6 h-6 text-orange-500" />
        </div>
      }
    >
      {/* Header Actions */}
      <div className="flex items-center justify-between mb-6 p-4 bg-gray-100 rounded-xl shadow-sm hover:shadow-md transition-all duration-300">
        <div>
          <p className="text-gray-700">Compete, collaborate, and achieve together!</p>
        </div>
        <div className="flex items-center space-x-4">
          <span className="btn btn--pastel-orange px-3 py-1 rounded-full text-sm font-medium">4 Active</span>
          <button className="btn btn--pastel-green font-medium transition-all duration-200">
            Create Challenge
          </button>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-4 gap-4 mb-6">
        <StatCard title="Active Challenges" value="4" color="bg-gray-100" />
        <StatCard title="Community Points" value="3,250" color="bg-gray-100" />
        <StatCard title="Team Rank" value="#1" color="bg-gray-100" />
        <StatCard title="Win Streak" value="8" color="bg-gray-100" />
      </div>

      {/* Tabs */}
      <div className="flex space-x-2 mb-6">
        {['Active', 'Upcoming', 'Leaderboard', 'Community'].map(tab => (
          <TabButton key={tab} active={activeTab === tab} onClick={() => setActiveTab(tab)}>
            {tab}
          </TabButton>
        ))}
      </div>

      {/* Challenge Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 flex flex-col h-80 hover:shadow-xl transition-all duration-300">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-lg font-bold text-gray-700">New Year Transformation</h3>
              <div className="flex space-x-2 mt-2">
                <span className="bg-red-100 text-red-700 px-2 py-1 rounded-full text-xs shadow-sm">fitness</span>
                <span className="bg-red-100 text-red-700 px-2 py-1 rounded-full text-xs shadow-sm">hard</span>
              </div>
            </div>
            <CircularProgress percentage={78} />
          </div>
          <p className="text-gray-600 mb-4">Complete 30-day fitness & nutrition program</p>
          <div className="flex justify-between items-center mb-4">
            <span className="text-sm text-gray-600">89/100 participants</span>
            <span className="text-sm text-gray-600">7 days remaining</span>
          </div>
          <ProgressBar percentage={78} />
          <div className="flex-grow"></div>
          <div className="mt-4">
            <div className="text-sm text-gray-600 mb-3">Rewards: 1000 XP, Transformation Badge, $100 Gift Card</div>
            <div className="flex space-x-2">
              <button className="btn btn--pastel-blue text-sm flex-1">Chat</button>
              <button className="btn btn--pastel-orange text-sm flex-1">View Details</button>
            </div>
          </div>
        </div>

        <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 flex flex-col h-80 hover:shadow-xl transition-all duration-300">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-lg font-bold text-gray-700">Hydration Heroes</h3>
              <div className="flex space-x-2 mt-2">
                <span className="bg-blue-100 text-blue-700 px-2 py-1 rounded-full text-xs shadow-sm">wellness</span>
                <span className="bg-green-100 text-green-700 px-2 py-1 rounded-full text-xs shadow-sm">easy</span>
              </div>
            </div>
            <CircularProgress percentage={92} />
          </div>
          <p className="text-gray-600 mb-4">Drink 8 glasses of water daily for 14 days</p>
          <div className="flex justify-between items-center mb-4">
            <span className="text-sm text-gray-600">234/250 participants</span>
            <span className="text-sm text-gray-600">2 days remaining</span>
          </div>
          <ProgressBar percentage={92} color="bg-blue-500" />
          <div className="flex-grow"></div>
          <div className="mt-4">
            <div className="text-sm text-gray-600 mb-3">Rewards: 200 XP, Hydration Badge, Smart Water Bottle</div>
            <div className="flex space-x-2">
              <button className="btn btn--pastel-blue text-sm flex-1">Chat</button>
              <button className="btn btn--pastel-orange text-sm flex-1">View Details</button>
            </div>
          </div>
        </div>

        <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 flex flex-col h-80 hover:shadow-xl transition-all duration-300">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-lg font-bold text-gray-700">Sleep Quality Quest</h3>
              <div className="flex space-x-2 mt-2">
                <span className="bg-indigo-100 text-indigo-700 px-2 py-1 rounded-full text-xs shadow-sm">sleep</span>
                <span className="bg-yellow-100 text-yellow-700 px-2 py-1 rounded-full text-xs shadow-sm">medium</span>
              </div>
            </div>
            <CircularProgress percentage={55} />
          </div>
          <p className="text-gray-600 mb-4">Achieve 7-8 hours quality sleep for 21 days</p>
          <div className="flex justify-between items-center mb-4">
            <span className="text-sm text-gray-600">67/80 participants</span>
            <span className="text-sm text-gray-600">10 days remaining</span>
          </div>
          <ProgressBar percentage={55} color="bg-indigo-500" />
          <div className="flex-grow"></div>
          <div className="mt-4">
            <div className="text-sm text-gray-600 mb-3">Rewards: 400 XP, Sleep Master Badge, Sleep Tracker</div>
            <div className="flex space-x-2">
              <button className="btn btn--pastel-blue text-sm flex-1">Chat</button>
              <button className="btn btn--pastel-orange text-sm flex-1">View Details</button>
            </div>
          </div>
        </div>

        <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 flex flex-col h-80 hover:shadow-xl transition-all duration-300">
          <div className="flex justify-between items-start mb-4">
            <div>
              <h3 className="text-lg font-bold text-gray-700">Plant-Based Power</h3>
              <div className="flex space-x-2 mt-2">
                <span className="bg-green-100 text-green-700 px-2 py-1 rounded-full text-xs shadow-sm">nutrition</span>
                <span className="bg-yellow-100 text-yellow-700 px-2 py-1 rounded-full text-xs shadow-sm">medium</span>
              </div>
            </div>
            <CircularProgress percentage={33} />
          </div>
          <p className="text-gray-600 mb-4">Eat 5 servings of fruits & vegetables daily</p>
          <div className="flex justify-between items-center mb-4">
            <span className="text-sm text-gray-600">145/200 participants</span>
            <span className="text-sm text-gray-600">20 days remaining</span>
          </div>
          <ProgressBar percentage={33} color="bg-green-500" />
          <div className="flex-grow"></div>
          <div className="mt-4">
            <div className="text-sm text-gray-600 mb-3">Rewards: 350 XP, Nutrition Badge, Recipe Book</div>
            <div className="flex space-x-2">
              <button className="btn btn--pastel-green text-sm flex-1">Chat</button>
              <button className="btn btn--pastel-orange text-sm flex-1">View Details</button>
            </div>
          </div>
        </div>
      </div>
    </CollapsibleCard>
  );
};

export default SocialChallengesCard;