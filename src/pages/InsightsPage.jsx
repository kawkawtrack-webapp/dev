import React, { useState, useEffect } from 'react';
import {
  Brain, Heart, Activity, TrendingUp, AlertCircle, CheckCircle,
  User, Calendar, Weight, Zap, Moon, Sun, Coffee, Apple,
  Droplet, Flame, Target, Award, ChevronRight, Info,
  BarChart3, PieChart, TrendingDown, Clock, Eye, Smartphone, Scale
} from 'lucide-react';
import { InlineLoader } from '../components/LoadingSpinner';
import {
  LineChart, Line, AreaChart, Area, BarChart, Bar,
  PieChart as RePieChart, Pie, Cell, RadialBarChart, RadialBar,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';

const InsightsPage = () => {
  const [activeTab, setActiveTab] = useState('body-score');
  const [selectedTimeRange, setSelectedTimeRange] = useState('week');
  const [isLoading, setIsLoading] = useState(true);
  const [dataLoaded, setDataLoaded] = useState(false);

  // Simulate data loading
  useEffect(() => {
    setIsLoading(true);
    const timer = setTimeout(() => {
      setIsLoading(false);
      setDataLoaded(true);
    }, 1500); // Simulate API call delay

    return () => clearTimeout(timer);
  }, [activeTab, selectedTimeRange]);

  // Sample data arrays
  const bodyCompositionData = [
    { name: 'Muscle', value: 45 },
    { name: 'Fat', value: 18 },
    { name: 'Water', value: 32 },
    { name: 'Bone', value: 5 }
  ];

  const weightData = [
    { date: 'Jan', weight: 70 },
    { date: 'Feb', weight: 69.5 },
    { date: 'Mar', weight: 69 },
    { date: 'Apr', weight: 68.5 },
    { date: 'May', weight: 68 }
  ];

  const nutrientData = [
    { name: 'Vitamin D', value: 25, target: 50, unit: 'ng/mL', percentage: 50, status: 'low', icon: Sun, recommendation: 'Increase sun exposure' },
    { name: 'Protein', value: 80, target: 100, unit: 'g', percentage: 80, status: 'optimal', icon: Apple },
    { name: 'Fiber', value: 15, target: 25, unit: 'g', percentage: 60, status: 'low', icon: Apple, recommendation: 'Add more vegetables' },
    { name: 'Water', value: 2.5, target: 3, unit: 'L', percentage: 83, status: 'optimal', icon: Droplet }
  ];

  const COLORS = ['#f97316', '#3b82f6', '#10b981', '#f59e0b'];

  const renderBodyScoreDashboard = () => (
    <div className="space-y-6">
      {/* Header with rounded corners and centered buttons */}
      <div className="bg-gradient-to-r from-orange-500 to-orange-600 text-white rounded-2xl p-6 shadow-xl">
        <div className="text-center mb-6">
          <h1 className="text-3xl font-bold mb-2">Body Score Dashboard</h1>
          <p className="text-white/90 text-lg">AI-powered body composition and wellness analysis</p>
        </div>
        
        {/* Centered button group */}
        <div className="flex justify-center items-center gap-3 flex-wrap">
          <button className="bg-white/20 backdrop-blur-sm hover:bg-white/30 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 border border-white/20">
            <Smartphone className="w-4 h-4 inline mr-2" />
            Connect Devices
          </button>
          <button className="bg-white/20 backdrop-blur-sm hover:bg-white/30 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 border border-white/20">
            <Eye className="w-4 h-4 inline mr-2" />
            Scan Inbody
          </button>
          <button className="bg-white/20 backdrop-blur-sm hover:bg-white/30 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 border border-white/20">
            <Target className="w-4 h-4 inline mr-2" />
            Find Centers
          </button>
          <button className="bg-blue-600 hover:bg-blue-700 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 shadow-lg transform hover:scale-105">
            <Brain className="w-4 h-4 inline mr-2" />
            AI Scanner
          </button>
          <button className="bg-orange-700 hover:bg-orange-800 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 shadow-lg transform hover:scale-105">
            <User className="w-4 h-4 inline mr-2" />
            Body Type
          </button>
        </div>
      </div>

      {/* Main Analysis Card with responsive width */}
      <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 w-full hover:shadow-xl transition-all duration-300">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className="p-3 bg-gradient-to-br from-blue-500 to-purple-600 rounded-xl">
              <Brain className="w-6 h-6 text-white" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-gray-700">AI Health Analysis</h3>
              <div className="flex items-center gap-2 mt-1">
                <CheckCircle className="w-4 h-4 text-green-500" />
                <span className="text-sm text-green-600 font-medium">94% Confidence</span>
              </div>
            </div>
          </div>
          <button className="text-gray-400 hover:text-gray-600 transition-colors">
            <Info className="w-5 h-5" />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-xl p-4 border border-orange-200">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm font-medium text-orange-700">Health Score</span>
              <TrendingUp className="w-4 h-4 text-orange-600" />
            </div>
            <div className="text-3xl font-bold text-orange-900">85</div>
            <div className="text-xs text-orange-600 mt-1">+3 from last week</div>
          </div>

          <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-4 border border-blue-200">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm font-medium text-blue-700">Body Type</span>
              <User className="w-4 h-4 text-blue-600" />
            </div>
            <div className="text-xl font-bold text-blue-900">Balanced</div>
            <div className="text-xs text-blue-600 mt-1">Optimal range</div>
          </div>

          <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-xl p-4 border border-purple-200">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm font-medium text-purple-700">Body Age</span>
              <Calendar className="w-4 h-4 text-purple-600" />
            </div>
            <div className="text-3xl font-bold text-purple-900">16</div>
            <div className="text-xs text-purple-600 mt-1">4 years younger</div>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-4">
            <div className="flex items-center gap-2 mb-2">
              <AlertCircle className="w-5 h-5 text-yellow-600" />
              <h4 className="font-semibold text-yellow-900">Risk Factors</h4>
            </div>
            <p className="text-sm text-yellow-800">Slightly elevated protein levels</p>
          </div>

          <div className="bg-gray-50 border border-gray-200 rounded-xl p-4">
            <div className="flex items-center gap-2 mb-2">
              <Brain className="w-5 h-5 text-gray-600" />
              <h4 className="font-semibold text-gray-700">AI Recommendations</h4>
            </div>
            <ul className="text-sm text-gray-700 space-y-1">
              <li className="flex items-start gap-1">
                <span className="text-gray-600 mt-0.5">•</span>
                <span>Increase fiber intake</span>
              </li>
              <li className="flex items-start gap-1">
                <span className="text-gray-600 mt-0.5">•</span>
                <span>Add cardiovascular exercise</span>
              </li>
            </ul>
          </div>
        </div>
      </div>

      {/* Additional cards with consistent rounded corners */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Body Composition Card */}
        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
          <h3 className="text-lg font-bold text-gray-700 mb-4">Body Composition</h3>
          {isLoading ? (
            <InlineLoader text="Loading body composition data..." size="medium" />
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <RePieChart>
                <Pie
                  data={bodyCompositionData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {bodyCompositionData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </RePieChart>
            </ResponsiveContainer>
          )}
          <div className="grid grid-cols-2 gap-3 mt-4">
            {bodyCompositionData.map((item, index) => (
              <div key={item.name} className="flex items-center gap-2">
                <div className={`w-3 h-3 rounded-full`} style={{ backgroundColor: COLORS[index] }} />
                <span className="text-sm text-gray-600">{item.name}: {item.value}%</span>
              </div>
            ))}
          </div>
        </div>

        {/* Weight Trend Card */}
        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
          <h3 className="text-lg font-bold text-gray-700 mb-4">Weight Trend</h3>
          {isLoading ? (
            <InlineLoader text="Loading weight trend data..." size="medium" />
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={weightData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                <XAxis dataKey="date" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" />
                <Tooltip />
                <Line 
                  type="monotone" 
                  dataKey="weight" 
                  stroke="#f97316" 
                  strokeWidth={3}
                  dot={{ fill: '#f97316', r: 4 }}
                  activeDot={{ r: 6 }}
                />
              </LineChart>
            </ResponsiveContainer>
          )}
        </div>
      </div>
    </div>
  );

  const renderNutritionDashboard = () => (
    <div className="space-y-6">
      <div className="bg-gradient-to-r from-green-500 to-green-600 text-white rounded-2xl p-6 shadow-xl">
        <div className="text-center mb-6">
          <h1 className="text-3xl font-bold mb-2">Nutrition Dashboard</h1>
          <p className="text-green-100">Track your nutritional intake and optimize your diet</p>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {nutrientData.map((nutrient, index) => (
          <div key={nutrient.name} className="bg-gray-100 rounded-xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
            <div className="flex items-center justify-between mb-4">
              <nutrient.icon className="w-8 h-8 text-green-500" />
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                nutrient.status === 'optimal' ? 'bg-green-100 text-green-800' : 'bg-orange-100 text-orange-800'
              }`}>
                {nutrient.status}
              </span>
            </div>
            <h3 className="font-semibold text-gray-800 mb-2">{nutrient.name}</h3>
            <div className="space-y-2">
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Current</span>
                <span className="font-medium">{nutrient.value} {nutrient.unit}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Target</span>
                <span className="font-medium">{nutrient.target} {nutrient.unit}</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className={`h-2 rounded-full ${nutrient.status === 'optimal' ? 'bg-green-500' : 'bg-orange-500'}`}
                  style={{ width: `${nutrient.percentage}%` }}
                ></div>
              </div>
              {nutrient.recommendation && (
                <p className="text-xs text-gray-500 mt-2">{nutrient.recommendation}</p>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  const renderWellnessDashboard = () => (
    <div className="space-y-6">
      <div className="bg-gradient-to-r from-purple-500 to-purple-600 text-white rounded-2xl p-6 shadow-xl">
        <div className="text-center mb-6">
          <h1 className="text-3xl font-bold mb-2">Wellness Dashboard</h1>
          <p className="text-purple-100">Monitor your overall wellness and mental health</p>
        </div>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div className="bg-gray-100 rounded-xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
          <div className="flex items-center mb-4">
            <Heart className="w-8 h-8 text-red-500 mr-3" />
            <h3 className="font-semibold text-gray-700">Stress Level</h3>
          </div>
          <div className="text-3xl font-bold text-gray-700 mb-2">Low</div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="h-2 rounded-full bg-green-500" style={{ width: '25%' }}></div>
          </div>
        </div>
        
        <div className="bg-gray-100 rounded-xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
          <div className="flex items-center mb-4">
            <Brain className="w-8 h-8 text-purple-500 mr-3" />
            <h3 className="font-semibold text-gray-700">Mood Score</h3>
          </div>
          <div className="text-3xl font-bold text-gray-700 mb-2">8.5/10</div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="h-2 rounded-full bg-purple-500" style={{ width: '85%' }}></div>
          </div>
        </div>
        
        <div className="bg-gray-100 rounded-xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
          <div className="flex items-center mb-4">
            <Zap className="w-8 h-8 text-yellow-500 mr-3" />
            <h3 className="font-semibold text-gray-700">Energy Level</h3>
          </div>
          <div className="text-3xl font-bold text-gray-700 mb-2">High</div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div className="h-2 rounded-full bg-yellow-500" style={{ width: '80%' }}></div>
          </div>
        </div>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-700 mb-2">Health Insights</h1>
          <p className="text-gray-600">Comprehensive view of your health metrics and progress</p>
        </div>

        {/* Navigation Tabs */}
        <div className="mb-8">
          <nav className="flex space-x-1 bg-gray-100 rounded-xl p-1">
            <button
              onClick={() => setActiveTab('body-score')}
              className={`flex-1 flex items-center justify-center px-4 py-3 rounded-lg font-medium transition-all duration-200 ${
                activeTab === 'body-score'
                  ? 'bg-white text-orange-600 shadow-sm'
                  : 'text-gray-600 hover:text-gray-900'
              }`}
            >
              <Scale className="w-5 h-5 mr-2" />
              Body Score
            </button>
            <button
              onClick={() => setActiveTab('nutrition')}
              className={`flex-1 flex items-center justify-center px-4 py-3 rounded-lg font-medium transition-all duration-200 ${
                activeTab === 'nutrition'
                  ? 'bg-white text-green-600 shadow-sm'
                  : 'text-gray-600 hover:text-gray-900'
              }`}
            >
              <Apple className="w-5 h-5 mr-2" />
              Nutrition
            </button>
            <button
              onClick={() => setActiveTab('wellness')}
              className={`flex-1 flex items-center justify-center px-4 py-3 rounded-lg font-medium transition-all duration-200 ${
                activeTab === 'wellness'
                  ? 'bg-white text-purple-600 shadow-sm'
                  : 'text-gray-600 hover:text-gray-900'
              }`}
            >
              <Heart className="w-5 h-5 mr-2" />
              Wellness
            </button>
          </nav>
        </div>

        {/* Tab Content */}
        <div>
          {activeTab === 'body-score' && renderBodyScoreDashboard()}
          {activeTab === 'nutrition' && renderNutritionDashboard()}
          {activeTab === 'wellness' && renderWellnessDashboard()}
        </div>
      </div>
    </div>
  );
};

export default InsightsPage;