import React from 'react';
import { 
  ArrowLeft, 
  Camera, 
  Brain, 
  ChefHat, 
  BarChart3, 
  Package, 
  Target 
} from 'lucide-react';

const MealTrackingNav = ({ onNavClick, currentPage, showBackButton = true, showQuickAccess = true }) => {
  const quickAccessItems = [
    { id: 'MealScanner', icon: Camera, label: 'Scanner', color: 'text-orange-600' },
    { id: 'AICoaching', icon: Brain, label: 'Coach', color: 'text-purple-600' },
    { id: 'RecipeSuggestions', icon: ChefHat, label: 'Recipes', color: 'text-green-600' },
    { id: 'FoodInsights', icon: BarChart3, label: 'Insights', color: 'text-blue-600' },
    { id: 'PantryInventory', icon: Package, label: 'Pantry', color: 'text-amber-600' },
    { id: 'MealPlanning', icon: Target, label: 'Planner', color: 'text-cyan-600' }
  ];

  return (
    <div className="bg-white rounded-xl shadow-lg border border-gray-100 p-4 mb-6">
      <div className="flex items-center justify-between">
        {/* Left side - Back button */}
        <div className="flex items-center gap-4">
          {showBackButton && (
            <button
              onClick={() => onNavClick('MealTracking')}
              className="flex items-center gap-2 px-4 py-2 bg-gray-100 hover:bg-gray-200 rounded-lg transition-colors duration-200"
            >
              <ArrowLeft className="w-4 h-4" />
              <span className="font-medium">Back to Hub</span>
            </button>
          )}
        </div>

        {/* Right side - Quick access buttons */}
        {showQuickAccess && (
          <div className="flex items-center gap-2">
            <span className="text-sm text-gray-500 mr-2">Quick Access:</span>
            {quickAccessItems.map((item) => {
              const Icon = item.icon;
              const isActive = currentPage === item.id;
              
              return (
                <button
                  key={item.id}
                  onClick={() => onNavClick(item.id)}
                  className={`p-2 rounded-lg transition-all duration-200 ${
                    isActive 
                      ? 'bg-blue-100 border-2 border-blue-300' 
                      : 'bg-gray-50 hover:bg-gray-100 border-2 border-transparent'
                  }`}
                  title={item.label}
                >
                  <Icon className={`w-5 h-5 ${isActive ? 'text-blue-600' : item.color}`} />
                </button>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

export default MealTrackingNav;