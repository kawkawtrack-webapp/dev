import { Coins, TrendingUp, Target, Flame, Clock } from 'lucide-react';
import { useState, useEffect } from 'react';

const PointsDashboard = () => {
  const [timeLeft, setTimeLeft] = useState({ hours: 4, minutes: 23 });

  useEffect(() => {
    const timer = setInterval(() => {
      setTimeLeft(prev => {
        if (prev.minutes > 0) {
          return { ...prev, minutes: prev.minutes - 1 };
        } else if (prev.hours > 0) {
          return { hours: prev.hours - 1, minutes: 59 };
        }
        return prev;
      });
    }, 60000);

    return () => clearInterval(timer);
  }, []);

  const currentXP = 1250;
  const nextLevelXP = 1500;
  const progressPercent = (currentXP / nextLevelXP) * 100;

  return (
    <div className="space-y-6">
      {/* Header Card */}
      <div className="bg-gradient-to-br from-orange-400 to-orange-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center gap-3 mb-4">
          <Coins className="w-8 h-8 text-yellow-200" />
          <h2 className="text-2xl font-bold">Discovery Points</h2>
        </div>
        
        <div className="text-4xl font-bold mb-4">2,450 points</div>
        
        <div className="bg-white/20 rounded-lg p-4">
          <div className="flex justify-between items-center mb-2">
            <span className="text-lg font-semibold">Level 7 - Wellness Enthusiast</span>
            <span className="text-sm">{currentXP}/{nextLevelXP} XP</span>
          </div>
          <div className="w-full bg-white/30 rounded-full h-3">
            <div 
              className="bg-yellow-300 h-3 rounded-full transition-all duration-500"
              style={{ width: `${progressPercent}%` }}
            ></div>
          </div>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid md:grid-cols-3 gap-4">
        {/* Total Points */}
        <div className="bg-gradient-to-br from-orange-50 to-orange-100 border-2 border-orange-200 rounded-lg p-4">
          <div className="flex items-center gap-3 mb-2">
            <Coins className="w-6 h-6 text-orange-500" />
            <h3 className="font-bold text-blue-900">Total Points</h3>
          </div>
          <div className="text-2xl font-bold text-orange-600">2,450</div>
          <div className="text-sm text-gray-600">lifetime earned</div>
        </div>

        {/* This Week */}
        <div className="bg-gradient-to-br from-blue-50 to-blue-100 border-2 border-blue-200 rounded-lg p-4">
          <div className="flex items-center gap-3 mb-2">
            <TrendingUp className="w-6 h-6 text-blue-500" />
            <h3 className="font-bold text-blue-900">This Week</h3>
          </div>
          <div className="text-2xl font-bold text-blue-600">340</div>
          <div className="text-sm text-gray-600">points earned</div>
        </div>

        {/* Next Milestone */}
        <div className="bg-gradient-to-br from-green-50 to-green-100 border-2 border-green-200 rounded-lg p-4">
          <div className="flex items-center gap-3 mb-2">
            <Target className="w-6 h-6 text-green-500" />
            <h3 className="font-bold text-blue-900">Next Milestone</h3>
          </div>
          <div className="text-2xl font-bold text-green-600">2,500</div>
          <div className="text-sm text-gray-600 mb-2">target (98% complete)</div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="bg-green-500 h-2 rounded-full" style={{ width: '98%' }}></div>
          </div>
        </div>
      </div>

      {/* Multiplier Banner */}
      <div className="bg-gradient-to-r from-red-500 to-orange-500 rounded-lg p-4 text-white relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-red-600/20 to-orange-600/20 animate-pulse"></div>
        <div className="relative z-10">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Flame className="w-6 h-6 text-yellow-300 animate-bounce" />
              <div>
                <div className="text-xl font-bold">🔥 2x Points Active!</div>
                <div className="text-sm opacity-90">Complete 3 tasks to maintain</div>
              </div>
            </div>
            <div className="flex items-center gap-2 bg-white/20 rounded-lg px-3 py-2">
              <Clock className="w-4 h-4" />
              <span className="font-bold">{timeLeft.hours}h {timeLeft.minutes}m left</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PointsDashboard;