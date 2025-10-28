import React, { useState } from 'react';
import { Search, Filter, Clock, Users, ChefHat, Heart, ShoppingCart, BookOpen, Fish, Egg, Leaf } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const RecipeSuggestionsPage = ({ onNavClick }) => {
  const [activeTab, setActiveTab] = useState('suggestions');
  const [searchQuery, setSearchQuery] = useState('');

  const stats = [
    { label: 'Inventory', value: '9', icon: '🥗', color: 'blue' },
    { label: 'Matches', value: '4', icon: '✅', color: 'green' },
    { label: 'Expiring', value: '2', icon: '⚠️', color: 'orange' },
    { label: 'Waste Reduction', value: '85%', icon: '♻️', color: 'purple' }
  ];

  const recipes = [
    {
      id: 1,
      title: "Baked Salmon with Roasted Vegetables",
      description: "Omega-rich salmon with carrots and spinach",
      time: 30,
      servings: 2,
      difficulty: "medium",
      missing: 2,
      tags: ["Heart Healthy", "Omega-3", "Low Carb"],
      calories: 380,
      protein: 32,
      carbs: 18,
      fat: 22,
      ingredients: 3,
      total: 5,
      match: 88,
      saved: false
    },
    {
      id: 2,
      title: "Veggie Scrambled Eggs",
      description: "Eggs with spinach and herbs",
      time: 10,
      servings: 1,
      difficulty: "easy",
      missing: 2,
      tags: ["High Protein", "Quick", "Vegetarian"],
      calories: 280,
      protein: 24,
      carbs: 8,
      fat: 18,
      ingredients: 4,
      total: 6,
      match: 82,
      saved: true
    },
    {
      id: 3,
      title: "Quinoa Power Bowl",
      description: "Nutritious quinoa with mixed vegetables",
      time: 25,
      servings: 2,
      difficulty: "easy",
      missing: 1,
      tags: ["High Fiber", "Plant-based", "Complete Protein"],
      calories: 420,
      protein: 18,
      carbs: 45,
      fat: 12,
      ingredients: 4,
      total: 5,
      match: 91,
      saved: false
    }
  ];

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'easy': return 'bg-blue-100 text-blue-800';
      case 'medium': return 'bg-orange-100 text-orange-800';
      case 'hard': return 'bg-red-100 text-red-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getTagColor = (index) => {
    const colors = ['bg-blue-100 text-blue-800', 'bg-green-100 text-green-800', 'bg-purple-100 text-purple-800'];
    return colors[index % colors.length];
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      {/* Navigation */}
        <MealTrackingNav onNavClick={onNavClick} activePage="RecipeSuggestions" />
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">🍽️ Recipe Suggestions</h1>
          <p className="text-gray-600">Smart recipe recommendations based on your inventory</p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          {stats.map((stat, index) => (
            <div key={index} className="bg-white rounded-xl shadow-lg p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600">{stat.label}</p>
                  <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                </div>
                <div className="text-2xl">{stat.icon}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Tab Navigation */}
        <div className="bg-white rounded-xl shadow-lg p-2 mb-6">
          <div className="flex space-x-1">
            {[
              { id: 'suggestions', label: 'Smart Suggestions', icon: <ChefHat className="w-4 h-4" /> },
              { id: 'pantry', label: 'Pantry', icon: <Leaf className="w-4 h-4" /> },
              { id: 'planning', label: 'Meal Planning', icon: <BookOpen className="w-4 h-4" /> },
              { id: 'shopping', label: 'Shopping List', icon: <ShoppingCart className="w-4 h-4" /> }
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-colors ${
                  activeTab === tab.id
                    ? 'bg-orange-100 text-orange-800'
                    : 'text-gray-600 hover:bg-gray-100'
                }`}
              >
                {tab.icon}
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        {/* Search and Filters */}
        <div className="bg-white rounded-xl shadow-lg p-6 mb-6">
          <div className="flex gap-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
              <input
                type="text"
                placeholder="Search recipes..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
              />
            </div>
            <button className="flex items-center gap-2 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50">
              <Filter className="w-4 h-4" />
              Filters
            </button>
          </div>
        </div>

        {/* Recipe Cards */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {recipes.map((recipe) => (
            <div key={recipe.id} className="bg-white rounded-xl shadow-lg overflow-hidden">
              <div className="p-6">
                {/* Recipe Header */}
                <div className="flex items-start justify-between mb-3">
                  <div className="flex items-center gap-3">
                    <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
                      <Fish className="w-6 h-6 text-blue-600" />
                    </div>
                    <div>
                      <h3 className="text-lg font-semibold text-gray-900">{recipe.title}</h3>
                      <p className="text-sm text-gray-600">{recipe.description}</p>
                    </div>
                  </div>
                </div>

                {/* Recipe Info */}
                <div className="flex items-center gap-4 mb-3 text-sm text-gray-600">
                  <div className="flex items-center gap-1">
                    <Clock className="w-4 h-4" />
                    <span>{recipe.time} min</span>
                  </div>
                  <div className="flex items-center gap-1">
                    <Users className="w-4 h-4" />
                    <span>{recipe.servings} serving{recipe.servings > 1 ? 's' : ''}</span>
                  </div>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getDifficultyColor(recipe.difficulty)}`}>
                    {recipe.difficulty}
                  </span>
                  <span className="bg-orange-100 text-orange-800 px-2 py-1 rounded-full text-xs font-medium">
                    {recipe.missing} missing
                  </span>
                </div>

                {/* Tags */}
                <div className="flex flex-wrap gap-2 mb-4">
                  {recipe.tags.map((tag, index) => (
                    <span key={index} className={`px-2 py-1 rounded-full text-xs font-medium ${getTagColor(index)}`}>
                      {tag}
                    </span>
                  ))}
                </div>

                {/* Nutrition */}
                <div className="grid grid-cols-4 gap-2 mb-4">
                  <div className="text-center p-2 bg-gray-50 rounded-lg">
                    <div className="text-lg font-bold text-orange-500">{recipe.calories}</div>
                    <div className="text-xs text-gray-600">cal</div>
                  </div>
                  <div className="text-center p-2 bg-gray-50 rounded-lg">
                    <div className="text-lg font-bold text-blue-500">{recipe.protein}g</div>
                    <div className="text-xs text-gray-600">protein</div>
                  </div>
                  <div className="text-center p-2 bg-gray-50 rounded-lg">
                    <div className="text-lg font-bold text-green-500">{recipe.carbs}g</div>
                    <div className="text-xs text-gray-600">carbs</div>
                  </div>
                  <div className="text-center p-2 bg-gray-50 rounded-lg">
                    <div className="text-lg font-bold text-purple-500">{recipe.fat}g</div>
                    <div className="text-xs text-gray-600">fat</div>
                  </div>
                </div>

                {/* Ingredients Match */}
                <div className="mb-4">
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-sm text-gray-600">Ingredients Available</span>
                    <span className="text-sm font-medium">{recipe.ingredients}/{recipe.total}</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div 
                      className="bg-green-500 h-2 rounded-full" 
                      style={{ width: `${(recipe.ingredients / recipe.total) * 100}%` }}
                    ></div>
                  </div>
                </div>

                {/* Match Score */}
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center gap-2">
                    <span className="text-sm text-gray-600">Match Score</span>
                    <div className="w-12 h-12 relative">
                      <svg className="w-12 h-12 transform -rotate-90" viewBox="0 0 36 36">
                        <path
                          className="text-gray-200"
                          stroke="currentColor"
                          strokeWidth="3"
                          fill="none"
                          d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                        />
                        <path
                          className="text-orange-500"
                          stroke="currentColor"
                          strokeWidth="3"
                          strokeDasharray={`${recipe.match}, 100`}
                          fill="none"
                          d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"
                        />
                      </svg>
                      <div className="absolute inset-0 flex items-center justify-center">
                        <span className="text-sm font-bold text-orange-500">{recipe.match}</span>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Action Buttons */}
                <div className="flex gap-2">
                  <button className="flex-1 flex items-center justify-center gap-2 py-2 px-4 border border-gray-300 rounded-lg hover:bg-gray-50">
                    <Heart className={`w-4 h-4 ${recipe.saved ? 'text-red-500 fill-current' : 'text-gray-400'}`} />
                    Save
                  </button>
                  <button className="flex-1 flex items-center justify-center gap-2 py-2 px-4 border border-gray-300 rounded-lg hover:bg-gray-50">
                    <ShoppingCart className="w-4 h-4 text-gray-400" />
                    Add
                  </button>
                  <button className="flex-1 flex items-center justify-center gap-2 py-2 px-4 bg-orange-500 text-white rounded-lg hover:bg-orange-600">
                    <BookOpen className="w-4 h-4" />
                    View
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
    </div>
  );
};

export default RecipeSuggestionsPage;