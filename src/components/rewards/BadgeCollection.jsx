import { Award, Flame, Calendar, Star, Crown, Trophy, Diamond, Utensils, BarChart3, Salad, ChefHat, Sparkles, Dumbbell, Zap, Users, Heart, Smile, Brain, Palette, Circle, MessageCircle, ThumbsUp, Lock } from 'lucide-react';
import { useState } from 'react';

const BadgeCollection = () => {
  const [equippedBadges, setEquippedBadges] = useState(['Week Warrior', 'Balanced Pro', 'Fan']);

  const Badge = ({ name, description, icon, earned, rarity, progress, category, isSecret = false, canEquip = false }) => {
    const rarityColors = {
      common: 'from-gray-400 to-gray-600',
      rare: 'from-blue-400 to-blue-600',
      epic: 'from-purple-400 to-purple-600',
      legendary: 'from-yellow-400 to-yellow-600'
    };

    const categoryColors = {
      streaks: 'border-green-400',
      nutrition: 'border-orange-400',
      fitness: 'border-red-400',
      mood: 'border-purple-400',
      social: 'border-blue-400',
      secret: 'border-gray-400'
    };

    const isEquipped = equippedBadges.includes(name);

    const toggleEquip = () => {
      if (!earned) return;
      
      if (isEquipped) {
        setEquippedBadges(prev => prev.filter(badge => badge !== name));
      } else if (equippedBadges.length < 3) {
        setEquippedBadges(prev => [...prev, name]);
      }
    };

    return (
      <div 
        className={`relative border-2 rounded-lg p-4 transition-all duration-300 hover:scale-105 cursor-pointer ${
          categoryColors[category]
        } ${
          earned ? 'bg-white shadow-md' : 'bg-gray-100 opacity-40'
        } ${
          isEquipped ? 'ring-4 ring-yellow-400 ring-opacity-50' : ''
        }`}
        onClick={toggleEquip}
      >
        {/* Rarity indicator */}
        <div className={`absolute top-2 right-2 w-3 h-3 rounded-full bg-gradient-to-r ${rarityColors[rarity]}`}></div>
        
        {/* Equipped indicator */}
        {isEquipped && (
          <div className="absolute -top-2 -right-2 bg-yellow-500 text-white rounded-full w-6 h-6 flex items-center justify-center text-xs font-bold">
            ✓
          </div>
        )}

        {/* Badge content */}
        <div className="text-center">
          <div className={`text-4xl mb-2 ${earned ? '' : 'filter grayscale'}`}>
            {isSecret && !earned ? <Lock className="w-10 h-10 mx-auto text-gray-400" /> : icon}
          </div>
          
          <h4 className={`font-bold text-sm mb-1 ${earned ? 'text-blue-900' : 'text-gray-500'}`}>
            {isSecret && !earned ? '???' : name}
          </h4>
          
          <p className={`text-xs ${earned ? 'text-gray-600' : 'text-gray-400'}`}>
            {isSecret && !earned ? 'Secret Badge' : description}
          </p>

          {/* Progress ring for locked badges */}
          {!earned && progress && !isSecret && (
            <div className="mt-2">
              <div className="relative w-12 h-12 mx-auto">
                <svg className="w-12 h-12 transform -rotate-90" viewBox="0 0 36 36">
                  <path
                    d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    fill="none"
                    stroke="#e5e7eb"
                    strokeWidth="2"
                  />
                  <path
                    d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                    fill="none"
                    stroke="#3b82f6"
                    strokeWidth="2"
                    strokeDasharray={`${progress}, 100`}
                  />
                </svg>
                <div className="absolute inset-0 flex items-center justify-center">
                  <span className="text-xs font-bold text-blue-600">{progress}%</span>
                </div>
              </div>
            </div>
          )}

          {/* Sparkle animation for earned badges */}
          {earned && (
            <div className="absolute inset-0 pointer-events-none">
              <Sparkles className="absolute top-1 left-1 w-3 h-3 text-yellow-400 animate-pulse" />
              <Sparkles className="absolute bottom-1 right-1 w-3 h-3 text-yellow-400 animate-pulse delay-500" />
            </div>
          )}
        </div>
      </div>
    );
  };

  const streakBadges = [
    { name: 'Starter', description: '3 day streak', icon: '🔥', earned: true, rarity: 'common', progress: 100 },
    { name: 'Week Warrior', description: '7 day streak', icon: '📅', earned: true, rarity: 'common', progress: 100 },
    { name: 'Dedicated', description: '14 day streak', icon: '🌟', earned: false, rarity: 'rare', progress: 65 },
    { name: 'Month Master', description: '30 day streak', icon: '👑', earned: false, rarity: 'epic', progress: 23 },
    { name: 'Legend', description: '90 day streak', icon: '🏆', earned: false, rarity: 'epic', progress: 8 },
    { name: 'Untouchable', description: '365 day streak', icon: '💎', earned: false, rarity: 'legendary', progress: 2 }
  ];

  const nutritionBadges = [
    { name: 'First Bite', description: '1 meal logged', icon: '🍽️', earned: true, rarity: 'common', progress: 100 },
    { name: 'Macro Novice', description: '7 days tracking', icon: '📊', earned: false, rarity: 'common', progress: 85 },
    { name: 'Balanced Pro', description: '30 days tracking', icon: '🥗', earned: true, rarity: 'rare', progress: 100 },
    { name: 'Master', description: '90 days tracking', icon: '👨‍🍳', earned: false, rarity: 'epic', progress: 45 },
    { name: 'Wizard', description: '10k meals logged', icon: '🌟', earned: false, rarity: 'legendary', progress: 12 }
  ];

  const fitnessBadges = [
    { name: 'First Step', description: '1 workout', icon: '💪', earned: true, rarity: 'common', progress: 100 },
    { name: 'Beginner', description: '10 workouts', icon: '⚡', earned: false, rarity: 'common', progress: 90 },
    { name: 'Fan', description: '50 workouts', icon: '🏃', earned: true, rarity: 'rare', progress: 100 },
    { name: 'Beast', description: '100 workouts', icon: '🔥', earned: false, rarity: 'epic', progress: 67 },
    { name: 'Legend', description: '500 workouts', icon: '🦸', earned: false, rarity: 'legendary', progress: 15 }
  ];

  const moodBadges = [
    { name: 'Aware', description: 'First mood log', icon: '💜', earned: true, rarity: 'common', progress: 100 },
    { name: 'Check-in', description: '7 days logging', icon: '😊', earned: false, rarity: 'common', progress: 75 },
    { name: 'Mindful', description: '30 days logging', icon: '🧘', earned: true, rarity: 'rare', progress: 100 },
    { name: 'Positivity', description: '50+ happy days', icon: '🌈', earned: false, rarity: 'epic', progress: 55 },
    { name: 'Zen', description: '90 days logging', icon: '☯️', earned: false, rarity: 'legendary', progress: 25 }
  ];

  const socialBadges = [
    { name: 'Newbie', description: 'Joined community', icon: '👋', earned: true, rarity: 'common', progress: 100 },
    { name: 'Socializer', description: '10 comments', icon: '💬', earned: false, rarity: 'common', progress: 80 },
    { name: 'Popular', description: '100 likes received', icon: '⭐', earned: true, rarity: 'rare', progress: 100 },
    { name: 'Influencer', description: 'Top 10 this month', icon: '🏆', earned: false, rarity: 'epic', progress: 30 },
    { name: 'Legend', description: 'Top 3 for 3 months', icon: '👑', earned: false, rarity: 'legendary', progress: 5 }
  ];

  const secretBadges = [
    { name: 'Bronze Master', description: 'Complete all bronze', icon: '🔒', earned: false, rarity: 'epic', isSecret: true },
    { name: 'Point Collector', description: 'Reach 10k points', icon: '🔒', earned: false, rarity: 'epic', isSecret: true },
    { name: 'Helper', description: 'Help 100 users', icon: '🔒', earned: false, rarity: 'legendary', isSecret: true }
  ];

  const badgeCategories = [
    { name: 'Streaks', badges: streakBadges, color: 'green', icon: <Flame className="w-5 h-5" /> },
    { name: 'Nutrition', badges: nutritionBadges, color: 'orange', icon: <Utensils className="w-5 h-5" /> },
    { name: 'Fitness', badges: fitnessBadges, color: 'red', icon: <Dumbbell className="w-5 h-5" /> },
    { name: 'Mood', badges: moodBadges, color: 'purple', icon: <Heart className="w-5 h-5" /> },
    { name: 'Social', badges: socialBadges, color: 'blue', icon: <Users className="w-5 h-5" /> },
    { name: 'Secret', badges: secretBadges, color: 'gray', icon: <Lock className="w-5 h-5" /> }
  ];

  const colorMap = {
    green: 'text-green-600 bg-green-100',
    orange: 'text-orange-600 bg-orange-100',
    red: 'text-red-600 bg-red-100',
    purple: 'text-purple-600 bg-purple-100',
    blue: 'text-blue-600 bg-blue-100',
    gray: 'text-gray-600 bg-gray-100'
  };

  const totalBadges = badgeCategories.reduce((total, category) => total + category.badges.length, 0);
  const earnedBadges = badgeCategories.reduce((total, category) => 
    total + category.badges.filter(badge => badge.earned).length, 0
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div className="flex items-center gap-3">
          <Award className="w-8 h-8 text-orange-500" />
          <h2 className="text-2xl font-bold text-blue-900">Badge Collection</h2>
        </div>
        <div className="flex items-center gap-4">
          <div className="text-sm text-gray-600">
            <span className="font-bold text-blue-900">{earnedBadges}</span> / {totalBadges} earned
          </div>
          <div className="text-sm text-gray-600">
            <span className="font-bold text-blue-900">{equippedBadges.length}</span> / 3 equipped
          </div>
        </div>
      </div>

      {/* Equipped Badges */}
      <div className="bg-gradient-to-r from-yellow-50 to-orange-50 border-2 border-yellow-200 rounded-lg p-4">
        <h3 className="font-bold text-blue-900 mb-3 flex items-center gap-2">
          <Crown className="w-5 h-5 text-yellow-600" />
          Equipped Badges (Shown on Profile)
        </h3>
        <div className="grid grid-cols-3 gap-4">
          {Array.from({ length: 3 }, (_, index) => {
            const equippedBadge = equippedBadges[index];
            if (equippedBadge) {
              // Find the badge details
              const allBadges = badgeCategories.flatMap(cat => cat.badges);
              const badge = allBadges.find(b => b.name === equippedBadge);
              return (
                <div key={index} className="bg-white border-2 border-yellow-300 rounded-lg p-3 text-center">
                  <div className="text-2xl mb-1">{badge.icon}</div>
                  <div className="text-sm font-bold text-blue-900">{badge.name}</div>
                </div>
              );
            }
            return (
              <div key={index} className="bg-gray-100 border-2 border-gray-200 rounded-lg p-3 text-center">
                <div className="text-2xl mb-1 text-gray-400">+</div>
                <div className="text-sm text-gray-500">Empty Slot</div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Badge Categories */}
      {badgeCategories.map((category, categoryIndex) => (
        <div key={categoryIndex}>
          <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
            <span className={`${colorMap[category.color]} px-3 py-1 rounded-lg flex items-center gap-2`}>
              {category.icon}
              {category.name}
            </span>
          </h3>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
            {category.badges.map((badge, badgeIndex) => (
              <Badge 
                key={badgeIndex} 
                {...badge} 
                category={category.name.toLowerCase()}
                canEquip={badge.earned && equippedBadges.length < 3}
              />
            ))}
          </div>
        </div>
      ))}

      {/* Badge Features Info */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
        <h3 className="font-bold text-blue-900 mb-2">Badge Features</h3>
        <div className="grid md:grid-cols-2 gap-2 text-sm text-gray-700">
          <div>• Progress rings show completion status</div>
          <div>• Rarity affects badge border color</div>
          <div>• Equip up to 3 badges for your profile</div>
          <div>• Sparkle animation when earned</div>
          <div>• Hover to scale and see details</div>
          <div>• Secret badges unlock with special achievements</div>
        </div>
      </div>
    </div>
  );
};

export default BadgeCollection;