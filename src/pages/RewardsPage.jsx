import React, { useState } from 'react';
import { Trophy, Target, Gift, Award, Calendar, RotateCcw, Zap, TrendingUp, Star, Coins } from 'lucide-react';
import PointsDashboard from '../components/cards/rewards/PointsDashboard';
import QuestBoard from '../components/cards/rewards/QuestBoard';
import RewardsStore from '../components/cards/rewards/RewardsStore';
import BadgeCollection from '../components/cards/rewards/BadgeCollection';

const RewardsPage = () => {
  const [activeTab, setActiveTab] = useState('dashboard');

  const tabs = [
    { id: 'dashboard', name: 'Points Dashboard', icon: Trophy, color: 'text-yellow-500' },
    { id: 'quests', name: 'Quest Board', icon: Target, color: 'text-blue-500' },
    { id: 'store', name: 'Rewards Store', icon: Gift, color: 'text-green-500' },
    { id: 'badges', name: 'Badge Collection', icon: Award, color: 'text-purple-500' },
    { id: 'extras', name: 'Extra Features', icon: Zap, color: 'text-orange-500' }
  ];

  const userStats = {
    totalPoints: 2450,
    level: 12,
    nextLevelPoints: 500,
    currentLevelProgress: 350,
    badgesEarned: 18,
    questsCompleted: 47
  };

  const ExtraFeatures = () => {
    const [spinWheelActive, setSpinWheelActive] = useState(false);
    const [selectedChest, setSelectedChest] = useState(null);

    const DailyLogin = () => {
      const days = [
        { day: 1, points: 10, claimed: true },
        { day: 2, points: 15, claimed: true },
        { day: 3, points: 20, claimed: true },
        { day: 4, points: 25, claimed: true },
        { day: 5, points: 30, claimed: true },
        { day: 6, points: 40, claimed: false },
        { day: 7, points: 100, claimed: false, bonus: 'badge' }
      ];

      return (
        <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
          <h3 className="font-bold text-gray-700 mb-4 flex items-center gap-2">
            <Calendar className="w-5 h-5 text-green-500" />
            Daily Login Rewards
          </h3>
          <div className="grid grid-cols-7 gap-2">
            {days.map((day, index) => (
              <div 
                key={index}
                className={`text-center p-2 rounded-lg border-2 ${
                  day.claimed 
                    ? 'bg-green-100 border-green-300' 
                    : day.day === 6 
                      ? 'bg-orange-100 border-orange-300 animate-pulse' 
                      : 'bg-gray-100 border-gray-200'
                }`}
              >
                <div className="text-sm font-bold">Day {day.day}</div>
                <div className="text-xs text-gray-600">{day.points} pts</div>
                {day.bonus && <div className="text-xs text-purple-600">+{day.bonus}</div>}
                {day.claimed && <div className="text-green-600 text-lg">✓</div>}
              </div>
            ))}
          </div>
        </div>
      );
    };

    const SpinWheel = () => {
      const segments = [
        { label: '50 pts', color: 'bg-red-400' },
        { label: '100 pts', color: 'bg-blue-400' },
        { label: '150 pts', color: 'bg-green-400' },
        { label: '200 pts', color: 'bg-yellow-400' },
        { label: '300 pts', color: 'bg-purple-400' },
        { label: '500 pts', color: 'bg-pink-400' },
        { label: 'Badge', color: 'bg-orange-400' },
        { label: 'Bonus', color: 'bg-indigo-400' }
      ];

      return (
        <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
          <h3 className="font-bold text-gray-700 mb-4 flex items-center gap-2">
            <RotateCcw className="w-5 h-5 text-purple-500" />
            Weekly Spin Wheel
          </h3>
          <div className="text-center">
            <div className={`relative w-48 h-48 mx-auto rounded-full border-8 border-gray-300 ${spinWheelActive ? 'animate-spin' : ''}`}>
              {segments.map((segment, index) => (
                <div 
                  key={index}
                  className={`absolute w-24 h-24 ${segment.color} flex items-center justify-center text-white font-bold text-sm`}
                  style={{
                    clipPath: 'polygon(50% 50%, 100% 0%, 100% 50%)',
                    transform: `rotate(${index * 45}deg)`,
                    transformOrigin: '0 100%'
                  }}
                >
                  {segment.label}
                </div>
              ))}
              <div className="absolute inset-0 flex items-center justify-center">
                <div className="w-8 h-8 bg-gray-100 rounded-full border-4 border-gray-400"></div>
              </div>
            </div>
            <button 
              onClick={() => setSpinWheelActive(!spinWheelActive)}
              className="mt-4 bg-purple-500 text-white px-6 py-2 rounded-xl font-bold hover:bg-purple-600 transition-colors"
            >
              {spinWheelActive ? 'Spinning...' : 'Spin Wheel!'}
            </button>
            <div className="text-sm text-gray-600 mt-2">Complete all dailies to unlock</div>
          </div>
        </div>
      );
    };

    const TreasureChests = () => {
      const chests = [
        { name: 'Bronze', cost: 100, reward: '50-100 bonus', color: 'from-amber-400 to-amber-600' },
        { name: 'Silver', cost: 500, reward: '200-400 + badge', color: 'from-gray-400 to-gray-600' },
        { name: 'Gold', cost: 1000, reward: '500-1000 + rare badge', color: 'from-yellow-400 to-yellow-600' },
        { name: 'Legendary', cost: 5000, reward: '2000-5000 + exclusive', color: 'from-purple-400 to-purple-600' }
      ];

      return (
        <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
          <h3 className="font-bold text-gray-700 mb-4 flex items-center gap-2">
            <Gift className="w-5 h-5 text-yellow-500" />
            Treasure Chests
          </h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {chests.map((chest, index) => (
              <div 
                key={index}
                className={`text-center p-4 rounded-xl bg-gradient-to-br ${chest.color} text-white cursor-pointer hover:scale-105 transition-transform ${
                  selectedChest === index ? 'ring-4 ring-yellow-400' : ''
                }`}
                onClick={() => setSelectedChest(selectedChest === index ? null : index)}
              >
                <div className="text-3xl mb-2">📦</div>
                <div className="font-bold">{chest.name}</div>
                <div className="text-sm opacity-90">{chest.cost} pts</div>
                <div className="text-xs mt-1">{chest.reward}</div>
                {selectedChest === index && (
                  <div className="mt-2 animate-bounce">
                    <div className="text-4xl">✨</div>
                    <div className="text-xs">Opening...</div>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      );
    };

    const Animations = () => (
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200">
        <h3 className="font-bold text-gray-700 mb-4">Animation Previews</h3>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="text-center p-4 bg-yellow-50 rounded-xl">
            <div className="text-2xl animate-bounce">🪙</div>
            <div className="text-sm font-bold">Points Earned</div>
            <div className="text-xs text-gray-600">Coin explosion</div>
          </div>
          <div className="text-center p-4 bg-purple-50 rounded-xl">
            <div className="text-2xl animate-pulse">🏆</div>
            <div className="text-sm font-bold">Badge Earned</div>
            <div className="text-xs text-gray-600">Zoom + confetti</div>
          </div>
          <div className="text-center p-4 bg-blue-50 rounded-xl">
            <div className="text-2xl animate-ping">⭐</div>
            <div className="text-sm font-bold">Level Up</div>
            <div className="text-xs text-gray-600">Flash + banner</div>
          </div>
          <div className="text-center p-4 bg-red-50 rounded-xl">
            <div className="text-2xl animate-pulse">🔥</div>
            <div className="text-sm font-bold">Streak</div>
            <div className="text-xs text-gray-600">Fire trail</div>
          </div>
        </div>
      </div>
    );

    return (
      <div className="space-y-6">
        <div className="grid lg:grid-cols-2 gap-6">
          <DailyLogin />
          <SpinWheel />
        </div>
        
        <TreasureChests />
        <Animations />
      </div>
    );
  };

  const renderContent = () => {
    switch(activeTab) {
      case 'dashboard':
        return <PointsDashboard />;
      case 'quests':
        return <QuestBoard />;
      case 'store':
        return <RewardsStore />;
      case 'badges':
        return <BadgeCollection />;
      case 'extras':
        return <ExtraFeatures />;
      default:
        return <PointsDashboard />;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      {/* Header Section */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 mb-8">
        <div className="flex items-center gap-3 mb-4">
          <Trophy className="w-8 h-8 text-orange-500" />
          <h1 className="text-3xl font-bold text-gray-700">Rewards & Achievements</h1>
        </div>
        <p className="text-gray-600 mb-6">Track your progress and earn amazing rewards</p>
        
        {/* User Stats Overview */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <div className="text-center p-4 bg-yellow-50 rounded-xl">
            <Coins className="w-8 h-8 text-yellow-500 mx-auto mb-2" />
            <div className="text-2xl font-bold text-yellow-600">{userStats.totalPoints.toLocaleString()}</div>
            <div className="text-sm text-gray-600">Total Points</div>
          </div>
          <div className="text-center p-4 bg-blue-50 rounded-xl">
            <Star className="w-8 h-8 text-blue-500 mx-auto mb-2" />
            <div className="text-2xl font-bold text-blue-600">{userStats.level}</div>
            <div className="text-sm text-gray-600">Current Level</div>
          </div>
          <div className="text-center p-4 bg-purple-50 rounded-xl">
            <Award className="w-8 h-8 text-purple-500 mx-auto mb-2" />
            <div className="text-2xl font-bold text-purple-600">{userStats.badgesEarned}</div>
            <div className="text-sm text-gray-600">Badges Earned</div>
          </div>
          <div className="text-center p-4 bg-green-50 rounded-xl">
            <Target className="w-8 h-8 text-green-500 mx-auto mb-2" />
            <div className="text-2xl font-bold text-green-600">{userStats.questsCompleted}</div>
            <div className="text-sm text-gray-600">Quests Completed</div>
          </div>
        </div>

        {/* Level Progress */}
        <div className="bg-gray-50 rounded-xl p-4">
          <div className="flex justify-between items-center mb-2">
            <span className="font-medium text-gray-700">Level {userStats.level} Progress</span>
            <span className="text-sm text-gray-600">
              {userStats.currentLevelProgress}/{userStats.nextLevelPoints} XP
            </span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-3">
            <div
              className="bg-gradient-to-r from-blue-500 to-purple-500 h-3 rounded-full transition-all duration-300"
              style={{ width: `${(userStats.currentLevelProgress / userStats.nextLevelPoints) * 100}%` }}
            />
          </div>
          <div className="text-xs text-gray-500 mt-1">
            {userStats.nextLevelPoints - userStats.currentLevelProgress} XP to next level
          </div>
        </div>
      </div>

      {/* Tab Navigation */}
      <div className="bg-gray-100 rounded-lg shadow-md p-6 mb-8 border border-gray-200">
        <div className="flex flex-wrap justify-center gap-3">
          {tabs.map(tab => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-6 py-3 rounded-xl font-medium transition-all ${
                  activeTab === tab.id
                    ? 'bg-orange-500 text-white shadow-lg transform scale-105'
                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200 hover:scale-102'
                }`}
              >
                <Icon className={`w-5 h-5 ${activeTab === tab.id ? 'text-white' : tab.color}`} />
                <span className="hidden sm:inline">{tab.name}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Content Area */}
      <div className="space-y-8">
        {renderContent()}
      </div>
    </div>
  );
};

export default RewardsPage;