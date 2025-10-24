import { Users, ChevronDown, Trophy, User, Zap as Lightning, Flame, Flower, Smile, Heart } from 'lucide-react';
import { useState } from 'react';

const LeaderboardCard = () => {
  const [isExpanded, setIsExpanded] = useState(true);
  const [followedUsers, setFollowedUsers] = useState([]);

  const toggleFollow = (userId) => {
    setFollowedUsers(prev => 
      prev.includes(userId) 
        ? prev.filter(id => id !== userId)
        : [...prev, userId]
    );
  };

  return (
    <div className="bg-gray-50 rounded-xl shadow-sm border border-gray-200 mb-4">
      {/* Header */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-4 cursor-pointer hover:bg-gray-100 transition-colors rounded-t-xl"
      >
        <div className="flex items-center gap-3">
          <Trophy className="w-6 h-6 text-yellow-500" />
          <h2 className="text-xl font-bold text-gray-700">Challenge Leaderboards</h2>
        </div>
        <ChevronDown className={`w-5 h-5 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      {/* Content */}
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="p-6">
          {/* Challenge Leaderboards */}
          <div className="grid md:grid-cols-2 gap-6 mb-8">
            {/* Summer Fitness Sprint */}
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Trophy className="w-5 h-5 text-orange-500" />
                <h3 className="font-bold text-gray-700">Summer Fitness Sprint</h3>
              </div>
              <div className="space-y-3">
                {[
                  { name: 'Team Alpha', rank: 1, pts: 2840, pct: 85, highlight: false, icon: <Trophy className="w-4 h-4 text-yellow-500" /> },
                  { name: 'Your Team', rank: 2, pts: 2650, pct: 78, highlight: true, icon: <User className="w-4 h-4 text-blue-500" /> },
                  { name: 'Team Beta', rank: 3, pts: 2420, pct: 72, highlight: false, icon: <Lightning className="w-4 h-4 text-purple-500" /> },
                  { name: 'Team Gamma', rank: 4, pts: 2180, pct: 65, highlight: false, icon: <Flame className="w-4 h-4 text-red-500" /> }
                ].map(team => (
                  <div key={team.rank} className={`p-4 rounded-xl ${team.highlight ? 'bg-orange-50 border-2 border-orange-500' : 'bg-gray-100 border border-gray-200 shadow-sm'}`}>
                    <div className="flex justify-between items-center">
                      <div className="flex items-center gap-2">
                        {team.icon}
                        <div>
                          <p className="font-bold text-gray-700">{team.name}</p>
                          <p className="text-sm text-gray-600">Rank #{team.rank}</p>
                        </div>
                      </div>
                      <div className="text-right">
                        <p className="font-bold text-gray-700">{team.pts} pts</p>
                        <p className="text-sm text-gray-600">{team.pct}% complete</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Mindful December */}
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Trophy className="w-5 h-5 text-orange-500" />
                <h3 className="font-bold text-gray-700">Mindful December</h3>
              </div>
              <div className="space-y-3">
                {[
                  { name: 'ZenMaster42', rank: 1, pts: 890, pct: 95, highlight: false, icon: <Flower className="w-4 h-4 text-purple-500" /> },
                  { name: 'You', rank: 2, pts: 780, pct: 82, highlight: true, icon: <Smile className="w-4 h-4 text-yellow-500" /> },
                  { name: 'MindfulMama', rank: 3, pts: 745, pct: 78, highlight: false, icon: <Flower className="w-4 h-4 text-pink-500" /> }
                ].map(user => (
                  <div key={user.rank} className={`p-4 rounded-xl ${user.highlight ? 'bg-orange-50 border-2 border-orange-500' : 'bg-gray-100 border border-gray-200 shadow-sm'}`}>
                    <div className="flex justify-between items-center">
                      <div className="flex items-center gap-2">
                        {user.icon}
                        <div>
                          <p className="font-bold text-gray-700">{user.name}</p>
                          <p className="text-sm text-gray-600">Rank #{user.rank}</p>
                        </div>
                      </div>
                      <div className="text-right">
                        <p className="font-bold text-gray-700">{user.pts} pts</p>
                        <p className="text-sm text-gray-600">{user.pct}% complete</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Community Champions */}
          <div>
            <h3 className="text-xl font-bold text-gray-700 mb-2">Community Champions</h3>
            <p className="text-gray-600 mb-6">Connect with top performers and wellness enthusiasts</p>
            <div className="grid md:grid-cols-2 gap-4">
              {[
                { id: 1, name: 'FitnessQueen', emoji: '👑', level: 15, pts: 4250, streak: 28, achievements: 45, badges: 3, tags: ['Champion', 'Streak Master', 'Team Player'] },
                { id: 2, name: 'HealthyDad', emoji: '🏃', level: 12, pts: 3680, streak: 21, achievements: 32, badges: 2, tags: ['Consistency King', 'Wellness Warrior'] },
                { id: 3, name: 'ZenMaster', emoji: '🧘', level: 18, pts: 5120, streak: 45, achievements: 67, badges: 3, tags: ['Mindfulness Guru', 'Meditation Master'] },
                { id: 4, name: 'ActiveAmy', emoji: '💃', level: 10, pts: 2940, streak: 14, achievements: 28, badges: 2, tags: ['Step Counter', 'Morning Warrior'] }
              ].map(champion => (
                <div key={champion.id} className="bg-gray-100 border border-gray-200 rounded-xl p-4 hover:shadow-md transition-shadow shadow-sm">
                  <div className="flex items-center gap-3 mb-3">
                    <div className="text-3xl">{champion.emoji}</div>
                    <div>
                      <p className="font-bold text-gray-700">{champion.name}</p>
                      <div className="flex items-center gap-2">
                        <span className="bg-blue-500 text-white text-xs px-2 py-1 rounded-full shadow-sm">Level {champion.level}</span>
                        <span className="text-sm text-gray-600">{champion.pts} points</span>
                      </div>
                    </div>
                  </div>
                  <div className="flex justify-between mb-3 text-sm">
                    <div><span className="font-bold text-gray-700">{champion.streak}</span><br/><span className="text-gray-600">Streak</span></div>
                    <div><span className="font-bold text-orange-500">{champion.achievements}</span><br/><span className="text-gray-600">Achievements</span></div>
                    <div><span className="font-bold text-blue-600">{champion.badges}</span><br/><span className="text-gray-600">Badges</span></div>
                  </div>
                  <div className="flex flex-wrap gap-2 mb-3">
                    {champion.tags.map(tag => (
                      <span key={tag} className="bg-orange-100 text-orange-700 text-xs px-2 py-1 rounded-full shadow-sm">{tag}</span>
                    ))}
                  </div>
                  <div className="flex gap-2">
                    <button 
                      onClick={() => toggleFollow(champion.id)}
                      className={`flex-1 py-2 rounded-xl font-medium transition-colors ${
                        followedUsers.includes(champion.id)
                          ? 'bg-blue-500 text-white shadow-sm'
                          : 'border-2 border-blue-500 text-blue-500 hover:bg-blue-50'
                      }`}
                    >
                      {followedUsers.includes(champion.id) ? 'Following' : 'Follow'}
                    </button>
                    <button className="p-2 border-2 border-gray-300 rounded-xl hover:bg-gray-200">
                      <Heart className="w-5 h-5 text-gray-600" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LeaderboardCard;