import React from 'react';
import { 
  Camera, 
  ChefHat, 
  BarChart3, 
  Brain, 
  Package, 
  TrendingUp,
  Scan,
  Utensils,
  Heart,
  Target,
  ArrowRight,
  Sparkles
} from 'lucide-react';

const MealTrackingPage = ({ onNavClick }) => {
  const mealTrackingFeatures = [
    {
      id: 'MealScanner',
      title: 'AI Meal Scanner',
      description: 'Instantly scan and analyze your meals with advanced AI technology',
      icon: <Scan className="w-8 h-8" />,
      gradient: 'from-orange-400 to-red-500',
      bgGradient: 'from-orange-50 to-red-50',
      features: ['Instant food recognition', 'Nutrition analysis', 'Calorie counting'],
      action: 'Start Scanning'
    },
    {
      id: 'AICoaching',
      title: 'AI Nutrition Coach',
      description: 'Get personalized nutrition advice and meal recommendations',
      icon: <Brain className="w-8 h-8" />,
      gradient: 'from-purple-400 to-pink-500',
      bgGradient: 'from-purple-50 to-pink-50',
      features: ['Personal coaching', 'Smart recommendations', 'Goal tracking'],
      action: 'Get Coaching'
    },
    {
      id: 'RecipeSuggestions',
      title: 'Smart Recipes',
      description: 'Discover personalized recipes based on your preferences and goals',
      icon: <ChefHat className="w-8 h-8" />,
      gradient: 'from-green-400 to-teal-500',
      bgGradient: 'from-green-50 to-teal-50',
      features: ['Personalized recipes', 'Dietary preferences', 'Cooking instructions'],
      action: 'Browse Recipes'
    },
    {
      id: 'FoodInsights',
      title: 'Nutrition Insights',
      description: 'Track your nutrition patterns and get detailed health insights',
      icon: <BarChart3 className="w-8 h-8" />,
      gradient: 'from-blue-400 to-indigo-500',
      bgGradient: 'from-blue-50 to-indigo-50',
      features: ['Nutrition tracking', 'Health analytics', 'Progress reports'],
      action: 'View Insights'
    },
    {
      id: 'PantryInventory',
      title: 'Smart Pantry',
      description: 'Manage your pantry inventory and track expiration dates',
      icon: <Package className="w-8 h-8" />,
      gradient: 'from-amber-400 to-orange-500',
      bgGradient: 'from-amber-50 to-orange-50',
      features: ['Inventory management', 'Expiry tracking', 'Shopping lists'],
      action: 'Manage Pantry'
    },
    {
      id: 'MealPlanning',
      title: 'Meal Planner',
      description: 'Plan your weekly meals and generate shopping lists automatically',
      icon: <Target className="w-8 h-8" />,
      gradient: 'from-cyan-400 to-blue-500',
      bgGradient: 'from-cyan-50 to-blue-50',
      features: ['Weekly planning', 'Auto shopping lists', 'Meal prep guides'],
      action: 'Plan Meals'
    }
  ];

  const handleCardClick = (featureId) => {
     if (onNavClick) {
       onNavClick(featureId);
     }
   };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-green-50 py-8">
      {/* Header Section */}
      <div className="px-4 sm:px-6 lg:px-8 mb-8">
        <div className="text-center">
          <div className="flex items-center justify-center gap-3 mb-4">
            <div className="w-16 h-16 bg-gradient-to-r from-green-400 to-blue-500 rounded-full flex items-center justify-center">
              <Utensils className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-600 to-green-600 bg-clip-text text-transparent">
              Meal Tracking Hub
            </h1>
          </div>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Your comprehensive nutrition and meal management center. Track, analyze, and optimize your eating habits with AI-powered tools.
          </p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-xl p-6 shadow-lg border border-gray-100">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
                <Heart className="w-6 h-6 text-green-600" />
              </div>
              <div>
                <h3 className="text-2xl font-bold text-gray-800">1,247</h3>
                <p className="text-gray-600">Calories Today</p>
              </div>
            </div>
          </div>
          <div className="bg-white rounded-xl p-6 shadow-lg border border-gray-100">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-blue-600" />
              </div>
              <div>
                <h3 className="text-2xl font-bold text-gray-800">87%</h3>
                <p className="text-gray-600">Weekly Goal</p>
              </div>
            </div>
          </div>
          <div className="bg-white rounded-xl p-6 shadow-lg border border-gray-100">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center">
                <Sparkles className="w-6 h-6 text-purple-600" />
              </div>
              <div>
                <h3 className="text-2xl font-bold text-gray-800">15</h3>
                <p className="text-gray-600">Streak Days</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Feature Cards Grid */}
      <div className="px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {mealTrackingFeatures.map((feature) => (
            <div
              key={feature.id}
              onClick={() => handleCardClick(feature.id)}
              className="group cursor-pointer transform transition-all duration-300 hover:scale-105 hover:shadow-2xl"
            >
              <div className={`bg-gradient-to-br ${feature.bgGradient} rounded-2xl p-8 h-full border border-white shadow-lg`}>
                {/* Card Header */}
                <div className="flex items-start justify-between mb-6">
                  <div className={`w-16 h-16 bg-gradient-to-r ${feature.gradient} rounded-xl flex items-center justify-center text-white shadow-lg`}>
                    {feature.icon}
                  </div>
                  <ArrowRight className="w-6 h-6 text-gray-400 group-hover:text-gray-600 transition-colors" />
                </div>

                {/* Card Content */}
                <div className="mb-6">
                  <h3 className="text-2xl font-bold text-gray-800 mb-3 group-hover:text-gray-900 transition-colors">
                    {feature.title}
                  </h3>
                  <p className="text-gray-600 text-lg leading-relaxed mb-4">
                    {feature.description}
                  </p>
                </div>

                {/* Features List */}
                <div className="mb-6">
                  <ul className="space-y-2">
                    {feature.features.map((item, index) => (
                      <li key={index} className="flex items-center gap-3 text-gray-700">
                        <div className="w-2 h-2 bg-gradient-to-r from-green-400 to-blue-500 rounded-full"></div>
                        <span className="text-sm font-medium">{item}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                {/* Action Button */}
                <div className="mt-auto">
                  <button className={`w-full bg-gradient-to-r ${feature.gradient} text-white font-semibold py-3 px-6 rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 transform group-hover:scale-105`}>
                    {feature.action}
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Quick Actions Section */}
      <div className="px-4 sm:px-6 lg:px-8 mt-12">
        <div className="bg-white rounded-2xl p-8 shadow-lg border border-gray-100">
          <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">Quick Actions</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <button 
              onClick={() => handleCardClick('MealScanner')}
              className="flex items-center gap-4 p-4 bg-gradient-to-r from-orange-50 to-red-50 rounded-xl hover:shadow-md transition-all"
            >
              <Camera className="w-8 h-8 text-orange-600" />
              <div className="text-left">
                <h3 className="font-semibold text-gray-800">Scan Meal</h3>
                <p className="text-sm text-gray-600">Quick photo analysis</p>
              </div>
            </button>
            <button 
              onClick={() => handleCardClick('MealPlanning')}
              className="flex items-center gap-4 p-4 bg-gradient-to-r from-cyan-50 to-blue-50 rounded-xl hover:shadow-md transition-all"
            >
              <Target className="w-8 h-8 text-cyan-600" />
              <div className="text-left">
                <h3 className="font-semibold text-gray-800">Plan Week</h3>
                <p className="text-sm text-gray-600">Weekly meal planning</p>
              </div>
            </button>
            <button 
              onClick={() => handleCardClick('RecipeSuggestions')}
              className="flex items-center gap-4 p-4 bg-gradient-to-r from-green-50 to-teal-50 rounded-xl hover:shadow-md transition-all"
            >
              <ChefHat className="w-8 h-8 text-green-600" />
              <div className="text-left">
                <h3 className="font-semibold text-gray-800">Get Recipe</h3>
                <p className="text-sm text-gray-600">Smart suggestions</p>
              </div>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default MealTrackingPage;