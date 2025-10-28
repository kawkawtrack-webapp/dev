import React, { useState } from 'react';
import { Settings, User, Clock, DollarSign, AlertTriangle, Heart, Dumbbell, Leaf, Fish } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const MealPlanningPage = ({ onNavClick }) => {
  const [activeTab, setActiveTab] = useState('generator');
  const [preferences, setPreferences] = useState({
    calorieGoal: 2000,
    servings: 1,
    dietType: 'balanced',
    cookingTime: 'medium',
    budget: 'moderate',
    allergies: '',
    foodsToAvoid: ''
  });

  const templates = [
    {
      id: 1,
      icon: '❤️',
      title: 'Weight Loss',
      description: '1800 cal',
      calories: 1800,
      type: 'weight-loss'
    },
    {
      id: 2,
      icon: '💪',
      title: 'Muscle Gain',
      description: '2200 cal high protein',
      calories: 2200,
      type: 'muscle-gain'
    },
    {
      id: 3,
      icon: '🥬',
      title: 'Vegetarian',
      description: '15 min quick meals',
      calories: 1900,
      type: 'vegetarian'
    },
    {
      id: 4,
      icon: '🐟',
      title: 'Mediterranean',
      description: 'Omega-3 rich',
      calories: 2100,
      type: 'mediterranean'
    }
  ];

  const savedPlans = [
    {
      id: 1,
      title: 'Healthy Balance Week',
      duration: '7 days',
      meals: 21,
      created: '2 days ago'
    },
    {
      id: 2,
      title: 'Quick & Easy',
      duration: '5 days',
      meals: 15,
      created: '1 week ago'
    }
  ];

  const handleGeneratePlan = () => {
    // Simulate plan generation
    alert('Generating personalized meal plan...');
  };

  const handleTemplateSelect = (template) => {
    setPreferences({
      ...preferences,
      calorieGoal: template.calories,
      dietType: template.type
    });
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      {/* Navigation */}
        <MealTrackingNav onNavClick={onNavClick} activePage="MealPlanning" />
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">🍽️ Meal Planning</h1>
          <p className="text-gray-600">Create personalized meal plans based on your preferences</p>
        </div>

        {/* Tab Navigation */}
        <div className="bg-white rounded-xl shadow-lg p-2 mb-6">
          <div className="flex space-x-1">
            {[
              { id: 'generator', label: 'Plan Generator', icon: <Settings className="w-4 h-4" /> },
              { id: 'current', label: 'Current', icon: <Leaf className="w-4 h-4" /> },
              { id: 'saved', label: 'Saved', icon: <Heart className="w-4 h-4" /> },
              { id: 'analysis', label: 'Analysis', icon: <Dumbbell className="w-4 h-4" /> }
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

        {activeTab === 'generator' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Preferences Card */}
            <div className="lg:col-span-2">
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h3 className="text-xl font-semibold text-gray-900 mb-6">Meal Plan Preferences</h3>
                
                <div className="space-y-6">
                  {/* Calorie Goal */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Calorie Goal: {preferences.calorieGoal} cal
                    </label>
                    <input
                      type="range"
                      min="1200"
                      max="3000"
                      step="100"
                      value={preferences.calorieGoal}
                      onChange={(e) => setPreferences({...preferences, calorieGoal: parseInt(e.target.value)})}
                      className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer slider"
                    />
                    <div className="flex justify-between text-xs text-gray-500 mt-1">
                      <span>1200</span>
                      <span>3000</span>
                    </div>
                  </div>

                  {/* Servings */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      <User className="w-4 h-4 inline mr-1" />
                      Servings: {preferences.servings} person{preferences.servings > 1 ? 's' : ''}
                    </label>
                    <input
                      type="range"
                      min="1"
                      max="8"
                      value={preferences.servings}
                      onChange={(e) => setPreferences({...preferences, servings: parseInt(e.target.value)})}
                      className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer slider"
                    />
                    <div className="flex justify-between text-xs text-gray-500 mt-1">
                      <span>1</span>
                      <span>8</span>
                    </div>
                  </div>

                  {/* Diet Type */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Diet Type
                    </label>
                    <select
                      value={preferences.dietType}
                      onChange={(e) => setPreferences({...preferences, dietType: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    >
                      <option value="balanced">Balanced</option>
                      <option value="vegetarian">Vegetarian</option>
                      <option value="vegan">Vegan</option>
                      <option value="keto">Keto</option>
                      <option value="paleo">Paleo</option>
                      <option value="mediterranean">Mediterranean</option>
                      <option value="high-protein">High Protein</option>
                      <option value="low-carb">Low Carb</option>
                    </select>
                  </div>

                  {/* Cooking Time */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      <Clock className="w-4 h-4 inline mr-1" />
                      Cooking Time
                    </label>
                    <select
                      value={preferences.cookingTime}
                      onChange={(e) => setPreferences({...preferences, cookingTime: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    >
                      <option value="quick">Quick (15 min)</option>
                      <option value="medium">Medium (30 min)</option>
                      <option value="long">Long (60+ min)</option>
                    </select>
                  </div>

                  {/* Budget */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      <DollarSign className="w-4 h-4 inline mr-1" />
                      Budget
                    </label>
                    <select
                      value={preferences.budget}
                      onChange={(e) => setPreferences({...preferences, budget: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    >
                      <option value="low">Low ($)</option>
                      <option value="moderate">Moderate ($$)</option>
                      <option value="high">High ($$$)</option>
                    </select>
                  </div>

                  {/* Allergies */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      <AlertTriangle className="w-4 h-4 inline mr-1" />
                      Allergies
                    </label>
                    <input
                      type="text"
                      placeholder="e.g., nuts, dairy, shellfish"
                      value={preferences.allergies}
                      onChange={(e) => setPreferences({...preferences, allergies: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    />
                  </div>

                  {/* Foods to Avoid */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Foods to Avoid
                    </label>
                    <input
                      type="text"
                      placeholder="e.g., mushrooms, olives, spicy food"
                      value={preferences.foodsToAvoid}
                      onChange={(e) => setPreferences({...preferences, foodsToAvoid: e.target.value})}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    />
                  </div>

                  {/* Generate Button */}
                  <button
                    onClick={handleGeneratePlan}
                    className="w-full bg-orange-500 hover:bg-orange-600 text-white font-semibold py-3 px-6 rounded-lg transition-colors"
                  >
                    Generate Meal Plan
                  </button>
                </div>
              </div>
            </div>

            {/* Templates Card */}
            <div className="space-y-6">
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Quick Templates</h3>
                <div className="grid grid-cols-2 gap-4">
                  {templates.map((template) => (
                    <button
                      key={template.id}
                      onClick={() => handleTemplateSelect(template)}
                      className="p-4 border border-gray-200 rounded-lg hover:border-orange-500 hover:bg-orange-50 transition-colors text-left"
                    >
                      <div className="text-2xl mb-2">{template.icon}</div>
                      <h4 className="font-medium text-gray-900 text-sm">{template.title}</h4>
                      <p className="text-xs text-gray-600 mt-1">{template.description}</p>
                    </button>
                  ))}
                </div>
              </div>

              {/* Saved Plans Card */}
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Saved Plans</h3>
                <div className="space-y-3">
                  {savedPlans.map((plan) => (
                    <div key={plan.id} className="p-3 border border-gray-200 rounded-lg hover:bg-gray-50 cursor-pointer">
                      <div className="flex justify-between items-start">
                        <div>
                          <h4 className="font-medium text-gray-900 text-sm">{plan.title}</h4>
                          <p className="text-xs text-gray-600">{plan.duration} • {plan.meals} meals</p>
                        </div>
                        <span className="text-xs text-gray-500">{plan.created}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'current' && (
          <div className="bg-white rounded-xl shadow-lg p-6">
            <h3 className="text-xl font-semibold text-gray-900 mb-4">Current Meal Plan</h3>
            <p className="text-gray-600">Your current meal plan will appear here once generated.</p>
          </div>
        )}

        {activeTab === 'saved' && (
          <div className="bg-white rounded-xl shadow-lg p-6">
            <h3 className="text-xl font-semibold text-gray-900 mb-4">Saved Meal Plans</h3>
            <div className="space-y-4">
              {savedPlans.map((plan) => (
                <div key={plan.id} className="p-4 border border-gray-200 rounded-lg">
                  <div className="flex justify-between items-center">
                    <div>
                      <h4 className="font-semibold text-gray-900">{plan.title}</h4>
                      <p className="text-sm text-gray-600">{plan.duration} • {plan.meals} meals • Created {plan.created}</p>
                    </div>
                    <div className="flex gap-2">
                      <button className="px-4 py-2 bg-orange-500 text-white rounded-lg hover:bg-orange-600 transition-colors">
                        View
                      </button>
                      <button className="px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50">
                        Delete
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {activeTab === 'analysis' && (
          <div className="bg-white rounded-xl shadow-lg p-6">
            <h3 className="text-xl font-semibold text-gray-900 mb-4">Meal Plan Analysis</h3>
            <p className="text-gray-600">Analysis of your meal planning patterns and nutrition goals will appear here.</p>
          </div>
        )}
      </div>
  );
};

export default MealPlanningPage;