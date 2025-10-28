import React, { useState } from 'react';
import { MessageCircle, Target, TrendingUp, Brain, Heart, Zap, Calendar, Award, ChevronRight, Send, Star, AlertCircle } from 'lucide-react';
import MealTrackingNav from '../components/MealTrackingNav';

const AICoachingPage = ({ onNavClick }) => {
  const [activeTab, setActiveTab] = useState('chat');
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'ai',
      content: 'Hello! I\'m your AI nutrition coach. I\'ve been analyzing your eating patterns and I\'m excited to help you achieve your health goals. How can I assist you today?',
      timestamp: '2 min ago'
    },
    {
      id: 2,
      type: 'user',
      content: 'I want to lose 10 pounds in 3 months. Can you help me create a plan?',
      timestamp: '1 min ago'
    },
    {
      id: 3,
      type: 'ai',
      content: 'Great goal! Based on your current data, I recommend a gradual weight loss of 0.8-1 pound per week. This means reducing your daily intake by about 500 calories. I\'ll create a personalized plan focusing on high-protein, nutrient-dense foods. Would you like me to suggest specific meal adjustments?',
      timestamp: 'just now'
    }
  ]);

  const coachingGoals = [
    {
      id: 1,
      title: 'Weight Loss Journey',
      progress: 65,
      target: 'Lose 10 lbs in 3 months',
      current: 'Lost 6.5 lbs in 7 weeks',
      status: 'on-track',
      nextMilestone: '2 lbs to next goal'
    },
    {
      id: 2,
      title: 'Protein Intake',
      progress: 80,
      target: '150g protein daily',
      current: 'Averaging 120g daily',
      status: 'almost-there',
      nextMilestone: '30g more needed'
    },
    {
      id: 3,
      title: 'Meal Consistency',
      progress: 45,
      target: '3 regular meals daily',
      current: '2.1 meals average',
      status: 'needs-attention',
      nextMilestone: 'Add breakfast routine'
    }
  ];

  const aiRecommendations = [
    {
      id: 1,
      category: 'nutrition',
      title: 'Boost Morning Protein',
      description: 'Add Greek yogurt with berries to your breakfast to increase protein intake by 15g',
      impact: 'high',
      difficulty: 'easy',
      evidence: 'Your morning meals are consistently low in protein (avg 8g)'
    },
    {
      id: 2,
      category: 'timing',
      title: 'Optimize Dinner Time',
      description: 'Try eating dinner 1 hour earlier to improve digestion and sleep quality',
      impact: 'medium',
      difficulty: 'medium',
      evidence: 'Your dinner timing varies by 2.5 hours daily'
    },
    {
      id: 3,
      category: 'hydration',
      title: 'Increase Water Intake',
      description: 'Aim for 8 glasses of water daily. Set reminders every 2 hours',
      impact: 'medium',
      difficulty: 'easy',
      evidence: 'You\'re averaging 4.2 glasses per day'
    }
  ];

  const weeklyInsights = [
    {
      id: 1,
      type: 'achievement',
      title: '🎯 Goal Progress Update',
      description: 'You\'re 65% toward your weight loss goal! Keep up the great work.',
      date: 'Today',
      actionable: false
    },
    {
      id: 2,
      type: 'trend',
      title: '📈 Protein Intake Trending Up',
      description: 'Your protein intake increased 12% this week. Excellent progress!',
      date: 'Yesterday',
      actionable: false
    },
    {
      id: 3,
      type: 'suggestion',
      title: '💡 Meal Timing Opportunity',
      description: 'Your lunch timing is inconsistent. Try setting a daily reminder for 12:30 PM.',
      date: '2 days ago',
      actionable: true
    }
  ];

  const handleSendMessage = () => {
    if (message.trim()) {
      const newMessage = {
        id: messages.length + 1,
        type: 'user',
        content: message,
        timestamp: 'just now'
      };
      setMessages([...messages, newMessage]);
      setMessage('');
      
      // Simulate AI response
      setTimeout(() => {
        const aiResponse = {
          id: messages.length + 2,
          type: 'ai',
          content: 'I understand your concern. Based on your recent data, I\'d recommend focusing on portion control and increasing your vegetable intake. Would you like me to suggest specific meal modifications?',
          timestamp: 'just now'
        };
        setMessages(prev => [...prev, aiResponse]);
      }, 1000);
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'on-track':
        return 'text-green-600 bg-green-100';
      case 'almost-there':
        return 'text-yellow-600 bg-yellow-100';
      case 'needs-attention':
        return 'text-red-600 bg-red-100';
      default:
        return 'text-gray-600 bg-gray-100';
    }
  };

  const getImpactColor = (impact) => {
    switch (impact) {
      case 'high':
        return 'bg-red-100 text-red-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      case 'low':
        return 'bg-green-100 text-green-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'easy':
        return 'bg-green-100 text-green-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      case 'hard':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
        {/* Navigation */}
        <MealTrackingNav onNavClick={onNavClick} activePage="AICoaching" />
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-700 mb-2">AI Coaching</h1>
          <p className="text-gray-600">Get personalized coaching recommendations powered by AI</p>
        </div>

        {/* Tab Navigation */}
        <div className="bg-white rounded-xl shadow-lg p-2 mb-6">
          <div className="flex space-x-1">
            {[
              { id: 'chat', label: 'AI Chat', icon: <MessageCircle className="w-4 h-4" /> },
              { id: 'goals', label: 'Goals', icon: <Target className="w-4 h-4" /> },
              { id: 'recommendations', label: 'Recommendations', icon: <Brain className="w-4 h-4" /> },
              { id: 'insights', label: 'Insights', icon: <TrendingUp className="w-4 h-4" /> }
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

        {activeTab === 'chat' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Chat Interface */}
            <div className="lg:col-span-2">
              <div className="bg-white rounded-xl shadow-lg h-96 flex flex-col">
                {/* Chat Header */}
                <div className="p-4 border-b border-gray-200">
                  <div className="flex items-center gap-3">
                    <div className="w-10 h-10 bg-orange-500 rounded-full flex items-center justify-center">
                      <Brain className="w-5 h-5 text-white" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-900">AI Nutrition Coach</h3>
                      <p className="text-sm text-green-600">● Online</p>
                    </div>
                  </div>
                </div>

                {/* Chat Messages */}
                <div className="flex-1 overflow-y-auto p-4 space-y-4">
                  {messages.map((msg) => (
                    <div
                      key={msg.id}
                      className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}
                    >
                      <div
                        className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                          msg.type === 'user'
                            ? 'bg-orange-500 text-white'
                            : 'bg-gray-100 text-gray-900'
                        }`}
                      >
                        <p className="text-sm">{msg.content}</p>
                        <p className={`text-xs mt-1 ${
                          msg.type === 'user' ? 'text-orange-100' : 'text-gray-500'
                        }`}>
                          {msg.timestamp}
                        </p>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Chat Input */}
                <div className="p-4 border-t border-gray-200">
                  <div className="flex gap-2">
                    <input
                      type="text"
                      value={message}
                      onChange={(e) => setMessage(e.target.value)}
                      onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
                      placeholder="Ask me anything about nutrition..."
                      className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-orange-500 focus:border-transparent"
                    />
                    <button
                      onClick={handleSendMessage}
                      className="px-4 py-2 bg-orange-500 hover:bg-orange-600 text-white rounded-lg transition-colors"
                    >
                      <Send className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="space-y-6">
              <div className="bg-white rounded-xl shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Quick Questions</h3>
                <div className="space-y-2">
                  {[
                    'How am I doing this week?',
                    'Suggest a healthy breakfast',
                    'Am I eating enough protein?',
                    'Help me plan dinner'
                  ].map((question, index) => (
                    <button
                      key={index}
                      onClick={() => setMessage(question)}
                      className="w-full text-left p-3 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
                    >
                      <div className="flex items-center justify-between">
                        <span className="text-sm text-gray-700">{question}</span>
                        <ChevronRight className="w-4 h-4 text-gray-400" />
                      </div>
                    </button>
                  ))}
                </div>
              </div>

              <div className="bg-white rounded-xl shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Coach Stats</h3>
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Conversations</span>
                    <span className="font-bold text-gray-900">47</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Goals Achieved</span>
                    <span className="font-bold text-green-600">12</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Streak</span>
                    <span className="font-bold text-orange-600">15 days</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Satisfaction</span>
                    <div className="flex items-center gap-1">
                      <Star className="w-4 h-4 text-yellow-500 fill-current" />
                      <span className="font-bold text-gray-900">4.8</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'goals' && (
          <div className="space-y-6">
            {/* Active Goals */}
            <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
              <h3 className="text-xl font-semibold text-gray-700 mb-6">Active Goals</h3>
              <div className="space-y-6">
                {coachingGoals.map((goal) => (
                  <div key={goal.id} className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <div className="flex items-center justify-between mb-3">
                      <h4 className="font-semibold text-gray-700">{goal.title}</h4>
                      <span className="px-2 py-1 rounded-full text-xs font-medium bg-gray-200 text-gray-700">
                        {goal.status.replace('-', ' ').toUpperCase()}
                      </span>
                    </div>
                    
                    <p className="text-sm text-gray-600 mb-3">{goal.target}</p>
                    
                    <div className="mb-3">
                      <div className="flex justify-between items-center mb-1">
                        <span className="text-sm text-gray-600">Progress</span>
                        <span className="text-sm font-medium text-gray-700">{goal.progress}%</span>
                      </div>
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-gray-500 h-2 rounded-full transition-all"
                          style={{ width: `${goal.progress}%` }}
                        ></div>
                      </div>
                    </div>
                    
                    <div className="flex items-center justify-between">
                      <p className="text-sm text-gray-600">{goal.current}</p>
                      <p className="text-sm font-medium text-gray-700">{goal.nextMilestone}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Goal Suggestions */}
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h3 className="text-xl font-semibold text-gray-900 mb-6">Suggested Goals</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {[
                  {
                    title: 'Hydration Master',
                    description: 'Drink 8 glasses of water daily',
                    difficulty: 'Easy',
                    impact: 'High'
                  },
                  {
                    title: 'Vegetable Champion',
                    description: 'Include vegetables in every meal',
                    difficulty: 'Medium',
                    impact: 'High'
                  },
                  {
                    title: 'Mindful Eating',
                    description: 'Eat without distractions 5x per week',
                    difficulty: 'Hard',
                    impact: 'Medium'
                  },
                  {
                    title: 'Meal Prep Sunday',
                    description: 'Prep meals for the week ahead',
                    difficulty: 'Medium',
                    impact: 'High'
                  }
                ].map((goal, index) => (
                  <div key={index} className="p-4 border border-gray-200 rounded-lg hover:border-orange-300 cursor-pointer">
                    <h4 className="font-semibold text-gray-900 mb-2">{goal.title}</h4>
                    <p className="text-sm text-gray-600 mb-3">{goal.description}</p>
                    <div className="flex items-center gap-2">
                      <span className={`px-2 py-1 rounded text-xs font-medium ${getDifficultyColor(goal.difficulty.toLowerCase())}`}>
                        {goal.difficulty}
                      </span>
                      <span className={`px-2 py-1 rounded text-xs font-medium ${getImpactColor(goal.impact.toLowerCase())}`}>
                        {goal.impact} Impact
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'recommendations' && (
          <div className="space-y-6">
            <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
              <h3 className="text-xl font-semibold text-gray-700 mb-6">Personalized Recommendations</h3>
              <div className="space-y-6">
                {aiRecommendations.map((rec) => (
                  <div key={rec.id} className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <div className="flex items-start justify-between mb-3">
                      <h4 className="font-semibold text-gray-700">{rec.title}</h4>
                      <div className="flex items-center gap-2">
                        <span className="px-2 py-1 rounded-full text-xs font-medium bg-gray-200 text-gray-700">
                          {rec.impact.toUpperCase()}
                        </span>
                        <span className="px-2 py-1 rounded-full text-xs font-medium bg-gray-200 text-gray-700">
                          {rec.difficulty.toUpperCase()}
                        </span>
                      </div>
                    </div>
                    
                    <p className="text-gray-700 mb-3">{rec.description}</p>
                    
                    <div className="bg-gray-200 p-3 rounded-lg mb-3">
                      <p className="text-sm text-gray-600">
                        <strong>Why this matters:</strong> {rec.evidence}
                      </p>
                    </div>
                    
                    <div className="flex gap-2">
                      <button className="px-4 py-2 bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-lg text-sm font-medium transition-colors">
                        Try This
                      </button>
                      <button className="px-4 py-2 border border-gray-300 hover:bg-gray-50 rounded-lg text-sm font-medium transition-colors">
                        Learn More
                      </button>
                      <button className="px-4 py-2 border border-gray-300 hover:bg-gray-50 rounded-lg text-sm font-medium transition-colors">
                        Remind Later
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Evidence-Based Insights */}
            <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
              <h3 className="text-xl font-semibold text-gray-700 mb-6">Evidence-Based Insights</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                  <h4 className="font-semibold text-gray-700 mb-2">🧠 Pattern Recognition</h4>
                  <p className="text-sm text-gray-600 mb-3">
                    I notice you tend to eat 200+ calories more on stressful work days. Consider stress-management techniques or healthier comfort foods.
                  </p>
                  <div className="text-xs text-gray-500">
                    Based on 14 days of data correlation
                  </div>
                </div>
                
                <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                  <h4 className="font-semibold text-gray-700 mb-2">📊 Success Factors</h4>
                  <p className="text-sm text-gray-600 mb-3">
                    Your most successful days include 25g+ protein at breakfast. This correlates with 15% better food choices throughout the day.
                  </p>
                  <div className="text-xs text-gray-500">
                    89% correlation over past month
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'insights' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Weekly Insights */}
            <div className="lg:col-span-2">
              <div className="bg-gray-100 border border-gray-200 rounded-lg p-6 mb-6">
                <h3 className="text-xl font-semibold text-gray-700 mb-6">This Week's Insights</h3>
                <div className="space-y-4">
                  {weeklyInsights.map((insight) => (
                    <div key={insight.id} className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                      <div className="flex items-start gap-3">
                        <div className="text-2xl">{insight.title.split(' ')[0]}</div>
                        <div className="flex-1">
                          <h4 className="font-semibold text-gray-700 mb-1">
                            {insight.title.split(' ').slice(1).join(' ')}
                          </h4>
                          <p className="text-sm text-gray-600 mb-2">{insight.description}</p>
                          <div className="flex items-center justify-between">
                            <span className="text-xs text-gray-500">{insight.date}</span>
                            {insight.actionable && (
                              <button className="text-xs text-gray-600 hover:text-gray-700 font-medium">
                                Take Action →
                              </button>
                            )}
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Progress Trends */}
              <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
                <h3 className="text-xl font-semibold text-gray-700 mb-6">Progress Trends</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <h4 className="font-semibold text-gray-700 mb-2">🎯 Goal Achievement Rate</h4>
                    <div className="text-2xl font-bold text-gray-700 mb-1">78%</div>
                    <p className="text-sm text-gray-600">+12% from last month</p>
                  </div>
                  
                  <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <h4 className="font-semibold text-gray-700 mb-2">💬 Coach Engagement</h4>
                    <div className="text-2xl font-bold text-gray-700 mb-1">23</div>
                    <p className="text-sm text-gray-600">Conversations this month</p>
                  </div>
                  
                  <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <h4 className="font-semibold text-gray-700 mb-2">⭐ Recommendation Success</h4>
                    <div className="text-2xl font-bold text-gray-700 mb-1">85%</div>
                    <p className="text-sm text-gray-600">Of AI suggestions adopted</p>
                  </div>
                  
                  <div className="p-4 bg-gray-50 border border-gray-200 rounded-lg">
                    <h4 className="font-semibold text-gray-700 mb-2">🏆 Streak Progress</h4>
                    <div className="text-2xl font-bold text-gray-700 mb-1">15 days</div>
                    <p className="text-sm text-gray-600">Personal best: 28 days</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Quick Stats */}
            <div className="space-y-6">
              <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
                <h3 className="text-lg font-semibold text-gray-700 mb-4">Coach Performance</h3>
                <div className="space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Accuracy</span>
                    <span className="font-bold text-gray-700">92%</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Helpfulness</span>
                    <span className="font-bold text-gray-700">4.9/5</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Response Time</span>
                    <span className="font-bold text-gray-700">2.3s</span>
                  </div>
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Goal Success</span>
                    <span className="font-bold text-gray-700">78%</span>
                  </div>
                </div>
              </div>

              <div className="bg-gray-100 border border-gray-200 rounded-lg p-6">
                <h3 className="text-lg font-semibold text-gray-700 mb-4">Improvement Areas</h3>
                <div className="space-y-3">
                  <div className="flex items-center gap-3 p-3 bg-gray-50 border border-gray-200 rounded-lg">
                    <AlertCircle className="w-5 h-5 text-gray-500" />
                    <div>
                      <div className="font-medium text-gray-700">Meal Consistency</div>
                      <div className="text-sm text-gray-600">Focus area this week</div>
                    </div>
                  </div>
                  
                  <div className="flex items-center gap-3 p-3 bg-gray-50 border border-gray-200 rounded-lg">
                    <Target className="w-5 h-5 text-gray-500" />
                    <div>
                      <div className="font-medium text-gray-700">Hydration Goal</div>
                      <div className="text-sm text-gray-600">Next milestone</div>
                    </div>
                  </div>
                  
                  <div className="flex items-center gap-3 p-3 bg-gray-50 border border-gray-200 rounded-lg">
                    <Award className="w-5 h-5 text-gray-500" />
                    <div>
                      <div className="font-medium text-gray-700">30-Day Streak</div>
                      <div className="text-sm text-gray-600">13 days to go</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
  );
};

export default AICoachingPage;