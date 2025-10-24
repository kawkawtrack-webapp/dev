import React, { useState } from 'react';
import { Download, Share2, Heart, Clock, Users, Flame, Leaf, Fish, ChevronLeft, ChevronRight, Filter, Star } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const GeneratedPlansPage = ({ onNavClick }) => {
  const [selectedPlan, setSelectedPlan] = useState(null);
  const [currentWeek, setCurrentWeek] = useState(0);
  const [filter, setFilter] = useState('all');

  const generatedPlans = [
    {
      id: 1,
      title: 'Mediterranean Week',
      description: 'Heart-healthy Mediterranean diet plan',
      duration: '7 days',
      totalCalories: 1850,
      mealsPerDay: 3,
      rating: 4.8,
      tags: ['Mediterranean', 'Heart-Healthy', 'Omega-3'],
      nutrition: {
        calories: 1850,
        protein: 120,
        carbs: 180,
        fat: 70
      },
      meals: [
        {
          day: 'Monday',
          breakfast: 'Greek Yogurt with Honey and Nuts',
          lunch: 'Grilled Salmon with Quinoa Salad',
          dinner: 'Mediterranean Chicken with Roasted Vegetables'
        },
        {
          day: 'Tuesday',
          breakfast: 'Avocado Toast with Olive Oil',
          lunch: 'Greek Salad with Feta Cheese',
          dinner: 'Baked Cod with Lemon and Herbs'
        }
      ]
    },
    {
      id: 2,
      title: 'High-Protein Muscle',
      description: 'Muscle building high-protein meal plan',
      duration: '7 days',
      totalCalories: 2200,
      mealsPerDay: 4,
      rating: 4.6,
      tags: ['High-Protein', 'Muscle-Building', 'Fitness'],
      nutrition: {
        calories: 2200,
        protein: 180,
        carbs: 160,
        fat: 80
      },
      meals: [
        {
          day: 'Monday',
          breakfast: 'Protein Smoothie with Berries',
          lunch: 'Grilled Chicken Breast with Sweet Potato',
          dinner: 'Lean Beef Stir-Fry with Brown Rice'
        },
        {
          day: 'Tuesday',
          breakfast: 'Greek Yogurt with Protein Powder',
          lunch: 'Turkey and Avocado Wrap',
          dinner: 'Salmon with Quinoa and Asparagus'
        }
      ]
    },
    {
      id: 3,
      title: 'Weight Loss',
      description: 'Balanced low-calorie meal plan for weight loss',
      duration: '7 days',
      totalCalories: 1600,
      mealsPerDay: 3,
      rating: 4.7,
      tags: ['Weight-Loss', 'Low-Calorie', 'Balanced'],
      nutrition: {
        calories: 1600,
        protein: 100,
        carbs: 140,
        fat: 60
      },
      meals: [
        {
          day: 'Monday',
          breakfast: 'Oatmeal with Berries',
          lunch: 'Mixed Green Salad with Grilled Chicken',
          dinner: 'Steamed Fish with Vegetables'
        },
        {
          day: 'Tuesday',
          breakfast: 'Greek Yogurt with Fruit',
          lunch: 'Vegetable Soup with Whole Grain Bread',
          dinner: 'Turkey Meatballs with Zucchini Noodles'
        }
      ]
    }
  ];

  const weeklyPlans = [
    {
      week: 1,
      title: 'Week 1',
      status: 'current',
      progress: 85,
      meals: 21,
      completed: 18
    },
    {
      week: 2,
      title: 'Week 2',
      status: 'upcoming',
      progress: 0,
      meals: 21,
      completed: 0
    },
    {
      week: 3,
      title: 'Week 3',
      status: 'upcoming',
      progress: 0,
      meals: 21,
      completed: 0
    }
  ];

  const handleDownload = (plan) => {
    alert(`Downloading ${plan.title}...`);
  };

  const handleShare = (plan) => {
    alert(`Sharing ${plan.title}...`);
  };

  const handleSave = (plan) => {
    alert(`Saving ${plan.title}...`);
  };

  const filteredPlans = filter === 'all' 
    ? generatedPlans 
    : generatedPlans.filter(plan => plan.tags.some(tag => tag.toLowerCase().includes(filter)));

  return (
    <div className="min-h-screen bg-gray-50 py-8">
        {/* Navigation */}
        <MealTrackingNav onNavClick={onNavClick} activePage="GeneratedPlans" />
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">📋 Generated Plans</h1>
          <p className="text-gray-600">Your personalized meal plans and recommendations</p>
        </div>

        {/* Weekly Navigation */}
        <div className="bg-white rounded-xl shadow-lg p-6 mb-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-semibold text-gray-900">Weekly Plans</h2>
            <div className="flex items-center gap-2">
              <button
                onClick={() => setCurrentWeek(Math.max(0, currentWeek - 1))}
                className="p-2 rounded-lg hover:bg-gray-100"
              >
                <ChevronLeft className="w-5 h-5" />
              </button>
              <span className="text-sm font-medium">Week {currentWeek + 1}</span>
              <button
                onClick={() => setCurrentWeek(Math.min(2, currentWeek + 1))}
                className="p-2 rounded-lg hover:bg-gray-100"
              >
                <ChevronRight className="w-5 h-5" />
              </button>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {weeklyPlans.map((week) => (
              <div
                key={week.week}
                className={`p-4 rounded-lg border-2 cursor-pointer transition-colors ${
                  currentWeek === week.week - 1
                    ? 'border-orange-500 bg-orange-50'
                    : 'border-gray-200 hover:border-gray-300'
                }`}
                onClick={() => setCurrentWeek(week.week - 1)}
              >
                <h3 className="font-semibold text-gray-900 mb-2">{week.title}</h3>
                <div className="flex items-center gap-2 text-sm text-gray-600 mb-2">
                  <span>{week.meals} meals</span>
                  <span>•</span>
                  <span>{week.completed} completed</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-orange-500 h-2 rounded-full transition-all"
                    style={{ width: `${week.progress}%` }}
                  ></div>
                </div>
                <div className="text-xs text-gray-500 mt-1">{week.progress}% complete</div>
              </div>
            ))}
          </div>
        </div>

        {/* Filter Bar */}
        <div className="bg-white rounded-xl shadow-lg p-4 mb-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Filter className="w-5 h-5 text-gray-500" />
              <div className="flex gap-2">
                {['all', 'mediterranean', 'high-protein', 'weight-loss'].map((filterType) => (
                  <button
                    key={filterType}
                    onClick={() => setFilter(filterType)}
                    className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                      filter === filterType
                        ? 'bg-orange-100 text-orange-800'
                        : 'text-gray-600 hover:bg-gray-100'
                    }`}
                  >
                    {filterType.charAt(0).toUpperCase() + filterType.slice(1).replace('-', ' ')}
                  </button>
                ))}
              </div>
            </div>
            <div className="text-sm text-gray-600">
              {filteredPlans.length} plans found
            </div>
          </div>
        </div>

        {/* Plans Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {filteredPlans.map((plan) => (
            <div key={plan.id} className="bg-white rounded-xl shadow-lg overflow-hidden">
              {/* Plan Header */}
              <div className="bg-gradient-to-r from-orange-500 to-orange-600 p-6 text-white">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="text-xl font-bold">{plan.title}</h3>
                  <div className="flex items-center gap-1">
                    <Star className="w-4 h-4 fill-current" />
                    <span className="text-sm font-medium">{plan.rating}</span>
                  </div>
                </div>
                <p className="text-orange-100 mb-4">{plan.description}</p>
                <div className="flex flex-wrap gap-2">
                  {plan.tags.map((tag, index) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-orange-400 bg-opacity-30 rounded-full text-xs font-medium"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>

              {/* Plan Details */}
              <div className="p-6">
                {/* Nutrition Summary */}
                <div className="grid grid-cols-4 gap-4 mb-6">
                  <div className="text-center">
                    <div className="text-2xl font-bold text-orange-600">{plan.nutrition.calories}</div>
                    <div className="text-xs text-gray-600">Calories</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-green-600">{plan.nutrition.protein}g</div>
                    <div className="text-xs text-gray-600">Protein</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-blue-600">{plan.nutrition.carbs}g</div>
                    <div className="text-xs text-gray-600">Carbs</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-purple-600">{plan.nutrition.fat}g</div>
                    <div className="text-xs text-gray-600">Fat</div>
                  </div>
                </div>

                {/* Sample Meals */}
                <div className="mb-6">
                  <h4 className="font-semibold text-gray-900 mb-3">Sample Meals</h4>
                  <div className="space-y-2">
                    {plan.meals.slice(0, 2).map((meal, index) => (
                      <div key={index} className="text-sm">
                        <div className="font-medium text-gray-700">{meal.day}</div>
                        <div className="text-gray-600 text-xs space-y-1">
                          <div>🍳 {meal.breakfast}</div>
                          <div>🥗 {meal.lunch}</div>
                          <div>🍽️ {meal.dinner}</div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Action Buttons */}
                <div className="flex gap-2">
                  <button
                    onClick={() => setSelectedPlan(plan)}
                    className="flex-1 bg-orange-500 hover:bg-orange-600 text-white font-medium py-2 px-4 rounded-lg transition-colors"
                  >
                    View Plan
                  </button>
                  <button
                    onClick={() => handleDownload(plan)}
                    className="p-2 border border-gray-300 rounded-lg hover:bg-gray-50"
                  >
                    <Download className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => handleShare(plan)}
                    className="p-2 border border-gray-300 rounded-lg hover:bg-gray-50"
                  >
                    <Share2 className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => handleSave(plan)}
                    className="p-2 border border-gray-300 rounded-lg hover:bg-gray-50"
                  >
                    <Heart className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Plan Detail Modal */}
        {selectedPlan && (
          <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
            <div className="bg-white rounded-xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
              <div className="p-6">
                <div className="flex justify-between items-center mb-6">
                  <h2 className="text-2xl font-bold text-gray-900">{selectedPlan.title}</h2>
                  <button
                    onClick={() => setSelectedPlan(null)}
                    className="text-gray-500 hover:text-gray-700"
                  >
                    ✕
                  </button>
                </div>

                {/* Full Meal Plan */}
                <div className="space-y-6">
                  {selectedPlan.meals.map((meal, index) => (
                    <div key={index} className="border border-gray-200 rounded-lg p-4">
                      <h3 className="font-semibold text-gray-900 mb-3">{meal.day}</h3>
                      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <div>
                          <h4 className="font-medium text-orange-600 mb-2">🍳 Breakfast</h4>
                          <p className="text-sm text-gray-700">{meal.breakfast}</p>
                        </div>
                        <div>
                          <h4 className="font-medium text-green-600 mb-2">🥗 Lunch</h4>
                          <p className="text-sm text-gray-700">{meal.lunch}</p>
                        </div>
                        <div>
                          <h4 className="font-medium text-blue-600 mb-2">🍽️ Dinner</h4>
                          <p className="text-sm text-gray-700">{meal.dinner}</p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Action Buttons */}
                <div className="flex gap-3 mt-6">
                  <button
                    onClick={() => handleDownload(selectedPlan)}
                    className="flex items-center gap-2 bg-orange-500 hover:bg-orange-600 text-white font-medium py-2 px-4 rounded-lg transition-colors"
                  >
                    <Download className="w-4 h-4" />
                    Download Plan
                  </button>
                  <button
                    onClick={() => handleShare(selectedPlan)}
                    className="flex items-center gap-2 border border-gray-300 hover:bg-gray-50 font-medium py-2 px-4 rounded-lg transition-colors"
                  >
                    <Share2 className="w-4 h-4" />
                    Share
                  </button>
                  <button
                    onClick={() => setSelectedPlan(null)}
                    className="border border-gray-300 hover:bg-gray-50 font-medium py-2 px-4 rounded-lg transition-colors"
                  >
                    Close
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
  );
};

export default GeneratedPlansPage;