import React, { useState } from 'react';
import { BarChart, TrendingUp, Target, Calendar, Award, Eye, Brain, Heart } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const FoodInsightsPage = ({ onNavClick }) => {
  const [activeTab, setActiveTab] = useState('overview');

  const nutritionData = {
    calories: { current: 1850, target: 2000, percentage: 92.5 },
    protein: { current: 125, target: 150, percentage: 83.3 },
    carbs: { current: 180, target: 200, percentage: 90 },
    fat: { current: 65, target: 70, percentage: 92.8 }
  };

  const insights = [
    {
      id: 1,
      type: 'positive',
      title: 'Great Protein Intake!',
      description: 'You\'ve consistently met your protein goals this week.',
      icon: <Award className="w-5 h-5" />,
      color: 'green'
    },
    {
      id: 2,
      type: 'suggestion',
      title: 'Add More Fiber',
      description: 'Consider adding more vegetables to reach your fiber goals.',
      icon: <Target className="w-5 h-5" />,
      color: 'blue'
    },
    {
      id: 3,
      type: 'warning',
      title: 'Hydration Reminder',
      description: 'You\'re slightly behind on your daily water intake.',
      icon: <Eye className="w-5 h-5" />,
      color: 'orange'
    }
  ];

  const weeklyTrends = [
    { day: 'Mon', calories: 1950, protein: 140, carbs: 190, fat: 68 },
    { day: 'Tue', calories: 1800, protein: 120, carbs: 170, fat: 62 },
    { day: 'Wed', calories: 2100, protein: 155, carbs: 210, fat: 75 },
    { day: 'Thu', calories: 1850, protein: 125, carbs: 180, fat: 65 },
    { day: 'Fri', calories: 1900, protein: 135, carbs: 185, fat: 70 },
    { day: 'Sat', calories: 2050, protein: 150, carbs: 200, fat: 72 },
    { day: 'Sun', calories: 1750, protein: 115, carbs: 165, fat: 58 }
  ];

  const getProgressColor = (percentage) => {
    if (percentage >= 90) return 'bg-green-500';
    if (percentage >= 70) return 'bg-blue-500';
    if (percentage >= 50) return 'bg-orange-500';
    return 'bg-red-500';
  };

  const getInsightColor = (color) => {
    switch (color) {
      case 'green': return 'bg-green-100 text-green-800 border-green-200';
      case 'blue': return 'bg-blue-100 text-blue-800 border-blue-200';
      case 'orange': return 'bg-orange-100 text-orange-800 border-orange-200';
      default: return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
        {/* Navigation */}
        <MealTrackingNav onNavClick={onNavClick} activePage="FoodInsights" />
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">📊 Nutrition Insights</h1>
          <p className="text-gray-600">Understand your eating patterns and optimize your nutrition</p>
        </div>

        {/* Tab Navigation */}
        <div className="bg-white rounded-xl shadow-lg p-2 mb-6">
          <div className="flex space-x-1">
            {['overview', 'trends', 'goals'].map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`flex-1 py-2 px-4 rounded-lg text-sm font-medium transition-colors ${
                  activeTab === tab
                    ? 'bg-blue-600 text-white'
                    : 'text-gray-600 hover:text-gray-900 hover:bg-gray-100'
                }`}
              >
                {tab.charAt(0).toUpperCase() + tab.slice(1)}
              </button>
            ))}
          </div>
        </div>

        {activeTab === 'overview' && (
          <div className="space-y-6">
            {/* Today's Progress */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Today's Nutrition Progress</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                {Object.entries(nutritionData).map(([key, data]) => (
                  <div key={key} className="text-center">
                    <div className="mb-2">
                      <div className="text-2xl font-bold text-gray-900">{data.current}</div>
                      <div className="text-sm text-gray-600">/ {data.target} {key === 'calories' ? 'cal' : 'g'}</div>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2 mb-2">
                      <div 
                        className={`h-2 rounded-full ${getProgressColor(data.percentage)}`}
                        style={{ width: `${Math.min(data.percentage, 100)}%` }}
                      ></div>
                    </div>
                    <div className="text-sm font-medium text-gray-700">{data.percentage.toFixed(1)}%</div>
                    <div className="text-xs text-gray-500 capitalize">{key}</div>
                  </div>
                ))}
              </div>
            </div>

            {/* AI Insights */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
                <Brain className="w-5 h-5 text-blue-500" />
                AI-Powered Insights
              </h3>
              <div className="space-y-4">
                {insights.map((insight) => (
                  <div key={insight.id} className={`p-4 rounded-lg border ${getInsightColor(insight.color)}`}>
                    <div className="flex items-start gap-3">
                      <div className={`p-1 rounded ${insight.color === 'green' ? 'bg-green-200' : insight.color === 'blue' ? 'bg-blue-200' : 'bg-orange-200'}`}>
                        {insight.icon}
                      </div>
                      <div>
                        <h4 className="font-medium">{insight.title}</h4>
                        <p className="text-sm mt-1">{insight.description}</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'trends' && (
          <div className="space-y-6">
            {/* Weekly Trends Chart */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-green-500" />
                Weekly Nutrition Trends
              </h3>
              <div className="space-y-4">
                {weeklyTrends.map((day, index) => (
                  <div key={index} className="flex items-center gap-4">
                    <div className="w-12 text-sm font-medium text-gray-600">{day.day}</div>
                    <div className="flex-1 grid grid-cols-4 gap-2 text-sm">
                      <div className="text-center">
                        <div className="font-medium">{day.calories}</div>
                        <div className="text-xs text-gray-500">cal</div>
                      </div>
                      <div className="text-center">
                        <div className="font-medium">{day.protein}g</div>
                        <div className="text-xs text-gray-500">protein</div>
                      </div>
                      <div className="text-center">
                        <div className="font-medium">{day.carbs}g</div>
                        <div className="text-xs text-gray-500">carbs</div>
                      </div>
                      <div className="text-center">
                        <div className="font-medium">{day.fat}g</div>
                        <div className="text-xs text-gray-500">fat</div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'goals' && (
          <div className="space-y-6">
            {/* Goal Setting */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
                <Target className="w-5 h-5 text-blue-500" />
                Nutrition Goals
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Daily Calories</label>
                    <input 
                      type="number" 
                      value="2000" 
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Protein (g)</label>
                    <input 
                      type="number" 
                      value="150" 
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>
                </div>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Carbohydrates (g)</label>
                    <input 
                      type="number" 
                      value="200" 
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Fat (g)</label>
                    <input 
                      type="number" 
                      value="70" 
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>
                </div>
              </div>
              <button className="mt-6 px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
                Update Goals
              </button>
            </div>
          </div>
        )}
      </div>
  );
};

export default FoodInsightsPage;