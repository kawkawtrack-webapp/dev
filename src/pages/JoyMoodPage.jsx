import React, { useState } from 'react';
import { 
  Heart, 
  Camera, 
  Smile, 
  TrendingUp, 
  Clock, 
  Flame, 
  Users, 
  X,
  BarChart3,
  Target,
  Utensils,
  Star,
  ShoppingBag,
  Sparkles,
  Music,
  PawPrint,
  ChevronDown
} from 'lucide-react';
import ActivityCard from '../components/cards/ActivityCard';

import NewMoodScannerModal from '../components/modals/NewMoodScannerModal';

// Enhanced Hunger Scale Tracker
const HungerScaleTracker = () => {
  const [selectedLevel, setSelectedLevel] = useState('satisfied');
  const [showTrend, setShowTrend] = useState(false);

  const hungerLevels = [
    { id: 'starving1', emoji: '😫', label: 'Starving', level: 1 },
    { id: 'starving2', emoji: '😋', label: 'Starving', level: 2 },
    { id: 'ravenous', emoji: '😐', label: 'Ravenous', level: 3 },
    { id: 'hungry', emoji: '😟', label: 'Hungry', level: 4 },
    { id: 'satisfied', emoji: '😊', label: 'Satisfied', level: 5 },
    { id: 'full', emoji: '😵', label: 'Full', level: 6 },
    { id: 'stuffed', emoji: '🤤', label: 'Stuffed', level: 7 },
    { id: 'bloated', emoji: '😌', label: 'Bloated', level: 8 },
    { id: 'nauseous', emoji: '🤢', label: 'Nauseous', level: 9 }
  ];

  const currentLevel = hungerLevels.find(level => level.id === selectedLevel);

  return (
    <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all duration-300">
      {/* Header */}
      <div className="flex items-center gap-3 mb-2">
        <div className="w-10 h-10 bg-yellow-100 rounded-full flex items-center justify-center">
          <Utensils className="w-6 h-6 text-yellow-600" />
        </div>
        <h3 className="text-xl font-bold text-gray-700">Hunger Scale Tracker</h3>
      </div>
      <p className="text-gray-600 mb-6">Track hunger levels throughout the day to optimize meal timing</p>
      
      {/* Current Level Display */}
      <div className="text-center mb-8 p-6 bg-gray-50 rounded-xl shadow-sm border border-gray-200">
        <div className="text-6xl mb-3">{currentLevel?.emoji}</div>
        <div className="text-2xl font-bold text-green-600 mb-2">{currentLevel?.label}</div>
        <div className="text-gray-600">
          {selectedLevel === 'satisfied' && "Perfectly satisfied, not hungry or full"}
          {selectedLevel === 'hungry' && "Ready for a meal, stomach feels empty"}
          {selectedLevel === 'full' && "Comfortably full, satisfied with meal"}
        </div>
      </div>

      {/* 3x3 Hunger Grid */}
      <div className="grid grid-cols-3 gap-3 mb-6">
        {hungerLevels.map(level => (
          <button
            key={level.id}
            onClick={() => setSelectedLevel(level.id)}
            className={`p-4 rounded-xl transition-all hover:shadow-md ${
              selectedLevel === level.id 
                ? 'border-2 border-green-500 bg-gray-100 shadow-lg scale-105' 
                : 'bg-gray-100 border border-gray-200 hover:border-gray-300'
            }`}
          >
            <div className="text-2xl mb-2">{level.emoji}</div>
            <div className="text-xs font-semibold text-gray-700">{level.label}</div>
          </button>
        ))}
      </div>

      {/* Bottom Stats */}
      <div className="flex justify-between items-center">
        <div className="text-sm">
          <span className="text-gray-600">Daily Average:</span>
          <span className="font-bold text-gray-700 ml-1">Satisfied</span>
          <span className="text-gray-400 ml-1">5.2/9</span>
        </div>
        <button 
          onClick={() => setShowTrend(!showTrend)}
          className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded-full text-sm font-semibold transition-colors"
        >
          Trend
        </button>
      </div>
    </div>
  );
};

