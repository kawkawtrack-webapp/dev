import React, { useState, useRef, useCallback } from "react";
import {
  AlertCircle,
  Award,
  BarChart,
  Camera,
  CheckCircle,
  Edit2,
  Eye,
  Info,
  Save,
  Scan,
  Square,
  Sparkles,
  Target,
  TrendingUp,
  Upload,
  X,
  XCircle,
  Zap,
} from "lucide-react";
import MealTrackingNav from "../components/MealTrackingNav";
import geminiService from "../services/geminiService";
import { compressImage, validateImage, getImageSize } from "../utils/imageCompression";

// Results Modal Component
const AnalysisResultsModal = ({
  isOpen,
  onClose,
  results,
  imagePreview,
  editingFoodIndex,
  editedFoodNames,
  onStartEditingFood,
  onSaveFoodName,
  onCancelEditingFood,
  editingMealTime,
  availableMealTimes,
  selectedMealTime,
  onStartEditingMealTime,
  onSaveMealTime,
  onCancelEditingMealTime,
  onMealTimeChange,
}) => {
  const [tempFoodName, setTempFoodName] = useState("");

  if (!isOpen || !results) return null;

  const totalNutrition = results.total_nutrition || {};
  const detectedFoods = results.detected_foods || [];
  const healthAnalysis = results.health_analysis || {};
  const healthInsights = results.health_insights || {};

  const handleEditClick = (index) => {
    setTempFoodName(detectedFoods[index]?.name || "");
    onStartEditingFood(index);
  };

  const handleSaveClick = (index) => {
    onSaveFoodName(index, tempFoodName);
    setTempFoodName("");
  };

  const handleCancelClick = () => {
    setTempFoodName("");
    onCancelEditingFood();
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4 overflow-y-auto">
      <div className="bg-white rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="sticky top-0 bg-gradient-to-r from-health-peach to-health-sage text-white p-8 rounded-t-2xl">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Sparkles className="w-8 h-8" />
              <div>
                <h2 className="text-2xl font-bold">AI Analysis Complete!</h2>
                <p className="text-orange-100">
                  Here's what we found in your meal
                </p>
              </div>
            </div>
            <button
              onClick={onClose}
              className="btn-pastel-enhanced btn-health-lavender-enhanced btn-pastel-icon-sm rounded-full"
              aria-label="Close analysis results"
            >
              <X className="w-6 h-6" />
            </button>
          </div>
        </div>

        <div className="p-6 space-y-6">
          {/* Image Preview */}
          {imagePreview && 
            <div className="rounded-xl overflow-hidden border-2 border-health-peach">
              <img
                src={imagePreview}
                alt="Analyzed meal"
                className="w-full h-64 object-cover"
              />
            </div>
          }

          {/* Health Score */}
          <div className="bg-gradient-to-br from-health-mint to-health-sky rounded-xl p-8 border border-health-mint">
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-3">
                <Award className="w-8 h-8 text-green-600" />
                <div>
                  <h3 className="text-xl font-bold text-gray-800">
                    Health Score
                  </h3>
                  <p className="text-sm text-gray-600">
                    Overall nutritional rating
                  </p>
                </div>
              </div>
              <div className="text-right">
                <div className="text-4xl font-bold text-green-600">
                  {healthAnalysis.health_score || 75}/100
                </div>
                <p className="text-sm text-gray-600">
                  {healthAnalysis.health_score >= 80
                    ? "Excellent!"
                    : healthAnalysis.health_score >= 60
                      ? "Good"
                      : "Needs Improvement"}
                </p>
              </div>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-3">
              <div
                className="bg-gradient-to-r from-health-mint to-health-sage h-3 rounded-full transition-all duration-500"
                style={{ width: `${healthAnalysis.health_score || 75}%` }}
              ></div>
            </div>
          </div>

          {/* Total Nutrition Summary */}
          <div className="bg-white rounded-xl border-2 border-gray-200 p-8">
            <h3 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
              <BarChart className="w-6 h-6 text-orange-500" />
              Total Nutrition Summary
            </h3>
            {/* Compact Nutrition Grid */}
            <div className="bg-gradient-to-r from-health-peach to-health-lavender rounded-xl p-6 border border-health-peach">
              <div className="grid grid-cols-2 gap-4">
                {/* Primary Macros */}
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-600">
                      Calories
                    </span>
                    <span className="text-xl font-bold text-orange-600">
                      {Math.round(totalNutrition.calories || 0)}
                    </span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-600">
                      Protein
                    </span>
                    <span className="text-lg font-bold text-blue-600">
                      {Math.round(totalNutrition.protein || 0)}g
                    </span>
                  </div>
                </div>

                {/* Secondary Macros */}
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-600">
                      Carbs
                    </span>
                    <span className="text-lg font-bold text-yellow-600">
                      {Math.round(totalNutrition.carbohydrates || 0)}g
                    </span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-600">
                      Fat
                    </span>
                    <span className="text-lg font-bold text-purple-600">
                      {Math.round(totalNutrition.fat || 0)}g
                    </span>
                  </div>
                </div>
              </div>

              {/* Optional Fiber Display (only if significant) */}
              {totalNutrition.fiber && totalNutrition.fiber > 2 && 
                <div className="mt-3 pt-3 border-t border-gray-200">
                  <div className="flex justify-between items-center">
                    <span className="text-sm font-medium text-gray-600">
                      Fiber
                    </span>
                    <span className="text-sm font-bold text-green-600">
                      {Math.round(totalNutrition.fiber)}g
                    </span>
                  </div>
                </div>
              }
            </div>
          </div>

          {/* Meal Time Section */}
          {results.meal_context && 
            <div className="bg-white rounded-xl border-2 border-gray-200 p-8">
              <h3 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                <span className="text-2xl">🕐</span>
                Meal Time
              </h3>

              {editingMealTime ? 
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Select Meal Time:
                    </label>
                    <select
                      value={selectedMealTime}
                      onChange={(e) => onMealTimeChange(e.target.value)}
                      className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-health-sky focus:outline-none"
                    >
                      <option value="">Select a meal time...</option>
                      {availableMealTimes.map((mealTime) => 
                        <option key={mealTime.type} value={mealTime.type}>
                          {mealTime.emoji} {mealTime.label} -{" "}
                          {mealTime.description}
                        </option>
                      )}
                    </select>
                  </div>

                  <div className="flex gap-2">
                    <button
                      onClick={onSaveMealTime}
                      disabled={!selectedMealTime}
                      className="btn-pastel-enhanced btn-health-mint-enhanced btn-pastel-rounded flex items-center gap-2"
                      aria-label="Save meal time"
                    >
                      <Save className="w-4 h-4" />
                      Save
                    </button>
                    <button
                      onClick={onCancelEditingMealTime}
                      className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-rounded flex items-center gap-2"
                      aria-label="Cancel editing meal time"
                    >
                      <XCircle className="w-4 h-4" />
                      Cancel
                    </button>
                  </div>
                </div>
               : 
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className="bg-health-peach rounded-lg p-3 border border-health-peach">
                      <span className="text-2xl">
                        {results.meal_context.meal_time_info?.emoji || "🍽️"}
                      </span>
                    </div>
                    <div>
                      <div className="text-lg font-semibold text-gray-800">
                        {results.meal_context.meal_time_info?.label ||
                          results.meal_context.meal_type
                            ?.charAt(0)
                            .toUpperCase() +
                            results.meal_context.meal_type?.slice(1) ||
                          "Meal"}
                      </div>
                      <div className="text-sm text-gray-600">
                        {results.meal_context.meal_time_info?.description ||
                          "Meal time"}
                        {results.meal_context.auto_detected && 
                          <span className="ml-2 text-xs bg-blue-100 text-blue-700 px-2 py-1 rounded-full">
                            Auto-detected
                          </span>
                        }
                      </div>
                      {results.meal_context.timestamp && 
                        <div className="text-xs text-gray-500 mt-1">
                          {new Date(
                            results.meal_context.timestamp,
                          ).toLocaleString()}
                        </div>
                      }
                    </div>
                  </div>
                  <button
                    onClick={onStartEditingMealTime}
                    className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-sm flex items-center gap-2"
                    aria-label="Edit meal time"
                  >
                    <Edit2 className="w-4 h-4" />
                    Edit
                  </button>
                </div>
              }
            </div>
          }

          {/* Detected Foods */}
          <div className="bg-white rounded-xl border-2 border-gray-200 p-8">
            <h3 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
              <Eye className="w-6 h-6 text-orange-500" />
              Detected Foods ({detectedFoods.length})
            </h3>
            <div className="space-y-3">
              {detectedFoods.map((food, index) => 
                <div
                  key={index}
                  className={`bg-gradient-to-r ${food.is_malaysian_food ? "from-health-peach via-white to-health-sage" : "from-gray-50 to-white"} rounded-lg p-6 border-2 ${food.is_malaysian_food ? "border-health-peach" : "border-gray-200"} hover:border-health-sky transition-all shadow-sm hover:shadow-md`}
                >
                  <div className="flex items-start justify-between mb-2">
                    <div className="flex-1">
                      {editingFoodIndex === index ? 
                        <div className="flex items-center gap-2">
                          <input
                            type="text"
                            value={tempFoodName}
                            onChange={(e) => setTempFoodName(e.target.value)}
                            className="font-bold text-gray-800 text-lg bg-white border-2 border-health-sky rounded-lg px-3 py-1 flex-1 focus:outline-none focus:border-health-sky"
                            placeholder="Enter food name"
                            autoFocus
                            onKeyPress={(e) => {
                              if (e.key === "Enter") {
                                handleSaveClick(index);
                              } else if (e.key === "Escape") {
                                handleCancelClick();
                              }
                            }}
                          />
                          <button
                            onClick={() => handleSaveClick(index)}
                            className="btn-pastel-enhanced btn-health-mint-enhanced btn-pastel-icon-sm"
                            title="Save changes"
                            aria-label="Save food name changes"
                          >
                            <Save className="w-4 h-4" />
                          </button>
                          <button
                            onClick={handleCancelClick}
                            className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-icon-sm"
                            title="Cancel editing"
                            aria-label="Cancel editing food name"
                          >
                            <XCircle className="w-4 h-4" />
                          </button>
                        </div>
                       : 
                        <div className="flex items-center gap-2">
                          <h4 className="font-bold text-gray-800 text-lg capitalize flex-1">
                            {food.is_malaysian_food && "🇲🇾 "}
                            {food.name || "Unknown Food"}
                          </h4>
                          <button
                            onClick={() => handleEditClick(index)}
                            className="btn-pastel-enhanced btn-health-sky-enhanced btn-pastel-icon-sm"
                            title="Edit food name"
                            aria-label="Edit food name"
                          >
                            <Edit2 className="w-4 h-4" />
                          </button>
                        </div>
                      }
                      {food.name_malay && 
                        <p className="text-sm text-gray-600 italic mt-1">
                          {food.name_malay}
                        </p>
                      }

                      {/* Food Summary/Insight */}
                      {food.enhanced && 
                        <p className="text-sm text-gray-700 mt-2 bg-health-peach border border-health-peach rounded-lg p-2">
                          {food.is_malaysian_food
                            ? `A delicious ${food.spice_level ? food.spice_level + " spiced" : ""} Malaysian dish${food.halal ? " (Halal)" : ""}! Rich in nutrients and full of authentic flavors.`
                            : `A healthy choice with ${food.nutrition?.protein ? food.nutrition.protein + "g of protein" : "balanced nutrients"}. ${food.nutrition?.calories < 300 ? "Light and nutritious!" : food.nutrition?.protein > 20 ? "Great for protein intake!" : "Enjoy!"}`}
                        </p>
                      }

                      <div className="flex flex-wrap gap-1 mt-2">
                        {food.category && 
                          <span className="text-xs bg-health-peach text-orange-700 px-2 py-1 rounded-full">
                            {food.category}
                          </span>
                        }
                        {food.halal && 
                          <span className="text-xs bg-green-100 text-green-700 px-2 py-1 rounded-full">
                            ✓ Halal
                          </span>
                        }
                        {food.spice_level && 
                          <span className="text-xs bg-red-100 text-red-700 px-2 py-1 rounded-full">
                            🌶️ {food.spice_level}
                          </span>
                        }
                        {food.enhanced && 
                          <span className="text-xs bg-blue-100 text-blue-700 px-2 py-1 rounded-full">
                            ✨ Enhanced
                          </span>
                        }
                        {food.source && 
                          <span className="text-xs bg-purple-100 text-purple-700 px-2 py-1 rounded-full">
                            📚 {food.source}
                          </span>
                        }
                      </div>
                    </div>
                    {food.confidence && 
                      <div className="text-right">
                        <div className="text-sm font-bold text-green-600">
                          {Math.round(food.confidence * 100)}%
                        </div>
                        <div className="text-xs text-gray-500">Confidence</div>
                      </div>
                    }
                  </div>

                  {food.estimated_portion_grams && 
                    <div className="text-sm text-gray-600 mb-2">
                      📏 Estimated portion:{" "}
                      <span className="font-semibold">
                        {food.estimated_portion_grams}g
                      </span>
                    </div>
                  }

                  {/* Food Nutrition */}
                  {food.nutrition && 
                    <div className="grid grid-cols-4 gap-2 mt-3 pt-3 border-t border-gray-200">
                      <div className="text-center p-2 bg-gradient-to-br from-health-peach to-white rounded-lg">
                        <div className="text-sm font-bold text-orange-600">
                          {Math.round(food.nutrition.calories || 0)}
                        </div>
                        <div className="text-xs text-gray-600 font-medium">
                          cal
                        </div>
                      </div>
                      {food.nutrition.protein > 0 && 
                        <div className="text-center p-2 bg-gradient-to-br from-blue-50 to-white rounded-lg">
                          <div className="text-sm font-bold text-blue-600">
                            {Math.round(food.nutrition.protein)}g
                          </div>
                          <div className="text-xs text-gray-600 font-medium">
                            protein
                          </div>
                        </div>
                      }
                      <div className="text-center p-2 bg-gradient-to-br from-yellow-50 to-white rounded-lg">
                        <div className="text-sm font-bold text-yellow-600">
                          {Math.round(food.nutrition.carbohydrates || 0)}g
                        </div>
                        <div className="text-xs text-gray-600 font-medium">
                          carbs
                        </div>
                      </div>
                      <div className="text-center p-2 bg-gradient-to-br from-purple-50 to-white rounded-lg">
                        <div className="text-sm font-bold text-purple-600">
                          {Math.round(food.nutrition.fat || 0)}g
                        </div>
                        <div className="text-xs text-gray-600 font-medium">
                          fat
                        </div>
                      </div>
                    </div>
                  }

                  {/* Allergens */}
                  {food.allergens && food.allergens.length > 0 && 
                    <div className="mt-3 flex items-center gap-2">
                      <AlertCircle className="w-4 h-4 text-red-500" />
                      <div className="text-sm text-red-600">
                        <span className="font-semibold">Allergens:</span>{" "}
                        {food.allergens.join(", ")}
                      </div>
                    </div>
                  }

                  {/* Dietary Tags */}
                  {food.dietary_tags && food.dietary_tags.length > 0 && 
                    <div className="mt-2 flex flex-wrap gap-1">
                      {food.dietary_tags.map((tag, idx) => 
                        <span
                          key={idx}
                          className="text-xs bg-green-100 text-green-700 px-2 py-1 rounded-full"
                        >
                          {tag}
                        </span>
                      )}
                    </div>
                  }
                </div>
              )}
            </div>
          </div>

          {/* Health Insights */}
          {healthInsights && Object.keys(healthInsights).length > 0 && 
            <div className="bg-gradient-to-br from-health-sky to-health-lavender rounded-xl p-8 border border-health-sky">
              <h3 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                <TrendingUp className="w-6 h-6 text-blue-500" />
                Health Insights & Recommendations
              </h3>
              <div className="space-y-3">
                {healthInsights.strengths &&
                  healthInsights.strengths.length > 0 && 
                    <div>
                      <h4 className="font-semibold text-green-700 mb-2 flex items-center gap-2">
                        <CheckCircle className="w-5 h-5" />
                        Strengths
                      </h4>
                      <ul className="list-disc list-inside space-y-1 text-gray-700">
                        {healthInsights.strengths.map((strength, idx) => 
                          <li key={idx} className="text-sm">
                            {strength}
                          </li>
                        )}
                      </ul>
                    </div>
                  }

                {healthInsights.concerns &&
                  healthInsights.concerns.length > 0 && 
                    <div>
                      <h4 className="font-semibold text-orange-700 mb-2 flex items-center gap-2">
                        <AlertCircle className="w-5 h-5" />
                        Areas to Watch
                      </h4>
                      <ul className="list-disc list-inside space-y-1 text-gray-700">
                        {healthInsights.concerns.map((concern, idx) => 
                          <li key={idx} className="text-sm">
                            {concern}
                          </li>
                        )}
                      </ul>
                    </div>
                  }

                {healthInsights.recommendations &&
                  healthInsights.recommendations.length > 0 && 
                    <div>
                      <h4 className="font-semibold text-blue-700 mb-2 flex items-center gap-2">
                        <Info className="w-5 h-5" />
                        Recommendations
                      </h4>
                      <div className="space-y-3">
                        {healthInsights.recommendations.map((rec, idx) => 
                          <div key={idx}>
                            {typeof rec === "string" ? 
                              <div className="text-sm text-gray-700 flex items-start gap-2">
                                <span className="text-blue-500 mt-1">•</span>
                                <span>{rec}</span>
                              </div>
                             : rec.type === "malaysian_foods" ? 
                              <div className="bg-green-50 rounded-lg p-3 border border-green-200">
                                <h5 className="font-semibold text-green-800 mb-1">
                                  {rec.title}
                                </h5>
                                <p className="text-sm text-green-700 mb-2">
                                  {rec.description}
                                </p>
                                <div className="grid grid-cols-1 gap-2">
                                  {rec.foods.map((food, foodIdx) => 
                                    <div
                                      key={foodIdx}
                                      className="bg-white rounded p-2 border border-green-100"
                                    >
                                      <div className="flex justify-between items-start">
                                        <div>
                                          <span className="font-medium text-gray-800">
                                            {food.name}
                                          </span>
                                          {food.name_malay && 
                                            <span className="text-sm text-gray-600 italic ml-2">
                                              ({food.name_malay})
                                            </span>
                                          }
                                        </div>
                                        {food.nutrition && 
                                          <div className="text-xs text-gray-600">
                                            {Math.round(
                                              food.nutrition.calories || 0,
                                            )}{" "}
                                            cal
                                          </div>
                                        }
                                      </div>
                                      {food.description && 
                                        <p className="text-xs text-gray-600 mt-1">
                                          {food.description}
                                        </p>
                                      }
                                    </div>
                                  )}
                                </div>
                              </div>
                             : 
                              <div className="text-sm text-gray-700 flex items-start gap-2">
                                <span className="text-blue-500 mt-1">•</span>
                                <span>{rec.title || rec}</span>
                              </div>
                            }
                          </div>
                        )}
                      </div>
                    </div>
                  }
              </div>
            </div>
          }

          {/* Enhancement Statistics */}
          {results.enhancement_stats && 
            <div className="bg-gradient-to-r from-health-sky to-health-mint rounded-xl p-6 border border-health-sky">
              <h4 className="text-sm font-semibold text-gray-800 mb-2 flex items-center gap-2">
                <span className="text-blue-600">✨</span>
                Nutrition Data Enhancement
              </h4>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-center">
                <div>
                  <div className="text-lg font-bold text-blue-600">
                    {results.enhancement_stats.enhanced_foods}/
                    {results.enhancement_stats.total_foods}
                  </div>
                  <div className="text-xs text-gray-600">Foods Enhanced</div>
                </div>
                {results.enhancement_stats.malaysian_foods > 0 && 
                  <div>
                    <div className="text-lg font-bold text-green-600">
                      {results.enhancement_stats.malaysian_foods}
                    </div>
                    <div className="text-xs text-gray-600">🇲🇾 Malaysian</div>
                  </div>
                }
                <div className="md:col-span-2">
                  <div className="text-xs text-gray-600 mb-1">
                    Data Sources:
                  </div>
                  <div className="flex flex-wrap gap-1 justify-center">
                    {results.enhancement_stats.data_sources.map(
                      (source, idx) => 
                        <span
                          key={idx}
                          className="text-xs bg-blue-100 text-blue-700 px-2 py-1 rounded-full"
                        >
                          {source}
                        </span>
                      ,
                    )}
                  </div>
                </div>
              </div>
            </div>
          }

          {/* Analysis Notes */}
          {results.analysis_notes && 
            <div className="bg-gray-50 rounded-xl p-4 border border-gray-200">
              <p className="text-sm text-gray-600 italic">
                {results.analysis_notes}
              </p>
            </div>
          }

          {/* Action Buttons */}
          <div className="flex gap-3 pt-4 border-t">
            <button
              onClick={onClose}
              className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-lg flex-1 flex items-center justify-center gap-2"
              aria-label="Close analysis results"
            >
              <CheckCircle className="w-5 h-5" />
              Got It!
            </button>
            <button
              onClick={() => {
                // TODO: Implement save to diary
                alert("Saving to diary...");
              }}
              className="btn-pastel-enhanced btn-health-sky-enhanced btn-pastel-lg flex-1 flex items-center justify-center gap-2"
              aria-label="Save meal to diary"
            >
              Save to Diary
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

const MealScannerPage = ({ onNavClick, embedded = false, onClose }) => {
  const [isScanning, setIsScanning] = useState(false);
  const [scanResults, setScanResults] = useState(null);
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [error, setError] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [isCameraActive, setIsCameraActive] = useState(false);
  const [stream, setStream] = useState(null);
  const [showResultsModal, setShowResultsModal] = useState(false);
  const [editingFoodIndex, setEditingFoodIndex] = useState(null);
  const [editedFoodNames, setEditedFoodNames] = useState({});
  const [editingMealTime, setEditingMealTime] = useState(false);
  const [availableMealTimes, setAvailableMealTimes] = useState([]);
  const [selectedMealTime, setSelectedMealTime] = useState("");

  const fileInputRef = useRef(null);
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  // Food name editing handlers
  const handleStartEditingFood = (index) => {
    setEditingFoodIndex(index);
    if (scanResults?.detected_foods?.[index]) {
      setEditedFoodNames({
        ...editedFoodNames,
        [index]: scanResults.detected_foods[index].name,
      });
    }
  };

  const handleSaveFoodName = (index, newName) => {
    if (
      scanResults &&
      scanResults.detected_foods &&
      scanResults.detected_foods[index]
    ) {
      const updatedResults = {
        ...scanResults,
        detected_foods: scanResults.detected_foods.map((food, i) =>
          i === index ? { ...food, name: newName } : food,
        ),
      };
      setScanResults(updatedResults);
      setEditingFoodIndex(null);
      setEditedFoodNames({
        ...editedFoodNames,
        [index]: newName,
      });
    }
  };

  const handleCancelEditingFood = () => {
    setEditingFoodIndex(null);
  };

  // Meal time editing handlers
  const handleStartEditingMealTime = async () => {
    try {
      // Get authentication token
      const token = localStorage.getItem('token');
      
      // Fetch available meal times from API
      const response = await fetch("/api/food/meal-times", {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });
      const data = await response.json();
      if (data.success) {
        setAvailableMealTimes(data.meal_times);
        setSelectedMealTime(scanResults?.meal_context?.meal_type || "");
        setEditingMealTime(true);
      }
    } catch (error) {
      console.error("Failed to fetch meal times:", error);
    }
  };

  const handleSaveMealTime = async () => {
    if (!selectedMealTime || !scanResults?.meal?.id) return;

    try {
      // Get authentication token
      const token = localStorage.getItem('token');
      
      const response = await fetch(
        `/api/food/meals/${scanResults.meal.id}/meal-time`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
            'Authorization': `Bearer ${token}`,
          },
          body: JSON.stringify({
            meal_type: selectedMealTime,
            timestamp: new Date().toISOString(),
          }),
        },
      );

      const data = await response.json();
      if (data.success) {
        // Update scan results with new meal time info
        setScanResults((prev) => ({
          ...prev,
          meal_context: {
            ...prev.meal_context,
            meal_type: selectedMealTime,
            meal_time_info: data.meal_time_info,
            auto_detected: false,
          },
        }));
        setEditingMealTime(false);
      }
    } catch (error) {
      console.error("Failed to update meal time:", error);
    }
  };

  const handleCancelEditingMealTime = () => {
    setEditingMealTime(false);
    setSelectedMealTime("");
  };

  const handleMealTimeChange = (mealTime) => {
    setSelectedMealTime(mealTime);
  };

  const handleImageSelect = async (event) => {
    const file = event.target.files[0];
    if (file) {
      try {
        // Validate image first
        const validation = validateImage(file);
        if (!validation.isValid) {
          setError(validation.message);
          return;
        }

        setSelectedImage(file);
        setError(null);
        setScanResults(null);

        // Show compression info for large files
        if (file.size > 2 * 1024 * 1024) { // 2MB
          console.log(`📸 Compressing image from ${getImageSize(file)} to optimize upload...`);
        }

        // Compress image before processing
        const compressedFile = await compressImage(file, {
          maxWidth: 1200,
          maxHeight: 1200,
          quality: 0.8,
          outputFormat: 'jpeg'
        });

        // Create preview
        const reader = new FileReader();
        reader.onload = (e) => {
          setImagePreview(e.target.result);
        };
        reader.readAsDataURL(compressedFile);

        // Log compression results
        const originalSize = getImageSize(file);
        const compressedSize = getImageSize(compressedFile);
        console.log(`📸 Image compressed: ${originalSize} → ${compressedSize}`);
      } catch (error) {
        console.error("Image processing error:", error);
        setError("Failed to process image. Please try another image.");
        setSelectedImage(null);
      }
    }
  };

  const analyzeWithAI = async (imageFile) => {
    // Create AbortController for timeout handling
    const controller = new AbortController();
    const timeoutId = setTimeout(() => {
      controller.abort();
      setError("Analysis timed out. Please try again with a smaller or clearer image.");
    }, 60000); // 60-second timeout

    // Network quality detection
    const connection = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    const isSlowNetwork = connection && (connection.effectiveType === 'slow-2g' || connection.effectiveType === '2g');
    
    try {
      setIsUploading(true);
      setError(null);
      console.log("Starting AI analysis...");

      // Create form data for API request
      const formData = new FormData();
      formData.append("image", imageFile);
      formData.append("timestamp", new Date().toISOString());
      formData.append("user_id", "123"); // Demo user ID
      formData.append("notes", "Analyzed via meal scanner");

      // Get authentication token
      const token = localStorage.getItem('token');
      
      // Make API request with timeout and network quality detection
      const response = await fetch("/api/food/scan-meal", {
        method: "POST",
        headers: {
          'Authorization': `Bearer ${token}`,
        },
        body: formData,
        signal: controller.signal,
        // Add timeout for slow networks
        ...(isSlowNetwork && { priority: 'low' })
      });

      clearTimeout(timeoutId);

      if (!response.ok) {
        throw new Error(`API request failed: ${response.statusText}`);
      }

      const result = await response.json();
      const reader = new FileReader();
      reader.readAsDataURL(imageFile);

      await new Promise((resolve) => {
        reader.onload = resolve;
      });

      if (!result.success) {
        throw new Error(result.detail || "Analysis failed");
      }

      // Format the results from the backend
      const formattedResults = {
        success: true,
        detected_foods: result.enhanced_food_items || [],
        total_nutrition: result.total_nutrition || {},
        health_analysis: result.health_analysis || { health_score: 75 },
        health_insights: result.health_insights || {},
        meal_context: result.meal_context || {},
        analysis_notes:
          result.analysis_notes || "Analysis completed successfully",
        enhancement_stats: result.enhancement_stats || {
          enhanced_foods: 0,
          total_foods: 0,
          malaysian_foods: 0,
          data_sources: [],
        },
        meal: result.meal || null,
      };

      // 🆕 ENHANCE WITH NUTRITION APIs
      // Import nutrition service dynamically
      const nutritionApiService = (
        await import("../services/nutritionApiService")
      ).default;

      // Enhance detected foods with accurate nutrition data
      if (
        formattedResults.detected_foods &&
        formattedResults.detected_foods.length > 0
      ) {
        console.log("🔍 Enhancing foods with multi-source nutrition APIs...");

        const enhancedFoods =
          await nutritionApiService.enhanceFoodsWithNutrition(
            formattedResults.detected_foods,
          );

        // Count enhanced foods and sources
        const enhancedCount = enhancedFoods.filter((f) => f.enhanced).length;
        const malaysianFoods = enhancedFoods.filter(
          (f) => f.country === "Malaysia",
        ).length;
        const sources = [
          ...new Set(
            enhancedFoods.filter((f) => f.source).map((f) => f.source),
          ),
        ];

        console.log(
          `✅ Enhanced ${enhancedCount}/${enhancedFoods.length} foods`,
        );
        console.log(`🇲🇾 Malaysian foods detected: ${malaysianFoods}`);
        console.log(`📊 Data sources: ${sources.join(", ")}`);

        // Recalculate total nutrition from enhanced data
        const totalNutrition = enhancedFoods.reduce(
          (acc, food) => {
            if (food.nutrition) {
              acc.calories += food.nutrition.calories || 0;
              acc.protein += food.nutrition.protein || 0;
              acc.carbohydrates += food.nutrition.carbohydrates || 0;
              acc.fat += food.nutrition.fat || 0;
              acc.fiber += food.nutrition.fiber || 0;
              acc.sugar += food.nutrition.sugars || food.nutrition.sugar || 0;
              acc.sodium += food.nutrition.sodium || 0;
            }
            return acc;
          },
          {
            calories: 0,
            protein: 0,
            carbohydrates: 0,
            fat: 0,
            fiber: 0,
            sugar: 0,
            sodium: 0,
          },
        );

        formattedResults.detected_foods = enhancedFoods;
        formattedResults.total_nutrition = totalNutrition;

        // Create enhanced analysis notes
        let enhancementNotes = "";
        if (enhancedCount > 0) {
          enhancementNotes = ` Enhanced ${enhancedCount}/${enhancedFoods.length} foods with multi-source nutrition data`;
          if (malaysianFoods > 0) {
            enhancementNotes += ` (${malaysianFoods} Malaysian foods detected)`;
          }
          enhancementNotes += `. Data sources: ${sources.join(", ")}.`;
        }

        formattedResults.analysis_notes =
          (formattedResults.analysis_notes || "") + enhancementNotes;
        formattedResults.enhancement_stats = {
          total_foods: enhancedFoods.length,
          enhanced_foods: enhancedCount,
          malaysian_foods: malaysianFoods,
          data_sources: sources,
        };

        // Get Malaysian food recommendations if Malaysian foods were detected
        if (malaysianFoods > 0) {
          try {
            const mealType = formattedResults.meal_context?.meal_type || "lunch";
            const recommendations =
              await nutritionApiService.getMalaysianRecommendations(mealType);

            if (recommendations && recommendations.length > 0) {
              // Add recommendations to health insights
              if (!formattedResults.health_insights) {
                formattedResults.health_insights = {};
              }
              if (!formattedResults.health_insights.recommendations) {
                formattedResults.health_insights.recommendations = [];
              }

              // Add Malaysian food recommendations
              formattedResults.health_insights.recommendations.push({
                type: "malaysian_foods",
                title: "🇲🇾 Malaysian Food Suggestions",
                description: `Based on your ${mealType}, here are some healthy Malaysian options:`,
                foods: recommendations.slice(0, 3), // Limit to 3 recommendations
              });
            }
          } catch (error) {
            console.warn("Failed to get Malaysian recommendations:", error);
          }
        }
      }

      // 🆕 SAVE TO BACKEND WITH MEAL TIME DETECTION
      try {
        console.log("💾 Saving meal to backend with timestamp...");

        const formData = new FormData();
        formData.append("image", imageFile);
        formData.append("timestamp", new Date().toISOString());
        formData.append("user_id", "123"); // Send as numeric string to match backend int expectation
        formData.append("notes", "Scanned via meal scanner");

        // Get authentication token
        const token = localStorage.getItem('token');
        
        const backendResponse = await fetch("/api/food/scan_malaysian_meal_with_medical_safety", {
          method: "POST",
          headers: {
            'Authorization': `Bearer ${token}`,
          },
          body: formData,
        });

        if (backendResponse.ok) {
          const backendData = await backendResponse.json();
          console.log("✅ Backend meal saved:", backendData);

          // Merge backend meal context with frontend analysis
          if (backendData.meal_context) {
            formattedResults.meal_context = {
              ...formattedResults.meal_context,
              ...backendData.meal_context,
              meal_id: backendData.meal?.id,
            };
          }
        } else {
          console.warn(
            "⚠️ Backend save failed, continuing with frontend analysis only",
          );
        }
      } catch (backendError) {
        console.warn("⚠️ Backend save error:", backendError);
        // Continue with frontend analysis even if backend fails
      }

      console.log("Analysis successful:", formattedResults);

      setScanResults(formattedResults);
      setShowResultsModal(true);
    } catch (error) {
      clearTimeout(timeoutId);
      
      // Handle different error types
      if (error.name === 'AbortError') {
        setError("Analysis timed out. Please try again with a smaller or clearer image.");
      } else if (error.message && error.message.includes('NetworkError')) {
        setError("Network connection failed. Please check your internet connection and try again.");
      } else if (error.message && error.message.includes('Failed to fetch')) {
        setError("Unable to connect to the server. Please try again later.");
      } else {
        console.error("Error analyzing meal:", error);
        setError(error.message || "Failed to analyze image. Please try again.");
      }
      
      setScanResults(null);
    } finally {
      setIsUploading(false);
      setIsScanning(false);
    }
  };

  const handleScan = async () => {
    if (!selectedImage) {
      setError("Please select an image to scan");
      return;
    }

    setIsScanning(true);
    await analyzeWithAI(selectedImage);
  };

  const startCamera = useCallback(async () => {
    try {
      setError(null);
      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: {
          width: { ideal: 1280 },
          height: { ideal: 720 },
        },
      });

      setStream(mediaStream);
      setIsCameraActive(true);

      if (videoRef.current) {
        videoRef.current.srcObject = mediaStream;
        videoRef.current.play();
      }
    } catch (error) {
      console.error("Error accessing camera:", error);
      setError(
        "Unable to access camera. Please check permissions or use file upload instead.",
      );
    }
  }, []);

  const stopCamera = useCallback(() => {
    if (stream) {
      stream.getTracks().forEach((track) => track.stop());
      setStream(null);
    }
    setIsCameraActive(false);
    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }
  }, [stream]);

  const capturePhoto = useCallback(async () => {
    if (!videoRef.current || !canvasRef.current) return;

    const video = videoRef.current;
    const canvas = canvasRef.current;
    const context = canvas.getContext("2d");

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);

    canvas.toBlob(
      async (blob) => {
        if (blob) {
          const file = new File([blob], "camera-capture.jpg", {
            type: "image/jpeg",
          });
          
          try {
            // Compress camera capture
            const compressedFile = await compressImage(file, {
              maxWidth: 1200,
              maxHeight: 1200,
              quality: 0.8,
              outputFormat: 'jpeg'
            });
            
            setSelectedImage(compressedFile);
    
            const reader = new FileReader();
            reader.onload = (e) => {
              setImagePreview(e.target.result);
            };
            reader.readAsDataURL(compressedFile);
    
            console.log(`📸 Camera capture compressed: ${getImageSize(file)} → ${getImageSize(compressedFile)}`);
          } catch (error) {
            console.error("Camera capture compression error:", error);
            setSelectedImage(file); // Fallback to original
            const reader = new FileReader();
            reader.onload = (e) => {
              setImagePreview(e.target.result);
            };
            reader.readAsDataURL(file);
          }
    
          stopCamera();
        }
      },
      "image/jpeg",
      0.9,
    );
  }, [stopCamera]);

  const handleTakePhoto = () => {
    if (isCameraActive) {
      capturePhoto();
    } else {
      startCamera();
    }
  };

  const handleUploadClick = () => {
    fileInputRef.current?.click();
  };

  const clearImage = () => {
    setSelectedImage(null);
    setImagePreview(null);
    setScanResults(null);
    setError(null);
    setShowResultsModal(false);
    stopCamera();
    if (fileInputRef.current) fileInputRef.current.value = "";
  };

  return (
    <div className={embedded ? "" : "min-h-screen bg-gray-50 p-6"}>
      <div className="max-w-7xl mx-auto">
        {!embedded && 
          <MealTrackingNav onNavClick={onNavClick} activePage="MealScanner" />
        }

        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">
              📸 AI Meal Scanner
            </h1>
            <p className="text-gray-600">
                Advanced food analysis powered by AI
              </p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Scanner Card */}
          <div className="lg:col-span-2">
            <div className="bg-white rounded-xl shadow-lg p-8">
              <div className="flex items-center justify-between mb-4">
                <span className="bg-health-peach text-orange-800 text-sm font-medium px-3 py-1 rounded-full flex items-center gap-2">
                  <Sparkles className="w-4 h-4" />
                  AI-Powered Analysis
                </span>
              </div>

              {/* Viewfinder */}
              <div className="relative bg-black rounded-lg h-80 flex items-center justify-center mb-8 overflow-hidden">
              <div className="absolute inset-4 border-2 border-health-sky rounded-lg opacity-50 z-10"></div>

                {isCameraActive && 
                  <video
                    ref={videoRef}
                    autoPlay
                    playsInline
                    muted
                    className="w-full h-full object-cover rounded-lg"
                  />
                }

                <canvas ref={canvasRef} className="hidden" />

                {imagePreview && !isCameraActive ? 
                  <div className="relative w-full h-full p-4">
                    <img
                      src={imagePreview}
                      alt="Selected meal"
                      className="w-full h-full object-cover rounded-lg"
                    />
                    <button
                      onClick={clearImage}
                      className="btn-pastel-enhanced btn-health-lavender-enhanced btn-pastel-icon-sm rounded-full absolute top-6 right-6 z-20"
                      aria-label="Clear selected image"
                    >
                      <X className="h-4 w-4" />
                    </button>
                  </div>
                 : isScanning || isUploading ? 
                  <div className="text-center z-10">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-health-sky mx-auto mb-4"></div>
                    <p className="text-white text-lg">
                      {isUploading
                        ? "Analyzing with AI..."
                        : "Processing image..."}
                    </p>
                    <p className="text-orange-300 text-sm mt-2">
                      This may take a few seconds
                    </p>
                  </div>
                 : !isCameraActive && !imagePreview ? 
                  <div className="text-center z-10">
                    <Eye className="w-16 h-16 text-orange-500 mx-auto mb-4" />
                    <p className="text-white text-lg">
                      Select or capture an image of your meal
                    </p>
                    <p className="text-gray-400 text-sm mt-2">
                      We'll analyze it using AI
                    </p>
                  </div>
                 : null}

                {isCameraActive && 
                  <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-20">
                    <div className="flex items-center gap-4">
                      <button
                        onClick={stopCamera}
                        className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-icon rounded-full"
                        title="Stop Camera"
                        aria-label="Stop camera"
                      >
                        <Square className="h-6 w-6" />
                      </button>
                      <button
                        onClick={capturePhoto}
                        className="btn-pastel-enhanced btn-health-mint-enhanced btn-pastel-icon-lg rounded-full"
                        title="Capture Photo"
                        aria-label="Capture photo"
                      >
                        <Camera className="h-8 w-8" />
                      </button>
                    </div>
                  </div>
                }
              </div>

              <input
                ref={fileInputRef}
                type="file"
                accept="image/*"
                onChange={handleImageSelect}
                className="hidden"
              />

              {error && 
                <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded-lg flex items-center gap-2">
                  <AlertCircle className="w-5 h-5" />
                  {error}
                </div>
              }

              {/* Action Buttons */}
              <div className="grid grid-cols-3 gap-4">
                <button
                  onClick={handleScan}
                  disabled={isScanning || isUploading || !selectedImage}
                  className="btn-pastel-enhanced btn-health-peach-enhanced btn-pastel-rounded flex items-center justify-center gap-2"
                  aria-label={isUploading ? "Analyzing image" : "Analyze meal image"}
                >
                  <Scan className="w-5 h-5" />
                  {isUploading ? "Analyzing..." : "Analyze Now"}
                </button>
                <button
                  onClick={handleTakePhoto}
                  disabled={isScanning || isUploading}
                  className="btn-pastel-enhanced btn-health-mint-enhanced btn-pastel-rounded flex items-center justify-center gap-2"
                  aria-label={isCameraActive ? "Capture photo" : "Open camera"}
                >
                  {isCameraActive ?
                    <Square className="w-5 h-5" />
                   :
                    <Camera className="w-5 h-5" />
                  }
                  {isCameraActive ? "Capture" : "Camera"}
                </button>
                <button
                  onClick={handleUploadClick}
                  disabled={isScanning || isUploading}
                  className="btn-pastel-enhanced btn-health-sky-enhanced btn-pastel-rounded flex items-center justify-center gap-2"
                  aria-label="Upload meal image"
                >
                  <Upload className="w-5 h-5" />
                  Upload
                </button>
              </div>
            </div>

            {/* Features Card */}
            <div className="bg-white rounded-xl shadow-lg p-8 mt-8">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                AI-Powered Features
              </h3>
              <div className="grid grid-cols-2 gap-4">
                <div className="flex items-center gap-3">
                  <Target className="w-5 h-5 text-orange-500" />
                  <span className="text-gray-700">Food recognition</span>
                </div>
                <div className="flex items-center gap-3">
                  <AlertCircle className="w-5 h-5 text-red-500" />
                  <span className="text-gray-700">Allergen detection</span>
                </div>
                <div className="flex items-center gap-3">
                  <BarChart className="w-5 h-5 text-green-500" />
                  <span className="text-gray-700">Nutrition analysis</span>
                </div>
                <div className="flex items-center gap-3">
                  <Zap className="w-5 h-5 text-yellow-500" />
                  <span className="text-gray-700">Health scoring</span>
                </div>
                <div className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-blue-500" />
                  <span className="text-gray-700">Dietary insights</span>
                </div>
                <div className="flex items-center gap-3">
                  <TrendingUp className="w-5 h-5 text-purple-500" />
                  <span className="text-gray-700">Health recommendations</span>
                </div>
              </div>
            </div>
          </div>

          {/* Right Column */}
          <div className="space-y-6">
            {/* Accuracy Card */}
            <div className="bg-white rounded-xl shadow-lg p-8">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                AI Accuracy
              </h3>
              <div className="mb-2">
                <div className="flex justify-between text-sm text-gray-600 mb-1">
                  <span>Recognition Rate</span>
                  <span>95%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-health-sky h-2 rounded-full"
                    style={{ width: "95%" }}
                  ></div>
                </div>
              </div>
            </div>

            {/* Info Card */}
            <div className="bg-gradient-to-br from-health-peach to-health-sage rounded-xl p-8 border border-health-peach">
              <h3 className="text-lg font-semibold text-gray-900 mb-3 flex items-center gap-2">
                <Sparkles className="w-5 h-5 text-orange-500" />
                Powered by AI
              </h3>
              <p className="text-sm text-gray-700 mb-3">
                Our advanced AI analyzes your meals and provides detailed
                nutritional information, health insights, and personalized
                recommendations.
              </p>
              <div className="space-y-2 text-sm">
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="w-4 h-4 text-green-500" />
                  <span>Instant food recognition</span>
                </div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="w-4 h-4 text-green-500" />
                  <span>Complete nutrition breakdown</span>
                </div>
                <div className="flex items-center gap-2 text-gray-700">
                  <CheckCircle className="w-4 h-4 text-green-500" />
                  <span>Health scoring & insights</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Results Modal */}
      <AnalysisResultsModal
        isOpen={showResultsModal}
        onClose={() => setShowResultsModal(false)}
        results={scanResults}
        imagePreview={imagePreview}
        editingFoodIndex={editingFoodIndex}
        editedFoodNames={editedFoodNames}
        onStartEditingFood={handleStartEditingFood}
        onSaveFoodName={handleSaveFoodName}
        onCancelEditingFood={handleCancelEditingFood}
        editingMealTime={editingMealTime}
        availableMealTimes={availableMealTimes}
        selectedMealTime={selectedMealTime}
        onStartEditingMealTime={handleStartEditingMealTime}
        onSaveMealTime={handleSaveMealTime}
        onCancelEditingMealTime={handleCancelEditingMealTime}
        onMealTimeChange={handleMealTimeChange}
      />
    </div>
  );
};

export default MealScannerPage;
