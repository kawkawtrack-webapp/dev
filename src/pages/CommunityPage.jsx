import React, { useState } from 'react';
import { Users, Trophy, Calendar, MessageCircle, ChevronDown } from 'lucide-react';
import LeaderboardCard from '../components/cards/community/LeaderboardCard';
import ActiveChallengesCard from '../components/cards/community/ActiveChallengesCard';
import UpcomingChallengesCard from '../components/cards/community/UpcomingChallengesCard';
import CommunityForumCard from '../components/cards/community/CommunityForumCard';

const Community = () => {
  const [isExpanded, setIsExpanded] = useState(true);

  return (
    <div className="space-y-6">
      <div className="bg-gray-100 rounded-xl shadow-sm border border-gray-200 p-6 hover:shadow-md transition-all duration-300">
        <div className="flex items-center gap-3 mb-6">
          <Users className="w-8 h-8 text-orange-500" />
          <h1 className="text-3xl font-bold text-gray-700">Community Hub</h1>
        </div>
        <p className="text-gray-600 mb-6">Connect with others, join challenges, and climb the leaderboard together</p>
      </div>

      {/* Main Content Card */}
      <div className="bg-gray-100 rounded-xl shadow-sm border border-gray-200 mb-4 hover:shadow-md transition-all duration-300">
        {/* Header */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-4 cursor-pointer hover:bg-gray-200 rounded-t-xl transition-colors"
      >
        <div className="flex items-center gap-3">
          <Users className="w-6 h-6 text-orange-500" />
          <h2 className="text-xl font-bold text-gray-700">Community</h2>
        </div>
        <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      {/* Content */}
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="p-4 space-y-4">
          <LeaderboardCard />
          <ActiveChallengesCard />
          <UpcomingChallengesCard />
          <CommunityForumCard />
        </div>
      </div>
    </div>
  </div>
  );
};

export default Community;