import React, { useState } from 'react';
import { Activity, Users, Dumbbell, Apple, Brain, Filter, Search, TrendingUp } from 'lucide-react';
import SocialChallengesCard from '../components/cards/SocialChallengesCard';
import VirtualTrainerCard from '../components/cards/VirtualTrainerCard';
import VirtualNutritionistCard from '../components/cards/VirtualNutritionistCard';
import MindfulnessCard from '../components/cards/MindfulnessCard';

const ActivitiesPage = () => {
  const [activeFilter, setActiveFilter] = useState('all');
  const [searchTerm, setSearchTerm] = useState('');

  const activityCategories = [
    { id: 'all', label: 'All Activities', icon: Activity, count: 4 },
    { id: 'social', label: 'Social', icon: Users, count: 1 },
    { id: 'fitness', label: 'Fitness', icon: Dumbbell, count: 1 },
    { id: 'nutrition', label: 'Nutrition', icon: Apple, count: 1 },
    { id: 'mindfulness', label: 'Mindfulness', icon: Brain, count: 1 }
  ];

  const activities = [
    { id: 'social', component: SocialChallengesCard, title: 'Social Challenges', description: 'Connect and compete with friends' },
    { id: 'fitness', component: VirtualTrainerCard, title: 'Virtual Trainer', description: 'AI-powered workout guidance' },
    { id: 'nutrition', component: VirtualNutritionistCard, title: 'Virtual Nutritionist', description: 'Personalized nutrition plans' },
    { id: 'mindfulness', component: MindfulnessCard, title: 'Mindfulness', description: 'Meditation and mental wellness' }
  ];

  const filteredActivities = activities.filter(activity => {
    const matchesFilter = activeFilter === 'all' || activity.id === activeFilter;
    const matchesSearch = activity.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         activity.description.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesFilter && matchesSearch;
  });

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      {/* Header Section */}
      <div className="bg-gray-100 rounded-xl shadow-sm border border-gray-200 p-6 mb-8 hover:shadow-md transition-all duration-300">
          <div className="flex items-center gap-3 mb-4">
            <Activity className="w-8 h-8 text-orange-500" />
            <h1 className="text-3xl font-bold text-gray-700">Activities Hub</h1>
          </div>
          <p className="text-gray-600 mb-6">Explore personalized activities to enhance your wellness journey</p>
          
          {/* Search Bar */}
          <div className="relative mb-6">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
            <input
              type="text"
              placeholder="Search activities..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
            />
          </div>

          {/* Activity Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="text-center p-4 bg-orange-50 rounded-xl">
              <div className="text-2xl font-bold text-orange-600">4</div>
              <div className="text-sm text-gray-600">Total Activities</div>
            </div>
            <div className="text-center p-4 bg-blue-50 rounded-xl">
              <div className="text-2xl font-bold text-blue-600">12</div>
              <div className="text-sm text-gray-600">Completed Today</div>
            </div>
            <div className="text-center p-4 bg-green-50 rounded-xl">
              <div className="text-2xl font-bold text-green-600">85%</div>
              <div className="text-sm text-gray-600">Weekly Progress</div>
            </div>
            <div className="text-center p-4 bg-purple-50 rounded-xl">
              <div className="text-2xl font-bold text-purple-600">7</div>
              <div className="text-sm text-gray-600">Day Streak</div>
            </div>
          </div>
        </div>

        {/* Filter Section */}
        <div className="bg-gray-100 rounded-xl shadow-sm border border-gray-200 p-6 mb-8 hover:shadow-md transition-all duration-300">
          <div className="flex items-center gap-3 mb-4">
            <Filter className="w-5 h-5 text-gray-600" />
            <h2 className="text-lg font-bold text-gray-700">Categories</h2>
          </div>
          <div className="flex flex-wrap gap-3">
            {activityCategories.map(category => {
              const Icon = category.icon;
              return (
                <button
                  key={category.id}
                  onClick={() => setActiveFilter(category.id)}
                  className={`flex items-center gap-2 px-4 py-2 rounded-xl font-medium transition-all ${
                    activeFilter === category.id
                      ? 'bg-orange-500 text-white shadow-md'
                      : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  {category.label}
                  <span className={`px-2 py-1 rounded-full text-xs ${
                    activeFilter === category.id
                      ? 'bg-white bg-opacity-20 text-white'
                      : 'bg-gray-200 text-gray-600'
                  }`}>
                    {category.count}
                  </span>
                </button>
              );
            })}
          </div>
        </div>

        {/* Activities Grid */}
        <div className="space-y-8">
          {filteredActivities.length > 0 ? (
            filteredActivities.map(activity => {
              const ActivityComponent = activity.component;
              return (
                <div key={activity.id} className="transform transition-all duration-300 hover:scale-[1.02]">
                  <ActivityComponent />
                </div>
              );
            })
          ) : (
            <div className="bg-gray-100 rounded-xl shadow-sm border border-gray-200 p-12 text-center hover:shadow-md transition-all duration-300">
              <TrendingUp className="w-16 h-16 text-gray-300 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-600 mb-2">No Activities Found</h3>
              <p className="text-gray-500">Try adjusting your search or filter criteria</p>
            </div>
          )}
        </div>
    </div>
  );
};

export default ActivitiesPage;