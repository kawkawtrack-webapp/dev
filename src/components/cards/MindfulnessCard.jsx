import React, { useState } from 'react';
import { Heart, Waves, Gift, Mountain, Brain, Wind, Sun, Eye, Play, Pause, Clock, Target, TrendingUp, Award } from 'lucide-react';

const MindfulnessCard = () => {
  const [activeTab, setActiveTab] = useState('sessions');
  const [currentSession, setCurrentSession] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [sessionTime, setSessionTime] = useState(0);
  const [selectedCategory, setSelectedCategory] = useState('all');

  // Meditation sessions data
  const sessions = {
    breathing: [
      { id: 1, name: '4-7-8 Breathing', duration: 5, difficulty: 'Beginner', icon: Wind, color: 'blue' },
      { id: 2, name: 'Box Breathing', duration: 8, difficulty: 'Intermediate', icon: Wind, color: 'blue' },
      { id: 3, name: 'Alternate Nostril', duration: 12, difficulty: 'Advanced', icon: Wind, color: 'blue' }
    ],
    meditation: [
      { id: 4, name: 'Body Scan', duration: 15, difficulty: 'Beginner', icon: Waves, color: 'purple' },
      { id: 5, name: 'Loving Kindness', duration: 10, difficulty: 'Intermediate', icon: Heart, color: 'green' },
      { id: 6, name: 'Visualization Journey', duration: 18, difficulty: 'Advanced', icon: Eye, color: 'indigo' }
    ],
    mindfulness: [
      { id: 7, name: 'Mindful Walking', duration: 12, difficulty: 'Beginner', icon: Sun, color: 'yellow' },
      { id: 8, name: 'Gratitude Practice', duration: 8, difficulty: 'Beginner', icon: Gift, color: 'rose' },
      { id: 9, name: 'Present Moment', duration: 20, difficulty: 'Intermediate', icon: Mountain, color: 'emerald' }
    ]
  };

  const allSessions = [...sessions.breathing, ...sessions.meditation, ...sessions.mindfulness];

  const stats = {
    totalSessions: 24,
    totalMinutes: 180,
    currentStreak: 7,
    weeklyGoal: 5
  };

  const getFilteredSessions = () => {
    if (selectedCategory === 'all') return allSessions;
    return sessions[selectedCategory] || [];
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'Beginner': return 'bg-green-100 text-green-800';
      case 'Intermediate': return 'bg-yellow-100 text-yellow-800';
      case 'Advanced': return 'bg-red-100 text-red-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 hover:shadow-xl transition-all duration-300">
        <div className="flex items-center gap-3 mb-4">
          <Brain className="w-6 h-6 text-purple-500" />
          <h2 className="text-xl font-bold text-gray-700">Mindfulness & Meditation</h2>
        </div>
        <p className="text-gray-600">Guided meditation and mindfulness exercises for mental wellness</p>
      </div>

      {/* Tab Navigation */}
      <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 hover:shadow-xl transition-all duration-300">
        <div className="flex space-x-1 bg-gray-100 rounded-lg p-1 mb-6">
          {[
            { id: 'sessions', label: 'Sessions', icon: Play },
            { id: 'progress', label: 'Progress', icon: TrendingUp },
            { id: 'achievements', label: 'Achievements', icon: Award }
          ].map(tab => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex-1 flex items-center justify-center gap-2 py-2 px-4 rounded-md font-medium transition-all ${
                  activeTab === tab.id
                    ? 'bg-white text-purple-600 shadow-sm'
                    : 'text-gray-600 hover:text-gray-800'
                }`}
              >
                <Icon className="w-4 h-4" />
                {tab.label}
              </button>
            );
          })}
        </div>

        {/* Sessions Tab */}
        {activeTab === 'sessions' && (
          <div className="space-y-6">
            {/* Current Session Player */}
            {currentSession && (
              <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-6 hover:shadow-xl transition-all duration-300">
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center gap-3">
                    <div className={`p-3 bg-purple-100 rounded-lg shadow-sm`}>
                      <currentSession.icon className={`w-6 h-6 text-purple-500`} />
                    </div>
                    <div>
                      <h3 className="font-bold text-gray-700">{currentSession.name}</h3>
                      <p className="text-sm text-gray-600">{currentSession.duration} minutes</p>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-2xl font-bold text-gray-700">{formatTime(sessionTime)}</div>
                    <div className="text-sm text-gray-600">
                      / {formatTime(currentSession.duration * 60)}
                    </div>
                  </div>
                </div>
                
                <div className="w-full bg-gray-200 rounded-full h-2 mb-4 shadow-inner">
                  <div
                    className="bg-purple-500 h-2 rounded-full transition-all duration-300 shadow-sm"
                    style={{ width: `${(sessionTime / (currentSession.duration * 60)) * 100}%` }}
                  />
                </div>
                
                <div className="flex justify-center gap-4">
                  <button
                    onClick={() => setIsPlaying(!isPlaying)}
                    className="flex items-center gap-2 btn btn--pastel-purple px-6 py-3 font-medium"
                  >
                    {isPlaying ? <Pause className="w-5 h-5" /> : <Play className="w-5 h-5" />}
                    {isPlaying ? 'Pause' : 'Play'}
                  </button>
                  <button
                    onClick={() => setCurrentSession(null)}
                    className="px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-100 transition-colors shadow-sm"
                  >
                    Stop
                  </button>
                </div>
              </div>
            )}

            {/* Category Filter */}
            <div className="flex space-x-2">
              {['all', 'breathing', 'meditation', 'mindfulness'].map(category => (
                <button
                  key={category}
                  onClick={() => setSelectedCategory(category)}
                  className={`px-4 py-2 rounded-lg font-medium capitalize transition-all ${
                    selectedCategory === category
                      ? 'btn btn--pastel-purple'
                      : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                  }`}
                >
                  {category}
                </button>
              ))}
            </div>

            {/* Session Grid */}
            <div className="grid gap-4">
              {getFilteredSessions().map(session => {
                const Icon = session.icon;
                return (
                  <div key={session.id} className="bg-gray-50 rounded-xl shadow-md border border-gray-200 p-4 hover:shadow-lg transition-all duration-300">
                    <div className="flex items-center justify-between mb-3">
                      <div className="flex items-center gap-3">
                        <div className={`p-2 bg-purple-100 rounded-lg shadow-sm`}>
                          <Icon className={`w-5 h-5 text-purple-500`} />
                        </div>
                        <div>
                          <h4 className="font-bold text-gray-700">{session.name}</h4>
                          <div className="flex items-center gap-2 text-sm text-gray-600">
                            <Clock className="w-4 h-4" />
                            {session.duration} minutes
                          </div>
                        </div>
                      </div>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium ${getDifficultyColor(session.difficulty)} shadow-sm`}>
                        {session.difficulty}
                      </span>
                    </div>
                    
                    <button
                      onClick={() => setCurrentSession(session)}
                      className="w-full btn btn--pastel-purple py-2 font-medium"
                    >
                      Start Session
                    </button>
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Progress Tab */}
        {activeTab === 'progress' && (
          <div className="space-y-6">
            {/* Weekly Stats */}
            <div>
              <h3 className="font-bold text-gray-700 mb-4">This Week's Progress</h3>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="text-center p-4 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                  <div className="text-2xl font-bold text-purple-600">{stats.totalSessions}</div>
                  <div className="text-sm text-gray-600">Total Sessions</div>
                </div>
                <div className="text-center p-4 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                  <div className="text-2xl font-bold text-blue-600">{stats.totalMinutes}</div>
                  <div className="text-sm text-gray-600">Minutes Meditated</div>
                </div>
                <div className="text-center p-4 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                  <div className="text-2xl font-bold text-green-600">{stats.currentStreak}</div>
                  <div className="text-sm text-gray-600">Day Streak</div>
                </div>
                <div className="text-center p-4 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                  <div className="text-2xl font-bold text-yellow-600">{stats.weeklyGoal}/7</div>
                  <div className="text-sm text-gray-600">Weekly Goal</div>
                </div>
              </div>
            </div>

            {/* Weekly Goal Progress */}
            <div className="border-t border-gray-200 pt-6">
              <h3 className="font-bold text-gray-700 mb-4">Weekly Goal Progress</h3>
              <div className="space-y-2">
                <div className="flex justify-between text-sm text-gray-600">
                  <span>Sessions completed this week</span>
                  <span>{stats.weeklyGoal}/7</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-3 shadow-inner">
                  <div
                    className="bg-purple-500 h-3 rounded-full transition-all duration-300 shadow-sm"
                    style={{ width: `${(stats.weeklyGoal / 7) * 100}%` }}
                  />
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Achievements Tab */}
        {activeTab === 'achievements' && (
          <div className="space-y-6">
            <h3 className="font-bold text-gray-700">Recent Achievements</h3>
            <div className="space-y-3">
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                <Award className="w-6 h-6 text-purple-500" />
                <div>
                  <div className="font-medium text-gray-700">Meditation Master</div>
                  <div className="text-sm text-gray-600">Completed 7 days in a row</div>
                </div>
              </div>
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                <Award className="w-6 h-6 text-blue-500" />
                <div>
                  <div className="font-medium text-gray-700">Mindful Moments</div>
                  <div className="text-sm text-gray-600">Practiced 100 minutes this week</div>
                </div>
              </div>
              <div className="flex items-center gap-3 p-3 bg-gray-100 rounded-lg shadow-sm border border-gray-200">
                <Award className="w-6 h-6 text-green-500" />
                <div>
                  <div className="font-medium text-gray-700">Breathing Expert</div>
                  <div className="text-sm text-gray-600">Mastered all breathing techniques</div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default MindfulnessCard;