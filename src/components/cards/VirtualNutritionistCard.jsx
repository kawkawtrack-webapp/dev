import React, { useState } from 'react';
import { Apple, Clock, Target, TrendingUp, Award, Calendar } from 'lucide-react';

export default function VirtualNutritionistCard() {
  const [selectedMeal, setSelectedMeal] = useState('breakfast');
  const [waterIntake, setWaterIntake] = useState(6);
  const [activeTab, setActiveTab] = useState('meal-plan');

  const mealPlans = {
    breakfast: [
      { name: 'Overnight Oats', calories: 320, protein: 12, carbs: 45, fat: 8, time: '5 min prep' },
      { name: 'Greek Yogurt Bowl', calories: 280, protein: 20, carbs: 25, fat: 10, time: '3 min prep' },
      { name: 'Avocado Toast', calories: 350, protein: 8, carbs: 30, fat: 22, time: '5 min prep' }
    ],
    lunch: [
      { name: 'Quinoa Buddha Bowl', calories: 450, protein: 18, carbs: 55, fat: 15, time: '15 min prep' },
      { name: 'Grilled Chicken Salad', calories: 380, protein: 35, carbs: 20, fat: 18, time: '10 min prep' },
      { name: 'Lentil Soup', calories: 320, protein: 16, carbs: 45, fat: 8, time: '20 min prep' }
    ],
    dinner: [
      { name: 'Salmon & Vegetables', calories: 520, protein: 40, carbs: 25, fat: 28, time: '25 min prep' },
      { name: 'Turkey Meatballs', calories: 420, protein: 32, carbs: 30, fat: 18, time: '30 min prep' },
      { name: 'Vegetarian Stir-fry', calories: 380, protein: 15, carbs: 50, fat: 12, time: '15 min prep' }
    ]
  };

  const nutritionGoals = {
    calories: { current: 1850, target: 2000, unit: 'kcal' },
    protein: { current: 120, target: 150, unit: 'g' },
    carbs: { current: 180, target: 200, unit: 'g' },
    fat: { current: 65, target: 80, unit: 'g' }
  };

  // Helper functions
  const getProgressPercentage = (current, target) => {
    return Math.min((current / target) * 100, 100);
  };

  const getProgressColor = (current, target) => {
    const percentage = (current / target) * 100;
    if (percentage >= 100) return 'bg-green-500';
    if (percentage >= 75) return 'bg-blue-500';
    if (percentage >= 50) return 'bg-yellow-500';
    return 'bg-red-500';
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex items-center gap-3 mb-4">
          <Apple className="w-6 h-6 text-green-500" />
          <h2 className="text-xl font-bold text-blue-900">Virtual Nutritionist</h2>
        </div>
        <p className="text-gray-600">AI-powered personalized nutrition guidance</p>
      </div>

      {/* Tab Navigation */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex space-x-1 bg-gray-100 rounded-lg p-1 mb-6">
          {[
            { id: 'meal-plan', label: 'Meal Plan', icon: Apple },
            { id: 'nutrition', label: 'Nutrition', icon: Target },
            { id: 'progress', label: 'Progress', icon: TrendingUp }
          ].map(tab => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex-1 flex items-center justify-center gap-2 py-2 px-4 rounded-md font-medium transition-all ${
                  activeTab === tab.id
                    ? 'bg-white text-blue-600 shadow-sm'
                    : 'text-gray-600 hover:text-gray-800'
                }`}
              >
                <Icon className="w-4 h-4" />
                {tab.label}
              </button>
            );
          })}
        </div>

        {/* Meal Plan Tab */}
        {activeTab === 'meal-plan' && (
          <div className="space-y-6">
            {/* Meal Type Selector */}
            <div className="flex space-x-2">
              {['breakfast', 'lunch', 'dinner'].map(meal => (
                <button
                  key={meal}
                  onClick={() => setSelectedMeal(meal)}
                  className={`px-4 py-2 rounded-lg font-medium capitalize transition-all ${
                    selectedMeal === meal
                      ? 'bg-green-500 text-white'
                      : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                  }`}
                >
                  {meal}
                </button>
              ))}
            </div>

            {/* Meal Options */}
            <div className="grid gap-4">
              {mealPlans[selectedMeal].map((meal, index) => (
                <div key={index} className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
                  <div className="flex justify-between items-start mb-3">
                    <div>
                      <h4 className="font-bold text-blue-900">{meal.name}</h4>
                      <div className="flex items-center gap-2 text-sm text-gray-600">
                        <Clock className="w-4 h-4" />
                        {meal.time}
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-lg font-bold text-green-600">{meal.calories}</div>
                      <div className="text-xs text-gray-500">calories</div>
                    </div>
                  </div>
                  
                  <div className="grid grid-cols-3 gap-4 text-sm">
                    <div className="text-center p-2 bg-blue-50 rounded">
                      <div className="font-bold text-blue-600">{meal.protein}g</div>
                      <div className="text-gray-600">Protein</div>
                    </div>
                    <div className="text-center p-2 bg-yellow-50 rounded">
                      <div className="font-bold text-yellow-600">{meal.carbs}g</div>
                      <div className="text-gray-600">Carbs</div>
                    </div>
                    <div className="text-center p-2 bg-purple-50 rounded">
                      <div className="font-bold text-purple-600">{meal.fat}g</div>
                      <div className="text-gray-600">Fat</div>
                    </div>
                  </div>
                  
                  <button className="w-full mt-4 bg-green-500 hover:bg-green-600 text-white py-2 rounded-lg font-medium transition-colors">
                    Add to Meal Plan
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Nutrition Tab */}
        {activeTab === 'nutrition' && (
          <div className="space-y-6">
            {/* Daily Goals Progress */}
            <div className="space-y-4">
              <h3 className="font-bold text-blue-900">Daily Nutrition Goals</h3>
              {Object.entries(nutritionGoals).map(([key, goal]) => (
                <div key={key} className="space-y-2">
                  <div className="flex justify-between text-sm">
                    <span className="capitalize font-medium">{key}</span>
                    <span>{goal.current}/{goal.target} {goal.unit}</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <div
                      className={`h-3 rounded-full transition-all duration-300 ${getProgressColor(goal.current, goal.target)}`}
                      style={{ width: `${getProgressPercentage(goal.current, goal.target)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>

            {/* Water Intake */}
            <div className="border-t pt-6">
              <h3 className="font-bold text-blue-900 mb-4">Water Intake</h3>
              <div className="flex items-center justify-between mb-4">
                <span>Glasses consumed today</span>
                <span className="font-bold text-blue-600">{waterIntake}/8</span>
              </div>
              <div className="flex gap-2 mb-4">
                {[...Array(8)].map((_, i) => (
                  <div
                    key={i}
                    className={`w-8 h-10 rounded border-2 transition-colors ${
                      i < waterIntake
                        ? 'bg-blue-200 border-blue-400'
                        : 'border-gray-300'
                    }`}
                  />
                ))}
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => setWaterIntake(Math.max(0, waterIntake - 1))}
                  className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors"
                >
                  -1
                </button>
                <button
                  onClick={() => setWaterIntake(Math.min(8, waterIntake + 1))}
                  className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors"
                >
                  +1
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Progress Tab */}
        {activeTab === 'progress' && (
          <div className="space-y-6">
            {/* Weekly Stats */}
            <div>
              <h3 className="font-bold text-blue-900 mb-4">This Week's Progress</h3>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="text-center p-4 bg-green-50 rounded-lg">
                  <div className="text-2xl font-bold text-green-600">6/7</div>
                  <div className="text-sm text-gray-600">Days on Track</div>
                </div>
                <div className="text-center p-4 bg-blue-50 rounded-lg">
                  <div className="text-2xl font-bold text-blue-600">1,950</div>
                  <div className="text-sm text-gray-600">Avg Calories</div>
                </div>
                <div className="text-center p-4 bg-purple-50 rounded-lg">
                  <div className="text-2xl font-bold text-purple-600">140g</div>
                  <div className="text-sm text-gray-600">Avg Protein</div>
                </div>
                <div className="text-center p-4 bg-yellow-50 rounded-lg">
                  <div className="text-2xl font-bold text-yellow-600">7.2</div>
                  <div className="text-sm text-gray-600">Avg Water (glasses)</div>
                </div>
              </div>
            </div>

            {/* Achievements */}
            <div className="border-t pt-6">
              <h3 className="font-bold text-blue-900 mb-4">Recent Achievements</h3>
              <div className="space-y-3">
                <div className="flex items-center gap-3 p-3 bg-green-50 rounded-lg">
                  <Award className="w-6 h-6 text-green-500" />
                  <div>
                    <div className="font-medium text-green-800">Protein Goal Streak</div>
                    <div className="text-sm text-green-600">5 days in a row!</div>
                  </div>
                </div>
                <div className="flex items-center gap-3 p-3 bg-blue-50 rounded-lg">
                  <Award className="w-6 h-6 text-blue-500" />
                  <div>
                    <div className="font-medium text-blue-800">Hydration Hero</div>
                    <div className="text-sm text-blue-600">Met water goal 7 days straight</div>
                  </div>
                </div>
                <div className="flex items-center gap-3 p-3 bg-purple-50 rounded-lg">
                  <Award className="w-6 h-6 text-purple-500" />
                  <div>
                    <div className="font-medium text-purple-800">Meal Prep Master</div>
                    <div className="text-sm text-purple-600">Planned all meals this week</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}