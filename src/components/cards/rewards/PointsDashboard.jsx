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
      <div className="bg-gray-100 rounded-xl p-6 text-gray-700 shadow-lg border border-gray-200">
        <div className="flex items-center gap-3 mb-4">
          <Coins className="w-8 h-8 text-orange-500" />
          <h2 className="text-2xl font-bold text-gray-700">Discovery Points</h2>
        </div>
        
        <div className="text-4xl font-bold mb-4 text-gray-700">2,450 points</div>
        
        <div className="bg-gray-200 rounded-lg p-4 border border-gray-300">
          <div className="flex justify-between items-center mb-2">
            <span className="text-lg font-semibold text-gray-700">Level 7 - Wellness Enthusiast</span>
            <span className="text-sm text-gray-600">{currentXP}/{nextLevelXP} XP</span>
          </div>
          <div className="w-full bg-gray-300 rounded-full h-3 shadow-inner">
            <div 
              className="bg-orange-500 h-3 rounded-full transition-all duration-500 shadow-sm"
              style={{ width: `${progressPercent}%` }}
            ></div>
          </div>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid md:grid-cols-3 gap-4">
        {/* Total Points */}
        <div className="bg-gray-100 border border-gray-200 rounded-lg p-4 shadow-sm">
          <div className="flex items-center gap-3 mb-2">
            <Coins className="w-6 h-6 text-orange-500" />
            <h3 className="font-bold text-gray-700">Total Points</h3>
          </div>
          <div className="text-2xl font-bold text-orange-600">2,450</div>
          <div className="text-sm text-gray-600">lifetime earned</div>
        </div>

        {/* This Week */}
        <div className="bg-gray-100 border border-gray-200 rounded-lg p-4 shadow-sm">
          <div className="flex items-center gap-3 mb-2">
            <TrendingUp className="w-6 h-6 text-blue-500" />
            <h3 className="font-bold text-gray-700">This Week</h3>
          </div>
          <div className="text-2xl font-bold text-blue-600">340</div>
          <div className="text-sm text-gray-600">points earned</div>
        </div>

        {/* Next Milestone */}
        <div className="bg-gray-100 border border-gray-200 rounded-lg p-4 shadow-sm">
          <div className="flex items-center gap-3 mb-2">
            <Target className="w-6 h-6 text-green-500" />
            <h3 className="font-bold text-gray-700">Next Milestone</h3>
          </div>
          <div className="text-2xl font-bold text-green-600">2,500</div>
          <div className="text-sm text-gray-600 mb-2">target (98% complete)</div>
          <div className="w-full bg-gray-200 rounded-full h-2 shadow-inner">
            <div className="bg-green-500 h-2 rounded-full shadow-sm" style={{ width: '98%' }}></div>
          </div>
        </div>
      </div>

      {/* Multiplier Banner */}
      <div className="bg-gray-100 rounded-lg p-4 text-gray-700 relative overflow-hidden border border-orange-200">
        <div className="absolute inset-0 bg-gradient-to-r from-orange-100/20 to-red-100/20 animate-pulse"></div>
        <div className="relative z-10">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Flame className="w-6 h-6 text-orange-500 animate-bounce" />
              <div>
                <div className="text-xl font-bold text-gray-700">🔥 2x Points Active!</div>
                <div className="text-sm text-gray-600">Complete 3 tasks to maintain</div>
              </div>
            </div>
            <div className="flex items-center gap-2 bg-gray-200 rounded-lg px-3 py-2 border border-gray-300">
              <Clock className="w-4 h-4 text-gray-600" />
              <span className="font-bold text-gray-700">{timeLeft.hours}h {timeLeft.minutes}m left</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PointsDashboard;