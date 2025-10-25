import React, { useState, useEffect } from 'react';
import { InlineLoader } from '../components/LoadingSpinner';
import { 
  // Core icons
  Heart, 
  Activity, 
  Moon, 
  Settings, 
  Plus, 
  Play, 
  CheckCircle, 
  Brain,
  Target,
  Star,
  BarChart3,
  Users,
  TrendingUp,
  Calendar,
  Clock,
  BookOpen,
  // UI icons
  ArrowUp,
  ArrowDown,
  Filter,
  Download,
  ChevronRight,
  MoreHorizontal,
  // Status icons
  AlertTriangle,
  AlertCircle,
  Award,
  Bell,
  Eye,
  Info,
  Smartphone,
  // Additional missing icons
  Zap,
  Watch,
  Lightbulb,
  RefreshCw,
  // New missing icons
  RotateCcw,
  Share2,
  MessageSquare,
  Droplets,
  Thermometer,
  Wind,
  Database,
  Search,
  Minus,
  Link
} from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, AreaChart, Area, BarChart, Bar, RadialBarChart, RadialBar } from 'recharts';
import StatCard from '../components/cards/StatCard';

const WellnessJournalPage = () => {
  // Generate unique ID for journal entries
    const generateId = () => {
        return Math.random().toString(36).substr(2, 9) + Math.random().toString(36).substr(2, 9);
    };

  const [activePage, setActivePage] = useState('mindfulness');
  const [activeTab, setActiveTab] = useState('meditate');
  const [activeInsightTab, setActiveInsightTab] = useState('overview');
  const [isLoading, setIsLoading] = useState(true);

  // Simulate data loading
  useEffect(() => {
    setIsLoading(true);
    const timer = setTimeout(() => {
      setIsLoading(false);
    }, 1200); // Simulate API call delay

    return () => clearTimeout(timer);
  }, [activePage, activeTab]);
  
  // Journal-related state
  const [journalEntries, setJournalEntries] = useState([
    {
      id: 1,
      title: "Morning Reflections",
      content: "Today I woke up feeling grateful for the beautiful sunrise. I spent 10 minutes meditating and setting intentions for the day. I want to focus on being more present in my conversations and taking time to appreciate small moments.",
      date: "2024-01-15",
      time: "08:30",
      mood: "grateful",
      tags: ["morning", "meditation", "gratitude"],
      wordCount: 45
    },
    {
      id: 2,
      title: "Workout Achievement",
      content: "Completed my first 5K run today! It was challenging but incredibly rewarding. I felt strong and determined throughout the run. This achievement makes me realize how much progress I've made in my fitness journey.",
      date: "2024-01-14",
      time: "18:45",
      mood: "accomplished",
      tags: ["fitness", "achievement", "running"],
      wordCount: 38
    },
    {
      id: 3,
      title: "Evening Thoughts",
      content: "Reflecting on today's challenges at work. Had a difficult conversation with a colleague, but I'm proud of how I handled it with patience and understanding. Learning to communicate better is an ongoing journey.",
      date: "2024-01-13",
      time: "21:15",
      mood: "reflective",
      tags: ["work", "communication", "growth"],
      wordCount: 35
    }
  ]);
  const [currentEntry, setCurrentEntry] = useState({ title: '', content: '', mood: '', tags: [] });
  const [isWriting, setIsWriting] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedMood, setSelectedMood] = useState('');
  const [journalTab, setJournalTab] = useState('write');

  // Enhanced data sets for comprehensive insights
  const sleepData = [
    { name: 'Mon', hours: 7.5, quality: 85, deep: 2.1, rem: 1.8, light: 3.6 },
    { name: 'Tue', hours: 8.2, quality: 92, deep: 2.4, rem: 2.1, light: 3.7 },
    { name: 'Wed', hours: 6.8, quality: 72, deep: 1.8, rem: 1.5, light: 3.5 },
    { name: 'Thu', hours: 7.9, quality: 88, deep: 2.2, rem: 1.9, light: 3.8 },
    { name: 'Fri', hours: 7.1, quality: 79, deep: 1.9, rem: 1.7, light: 3.5 },
    { name: 'Sat', hours: 8.5, quality: 94, deep: 2.6, rem: 2.2, light: 3.7 },
    { name: 'Sun', hours: 8.0, quality: 90, deep: 2.3, rem: 2.0, light: 3.7 },
  ];

  const meditationData = [
    { week: 'Week 1', sessions: 3, duration: 45, focus: 72 },
    { week: 'Week 2', sessions: 5, duration: 75, focus: 78 },
    { week: 'Week 3', sessions: 4, duration: 60, focus: 85 },
    { week: 'Week 4', sessions: 6, duration: 90, focus: 92 },
  ];

  const heartRateData = [
    { time: '6:00', resting: 58, active: 85, recovery: 62 },
    { time: '9:00', resting: 62, active: 120, recovery: 68 },
    { time: '12:00', resting: 65, active: 95, recovery: 70 },
    { time: '15:00', resting: 68, active: 110, recovery: 72 },
    { time: '18:00', resting: 64, active: 130, recovery: 69 },
    { time: '21:00', resting: 60, active: 75, recovery: 65 },
  ];

  const wellnessScoreData = [
    { category: 'Sleep', score: 85, target: 90 },
    { category: 'Activity', score: 78, target: 85 },
    { category: 'Mindfulness', score: 92, target: 80 },
    { category: 'Nutrition', score: 73, target: 85 },
    { category: 'Recovery', score: 88, target: 90 },
  ];

  const deviceUsageData = [
    { device: 'Apple Watch', usage: 95, battery: 78, sync: 'Real-time' },
    { device: 'Oura Ring', usage: 88, battery: 65, sync: 'Hourly' },
    { device: 'Sleep Tracker', usage: 92, battery: 82, sync: 'Daily' },
  ];

  // Color scheme
  const colors = {
    orange: '#FF6B1A',
    blue: '#2B5BA8', 
    green: '#10B981',
    red: '#EF4444',
    lightBg: '#F8F9FA'
  };

  const pages = [
    { id: 'mindfulness', name: 'Mindfulness Centre', icon: Brain },
    { id: 'wellness', name: 'Wellness Hub', icon: Heart },
    { id: 'sleep', name: 'Sleep Management', icon: Moon },
    { id: 'devices', name: 'Connected Devices', icon: Smartphone },
    { id: 'journal', name: 'Personal Journal', icon: BookOpen },
    { id: 'settings', name: 'Integration Settings', icon: Settings }
  ];

  const getPageDescription = (pageId) => {
    const descriptions = {
      'mindfulness': 'Meditation and mindfulness practices',
      'wellness': 'Health insights and body score analysis',
      'sleep': 'Sleep tracking and optimization',
      'devices': 'Connected health devices and wearables',
      'journal': 'Personal wellness journal and notes',
      'settings': 'Integration and app settings'
    };
    return descriptions[pageId] || '';
  };



  const ProgressRing = ({ percentage, size = 120, strokeWidth = 8 }) => {
    const radius = (size - strokeWidth) / 2;
    const circumference = radius * 2 * Math.PI;
    const strokeDasharray = `${(percentage / 100) * circumference} ${circumference}`;

    return (
      <div className="relative flex items-center justify-center">
        <svg width={size} height={size} className="transform -rotate-90">
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            stroke="#e5e7eb"
            strokeWidth={strokeWidth}
            fill="none"
          />
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            stroke={colors.green}
            strokeWidth={strokeWidth}
            fill="none"
            strokeDasharray={strokeDasharray}
            strokeLinecap="round"
          />
        </svg>
        <div className="absolute text-center">
          <div className="text-2xl font-bold text-gray-900">{percentage}%</div>
        </div>
      </div>
    );
  };

  const renderMindfulnessPage = () => (
    <div className="space-y-6">
      {/* Header Card with Health Insights Theme */}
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
          <button className="bg-gray-600 hover:bg-gray-700 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 shadow-lg transform hover:scale-105">
            <Brain className="w-4 h-4 inline mr-2" />
            AI Scanner
          </button>
          <button className="bg-white/20 backdrop-blur-sm hover:bg-white/30 px-5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 border border-white/20">
            <Users className="w-4 h-4 inline mr-2" />
            Body Type
          </button>
        </div>
      </div>

      {/* Health Insights Tab Navigation */}
      <div className="mb-8">
        <nav className="flex space-x-1 bg-gray-100 rounded-xl p-1">
          {[
            { id: 'body-score', label: 'Body Score', icon: Target },
            { id: 'nutrition', label: 'Nutrition', icon: Heart },
            { id: 'wellness', label: 'Wellness', icon: Activity }
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex-1 flex items-center justify-center px-4 py-3 rounded-lg font-medium transition-all duration-200 ${
                activeTab === tab.id 
                  ? 'bg-white text-orange-600 shadow-sm' 
                  : 'text-gray-600 hover:text-gray-900'
              }`}
            >
              <tab.icon className="w-5 h-5 mr-2" />
              {tab.label}
            </button>
          ))}
        </nav>
      </div>

      {/* AI Health Analysis Section */}
      <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
              <Brain className="w-5 h-5 text-blue-600" />
            </div>
            <div>
              <h3 className="font-semibold text-gray-700 text-lg">AI Health Analysis</h3>
              <div className="flex items-center space-x-2">
                <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                <span className="text-sm text-green-600 font-medium">94% Confidence</span>
              </div>
            </div>
          </div>
          <button className="text-gray-400 hover:text-gray-600 p-2 rounded-lg hover:bg-gray-50 transition-colors">
            <MoreHorizontal className="w-5 h-5" />
          </button>
        </div>

        {/* Health Metric Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Health Score Card */}
          <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-2xl p-6 border border-orange-200">
            <div className="flex items-center justify-between mb-4">
              <h4 className="text-sm font-medium text-orange-800">Health Score</h4>
              <TrendingUp className="w-4 h-4 text-orange-600" />
            </div>
            <div className="text-3xl font-bold text-orange-900 mb-2">85</div>
            <div className="text-sm text-orange-700 flex items-center space-x-1">
              <ArrowUp className="w-3 h-3" />
              <span>+3 from last week</span>
            </div>
          </div>

          {/* Body Type Card */}
          <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-2xl p-6 border border-gray-200">
            <div className="flex items-center justify-between mb-4">
              <h4 className="text-sm font-medium text-gray-700">Body Type</h4>
              <Users className="w-4 h-4 text-gray-600" />
            </div>
            <div className="text-2xl font-bold text-gray-700 mb-2">Balanced</div>
            <div className="text-sm text-gray-600">Optimal range</div>
          </div>

          {/* Body Age Card */}
          <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-2xl p-6 border border-purple-200">
            <div className="flex items-center justify-between mb-4">
              <h4 className="text-sm font-medium text-purple-800">Body Age</h4>
              <Calendar className="w-4 h-4 text-purple-600" />
            </div>
            <div className="text-3xl font-bold text-purple-900 mb-2">16</div>
            <div className="text-sm text-purple-700">4 years younger</div>
          </div>
        </div>
      </div>

      {/* Risk Factors and AI Recommendations */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Risk Factors */}
        <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-2xl p-6 border border-yellow-200">
          <div className="flex items-center space-x-3 mb-4">
            <div className="w-8 h-8 bg-yellow-200 rounded-full flex items-center justify-center">
              <AlertTriangle className="w-4 h-4 text-yellow-700" />
            </div>
            <h3 className="font-semibold text-yellow-900 text-lg">Risk Factors</h3>
          </div>
          <div className="space-y-3">
            <div className="flex items-center justify-between p-3 bg-white/60 rounded-lg">
              <span className="text-yellow-800 text-sm">Sedentary Lifestyle</span>
              <span className="text-yellow-700 text-xs bg-yellow-200 px-2 py-1 rounded-full">Medium</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-white/60 rounded-lg">
              <span className="text-yellow-800 text-sm">Sleep Quality</span>
              <span className="text-red-700 text-xs bg-red-200 px-2 py-1 rounded-full">High</span>
            </div>
            <div className="flex items-center justify-between p-3 bg-white/60 rounded-lg">
              <span className="text-yellow-800 text-sm">Stress Levels</span>
              <span className="text-yellow-700 text-xs bg-yellow-200 px-2 py-1 rounded-full">Medium</span>
            </div>
          </div>
        </div>

        {/* AI Recommendations */}
        <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-2xl p-6 border border-gray-200">
          <div className="flex items-center space-x-3 mb-4">
            <div className="w-8 h-8 bg-gray-200 rounded-full flex items-center justify-center">
              <Brain className="w-4 h-4 text-gray-600" />
            </div>
            <h3 className="font-semibold text-gray-700 text-lg">AI Recommendations</h3>
          </div>
          <div className="space-y-3">
            <div className="p-3 bg-gray-50 rounded-lg">
              <div className="flex items-center space-x-2 mb-2">
                <Activity className="w-4 h-4 text-gray-600" />
                <span className="text-gray-700 text-sm font-medium">Increase Daily Activity</span>
              </div>
              <p className="text-gray-600 text-xs">Add 30 minutes of moderate exercise to improve cardiovascular health</p>
            </div>
            <div className="p-3 bg-gray-50 rounded-lg">
              <div className="flex items-center space-x-2 mb-2">
                <Moon className="w-4 h-4 text-gray-600" />
                <span className="text-gray-700 text-sm font-medium">Optimize Sleep Schedule</span>
              </div>
              <p className="text-gray-600 text-xs">Maintain consistent bedtime to improve recovery and energy levels</p>
            </div>
            <div className="p-3 bg-gray-50 rounded-lg">
              <div className="flex items-center space-x-2 mb-2">
                <Heart className="w-4 h-4 text-gray-600" />
                <span className="text-gray-700 text-sm font-medium">Stress Management</span>
              </div>
              <p className="text-gray-600 text-xs">Practice mindfulness techniques to reduce cortisol levels</p>
            </div>
          </div>
        </div>
      </div>

      {/* Meditation Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-200 border border-gray-200 min-h-[180px] flex flex-col">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-gray-700">Morning Meditation</h3>
            <span className="bg-gray-200 text-gray-700 text-xs px-3 py-1 rounded-full font-medium">Progress</span>
          </div>
          <p className="text-gray-600 text-sm mb-4 flex-grow">Ease into your day</p>
          <div className="flex items-center justify-center">
            <div className="flex items-center space-x-3">
              <span className="text-sm text-gray-500">15 min • 0.4 pts</span>
              <button className="bg-gray-600 hover:bg-gray-700 text-white p-2 rounded-xl transition-colors shadow-md">
                <Play className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>

        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-200 border border-gray-200 min-h-[180px] flex flex-col">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-gray-700">Stress Relief Session</h3>
            <span className="bg-orange-100 text-orange-800 text-xs px-3 py-1 rounded-full font-medium">Active</span>
          </div>
          <p className="text-gray-600 text-sm mb-4 flex-grow">Reduce anxiety and find calm</p>
          <div className="flex items-center justify-center">
            <div className="flex items-center space-x-3">
              <span className="text-sm text-gray-500">10 min • 0.5 pts</span>
              <button className="bg-gray-600 hover:bg-gray-700 text-white p-2 rounded-xl transition-colors shadow-md">
                <Play className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>

        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-200 border border-gray-200 min-h-[180px] flex flex-col">
          <div className="flex items-center justify-between mb-4">
            <h3 className="font-semibold text-gray-700">Sleep Preparation</h3>
            <span className="bg-gray-200 text-gray-700 text-xs px-3 py-1 rounded-full font-medium">Pending</span>
          </div>
          <p className="text-gray-600 text-sm mb-4 flex-grow">Prepare mind and body</p>
          <div className="flex items-center justify-center">
            <div className="flex items-center space-x-3">
              <span className="text-sm text-gray-500">8 min • 0.3 pts</span>
              <button className="bg-gray-400 hover:bg-gray-500 text-white p-2 rounded-xl transition-colors shadow-md">
                <Play className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Practice Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-200 border border-gray-200 min-h-[160px] flex flex-col">
          <h3 className="font-semibold text-gray-700 mb-2">Nature Sounds Forest</h3>
          <div className="flex items-center justify-between mb-4 flex-grow">
            <span className="text-sm text-gray-500">25m • 0.8 pts</span>
            <div className="w-24 bg-gray-200 rounded-full h-2">
              <div className="bg-gray-600 h-2 rounded-full" style={{width: '60%'}}></div>
            </div>
          </div>
          <div className="flex space-x-3 justify-center">
            <button className="bg-gray-600 hover:bg-gray-700 text-white px-4 py-2 rounded-xl font-medium transition-all duration-200 flex items-center shadow-md">
              <Play className="w-4 h-4 mr-2" />
              Play
            </button>
            <button className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-xl font-medium transition-all duration-200 shadow-md">
              Mark Complete
            </button>
          </div>
        </div>

        <div className="bg-gray-100 rounded-2xl p-6 shadow-lg hover:shadow-xl transition-all duration-200 border border-gray-200 min-h-[160px] flex flex-col">
          <h3 className="font-semibold text-gray-700 mb-2">Loving Kindness Practice</h3>
          <div className="flex items-center justify-between mb-4 flex-grow">
            <span className="text-sm text-gray-500">12m • 0.6 pts</span>
            <div className="w-24 bg-gray-200 rounded-full h-2">
              <div className="bg-gray-600 h-2 rounded-full" style={{width: '40%'}}></div>
            </div>
          </div>
          <div className="flex space-x-3 justify-center">
            <button className="bg-gray-600 hover:bg-gray-700 text-white px-4 py-2 rounded-xl font-medium transition-all duration-200 flex items-center shadow-md">
              <Play className="w-4 h-4 mr-2" />
              Play
            </button>
            <button className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-xl font-medium transition-all duration-200 shadow-md">
              Mark Complete
            </button>
          </div>
        </div>
      </div>
    </div>
  );

  const renderWellnessHub = () => (
    <div className="space-y-6">
      {/* Enhanced Header with Real-time Status */}
      <div className="card bg-gradient-to-r from-success to-primary text-white">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold mb-2">Wellness Hub</h1>
            <p className="text-green-100">Your comprehensive health overview</p>
            <div className="flex items-center gap-2 mt-2">
              <div className="w-2 h-2 bg-green-300 rounded-full animate-pulse"></div>
              <span className="text-sm text-green-100">Live data streaming</span>
            </div>
          </div>
          <div className="text-right">
            <div className="text-2xl font-bold">87</div>
            <div className="text-sm text-green-100">Wellness Score</div>
            <div className="text-xs text-green-200 mt-1">+5 from yesterday</div>
          </div>
        </div>
        <div className="flex space-x-3 mt-4 justify-center">
          <button className="btn btn--secondary">
            <RotateCcw className="w-4 h-4" />
            Refresh Data
          </button>
          <button className="btn btn--primary">
            <Share2 className="w-4 h-4" />
            Share Report
          </button>
          <button className="btn btn--success">
            AI Analysis
          </button>
        </div>
      </div>

      {/* Top Stats Row */}
      <div className="grid grid-cols-6 gap-4">
        <StatCard icon={Moon} value="72" label="Sleep Score" />
        <StatCard icon={Heart} value="68" label="Heart Rate" />
        <StatCard icon={Activity} value="78%" label="Recovery Score" />
        <StatCard icon={MessageSquare} value="3" label="Messages" />
        <StatCard icon={Clock} value="7.5h" label="Sleep Duration" />
        <StatCard icon={Droplets} value="35" label="Hydration Level" />
      </div>

      {/* Sidebar Navigation */}
      <div className="flex space-x-1 bg-surface rounded-lg p-1">
        {['overview', 'insights', 'details', 'trends'].map((tab) => (
          <button
            key={tab}
            onClick={() => setActiveInsightTab(tab)}
            className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-colors ${
              activeInsightTab === tab 
                ? 'bg-white text-primary shadow-sm' 
                : 'text-text-secondary hover:text-text-primary'
            }`}
          >
            {tab.charAt(0).toUpperCase() + tab.slice(1)}
          </button>
        ))}
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Heart Rate Variability */}
        <div className="card">
          <h3 className="font-semibold text-text-primary mb-4">Heart Rate Variability</h3>
          <div className="flex items-center justify-between mb-4">
            <div>
              <div className="text-sm text-text-secondary">Current</div>
              <div className="text-2xl font-bold text-text-primary">40bpm</div>
            </div>
            <CheckCircle className="w-6 h-6 text-success" />
          </div>
          <div className="h-20 bg-surface rounded-lg flex items-center justify-center">
            <TrendingUp className="w-8 h-8 text-success" />
          </div>
        </div>

        {/* Activity Summary */}
        <div className="card">
          <h3 className="font-semibold text-text-primary mb-4">Activity Summary</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between text-sm mb-1 text-text-secondary">
                <span>Resting</span>
                <span>6,602/10,000</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary h-2 rounded-full" style={{width: '66%'}}></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between text-sm mb-1 text-text-secondary">
                <span>Daily</span>
                <span>100/250</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-warning h-2 rounded-full" style={{width: '40%'}}></div>
              </div>
            </div>
          </div>
        </div>

        {/* Recovery Status */}
        <div className="card">
          <h3 className="font-semibold text-text-primary mb-4">Recovery Status</h3>
          <div className="flex flex-col items-center">
            <ProgressRing percentage={78} />
            <p className="text-sm text-text-secondary text-center mt-4">
              You're ready for moderate exercise today
            </p>
          </div>
        </div>
      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard icon={Clock} value="7.5h" label="Average Sleep" />
        <StatCard icon={Moon} value="1.8h" label="Deep Sleep" />
        <StatCard icon={Brain} value="2.1h" label="REM Sleep" />
        <StatCard icon={Heart} value="68" label="Avg Heart Rate" />
      </div>

      {/* AI Health Insights */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card border-success">
          <div className="flex items-start space-x-3">
            <CheckCircle className="w-6 h-6 text-success mt-1" />
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold text-text-primary">Great Sleep Quality!</h3>
                <span className="bg-success/10 text-success text-xs px-2 py-1 rounded-full">High Priority</span>
              </div>
              <p className="text-text-secondary text-sm">
                You got 7+ hours of quality sleep with good REM and deep sleep phases.
              </p>
            </div>
          </div>
        </div>

        <div className="card border-warning">
          <div className="flex items-start space-x-3">
            <AlertTriangle className="w-6 h-6 text-warning mt-1" />
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold text-text-primary">Elevated Stress Detected</h3>
                <span className="bg-warning/10 text-warning text-xs px-2 py-1 rounded-full">High Priority</span>
              </div>
              <p className="text-text-secondary text-sm mb-3">
                Your HRV indicates higher stress levels. Consider meditation or breathing exercise.
              </p>
              <button className="btn btn--warning btn--sm">
                Start Breathing Exercise
              </button>
            </div>
          </div>
        </div>

        <div className="card border-primary">
          <div className="flex items-start space-x-3">
            <BarChart3 className="w-6 h-6 text-primary mt-1" />
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold text-text-primary">Recovery Trending Up</h3>
                <span className="bg-primary/10 text-primary text-xs px-2 py-1 rounded-full">Medium Priority</span>
              </div>
              <p className="text-text-secondary text-sm">
                Your recovery score improved by 12% this week. Great job maintaining consistency!
              </p>
            </div>
          </div>
        </div>

        <div className="card border-warning">
          <div className="flex items-start space-x-3">
            <Star className="w-6 h-6 text-warning mt-1" />
            <div className="flex-1">
              <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold text-text-primary">Personal Workout Window</h3>
                <span className="bg-warning/10 text-warning text-xs px-2 py-1 rounded-full">Medium Priority</span>
              </div>
              <p className="text-text-secondary text-sm mb-3">
                Based on your recovery and energy levels, 7 AM would be ideal for exercise today.
              </p>
              <button className="btn btn--warning btn--sm">
                Schedule Workout
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );

  const renderSleepManagement = () => (
    <div className="space-y-6">
      {/* Enhanced Header with Sleep Score */}
      <div className="card bg-gradient-to-r from-primary to-primary-light text-white">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold mb-2">Sleep Management Dashboard</h1>
            <p className="text-white/80">Optimize your sleep for better health</p>
            <div className="flex items-center gap-2 mt-2">
              <Moon className="w-4 h-4 text-white/70" />
              <span className="text-sm text-white/80">Sleep tracking active</span>
            </div>
          </div>
          <div className="text-right">
            <div className="text-3xl font-bold">85</div>
            <div className="text-sm text-white/80">Sleep Score</div>
            <div className="text-xs text-white/70 mt-1">+3 from last week</div>
          </div>
        </div>
        <div className="flex gap-3 mt-4 justify-center">
          <button className="btn btn--secondary">
            <BarChart3 className="w-4 h-4" />
            Sleep Analysis
          </button>
          <button className="btn btn--primary">
            <Bell className="w-4 h-4" />
            Bedtime Reminder
          </button>
          <button className="btn btn--outline">
            <Download className="w-4 h-4" />
            Export Report
          </button>
        </div>
      </div>

      {/* Enhanced Sleep Stats with Trends */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary">7h 32m</div>
            <div className="text-xs text-success flex items-center gap-1">
              <ArrowUp className="w-3 h-3" />
              +12m
            </div>
          </div>
          <div className="text-sm text-text-secondary">Last Night</div>
          <div className="text-xs text-text-tertiary mt-1">Above average</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary-light">85%</div>
            <div className="text-xs text-success flex items-center gap-1">
              <ArrowUp className="w-3 h-3" />
              +5%
            </div>
          </div>
          <div className="text-sm text-text-secondary">Sleep Quality</div>
          <div className="text-xs text-primary-light mt-1">Excellent</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary">22:30</div>
            <div className="text-xs text-primary flex items-center gap-1">
              <Clock className="w-3 h-3" />
              Consistent
            </div>
          </div>
          <div className="text-sm text-text-secondary">Avg Bedtime</div>
          <div className="text-xs text-primary mt-1">±15 min variance</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-success">06:45</div>
            <div className="text-xs text-success flex items-center gap-1">
              <ArrowUp className="w-3 h-3" />
              Natural
            </div>
          </div>
          <div className="text-sm text-text-secondary">Avg Wake Time</div>
          <div className="text-xs text-success mt-1">No alarm needed</div>
        </div>
      </div>

      {/* Sleep Pattern Analysis */}
      <div className="grid lg:grid-cols-3 gap-6">
        {/* Sleep Chart */}
        <div className="lg:col-span-2 card">
          <div className="flex justify-between items-center mb-4">
            <h3 className="font-semibold text-text-primary">Sleep Pattern Analysis</h3>
            <div className="flex gap-2 justify-center">
              <button className="btn btn--primary btn--sm">7 Days</button>
              <button className="btn btn--secondary btn--sm">30 Days</button>
              <button className="btn btn--secondary btn--sm">3 Months</button>
            </div>
          </div>
          <div className="h-64 mb-4">
            {isLoading ? (
              <InlineLoader text="Loading sleep pattern data..." />
            ) : (
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={sleepData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis />
                  <Tooltip 
                    formatter={(value, name) => [
                      `${value}h`, 
                      name === 'hours' ? 'Sleep Duration' : name
                    ]}
                  />
                  <Bar dataKey="hours" fill="#6366F1" radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            )}
          </div>
          
          {/* Sleep Stages Breakdown */}
          <div className="grid grid-cols-4 gap-4 pt-4 border-t border-border">
            <div className="text-center">
              <div className="text-lg font-bold text-primary">1h 45m</div>
              <div className="text-xs text-text-secondary">Deep Sleep</div>
              <div className="text-xs text-primary">23%</div>
            </div>
            <div className="text-center">
              <div className="text-lg font-bold text-success">3h 20m</div>
              <div className="text-xs text-text-secondary">Light Sleep</div>
              <div className="text-xs text-success">44%</div>
            </div>
            <div className="text-center">
              <div className="text-lg font-bold text-primary-light">1h 52m</div>
              <div className="text-xs text-text-secondary">REM Sleep</div>
              <div className="text-xs text-primary-light">25%</div>
            </div>
            <div className="text-center">
              <div className="text-lg font-bold text-warning">35m</div>
              <div className="text-xs text-text-secondary">Awake</div>
              <div className="text-xs text-warning">8%</div>
            </div>
          </div>
        </div>

        {/* Sleep Quality Metrics */}
        <div className="card">
          <h3 className="font-semibold mb-4 text-text-primary">Sleep Quality Metrics</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Sleep Efficiency</span>
                <span className="text-sm font-bold text-success">92%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-success h-2 rounded-full" style={{width: '92%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Time asleep vs time in bed</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Sleep Latency</span>
                <span className="text-sm font-bold text-primary">8 min</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary h-2 rounded-full" style={{width: '85%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Time to fall asleep</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Restfulness</span>
                <span className="text-sm font-bold text-primary-light">88%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary-light h-2 rounded-full" style={{width: '88%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Movement during sleep</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Consistency</span>
                <span className="text-sm font-bold text-primary">85%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary h-2 rounded-full" style={{width: '85%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Schedule regularity</div>
            </div>
          </div>
        </div>
      </div>

      {/* Enhanced Sleep Insights and Recommendations */}
      <div className="grid md:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="font-semibold mb-4 flex items-center gap-2 text-text-primary">
            <Lightbulb className="w-5 h-5 text-warning" />
            Sleep Insights
          </h3>
          <div className="space-y-4">
            <div className="flex items-start gap-3 p-4 bg-primary/10 rounded-lg border border-primary/20">
              <div className="w-8 h-8 bg-primary rounded-full flex items-center justify-center flex-shrink-0">
                <Moon className="w-4 h-4 text-white" />
              </div>
              <div>
                <div className="font-medium text-primary">Optimal Sleep Window</div>
                <div className="text-sm text-text-secondary mt-1">Your natural sleep window is 22:15 - 06:30. You're currently within 15 minutes of optimal timing.</div>
                <div className="text-xs text-primary mt-2 font-medium">Consistency Score: 85%</div>
              </div>
            </div>
            
            <div className="flex items-start gap-3 p-4 bg-success/10 rounded-lg border border-success/20">
              <div className="w-8 h-8 bg-success rounded-full flex items-center justify-center flex-shrink-0">
                <CheckCircle className="w-4 h-4 text-white" />
              </div>
              <div>
                <div className="font-medium text-text-primary">Deep Sleep Quality</div>
                <div className="text-sm text-text-secondary mt-1">Excellent deep sleep duration (23% of total). This supports memory consolidation and physical recovery.</div>
                <div className="text-xs text-success mt-2 font-medium">Above average for your age group</div>
              </div>
            </div>
            
            <div className="flex items-start gap-3 p-4 bg-warning/10 rounded-lg border border-warning/20">
              <div className="w-8 h-8 bg-warning rounded-full flex items-center justify-center flex-shrink-0">
                <AlertCircle className="w-4 h-4 text-white" />
              </div>
              <div>
                <div className="font-medium text-text-primary">Weekend Sleep Debt</div>
                <div className="text-sm text-text-secondary mt-1">You tend to sleep 45 minutes longer on weekends, indicating weekday sleep debt.</div>
                <div className="text-xs text-warning mt-2 font-medium">Consider earlier weekday bedtime</div>
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <h3 className="font-semibold mb-4 flex items-center gap-2 text-text-primary">
            <Target className="w-5 h-5 text-primary-light" />
            Sleep Goals & Recommendations
          </h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Sleep Duration Goal</span>
                <span className="text-sm font-medium text-text-primary">7.5h / 8h</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary h-2 rounded-full" style={{width: '94%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">30 minutes to optimal duration</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary">Bedtime Consistency</span>
                <span className="text-sm font-medium text-text-primary">85%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-primary-light h-2 rounded-full" style={{width: '85%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">±15 minutes variance</div>
            </div>
            
            <div className="mt-6 p-4 bg-gradient-to-r from-primary-light/10 to-primary/10 rounded-lg border border-primary-light/20">
              <h4 className="font-medium text-text-primary mb-2">Tonight's Recommendations</h4>
              <ul className="text-sm text-text-secondary space-y-1">
                <li className="flex items-center gap-2">
                  <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                  Dim lights at 21:30 (1 hour before bed)
                </li>
                <li className="flex items-center gap-2">
                  <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                  Avoid screens 30 minutes before bedtime
                </li>
                <li className="flex items-center gap-2">
                  <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                  Room temperature: 18-20°C (65-68°F)
                </li>
                <li className="flex items-center gap-2">
                  <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                  Try 5-minute breathing exercise
                </li>
              </ul>
            </div>
            
            <div className="flex gap-2 mt-4 justify-center">
              <button className="btn btn--primary btn--sm flex-1">
                Set Bedtime Reminder
              </button>
              <button className="btn btn--secondary btn--sm flex-1">
                Sleep Tips
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Sleep Environment & Factors */}
      <div className="card">
        <h3 className="font-semibold mb-4 flex items-center gap-2 text-text-primary">
          <Thermometer className="w-5 h-5 text-primary" />
          Sleep Environment & Factors
        </h3>
        <div className="grid md:grid-cols-4 gap-6">
          <div className="text-center p-4 bg-primary/10 rounded-lg">
            <div className="w-12 h-12 bg-primary rounded-full flex items-center justify-center mx-auto mb-3">
              <Thermometer className="w-6 h-6 text-white" />
            </div>
            <div className="text-lg font-bold text-primary">19°C</div>
            <div className="text-sm text-text-secondary">Room Temperature</div>
            <div className="text-xs text-success mt-1">Optimal</div>
          </div>
          
          <div className="text-center p-4 bg-primary-light/10 rounded-lg">
            <div className="w-12 h-12 bg-primary-light rounded-full flex items-center justify-center mx-auto mb-3">
              <Wind className="w-6 h-6 text-white" />
            </div>
            <div className="text-lg font-bold text-primary-light">28 dB</div>
            <div className="text-sm text-text-secondary">Noise Level</div>
            <div className="text-xs text-success mt-1">Quiet</div>
          </div>
          
          <div className="text-center p-4 bg-warning/10 rounded-lg">
            <div className="w-12 h-12 bg-warning rounded-full flex items-center justify-center mx-auto mb-3">
              <Eye className="w-6 h-6 text-white" />
            </div>
            <div className="text-lg font-bold text-warning">0 lux</div>
            <div className="text-sm text-text-secondary">Light Exposure</div>
            <div className="text-xs text-success mt-1">Dark</div>
          </div>
          
          <div className="text-center p-4 bg-success/10 rounded-lg">
            <div className="w-12 h-12 bg-success rounded-full flex items-center justify-center mx-auto mb-3">
              <Droplets className="w-6 h-6 text-white" />
            </div>
            <div className="text-lg font-bold text-success">45%</div>
            <div className="text-sm text-text-secondary">Humidity</div>
            <div className="text-xs text-success mt-1">Ideal</div>
          </div>
        </div>
      </div>
    </div>
  );

  const renderConnectedDevices = () => (
    <div className="space-y-6">
      {/* Enhanced Header with Device Status Overview */}
      <div className="card bg-gradient-to-r from-primary to-success text-white">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold mb-2">Connected Devices</h1>
            <p className="text-white/80 mb-4">Monitor and manage your health devices</p>
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-success/60 rounded-full animate-pulse"></div>
                <span className="text-sm text-white/80">2 devices online</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-warning/60 rounded-full"></div>
                <span className="text-sm text-white/80">1 needs attention</span>
              </div>
            </div>
          </div>
          <div className="text-right">
            <div className="text-2xl font-bold">92%</div>
            <div className="text-sm text-white/80">Avg Performance</div>
            <div className="text-xs text-white/70 mt-1">System healthy</div>
          </div>
        </div>
        <div className="flex gap-3 mt-4 justify-center">
          <button className="btn btn--outline">
            <Plus className="w-4 h-4" />
            Add Device
          </button>
          <button className="btn btn--success">
            <RotateCcw className="w-4 h-4" />
            Sync All
          </button>
          <button className="btn btn--secondary">
            <BarChart3 className="w-4 h-4" />
            Analytics
          </button>
        </div>
      </div>

      {/* Device Performance Overview */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-success">98.5%</div>
            <div className="text-xs text-success flex items-center gap-1">
              <CheckCircle className="w-3 h-3" />
              Excellent
            </div>
          </div>
          <div className="text-sm text-text-secondary">Data Accuracy</div>
          <div className="text-xs text-text-tertiary mt-1">All sensors calibrated</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary">2.3s</div>
            <div className="text-xs text-primary flex items-center gap-1">
              <Zap className="w-3 h-3" />
              Fast
            </div>
          </div>
          <div className="text-sm text-text-secondary">Avg Sync Time</div>
          <div className="text-xs text-text-tertiary mt-1">Real-time updates</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary-light">99.2%</div>
            <div className="text-xs text-success flex items-center gap-1">
              <ArrowUp className="w-3 h-3" />
              +0.5%
            </div>
          </div>
          <div className="text-sm text-text-secondary">Uptime</div>
          <div className="text-xs text-text-tertiary mt-1">Last 30 days</div>
        </div>
        
        <div className="card">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-warning">1.2GB</div>
            <div className="text-xs text-primary flex items-center gap-1">
              <Database className="w-3 h-3" />
              Stored
            </div>
          </div>
          <div className="text-sm text-text-secondary">Data Volume</div>
          <div className="text-xs text-text-tertiary mt-1">This month</div>
        </div>
      </div>

      {/* Enhanced Device Cards with Performance Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-3">
              <div className="relative">
                <div className="w-16 h-16 bg-primary/10 rounded-xl flex items-center justify-center">
                  <Watch className="w-8 h-8 text-primary" />
                </div>
                <div className="absolute -top-1 -right-1 w-4 h-4 bg-success rounded-full border-2 border-white"></div>
              </div>
              <div>
                <h3 className="font-semibold text-text-primary mb-1">Apple Watch Series 9</h3>
                <p className="text-sm text-success flex items-center gap-1">
                  <div className="w-2 h-2 bg-success rounded-full"></div>
                  Connected & Syncing
                </p>
              </div>
            </div>
            <button className="text-text-tertiary hover:text-text-secondary">
              <Settings className="w-5 h-5" />
            </button>
          </div>
          
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Battery Level</span>
              <div className="flex items-center gap-2">
                <div className="w-16 bg-surface rounded-full h-2">
                  <div className="bg-success h-2 rounded-full" style={{width: '85%'}}></div>
                </div>
                <span className="text-sm font-medium text-text-primary">85%</span>
              </div>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Data Quality</span>
              <span className="text-sm font-medium text-success">Excellent</span>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Last Sync</span>
              <span className="text-sm font-medium text-text-primary">2 min ago</span>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Data Points Today</span>
              <span className="text-sm font-medium text-text-primary">1,247</span>
            </div>
          </div>
          
          <div className="mt-4 pt-4 border-t border-border">
            <div className="flex justify-between text-xs text-text-tertiary mb-2">
              <span>Heart Rate</span>
              <span>Sleep</span>
              <span>Activity</span>
              <span>Workout</span>
            </div>
            <div className="flex justify-between text-xs font-medium">
              <span className="text-error flex items-center gap-1">
                <div className="w-2 h-2 bg-error rounded-full"></div>
                Active
              </span>
              <span className="text-primary flex items-center gap-1">
                <div className="w-2 h-2 bg-primary rounded-full"></div>
                Active
              </span>
              <span className="text-success flex items-center gap-1">
                <div className="w-2 h-2 bg-success rounded-full"></div>
                Active
              </span>
              <span className="text-primary-light flex items-center gap-1">
                <div className="w-2 h-2 bg-primary-light rounded-full"></div>
                Active
              </span>
            </div>
          </div>
          
          <div className="flex gap-2 mt-4 justify-center">
            <button className="btn btn--primary btn--sm flex-1">
              View Details
            </button>
            <button className="btn btn--secondary btn--sm">
              Settings
            </button>
          </div>
        </div>

        <div className="card border-warning/20">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-3">
              <div className="relative">
                <div className="w-16 h-16 bg-surface rounded-xl flex items-center justify-center">
                  <Activity className="w-8 h-8 text-text-secondary" />
                </div>
                <div className="absolute -top-1 -right-1 w-4 h-4 bg-error rounded-full border-2 border-white"></div>
              </div>
              <div>
                <h3 className="font-semibold text-text-primary mb-1">Oura Ring Gen 3</h3>
                <p className="text-sm text-warning flex items-center gap-1">
                  <div className="w-2 h-2 bg-warning rounded-full"></div>
                  Connection Issues
                </p>
              </div>
            </div>
            <button className="text-warning hover:text-warning/80">
              <AlertCircle className="w-5 h-5" />
            </button>
          </div>
          
          <div className="space-y-3">
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Battery Level</span>
              <div className="flex items-center gap-2">
                <div className="w-16 bg-surface rounded-full h-2">
                  <div className="bg-warning h-2 rounded-full" style={{width: '45%'}}></div>
                </div>
                <span className="text-sm font-medium text-warning">45%</span>
              </div>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Connection</span>
              <span className="text-sm font-medium text-error">Disconnected</span>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Last Sync</span>
              <span className="text-sm font-medium text-text-tertiary">2 days ago</span>
            </div>
            
            <div className="flex justify-between items-center">
              <span className="text-sm text-text-secondary">Data Points Today</span>
              <span className="text-sm font-medium text-text-tertiary">0</span>
            </div>
          </div>
          
          <div className="mt-4 pt-4 border-t border-border">
            <div className="p-3 bg-warning/10 rounded-lg border border-warning/20">
              <div className="flex items-center gap-2 mb-2">
                <AlertCircle className="w-4 h-4 text-warning" />
                <span className="text-sm font-medium text-text-primary">Connection Issue</span>
              </div>
              <p className="text-xs text-text-secondary">Device hasn't synced in 2 days. Check battery and Bluetooth connection.</p>
            </div>
          </div>
          
          <div className="flex gap-2 mt-4 justify-center">
            <button className="btn btn--warning btn--sm flex-1">
              Reconnect
            </button>
            <button className="btn btn--secondary btn--sm">
              Troubleshoot
            </button>
          </div>
        </div>
      </div>

      {/* Device Analytics Dashboard */}
      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card">
          <div className="flex justify-between items-center mb-4">
            <h3 className="font-semibold text-text-primary">Device Usage Analytics</h3>
            <div className="flex gap-2 justify-center">
              <button className="btn btn--primary btn--sm">7 Days</button>
              <button className="btn btn--secondary btn--sm">30 Days</button>
            </div>
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={deviceUsageData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="watch" stroke="#3B82F6" strokeWidth={2} name="Apple Watch" />
                <Line type="monotone" dataKey="ring" stroke="#10B981" strokeWidth={2} name="Oura Ring" />
                <Line type="monotone" dataKey="scale" stroke="#F59E0B" strokeWidth={2} name="Smart Scale" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card">
          <h3 className="font-semibold mb-4 text-text-primary">Data Quality Metrics</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <Watch className="w-4 h-4 text-primary" />
                  Apple Watch
                </span>
                <span className="text-sm font-bold text-success">98.5%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-success h-2 rounded-full" style={{width: '98.5%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">1,247 data points today</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <Activity className="w-4 h-4 text-text-secondary" />
                  Oura Ring
                </span>
                <span className="text-sm font-bold text-error">0%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-error h-2 rounded-full" style={{width: '0%'}}></div>
              </div>
              <div className="text-xs text-error mt-1">No data - device disconnected</div>
            </div>
          </div>
          
          <div className="mt-6 p-4 bg-primary/10 rounded-lg border border-primary/20">
            <h4 className="font-medium text-text-primary mb-2 flex items-center gap-2">
              <Lightbulb className="w-4 h-4 text-primary" />
              Performance Insights
            </h4>
            <ul className="text-sm text-text-secondary space-y-1">
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary rounded-full"></div>
                Apple Watch showing excellent performance
              </li>
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary rounded-full"></div>
                Oura Ring needs reconnection
              </li>
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary rounded-full"></div>
                Consider enabling auto-sync for better data flow
              </li>
            </ul>
          </div>
        </div>
      </div>

      {/* Device Health Insights */}
      <div className="card">
        <h3 className="font-semibold mb-4 flex items-center gap-2 text-text-primary">
          <Lightbulb className="w-5 h-5 text-warning" />
          Device Health & Recommendations
        </h3>
        <div className="grid md:grid-cols-3 gap-6">
          <div className="p-4 bg-success/10 rounded-lg border border-success/20">
            <div className="flex items-center gap-3 mb-3">
              <div className="w-8 h-8 bg-success rounded-full flex items-center justify-center">
                <CheckCircle className="w-4 h-4 text-white" />
              </div>
              <span className="text-xs bg-success text-white px-2 py-1 rounded-full">Excellent</span>
            </div>
            <h4 className="font-semibold mb-2 text-text-primary">Apple Watch Performance</h4>
            <p className="text-sm text-text-secondary mb-3">Your Apple Watch is performing optimally with excellent data quality and battery life.</p>
            <div className="text-xs text-success font-medium">99.2% uptime this month</div>
          </div>

          <div className="p-4 bg-warning/10 rounded-lg border border-warning/20">
            <div className="flex items-center gap-3 mb-3">
              <div className="w-8 h-8 bg-warning rounded-full flex items-center justify-center">
                <AlertCircle className="w-4 h-4 text-white" />
              </div>
              <span className="text-xs bg-warning text-white px-2 py-1 rounded-full">Action Needed</span>
            </div>
            <h4 className="font-semibold mb-2 text-text-primary">Oura Ring Issue</h4>
            <p className="text-sm text-text-secondary mb-3">Your Oura Ring has been disconnected for 2 days. Low battery may be the cause.</p>
            <button className="text-warning text-xs font-medium hover:text-warning/80">
              Troubleshoot →
            </button>
          </div>

          <div className="p-4 bg-primary/10 rounded-lg border border-primary/20">
            <div className="flex items-center gap-3 mb-3">
              <div className="w-8 h-8 bg-primary rounded-full flex items-center justify-center">
                <TrendingUp className="w-4 h-4 text-white" />
              </div>
              <span className="text-xs bg-primary text-white px-2 py-1 rounded-full">Insight</span>
            </div>
            <h4 className="font-semibold mb-2 text-text-primary">Usage Optimization</h4>
            <p className="text-sm text-text-secondary mb-3">Consider enabling automatic sync for more frequent data updates and better insights.</p>
            <button className="text-primary text-xs font-medium hover:text-primary/80">
              Enable Auto-Sync →
            </button>
          </div>
        </div>
      </div>
    </div>
  );

  // Journal helper functions
  const saveJournalEntry = () => {
    if (currentEntry.title.trim() && currentEntry.content.trim()) {
      const newEntry = {
        id: generateId(),
        ...currentEntry,
        date: new Date().toISOString().split('T')[0],
        time: new Date().toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit' }),
        wordCount: currentEntry.content.trim().split(/\s+/).length,
        tags: currentEntry.tags.filter(tag => tag.trim() !== '')
      };
      setJournalEntries([newEntry, ...journalEntries]);
      setCurrentEntry({ title: '', content: '', mood: '', tags: [] });
      setIsWriting(false);
      setJournalTab('entries');
    }
  };

  const deleteEntry = (id) => {
    setJournalEntries(journalEntries.filter(entry => entry.id !== id));
  };

  const editEntry = (entry) => {
    setCurrentEntry(entry);
    setIsWriting(true);
    setJournalTab('write');
  };

  const filteredEntries = journalEntries.filter(entry => {
    const matchesSearch = entry.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         entry.content.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         entry.tags.some(tag => tag.toLowerCase().includes(searchTerm.toLowerCase()));
    const matchesMood = selectedMood === '' || entry.mood === selectedMood;
    return matchesSearch && matchesMood;
  });

  const moodOptions = [
    { value: 'grateful', label: '😊 Grateful', color: 'text-success' },
    { value: 'accomplished', label: '🎯 Accomplished', color: 'text-primary' },
    { value: 'reflective', label: '🤔 Reflective', color: 'text-primary-light' },
    { value: 'peaceful', label: '😌 Peaceful', color: 'text-primary' },
    { value: 'excited', label: '🚀 Excited', color: 'text-warning' },
    { value: 'thoughtful', label: '💭 Thoughtful', color: 'text-primary' },
    { value: 'content', label: '😌 Content', color: 'text-success' },
    { value: 'motivated', label: '💪 Motivated', color: 'text-error' }
  ];

  const renderPersonalJournal = () => (
    <div className="space-y-6">
      {/* Enhanced Header - Following Wellness Hub Pattern */}
      <div className="card bg-gradient-to-r from-success to-primary text-white">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold mb-2">Personal Journal</h1>
            <p className="text-green-100">Capture your thoughts, reflections, and daily experiences</p>
            <div className="flex items-center gap-2 mt-2">
              <div className="w-2 h-2 bg-green-300 rounded-full animate-pulse"></div>
              <span className="text-sm text-green-100">Active journaling</span>
            </div>
          </div>
          <div className="text-right">
            <div className="text-2xl font-bold">{journalEntries.reduce((total, entry) => total + entry.wordCount, 0)}</div>
            <div className="text-sm text-green-100">Words Total</div>
            <div className="text-xs text-green-200 mt-1">{journalEntries.length} Entries</div>
          </div>
        </div>
        <div className="flex space-x-3 mt-4 justify-center">
          <button 
            onClick={() => setJournalTab('write')}
            className="btn btn--secondary"
          >
            <Plus className="w-4 h-4" />
            New Entry
          </button>
          <button className="btn btn--primary">
            <Download className="w-4 h-4" />
            Export
          </button>
          <button className="btn btn--success">
            <BarChart3 className="w-4 h-4" />
            Insights
          </button>
        </div>
      </div>

      {/* Tab Navigation */}
      <div className="flex space-x-1 bg-surface p-1 rounded-lg">
        {[
          { id: 'write', name: 'Write', icon: BookOpen },
          { id: 'entries', name: 'My Entries', icon: Calendar },
          { id: 'insights', name: 'Insights', icon: BarChart3 }
        ].map((tab) => (
          <button
            key={tab.id}
            onClick={() => setJournalTab(tab.id)}
            className={`flex-1 flex items-center justify-center gap-2 py-2 px-4 rounded-md text-sm font-medium transition-colors ${
              journalTab === tab.id
                ? 'bg-white text-success shadow-sm'
                : 'text-text-secondary hover:text-text-primary'
            }`}
          >
            <tab.icon className="w-4 h-4" />
            {tab.name}
          </button>
        ))}
      </div>

      {/* Tab Content */}
      {journalTab === 'write' && (
        <div className="card">
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">Entry Title</label>
              <input
                type="text"
                value={currentEntry.title}
                onChange={(e) => setCurrentEntry({ ...currentEntry, title: e.target.value })}
                placeholder="Give your entry a meaningful title..."
                className="input"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">Your Thoughts</label>
              <textarea
                value={currentEntry.content}
                onChange={(e) => setCurrentEntry({ ...currentEntry, content: e.target.value })}
                placeholder="What's on your mind today? Share your thoughts, experiences, or reflections..."
                rows={8}
                className="input resize-none"
              />
              <div className="flex justify-between items-center mt-2">
                <span className="text-sm text-text-tertiary">
                  {currentEntry.content.trim().split(/\s+/).filter(word => word.length > 0).length} words
                </span>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-text-primary mb-2">Current Mood</label>
                <select
                  value={currentEntry.mood}
                  onChange={(e) => setCurrentEntry({ ...currentEntry, mood: e.target.value })}
                  className="input"
                >
                  <option value="">Select your mood...</option>
                  {moodOptions.map((mood) => (
                    <option key={mood.value} value={mood.value}>{mood.label}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-text-primary mb-2">Tags</label>
                <input
                  type="text"
                  value={currentEntry.tags.join(', ')}
                  onChange={(e) => setCurrentEntry({ 
                    ...currentEntry, 
                    tags: e.target.value.split(',').map(tag => tag.trim()) 
                  })}
                  placeholder="Add tags (comma separated)..."
                  className="input"
                />
              </div>
            </div>

            <div className="flex justify-end gap-3 pt-4">
              <button
                onClick={() => {
                  setCurrentEntry({ title: '', content: '', mood: '', tags: [] });
                  setIsWriting(false);
                }}
                className="btn btn--secondary"
              >
                Cancel
              </button>
              <button
                onClick={saveJournalEntry}
                disabled={!currentEntry.title.trim() || !currentEntry.content.trim()}
                className="btn btn--success disabled:bg-surface disabled:text-text-tertiary disabled:cursor-not-allowed"
              >
                Save Entry
              </button>
            </div>
          </div>
        </div>
      )}

      {journalTab === 'entries' && (
        <div className="space-y-4">
          {/* Search and Filter */}
          <div className="card">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="md:col-span-2">
                <div className="relative">
                  <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-text-tertiary w-4 h-4" />
                  <input
                    type="text"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    placeholder="Search entries by title, content, or tags..."
                    className="input pl-10"
                  />
                </div>
              </div>
              <div>
                <select
                  value={selectedMood}
                  onChange={(e) => setSelectedMood(e.target.value)}
                  className="input"
                >
                  <option value="">All Moods</option>
                  {moodOptions.map((mood) => (
                    <option key={mood.value} value={mood.value}>{mood.label}</option>
                  ))}
                </select>
              </div>
            </div>
          </div>

          {/* Journal Entries */}
          <div className="space-y-4">
            {filteredEntries.length === 0 ? (
              <div className="card text-center">
                <BookOpen className="w-12 h-12 text-text-tertiary mx-auto mb-4" />
                <h3 className="text-lg font-medium text-text-primary mb-2">
                  {journalEntries.length === 0 ? 'No entries yet' : 'No entries match your search'}
                </h3>
                <p className="text-text-secondary mb-4">
                  {journalEntries.length === 0 
                    ? 'Start your journaling journey by writing your first entry'
                    : 'Try adjusting your search terms or filters'
                  }
                </p>
                {journalEntries.length === 0 && (
                  <button
                    onClick={() => setJournalTab('write')}
                    className="btn btn--success"
                  >
                    Write First Entry
                  </button>
                )}
              </div>
            ) : (
              filteredEntries.map((entry) => (
                <div key={entry.id} className="card hover:shadow-md transition-shadow">
                  <div className="flex justify-between items-start mb-3">
                    <div>
                      <h3 className="text-lg font-semibold text-text-primary mb-1">{entry.title}</h3>
                      <div className="flex items-center gap-4 text-sm text-text-secondary">
                        <span>{entry.date}</span>
                        <span>{entry.time}</span>
                        <span>{entry.wordCount} words</span>
                        {entry.mood && (
                          <span className={`font-medium ${moodOptions.find(m => m.value === entry.mood)?.color || 'text-text-secondary'}`}>
                            {moodOptions.find(m => m.value === entry.mood)?.label || entry.mood}
                          </span>
                        )}
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <button
                        onClick={() => editEntry(entry)}
                        className="text-text-tertiary hover:text-success p-1"
                      >
                        <BookOpen className="w-4 h-4" />
                      </button>
                      <button
                        onClick={() => deleteEntry(entry.id)}
                        className="text-text-tertiary hover:text-error p-1"
                      >
                        <Minus className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                  
                  <p className="text-text-secondary mb-3 line-clamp-3">{entry.content}</p>
                  
                  {entry.tags.length > 0 && (
                    <div className="flex flex-wrap gap-2">
                      {entry.tags.map((tag, index) => (
                        <span
                          key={index}
                          className="px-2 py-1 bg-success/10 text-success text-xs rounded-full"
                        >
                          #{tag}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              ))
            )}
          </div>
        </div>
      )}

      {journalTab === 'insights' && (
        <div className="space-y-6">
          {/* Writing Statistics */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-text-secondary">Total Entries</p>
                  <p className="text-2xl font-bold text-text-primary">{journalEntries.length}</p>
                </div>
                <BookOpen className="w-8 h-8 text-success" />
              </div>
            </div>
            
            <div className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-text-secondary">Total Words</p>
                  <p className="text-2xl font-bold text-text-primary">
                    {journalEntries.reduce((total, entry) => total + entry.wordCount, 0)}
                  </p>
                </div>
                <Target className="w-8 h-8 text-primary" />
              </div>
            </div>
            
            <div className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-text-secondary">Avg Words/Entry</p>
                  <p className="text-2xl font-bold text-text-primary">
                    {journalEntries.length > 0 
                      ? Math.round(journalEntries.reduce((total, entry) => total + entry.wordCount, 0) / journalEntries.length)
                      : 0
                    }
                  </p>
                </div>
                <BarChart3 className="w-8 h-8 text-primary-light" />
              </div>
            </div>
            
            <div className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-text-secondary">Writing Streak</p>
                  <p className="text-2xl font-bold text-text-primary">3 days</p>
                </div>
                <Zap className="w-8 h-8 text-warning" />
              </div>
            </div>
          </div>

          {/* Mood Analysis */}
          <div className="card">
            <h3 className="text-lg font-semibold text-text-primary mb-4">Mood Analysis</h3>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              {moodOptions.map((mood) => {
                const count = journalEntries.filter(entry => entry.mood === mood.value).length;
                const percentage = journalEntries.length > 0 ? (count / journalEntries.length) * 100 : 0;
                return (
                  <div key={mood.value} className="text-center">
                    <div className={`text-2xl mb-2 ${mood.color}`}>{mood.label}</div>
                    <div className="text-lg font-semibold text-text-primary">{count}</div>
                    <div className="text-sm text-text-secondary">{percentage.toFixed(0)}%</div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Recent Activity */}
          <div className="card">
            <h3 className="text-lg font-semibold text-text-primary mb-4">Writing Activity</h3>
            <div className="space-y-3">
              {journalEntries.slice(0, 5).map((entry) => (
                <div key={entry.id} className="flex items-center justify-between py-2 border-b border-border last:border-b-0">
                  <div>
                    <p className="font-medium text-text-primary">{entry.title}</p>
                    <p className="text-sm text-text-secondary">{entry.date} • {entry.wordCount} words</p>
                  </div>
                  {entry.mood && (
                    <span className={`text-sm ${moodOptions.find(m => m.value === entry.mood)?.color || 'text-text-secondary'}`}>
                      {moodOptions.find(m => m.value === entry.mood)?.label || entry.mood}
                    </span>
                  )}
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );

  const renderIntegrationSettings = () => (
    <div className="space-y-6">
      {/* Enhanced Header with Real-time Status - Following Wellness Hub Pattern */}
      <div className="card bg-gradient-to-r from-blue-500 to-blue-600 text-white">
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold mb-2">Integration Settings</h1>
            <p className="text-blue-100">Monitor and optimize your health data integrations</p>
            <div className="flex items-center gap-4 mt-2">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-green-300 rounded-full animate-pulse"></div>
                <span className="text-sm text-blue-100">5 active integrations</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 bg-yellow-300 rounded-full"></div>
                <span className="text-sm text-blue-100">2 need attention</span>
              </div>
            </div>
          </div>
          <div className="text-right">
            <div className="text-2xl font-bold">94.2%</div>
            <div className="text-sm text-blue-100">Sync Success Rate</div>
            <div className="text-xs text-blue-200 mt-1">Last 30 days</div>
          </div>
        </div>
        <div className="flex space-x-3 mt-4 justify-center">
          <button className="btn btn--secondary">
            <Plus className="w-4 h-4" />
            Add Integration
          </button>
          <button className="btn btn--primary">
            <RotateCcw className="w-4 h-4" />
            Sync All
          </button>
          <button className="btn btn--success">
            <BarChart3 className="w-4 h-4" />
            View Reports
          </button>
        </div>
      </div>

      {/* Integration Performance Overview */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card p-4">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-success">99.1%</div>
            <div className="text-xs text-success flex items-center gap-1">
              <CheckCircle className="w-3 h-3" />
              Excellent
            </div>
          </div>
          <div className="text-sm text-text-secondary">Data Integrity</div>
          <div className="text-xs text-text-tertiary mt-1">All sources validated</div>
        </div>
        
        <div className="card p-4">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary">1.8s</div>
            <div className="text-xs text-primary flex items-center gap-1">
              <Zap className="w-3 h-3" />
              Fast
            </div>
          </div>
          <div className="text-sm text-text-secondary">Avg Sync Time</div>
          <div className="text-xs text-text-tertiary mt-1">Cross-platform sync</div>
        </div>
        
        <div className="card p-4">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-primary-light">2.8M</div>
            <div className="text-xs text-success flex items-center gap-1">
              <ArrowUp className="w-3 h-3" />
              +12%
            </div>
          </div>
          <div className="text-sm text-text-secondary">Data Points</div>
          <div className="text-xs text-text-tertiary mt-1">This month</div>
        </div>
        
        <div className="card p-4">
          <div className="flex justify-between items-start mb-2">
            <div className="text-2xl font-bold text-warning">7</div>
            <div className="text-xs text-primary flex items-center gap-1">
              <Link className="w-3 h-3" />
              Active
            </div>
          </div>
          <div className="text-sm text-text-secondary">Integrations</div>
          <div className="text-xs text-text-tertiary mt-1">Health platforms</div>
        </div>
      </div>

      {/* Enhanced Tab Navigation */}
      <div className="flex space-x-1 bg-surface rounded-lg p-1">
        {['overview', 'analytics', 'sync-status', 'performance'].map((tab) => (
          <button
            key={tab}
            className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-colors ${
              activeTab === tab 
                ? 'bg-white text-primary-light shadow-sm' 
                : 'text-text-secondary hover:text-text-primary'
            }`}
          >
            {tab.split('-').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join(' ')}
          </button>
        ))}
      </div>

      {/* Integration Analytics Dashboard */}
      <div className="grid lg:grid-cols-2 gap-6">
        <div className="card">
          <div className="flex justify-between items-center mb-4">
            <h3 className="font-semibold">Sync Performance Trends</h3>
            <div className="flex gap-2 justify-center">
              <button className="btn btn--primary btn--sm">7 Days</button>
              <button className="btn btn--secondary btn--sm">30 Days</button>
            </div>
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={deviceUsageData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Area type="monotone" dataKey="watch" stackId="1" stroke="#8B5CF6" fill="#8B5CF6" fillOpacity={0.6} name="Apple Health" />
                <Area type="monotone" dataKey="ring" stackId="1" stroke="#10B981" fill="#10B981" fillOpacity={0.6} name="Google Fit" />
                <Area type="monotone" dataKey="scale" stackId="1" stroke="#F59E0B" fill="#F59E0B" fillOpacity={0.6} name="MyFitnessPal" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card">
          <h3 className="font-semibold mb-4">Integration Health Status</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <Heart className="w-4 h-4 text-error" />
                  Apple Health
                </span>
                <span className="text-sm font-bold text-success">100%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-success h-2 rounded-full" style={{width: '100%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Real-time sync • 847 data points today</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <Activity className="w-4 h-4 text-primary" />
                  Google Fit
                </span>
                <span className="text-sm font-bold text-success">98.5%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-success h-2 rounded-full" style={{width: '98.5%'}}></div>
              </div>
              <div className="text-xs text-text-tertiary mt-1">Hourly sync • 423 data points today</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <Zap className="w-4 h-4 text-success" />
                  MyFitnessPal
                </span>
                <span className="text-sm font-bold text-warning">75%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-warning h-2 rounded-full" style={{width: '75%'}}></div>
              </div>
              <div className="text-xs text-warning mt-1">Manual sync • Last updated 6 hours ago</div>
            </div>
            
            <div>
              <div className="flex justify-between items-center mb-2">
                <span className="text-sm text-text-secondary flex items-center gap-2">
                  <TrendingUp className="w-4 h-4 text-warning" />
                  Strava
                </span>
                <span className="text-sm font-bold text-error">0%</span>
              </div>
              <div className="w-full bg-surface rounded-full h-2">
                <div className="bg-error h-2 rounded-full" style={{width: '0%'}}></div>
              </div>
              <div className="text-xs text-error mt-1">Connection error • Requires re-authentication</div>
            </div>
          </div>
        </div>
      </div>

      {/* Enhanced Connected Devices Section */}
      <div className="card">
        <div className="flex justify-between items-center mb-4">
          <h3 className="font-semibold text-text-primary">Connected Devices & Platforms</h3>
          <button className="text-primary-light text-sm font-medium hover:text-primary flex items-center gap-1">
            <Settings className="w-4 h-4" />
            Manage All
          </button>
        </div>
        <div className="grid md:grid-cols-2 gap-4">
          <div className="space-y-3">
            <div className="flex items-center justify-between p-4 bg-success/10 rounded-lg border border-success/20">
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-success/20 rounded-lg flex items-center justify-center">
                  <Watch className="w-5 h-5 text-success" />
                </div>
                <div>
                  <span className="font-medium">Apple Watch Series 9</span>
                  <div className="text-xs text-success flex items-center gap-1">
                    <div className="w-2 h-2 bg-success rounded-full"></div>
                    Real-time sync active
                  </div>
                </div>
              </div>
              <div className="text-right">
                <div className="text-sm font-medium text-success">100%</div>
                <div className="text-xs text-text-tertiary">2 min ago</div>
              </div>
            </div>
            
            <div className="flex items-center justify-between p-4 bg-warning/10 rounded-lg border border-warning/20">
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-warning/20 rounded-lg flex items-center justify-center">
                  <Activity className="w-5 h-5 text-warning" />
                </div>
                <div>
                  <span className="font-medium">Oura Ring Gen 3</span>
                  <div className="text-xs text-warning flex items-center gap-1">
                    <div className="w-2 h-2 bg-warning rounded-full"></div>
                    Connection issues
                  </div>
                </div>
              </div>
              <div className="text-right">
                <div className="text-sm font-medium text-error">0%</div>
                <div className="text-xs text-text-tertiary">2 days ago</div>
              </div>
            </div>
          </div>
          
          <div className="space-y-3">
            <div className="flex items-center justify-between p-4 bg-primary/10 rounded-lg border border-primary/20">
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-primary/20 rounded-lg flex items-center justify-center">
                  <Heart className="w-5 h-5 text-primary" />
                </div>
                <div>
                  <span className="font-medium">Apple Health</span>
                  <div className="text-xs text-primary flex items-center gap-1">
                    <div className="w-2 h-2 bg-primary rounded-full"></div>
                    Auto-sync enabled
                  </div>
                </div>
              </div>
              <div className="text-right">
                <div className="text-sm font-medium text-success">100%</div>
                <div className="text-xs text-text-tertiary">Live</div>
              </div>
            </div>
            
            <div className="flex items-center justify-between p-4 bg-surface rounded-lg border border-border">
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-surface rounded-lg flex items-center justify-center">
                  <TrendingUp className="w-5 h-5 text-text-secondary" />
                </div>
                <div>
                  <span className="font-medium">Strava</span>
                  <div className="text-xs text-error flex items-center gap-1">
                    <div className="w-2 h-2 bg-error rounded-full"></div>
                    Authentication expired
                  </div>
                </div>
              </div>
              <div className="text-right">
                <div className="text-sm font-medium text-error">0%</div>
                <div className="text-xs text-text-tertiary">5 days ago</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Enhanced Sync Frequency & Analytics */}
      <div className="card">
        <h3 className="font-semibold text-text-primary mb-4 flex items-center gap-2">
          <Clock className="w-5 h-5 text-primary-light" />
          Sync Frequency & Performance
        </h3>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <div className="text-center p-4 bg-warning/10 rounded-lg border border-warning/20">
            <div className="text-sm text-text-secondary mb-2">Heart Rate</div>
            <span className="bg-warning text-white text-xs px-3 py-1 rounded-full">Real-time</span>
            <div className="text-xs text-text-tertiary mt-2">847 points today</div>
            <div className="text-xs text-success font-medium">99.8% success</div>
          </div>
          <div className="text-center p-4 bg-primary/10 rounded-lg border border-primary/20">
            <div className="text-sm text-text-secondary mb-2">Activity Data</div>
            <span className="bg-primary text-white text-xs px-3 py-1 rounded-full">Hourly</span>
            <div className="text-xs text-text-tertiary mt-2">24 points today</div>
            <div className="text-xs text-success font-medium">100% success</div>
          </div>
          <div className="text-center p-4 bg-primary-light/10 rounded-lg border border-primary-light/20">
            <div className="text-sm text-text-secondary mb-2">Sleep Data</div>
            <span className="bg-primary-light text-white text-xs px-3 py-1 rounded-full">Daily</span>
            <div className="text-xs text-text-tertiary mt-2">1 point today</div>
            <div className="text-xs text-success font-medium">100% success</div>
          </div>
          <div className="text-center p-4 bg-success/10 rounded-lg border border-success/20">
            <div className="text-sm text-text-secondary mb-2">Weight Data</div>
            <span className="bg-success text-white text-xs px-3 py-1 rounded-full">Weekly</span>
            <div className="text-xs text-text-tertiary mt-2">2 points this week</div>
            <div className="text-xs text-success font-medium">100% success</div>
          </div>
        </div>
        
        <div className="p-4 bg-primary-light/10 rounded-lg border border-primary-light/20">
          <h4 className="font-medium text-primary-light mb-2 flex items-center gap-2">
            <Lightbulb className="w-4 h-4" />
            Sync Optimization Insights
          </h4>
          <div className="grid md:grid-cols-2 gap-4 text-sm text-text-primary">
            <ul className="space-y-1">
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                Real-time heart rate sync performing excellently
              </li>
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                Sleep data sync is consistent and reliable
              </li>
            </ul>
            <ul className="space-y-1">
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                Consider enabling auto-sync for MyFitnessPal
              </li>
              <li className="flex items-center gap-2">
                <div className="w-1.5 h-1.5 bg-primary-light rounded-full"></div>
                Strava requires re-authentication
              </li>
            </ul>
          </div>
        </div>
      </div>

      {/* Data Sharing Section */}
      <div className="card">
        <h3 className="font-semibold text-text-primary mb-4">Data Sharing</h3>
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Heart className="w-5 h-5 text-error" />
              <span className="font-medium">Apple Health</span>
            </div>
            <button className="relative inline-flex h-6 w-11 items-center rounded-full bg-warning transition-colors">
              <span className="inline-block h-4 w-4 transform rounded-full bg-white transition-transform translate-x-6"></span>
            </button>
          </div>
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Activity className="w-5 h-5 text-primary" />
              <span className="font-medium">Google Fit</span>
            </div>
            <button className="relative inline-flex h-6 w-11 items-center rounded-full bg-primary transition-colors">
              <span className="inline-block h-4 w-4 transform rounded-full bg-white transition-transform translate-x-6"></span>
            </button>
          </div>
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Zap className="w-5 h-5 text-success" />
              <span className="font-medium">MyFitnessPal</span>
            </div>
            <button className="relative inline-flex h-6 w-11 items-center rounded-full bg-surface transition-colors">
              <span className="inline-block h-4 w-4 transform rounded-full bg-white transition-transform translate-x-1"></span>
            </button>
          </div>
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <TrendingUp className="w-5 h-5 text-warning" />
              <span className="font-medium">Strava</span>
            </div>
            <button className="relative inline-flex h-6 w-11 items-center rounded-full bg-surface transition-colors">
              <span className="inline-block h-4 w-4 transform rounded-full bg-white transition-transform translate-x-1"></span>
            </button>
          </div>
        </div>
      </div>

      {/* Bottom Action Buttons */}
      <div className="flex flex-wrap gap-4">
        <button className="btn btn--primary flex items-center">
          <Settings className="w-5 h-5 mr-2" />
          Configure Alerts
        </button>
        <button className="btn btn--primary flex items-center">
          <RefreshCw className="w-5 h-5 mr-2" />
          Sync Settings
        </button>
        <button className="btn bg-warning text-white hover:bg-warning/90 flex items-center">
          <Plus className="w-5 h-5 mr-2" />
          Add Integration
        </button>
      </div>
    </div>
  );

  const renderCurrentPage = () => {
    switch(activePage) {
      case 'mindfulness': return renderMindfulnessPage();
      case 'wellness': return renderWellnessHub();
      case 'sleep': return renderSleepManagement();
      case 'devices': return renderConnectedDevices();
      case 'journal': return renderPersonalJournal();
      case 'settings': return renderIntegrationSettings();
      default: return renderMindfulnessPage();
    }
  };

  return (
    <div className="min-h-screen bg-[var(--background)] p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-[var(--text-primary)] mb-2">Wellness Journal</h1>
          <p className="text-[var(--text-secondary)]">Track your health journey and discover personalized insights</p>
        </div>

        {/* Navigation Tabs - Centered with pastel theme */}
        <div className="mb-8">
          <nav className="flex justify-center">
            <div className="flex space-x-1 bg-[var(--surface)] rounded-xl p-1 shadow-sm">
              {pages.map((page) => {
                const Icon = page.icon;
                return (
                  <button
                    key={page.id}
                    onClick={() => setActivePage(page.id)}
                    className={`px-6 py-3 rounded-lg font-medium transition-all duration-200 flex items-center space-x-2 ${
                      activePage === page.id
                        ? 'bg-[var(--primary-light)] text-[var(--primary)] shadow-sm'
                        : 'text-[var(--text-secondary)] hover:bg-[var(--surface-hover)] hover:text-[var(--text-primary)]'
                    }`}
                    aria-pressed={activePage === page.id}
                    aria-label={`Navigate to ${page.name} section`}
                  >
                    <Icon className="w-5 h-5" />
                    <span>{page.name}</span>
                  </button>
                );
              })}
            </div>
          </nav>
        </div>

        {/* Tab Content Container with Pastel Theme */}
        <div className="bg-[var(--primary-light)] rounded-xl p-6 mb-8">
          {renderCurrentPage()}
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-[var(--secondary-light)] rounded-xl p-6">
            <div className="flex items-center space-x-3 mb-4">
              <div className="p-2 bg-[var(--secondary)] rounded-lg">
                <BookOpen className="w-5 h-5 text-white" />
              </div>
              <h3 className="text-lg font-semibold text-[var(--text-primary)]">Daily Journal</h3>
            </div>
            <p className="text-[var(--text-secondary)] mb-4">Record your daily wellness activities and reflections</p>
            <button className="w-full bg-[var(--secondary)] text-white py-2 px-4 rounded-lg hover:bg-[var(--secondary-hover)] transition-colors">
              Start Journaling
            </button>
          </div>

          <div className="bg-[var(--success-light)] rounded-xl p-6">
            <div className="flex items-center space-x-3 mb-4">
              <div className="p-2 bg-[var(--success)] rounded-lg">
                <TrendingUp className="w-5 h-5 text-white" />
              </div>
              <h3 className="text-lg font-semibold text-[var(--text-primary)]">Progress Tracking</h3>
            </div>
            <p className="text-[var(--text-secondary)] mb-4">Monitor your wellness metrics over time</p>
            <button className="w-full bg-[var(--success)] text-white py-2 px-4 rounded-lg hover:bg-[var(--success-hover)] transition-colors">
              View Progress
            </button>
          </div>

          <div className="bg-[var(--accent-light)] rounded-xl p-6">
            <div className="flex items-center space-x-3 mb-4">
              <div className="p-2 bg-[var(--accent)] rounded-lg">
                <Zap className="w-5 h-5 text-white" />
              </div>
              <h3 className="text-lg font-semibold text-[var(--text-primary)]">Quick Insights</h3>
            </div>
            <p className="text-[var(--text-secondary)] mb-4">Get personalized wellness recommendations</p>
            <button className="w-full bg-[var(--accent)] text-white py-2 px-4 rounded-lg hover:bg-[var(--accent-hover)] transition-colors">
              Get Insights
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default WellnessJournalPage;