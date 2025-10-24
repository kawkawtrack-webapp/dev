import { Coffee, Package, Music, Utensils, Sparkles, Phone, Watch, Dumbbell, Mountain, Crown, Gift, HelpCircle, Zap, Clock, Star, TrendingUp, Plus } from 'lucide-react';
import { useState } from 'react';

const RewardsStore = () => {
  const [selectedFilter, setSelectedFilter] = useState('All');
  const [userPoints] = useState(2450);

  const filters = ['All', 'Food', 'Wellness', 'Premium', 'Limited'];

  const RewardCard = ({ title, points, description, icon, tier, stock, tags = [], isFlashSale = false, originalPrice, timer, canAfford }) => {
    const tierColors = {
      bronze: 'border-amber-300 bg-gradient-to-br from-amber-50 to-yellow-50',
      silver: 'border-gray-300 bg-gradient-to-br from-gray-50 to-slate-50',
      gold: 'border-yellow-400 bg-gradient-to-br from-yellow-50 to-amber-50',
      platinum: 'border-purple-400 bg-gradient-to-br from-purple-50 to-indigo-50'
    };

    return (
      <div className={`border-2 rounded-lg p-4 hover:shadow-lg transition-all ${tierColors[tier]} ${!canAfford ? 'opacity-60' : ''}`}>
        {/* Tags */}
        <div className="flex flex-wrap gap-1 mb-2">
          {tags.map((tag, index) => {
            const tagStyles = {
              'Most redeemed': 'bg-red-500 text-white',
              'Just added': 'bg-green-500 text-white',
              'Top rated': 'bg-yellow-500 text-white',
              'Urgency': 'bg-red-600 text-white animate-pulse',
              'Flash Sale': 'bg-orange-500 text-white'
            };
            return (
              <span key={index} className={`text-xs px-2 py-1 rounded-full font-bold ${tagStyles[tag] || 'bg-gray-500 text-white'}`}>
                {tag}
              </span>
            );
          })}
        </div>

        <div className="flex items-start gap-3 mb-3">
          <div className="text-2xl">{icon}</div>
          <div className="flex-1">
            <h4 className="font-bold text-blue-900">{title}</h4>
            <p className="text-sm text-gray-600">{description}</p>
            
            {/* Price */}
            <div className="flex items-center gap-2 mt-2">
              {isFlashSale && originalPrice && (
                <span className="text-sm text-gray-500 line-through">{originalPrice} pts</span>
              )}
              <span className="font-bold text-lg text-orange-600">{points} pts</span>
              {isFlashSale && (
                <span className="bg-orange-500 text-white text-xs px-2 py-1 rounded font-bold">
                  {Math.round(((originalPrice - points) / originalPrice) * 100)}% off
                </span>
              )}
            </div>

            {/* Stock or Timer */}
            {stock && (
              <div className="text-sm text-gray-600 mt-1">
                Stock: <span className="font-bold">{stock} left</span>
              </div>
            )}
            {timer && (
              <div className="flex items-center gap-1 text-orange-600 text-sm font-bold mt-1">
                <Clock className="w-4 h-4" />
                {timer}
              </div>
            )}
          </div>
        </div>

        <button 
          className={`w-full py-2 rounded-lg font-medium transition-colors ${
            canAfford 
              ? 'bg-orange-500 text-white hover:bg-orange-600' 
              : 'bg-gray-300 text-gray-500 cursor-not-allowed'
          }`}
          disabled={!canAfford}
        >
          {canAfford ? 'Redeem' : 'Insufficient Points'}
        </button>
      </div>
    );
  };

  const MysteryBox = () => (
    <div className="border-2 border-purple-300 bg-gradient-to-br from-purple-50 to-indigo-50 rounded-lg p-4 hover:shadow-lg transition-all">
      <div className="flex items-start gap-3 mb-3">
        <div className="text-2xl">🎁</div>
        <div className="flex-1">
          <h4 className="font-bold text-blue-900">Mystery Box</h4>
          <p className="text-sm text-gray-600">❓ Worth 500-1500 pts</p>
          <p className="text-sm text-purple-600 font-medium">"Feeling lucky?"</p>
          <div className="font-bold text-lg text-orange-600 mt-2">500 pts</div>
        </div>
      </div>

      {/* Blurred prizes */}
      <div className="mb-3">
        <div className="text-xs text-gray-500 mb-2">Possible rewards:</div>
        <div className="grid grid-cols-3 gap-1">
          {['🎵', '☕', '🥜', '⌚', '💪', '🎁'].map((emoji, index) => (
            <div key={index} className="bg-white bg-opacity-50 backdrop-blur-sm rounded p-2 text-center text-lg filter blur-sm">
              {emoji}
            </div>
          ))}
        </div>
      </div>

      <button className="w-full py-2 rounded-lg font-medium bg-purple-500 text-white hover:bg-purple-600 transition-colors">
        Open Mystery Box
      </button>
    </div>
  );

  const bronzeRewards = [
    {
      title: 'Coffee Voucher',
      points: 300,
      description: '☕ Partner cafe',
      icon: <Coffee className="w-6 h-6 text-amber-600" />,
      tier: 'bronze',
      stock: 'Unlimited',
      canAfford: userPoints >= 300
    },
    {
      title: 'Snack Box',
      points: 450,
      description: '🥜 Healthy snacks',
      icon: <Package className="w-6 h-6 text-green-600" />,
      tier: 'bronze',
      stock: '23',
      canAfford: userPoints >= 450
    },
    {
      title: 'Workout Playlist',
      points: 200,
      description: '🎵 Instant download',
      icon: <Music className="w-6 h-6 text-purple-600" />,
      tier: 'bronze',
      canAfford: userPoints >= 200
    }
  ];

  const silverRewards = [
    {
      title: 'Free Meal',
      points: 600,
      description: '🔥 Partner restaurant',
      icon: <Utensils className="w-6 h-6 text-red-600" />,
      tier: 'silver',
      tags: ['Most redeemed', '15% off'],
      canAfford: userPoints >= 600
    },
    {
      title: 'Premium Week',
      points: 800,
      description: '✨ 7-day trial',
      icon: <Sparkles className="w-6 h-6 text-purple-600" />,
      tier: 'silver',
      tags: ['Just added'],
      canAfford: userPoints >= 800
    },
    {
      title: 'Nutrition Call',
      points: 1500,
      description: '⭐ 30-min session',
      icon: <Phone className="w-6 h-6 text-blue-600" />,
      tier: 'silver',
      tags: ['Top rated'],
      canAfford: userPoints >= 1500
    }
  ];

  const goldRewards = [
    {
      title: 'Fitness Tracker',
      points: 3000,
      description: '⌚ Smart watch',
      icon: <Watch className="w-6 h-6 text-blue-600" />,
      tier: 'gold',
      stock: '8',
      tags: ['Urgency'],
      canAfford: userPoints >= 3000
    },
    {
      title: 'Personal Training',
      points: 2500,
      description: '💪 3 sessions',
      icon: <Dumbbell className="w-6 h-6 text-red-600" />,
      tier: 'gold',
      canAfford: userPoints >= 2500
    },
    {
      title: 'Retreat Discount',
      points: 4000,
      description: '🏔️ 20% off',
      icon: <Mountain className="w-6 h-6 text-green-600" />,
      tier: 'gold',
      canAfford: userPoints >= 4000
    }
  ];

  const platinumRewards = [
    {
      title: 'VIP Membership',
      points: 5000,
      description: '👑 3 months premium',
      icon: <Crown className="w-6 h-6 text-yellow-600" />,
      tier: 'platinum',
      canAfford: userPoints >= 5000
    },
    {
      title: 'Wellness Kit',
      points: 6500,
      description: '🎁 Bundle pack',
      icon: <Gift className="w-6 h-6 text-purple-600" />,
      tier: 'platinum',
      canAfford: userPoints >= 6500
    }
  ];

  const specialRewards = [
    {
      title: 'Flash Sale',
      points: 400,
      originalPrice: 600,
      description: '⚡ Limited time offer',
      icon: <Zap className="w-6 h-6 text-yellow-600" />,
      tier: 'silver',
      tags: ['Flash Sale'],
      timer: '2d 14h left',
      isFlashSale: true,
      canAfford: userPoints >= 400
    }
  ];

  const allRewards = [...bronzeRewards, ...silverRewards, ...goldRewards, ...platinumRewards, ...specialRewards];

  const filteredRewards = selectedFilter === 'All' ? allRewards : 
    allRewards.filter(reward => {
      switch(selectedFilter) {
        case 'Food': return ['Coffee Voucher', 'Snack Box', 'Free Meal'].includes(reward.title);
        case 'Wellness': return ['Workout Playlist', 'Nutrition Call', 'Personal Training', 'Wellness Kit'].includes(reward.title);
        case 'Premium': return ['Premium Week', 'VIP Membership'].includes(reward.title);
        case 'Limited': return reward.stock || reward.timer;
        default: return true;
      }
    });

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div className="flex items-center gap-3">
          <Gift className="w-8 h-8 text-orange-500" />
          <h2 className="text-2xl font-bold text-blue-900">Rewards Marketplace</h2>
        </div>
        <div className="flex items-center gap-2 bg-gradient-to-r from-orange-500 to-yellow-500 text-white px-4 py-2 rounded-lg">
          <span className="font-bold">Balance: {userPoints.toLocaleString()} pts</span>
        </div>
      </div>

      {/* Filters */}
      <div className="flex flex-wrap gap-2">
        {filters.map(filter => (
          <button
            key={filter}
            onClick={() => setSelectedFilter(filter)}
            className={`px-4 py-2 rounded-lg font-medium transition-colors ${
              selectedFilter === filter
                ? 'bg-orange-500 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            {filter}
          </button>
        ))}
      </div>

      {/* Bronze Tier */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-amber-500 text-white px-3 py-1 rounded text-sm">Bronze Tier</span>
          <span className="text-sm text-gray-600">&lt;1000 pts</span>
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {bronzeRewards.filter(reward => selectedFilter === 'All' || filteredRewards.includes(reward)).map((reward, index) => (
            <RewardCard key={index} {...reward} />
          ))}
        </div>
      </div>

      {/* Silver Tier */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-gray-500 text-white px-3 py-1 rounded text-sm">Silver Tier</span>
          <span className="text-sm text-gray-600">1000-2500 pts</span>
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {silverRewards.filter(reward => selectedFilter === 'All' || filteredRewards.includes(reward)).map((reward, index) => (
            <RewardCard key={index} {...reward} />
          ))}
        </div>
      </div>

      {/* Gold Tier */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-yellow-500 text-white px-3 py-1 rounded text-sm">Gold Tier</span>
          <span className="text-sm text-gray-600">2500-5000 pts</span>
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {goldRewards.filter(reward => selectedFilter === 'All' || filteredRewards.includes(reward)).map((reward, index) => (
            <RewardCard key={index} {...reward} />
          ))}
        </div>
      </div>

      {/* Platinum Tier */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
          <span className="bg-purple-500 text-white px-3 py-1 rounded text-sm">Platinum</span>
          <span className="text-sm text-gray-600">5000+ pts</span>
        </h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {platinumRewards.filter(reward => selectedFilter === 'All' || filteredRewards.includes(reward)).map((reward, index) => (
            <RewardCard key={index} {...reward} />
          ))}
        </div>
      </div>

      {/* Special Section */}
      <div>
        <h3 className="text-lg font-bold text-blue-900 mb-4">Special Offers</h3>
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
          {specialRewards.map((reward, index) => (
            <RewardCard key={index} {...reward} />
          ))}
          <MysteryBox />
        </div>
      </div>
    </div>
  );
};

export default RewardsStore;