// Mood Insights Dashboard
const MoodInsightsDashboard = () => {
  const [activeTab, setActiveTab] = useState('daily');

  const tabs = [
    { id: 'daily', label: 'Daily' },
    { id: 'weekly', label: 'Weekly' },
    { id: 'monthly', label: 'Monthly' }
  ];

  return (
    <div className="space-y-6">
      {/* Analytics Dashboard Card */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all duration-300">
        <div className="flex items-center gap-3 mb-6">
          <Heart className="w-8 h-8 text-pink-500" />
          <h3 className="text-xl font-bold text-gray-700">Hunger Scale Tracker</h3>
        </div>
        
        <div className="text-center mb-8 p-6 bg-gray-50 rounded-xl shadow-sm border border-gray-200">
          <div className="h-64 bg-gray-50 rounded-xl p-6 border-2 border-dashed border-gray-200">
            <div className="h-full flex items-center justify-center">
              <div className="text-center text-gray-500">
                <TrendingUp className="w-12 h-12 mx-auto mb-2 text-orange-400" />
                <p className="text-sm">Line chart: 6 AM to 9 PM</p>
                <p className="text-xs">🔴 Actual Intake • ⭕ Daily Goal</p>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      {/* Tabs */}
      <div className="flex gap-2 mb-8">
        {tabs.map(tab => (
          <button 
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-6 py-3 rounded-xl font-semibold transition-all ${
              activeTab === tab.id 
                ? 'bg-orange-500 text-white shadow-md' 
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Two Panel Layout */}
      <div className="grid lg:grid-cols-2 gap-8">
        {/* Left Panel - Calorie Graph */}
        <div>
          <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
            📊 Calorie Intake Today
          </h3>
          <div className="h-64 bg-gray-50 rounded-xl p-6 border-2 border-dashed border-gray-200">
            <div className="h-full flex items-center justify-center">
              <div className="text-center text-gray-500">
                <TrendingUp className="w-12 h-12 mx-auto mb-2 text-orange-400" />
                <p className="text-sm">Line chart: 6 AM to 9 PM</p>
                <p className="text-xs">🔴 Actual Intake • ⭕ Daily Goal</p>
              </div>
            </div>
          </div>
        </div>
        
        {/* Right Panel - Today's Summary */}
        <div>
          <h3 className="text-lg font-bold text-blue-900 mb-4 flex items-center gap-2">
            📈 Today's Summary
          </h3>
          <div className="space-y-4">
            <div className="flex justify-between items-center p-4 bg-orange-50 rounded-xl">
              <span className="font-semibold text-gray-700">Total Calories</span>
              <span className="bg-orange-500 text-white px-4 py-2 rounded-full font-bold">1850 cal</span>
            </div>
            <div className="flex justify-between items-center p-4 bg-blue-50 rounded-xl">
              <span className="font-semibold text-gray-700">Goal Progress</span>
              <span className="bg-blue-500 text-white px-4 py-2 rounded-full font-bold">92.5%</span>
            </div>
            <div className="flex justify-between items-center p-4 bg-orange-50 rounded-xl">
              <span className="font-semibold text-gray-700">Meals Logged</span>
              <span className="bg-orange-500 text-white px-4 py-2 rounded-full font-bold">4/5</span>
            </div>
            <div className="flex justify-between items-center p-4 bg-blue-50 rounded-xl">
              <span className="font-semibold text-gray-700">Average Mood</span>
              <span className="bg-blue-500 text-white px-4 py-2 rounded-full font-bold">😊 Happy</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};



// Mood-Boosting Activities Section
const MoodBoostingActivities = () => {
  const activities = [
    {
      icon: "🛍️",
      title: "Mall Shopping Spree",
      difficulty: "Low",
      description: "Browse, try on clothes, carry bags",
      duration: "60 min",
      calories: "200 cal",
      bgColor: "blue"
    },
    {
      icon: "🧹",
      title: "Deep House Cleaning",
      difficulty: "Medium", 
      description: "Vacuum, scrub, organize everything",
      duration: "45 min",
      calories: "250 cal",
      bgColor: "orange"
    },
    {
      icon: "💃",
      title: "Dance Party in Room",
      difficulty: "Medium",
      description: "Turn up your playlist and go wild",
      duration: "25 min", 
      calories: "180 cal",
      bgColor: "orange"
    },
    {
      icon: "🐕",
      title: "Playing with Pets",
      difficulty: "Low",
      description: "Fetch, chase, and active playtime",
      duration: "40 min",
      calories: "160 cal", 
      bgColor: "orange"
    }
  ];

  return (
    <div className="space-y-6">
      <div className="text-center mb-8">
        <h2 className="text-3xl font-bold text-gray-700 mb-3">Mood-Boosting Activities</h2>
        <p className="text-gray-600 text-lg">Choose activities that match your energy level and boost your mood</p>
      </div>
      
      <div className="grid md:grid-cols-2 gap-6">
        {activities.map((activity, index) => (
          <ActivityCard key={index} {...activity} />
        ))}
      </div>
    </div>
  );
};

// Collapsible Section Component
const CollapsibleSection = ({ title, icon, children, defaultOpen = true }) => {
  const [isExpanded, setIsExpanded] = useState(defaultOpen);

  return (
    <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 mb-6 hover:shadow-md transition-all duration-300">
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="flex items-center justify-between p-6 cursor-pointer hover:bg-gray-50 transition-colors"
      >
        <div className="flex items-center gap-3">
          {icon}
          <h2 className="text-xl font-bold text-gray-700">{title}</h2>
        </div>
        <ChevronDown className={`w-6 h-6 text-gray-400 transition-transform duration-300 ${isExpanded ? 'rotate-180' : ''}`} />
      </div>
      
      <div className={`transition-all duration-300 ease-in-out overflow-hidden ${isExpanded ? 'max-h-[5000px]' : 'max-h-0'}`}>
        <div className="px-6 pb-6">
          {children}
        </div>
      </div>
    </div>
  );
};

// AI Nutrition Coach Component
const AINutritionCoach = () => {
  return (
    <div className="space-y-6">
      {/* AI Nutrition Coach Card */}
      <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-all duration-300">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center">
              <Sparkles className="w-6 h-6 text-purple-600" />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-gray-700">AI Nutrition Coach</h2>
              <p className="text-gray-600">Personalized nutrition guidance powered by AI</p>
            </div>
          </div>
          <span className="bg-orange-500 text-white px-3 py-1 rounded-full text-sm font-semibold">
            ⭐ Premium Feature
          </span>
        </div>

        {/* Macro Tracking */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="text-center">
            <div className="text-2xl font-bold text-gray-700 mb-1">87/150g</div>
            <div className="text-sm text-gray-600 mb-2">Protein</div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-orange-500 h-2 rounded-full" style={{width: '58%'}}></div>
            </div>
            <div className="text-xs text-gray-500 mt-1">58%</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-gray-700 mb-1">23/35g</div>
            <div className="text-sm text-gray-600 mb-2">Fiber</div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-orange-500 h-2 rounded-full" style={{width: '66%'}}></div>
            </div>
            <div className="text-xs text-gray-500 mt-1">66%</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-gray-700 mb-1">6/8</div>
            <div className="text-sm text-gray-600 mb-2">Water (glasses)</div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-blue-500 h-2 rounded-full" style={{width: '75%'}}></div>
            </div>
            <div className="text-xs text-gray-500 mt-1">75%</div>
          </div>
          <div className="text-center">
            <div className="text-2xl font-bold text-gray-700 mb-1">78/100%</div>
            <div className="text-sm text-gray-600 mb-2">Vitamins</div>
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div className="bg-orange-500 h-2 rounded-full" style={{width: '78%'}}></div>
            </div>
            <div className="text-xs text-gray-500 mt-1">78%</div>
          </div>
        </div>

        {/* AI Coach Tabs */}
        <div className="flex gap-2 mb-6 overflow-x-auto">
          {[
            { icon: '🍽️', label: 'Meal Plans' },
            { icon: '💡', label: 'AI Insights' },
            { icon: '📊', label: 'Progress' },
            { icon: '🛒', label: 'Smart Lists' }
          ].map((tab, index) => (
            <button 
              key={tab.label}
              className={`px-4 py-2 rounded-lg font-semibold whitespace-nowrap flex items-center gap-2 ${
                index === 0 
                  ? 'bg-orange-500 text-white' 
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              <span>{tab.icon}</span>
              {tab.label}
            </button>
          ))}
        </div>

        {/* Meal Recommendation */}
        <div>
          <h3 className="text-lg font-bold text-gray-700 mb-2">Today's Personalized Meal Recommendations</h3>
          <p className="text-gray-600 mb-6">Based on your mood patterns, calorie goals, and nutritional needs</p>
          
          <div className="bg-gray-50 rounded-xl p-6">
            <div className="flex justify-between items-start mb-4">
              <div>
                <div className="flex items-center gap-3 mb-2">
                  <h4 className="text-xl font-bold text-gray-700">Quinoa Power Bowl</h4>
                  <span className="bg-blue-100 text-blue-700 px-2 py-1 rounded-full text-xs font-semibold">Easy</span>
                  <span className="bg-blue-100 text-blue-700 px-2 py-1 rounded-full text-xs font-semibold">Lunch</span>
                </div>
                <div className="flex items-center gap-4 text-sm text-gray-600 mb-3">
                  <span className="flex items-center gap-1">
                    <Clock className="w-4 h-4" />
                    20 min
                  </span>
                  <span>420 cal</span>
                  <span>P: 18g</span>
                  <span>C: 45g</span>
                  <span>F: 12g</span>
                </div>
              </div>
            </div>
            
            <div className="bg-orange-50 rounded-xl p-4 mb-4 flex gap-2">
              <span>💡</span>
              <p className="text-orange-800 text-sm">
                High protein and fiber to boost afternoon energy based on mood patterns
              </p>
            </div>
            
            <div className="mb-4">
              <p className="text-sm text-gray-600 mb-2">
                <span className="font-semibold">Ingredients:</span> Quinoa • Black beans • Avocado • +2 more
              </p>
            </div>
            
            <div className="flex gap-3">
              <button className="bg-orange-500 hover:bg-orange-600 text-white px-4 py-2 rounded-xl font-semibold flex items-center gap-2">
                🔍 View Recipe
              </button>
              <button className="border-2 border-gray-300 text-gray-700 hover:bg-gray-50 px-4 py-2 rounded-xl font-semibold flex items-center gap-2">
                🛒 Add to List
              </button>
              <button className="border-2 border-gray-300 text-gray-700 hover:bg-gray-50 px-4 py-2 rounded-xl font-semibold flex items-center gap-2">
                📅 Schedule
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

// Main JoyMoodPage Component
const JoyMoodPage = () => {
  const [isNewMoodScannerOpen, setIsNewMoodScannerOpen] = useState(false);

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto p-6">
        {/* Page Header */}
        <div className="bg-gray-100 rounded-xl p-6 shadow-sm border border-gray-200 mb-6 hover:shadow-md transition-all duration-300">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-gradient-to-br from-orange-400 to-pink-500 rounded-xl flex items-center justify-center">
                <Heart className="w-7 h-7 text-white" />
              </div>
              <div>
                <h1 className="text-3xl font-bold text-gray-700">Joy & Mood Tracker</h1>
                <p className="text-gray-600">Track your emotional wellness and discover mood-boosting activities</p>
              </div>
            </div>
            <button 
              onClick={() => setIsNewMoodScannerOpen(true)}
              className="bg-orange-500 hover:bg-orange-600 text-white px-6 py-3 rounded-xl font-semibold transition-colors flex items-center gap-2"
            >
              <Heart className="w-5 h-5" />
              Log Mood
            </button>
          </div>
        </div>

        {/* Collapsible Sections */}
        <div className="space-y-6">
          {/* Hunger Scale Tracker Section */}
          <CollapsibleSection 
            title="Hunger Scale Tracker" 
            icon={<Utensils className="w-6 h-6 text-yellow-500" />}
            defaultOpen={true}
          >
            <HungerScaleTracker />
          </CollapsibleSection>
          
          {/* Mood Insights Dashboard Section */}
          <CollapsibleSection 
            title="Mood Insights Dashboard" 
            icon={<BarChart3 className="w-6 h-6 text-blue-500" />}
            defaultOpen={true}
          >
            <MoodInsightsDashboard />
          </CollapsibleSection>
          
          {/* AI Nutrition Coach Section */}
          <CollapsibleSection 
            title="AI Nutrition Coach" 
            icon={<Sparkles className="w-6 h-6 text-purple-500" />}
            defaultOpen={true}
          >
            <AINutritionCoach />
          </CollapsibleSection>
          
          {/* Mood-Boosting Activities Section */}
          <CollapsibleSection 
            title="Mood-Boosting Activities" 
            icon={<Sparkles className="w-6 h-6 text-purple-500" />}
            defaultOpen={true}
          >
            <MoodBoostingActivities />
          </CollapsibleSection>
        </div>
      </div>

      {/* Mood Logger Modal */}
      <NewMoodScannerModal 
        isOpen={isNewMoodScannerOpen} 
        onClose={() => setIsNewMoodScannerOpen(false)} 
      />
    </div>
  );
};

export default JoyMoodPage;