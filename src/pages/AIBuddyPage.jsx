import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Icons } from '../assets';
import { generateResponse } from '../lib/gemini';

const AIBuddyPage = () => {
  const [selectedJourney, setSelectedJourney] = useState('overview');
  const [chatMessages, setChatMessages] = useState([
    {
      id: 1,
      type: 'ai',
      message: "Hello! I'm your AI Health Buddy powered by Google Gemini. I'm here to provide personalized insights about your wellness journey. How can I assist you today?",
      timestamp: new Date().toLocaleTimeString()
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const [retryCount, setRetryCount] = useState(0);
  const [lastFailedMessage, setLastFailedMessage] = useState(null);
  const chatEndRef = useRef(null);
  const inputRef = useRef(null);

  const journeySteps = [
    {
      id: 'overview',
      title: 'Health Overview',
      description: 'Comprehensive view of your wellness progress',
      icon: <Icons.Home />,
      color: 'from-blue-500 to-blue-600',
      bgColor: 'from-blue-50 to-blue-100'
    },
    {
      id: 'nutrition',
      title: 'Nutrition Analysis',
      description: 'Meal patterns and nutritional insights',
      icon: <Icons.MealTracking />,
      color: 'from-green-500 to-green-600',
      bgColor: 'from-green-50 to-green-100'
    },
    {
      id: 'wellness',
      title: 'Mental Wellness',
      description: 'Mood patterns and mental health tracking',
      icon: <Icons.JoyMood />,
      color: 'from-purple-500 to-purple-600',
      bgColor: 'from-purple-50 to-purple-100'
    },
    {
      id: 'activities',
      title: 'Activity Insights',
      description: 'Physical activities and fitness achievements',
      icon: <Icons.Activities />,
      color: 'from-orange-500 to-orange-600',
      bgColor: 'from-orange-50 to-orange-100'
    },
    {
      id: 'insights',
      title: 'AI Recommendations',
      description: 'Personalized suggestions and trends',
      icon: <Icons.Insight />,
      color: 'from-indigo-500 to-indigo-600',
      bgColor: 'from-indigo-50 to-indigo-100'
    }
  ];

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatMessages, isTyping]);

  const handleSendMessage = async () => {
    if (!inputMessage.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      message: inputMessage.trim(),
      timestamp: new Date().toLocaleTimeString()
    };

    setChatMessages(prev => [...prev, userMessage]);
    const currentMessage = inputMessage.trim();
    setInputMessage('');
    setIsLoading(true);
    setIsTyping(true);

    try {
      // Create a health-focused prompt for Gemini
      const healthPrompt = `As an AI Health Buddy powered by Google Gemini, please provide helpful, accurate, and personalized health advice. 
      User's question: "${currentMessage}"
      
      Guidelines for your response:
      - Provide evidence-based health information
      - Be supportive and encouraging
      - Include actionable tips when relevant
      - Mention when professional medical advice is needed
      - Keep responses concise but informative (2-3 paragraphs max)
      - Focus on nutrition, fitness, mental wellness, or general health topics
      
      Please respond in a friendly, professional tone as a knowledgeable health companion.`;

      const aiResponse = await generateResponse(healthPrompt);
      
      // Simulate realistic typing delay
      await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));
      
      const aiMessage = {
        id: Date.now() + 1,
        type: 'ai',
        message: aiResponse,
        timestamp: new Date().toLocaleTimeString()
      };
      setChatMessages(prev => [...prev, aiMessage]);
      
    } catch (error) {
      console.error('Error generating AI response:', error);
      
      // Store the failed message for retry
      setLastFailedMessage(currentMessage);
      
      let errorMessage;
      if (error.message?.includes('API key')) {
        errorMessage = {
          id: Date.now() + 1,
          type: 'ai',
          message: "🔑 I'm having trouble accessing my AI capabilities right now due to an API configuration issue. Please contact support or try again later. In the meantime, I recommend consulting with healthcare professionals for personalized advice!",
          timestamp: new Date().toLocaleTimeString(),
          isRetryable: false
        };
      } else if (error.message?.includes('quota') || error.message?.includes('limit')) {
        errorMessage = {
          id: Date.now() + 1,
          type: 'ai',
          message: "⏳ I've reached my response limit for now, but I'll be back soon! While you wait, remember that small daily habits like drinking water, taking short walks, and practicing deep breathing can make a big difference in your health journey.",
          timestamp: new Date().toLocaleTimeString(),
          isRetryable: false
        };
      } else if (error.message?.includes('network') || error.message?.includes('fetch')) {
        errorMessage = {
          id: Date.now() + 1,
          type: 'ai',
          message: "🌐 I'm having trouble connecting to my knowledge base right now. Please check your internet connection and try again.",
          timestamp: new Date().toLocaleTimeString(),
          isRetryable: true
        };
      } else {
        errorMessage = {
          id: Date.now() + 1,
          type: 'ai',
          message: "🤖 I apologize, but I'm experiencing some technical difficulties. Would you like me to try again?",
          timestamp: new Date().toLocaleTimeString(),
          isRetryable: true
        };
      }
      
      setChatMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      setIsTyping(false);
    }
  };

  const retryLastMessage = async () => {
    if (!lastFailedMessage) return;
    
    setIsLoading(true);
    setIsTyping(true);
    setRetryCount(prev => prev + 1);

    try {
      const healthPrompt = `As an AI Health Buddy powered by Google Gemini, please provide helpful, accurate, and personalized health advice. 
      User's question: "${lastFailedMessage}"
      
      Guidelines for your response:
      - Provide evidence-based health information
      - Be supportive and encouraging
      - Include actionable tips when relevant
      - Mention when professional medical advice is needed
      - Keep responses concise but informative (2-3 paragraphs max)
      - Focus on nutrition, fitness, mental wellness, or general health topics
      
      Please respond in a friendly, professional tone as a knowledgeable health companion.`;

      const aiResponse = await generateResponse(healthPrompt);
      
      // Simulate realistic typing delay
      await new Promise(resolve => setTimeout(resolve, 1000 + Math.random() * 2000));
      
      const aiMessage = {
        id: Date.now(),
        type: 'ai',
        message: aiResponse,
        timestamp: new Date().toLocaleTimeString()
      };

      setChatMessages(prev => [...prev, aiMessage]);
      setLastFailedMessage(null);
      setRetryCount(0);
    } catch (error) {
      console.error('Retry failed:', error);
      const retryErrorMessage = {
        id: Date.now(),
        type: 'ai',
        message: `🔄 Retry attempt ${retryCount + 1} failed. ${retryCount >= 2 ? 'Please try again later or contact support if the issue persists.' : 'Would you like to try again?'}`,
        timestamp: new Date().toLocaleTimeString(),
        isRetryable: retryCount < 2
      };
      setChatMessages(prev => [...prev, retryErrorMessage]);
    } finally {
      setIsLoading(false);
      setIsTyping(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const renderJourneyContent = () => {
    const journey = journeySteps.find(step => step.id === selectedJourney);
    
    return (
      <motion.div
        key={selectedJourney}
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.4, ease: "easeOut" }}
        className={`bg-gradient-to-br ${journey.bgColor} rounded-2xl p-8 shadow-lg border border-white/50 backdrop-blur-sm`}
      >
        <div className="flex items-center mb-6">
          <div className={`w-16 h-16 bg-gradient-to-br ${journey.color} rounded-2xl flex items-center justify-center text-white mr-6 shadow-lg`}>
            <div className="text-xl">
              {journey.icon}
            </div>
          </div>
          <div>
            <h3 className="text-2xl font-bold text-gray-800 mb-1">{journey.title}</h3>
            <p className="text-gray-600 text-lg">{journey.description}</p>
          </div>
        </div>
        
        {selectedJourney === 'overview' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <motion.div 
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.1 }}
                className="bg-white/70 backdrop-blur-sm p-6 rounded-2xl shadow-lg border border-green-200/50"
              >
                <div className="flex items-center mb-4">
                  <div className="w-12 h-12 bg-gradient-to-br from-green-500 to-green-600 rounded-xl flex items-center justify-center text-white mr-4">
                    <Icons.MealTracking className="w-6 h-6" />
                  </div>
                  <div>
                    <h4 className="font-bold text-green-800 text-lg">Nutrition Progress</h4>
                    <p className="text-green-700 text-sm">Weekly goal achievement</p>
                  </div>
                </div>
                <div className="mb-3">
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-green-700 font-medium">85% Complete</span>
                    <span className="text-2xl font-bold text-green-800">85%</span>
                  </div>
                  <div className="w-full bg-green-200 rounded-full h-3">
                    <motion.div 
                      initial={{ width: 0 }}
                      animate={{ width: '85%' }}
                      transition={{ duration: 1, delay: 0.3 }}
                      className="bg-gradient-to-r from-green-500 to-green-600 h-3 rounded-full shadow-sm"
                    ></motion.div>
                  </div>
                </div>
              </motion.div>
              
              <motion.div 
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.2 }}
                className="bg-white/70 backdrop-blur-sm p-6 rounded-2xl shadow-lg border border-purple-200/50"
              >
                <div className="flex items-center mb-4">
                  <div className="w-12 h-12 bg-gradient-to-br from-purple-500 to-purple-600 rounded-xl flex items-center justify-center text-white mr-4">
                    <Icons.JoyMood className="w-6 h-6" />
                  </div>
                  <div>
                    <h4 className="font-bold text-purple-800 text-lg">Wellness Score</h4>
                    <p className="text-purple-700 text-sm">Mood trending upward</p>
                  </div>
                </div>
                <div className="mb-3">
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-purple-700 font-medium">+12% this week</span>
                    <span className="text-2xl font-bold text-purple-800">78%</span>
                  </div>
                  <div className="w-full bg-purple-200 rounded-full h-3">
                    <motion.div 
                      initial={{ width: 0 }}
                      animate={{ width: '78%' }}
                      transition={{ duration: 1, delay: 0.4 }}
                      className="bg-gradient-to-r from-purple-500 to-purple-600 h-3 rounded-full shadow-sm"
                    ></motion.div>
                  </div>
                </div>
              </motion.div>
            </div>
            
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="bg-white/80 backdrop-blur-sm p-6 rounded-2xl shadow-lg border border-indigo-200/50"
            >
              <div className="flex items-start">
                <div className="w-12 h-12 bg-gradient-to-br from-indigo-500 to-indigo-600 rounded-xl flex items-center justify-center text-white mr-4 flex-shrink-0">
                  <Icons.Sparkle className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="font-bold text-indigo-800 text-lg mb-2">AI Recommendation</h4>
                  <p className="text-indigo-700 leading-relaxed">Based on your patterns, try adding 10 minutes of morning meditation to boost your wellness score! Your energy levels peak between 9-11 AM, making this the optimal time for mindfulness practice.</p>
                </div>
              </div>
            </motion.div>
          </div>
        )}
        
        {selectedJourney === 'nutrition' && (
          <div className="space-y-4">
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center p-4 bg-green-50 rounded-xl">
                <div className="text-2xl font-bold text-green-600">1,847</div>
                <div className="text-sm text-gray-600">Avg Daily Calories</div>
              </div>
              <div className="text-center p-4 bg-gray-50 rounded-xl border border-gray-200">
                <div className="text-2xl font-bold text-gray-600">127g</div>
                <div className="text-sm text-gray-600">Protein Intake</div>
              </div>
              <div className="text-center p-4 bg-orange-50 rounded-xl">
                <div className="text-2xl font-bold text-orange-600">8.5</div>
                <div className="text-sm text-gray-600">Nutrition Score</div>
              </div>
            </div>
            <div className="bg-yellow-50 p-4 rounded-xl">
              <h4 className="font-semibold text-yellow-800 mb-2">💡 AI Insight</h4>
              <p className="text-yellow-700">Your protein intake has improved significantly! Consider adding more leafy greens to boost your micronutrient profile.</p>
            </div>
          </div>
        )}
        
        {selectedJourney === 'wellness' && (
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="text-center p-4 bg-purple-50 rounded-xl">
                <div className="text-2xl font-bold text-purple-600">7.8/10</div>
                <div className="text-sm text-gray-600">Average Mood</div>
              </div>
              <div className="text-center p-4 bg-pink-50 rounded-xl">
                <div className="text-2xl font-bold text-pink-600">23</div>
                <div className="text-sm text-gray-600">Journal Entries</div>
              </div>
            </div>
            <div className="bg-purple-50 p-4 rounded-xl">
              <h4 className="font-semibold text-purple-800 mb-2">🧠 Wellness Pattern</h4>
              <p className="text-purple-700">You tend to feel most positive on Tuesdays and Fridays. Your mood correlates strongly with physical activity levels.</p>
            </div>
          </div>
        )}
        
        {selectedJourney === 'activities' && (
          <div className="space-y-4">
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center p-4 bg-orange-50 rounded-xl">
                <div className="text-2xl font-bold text-orange-600">8,247</div>
                <div className="text-sm text-gray-600">Daily Steps</div>
              </div>
              <div className="text-center p-4 bg-red-50 rounded-xl">
                <div className="text-2xl font-bold text-red-600">4.2</div>
                <div className="text-sm text-gray-600">Workouts/Week</div>
              </div>
              <div className="text-center p-4 bg-green-50 rounded-xl">
                <div className="text-2xl font-bold text-green-600">127</div>
                <div className="text-sm text-gray-600">Active Minutes</div>
              </div>
            </div>
            <div className="bg-orange-50 p-4 rounded-xl">
              <h4 className="font-semibold text-orange-800 mb-2">🏃‍♂️ Activity Insight</h4>
              <p className="text-orange-700">Great consistency! Your activity levels are 23% higher than last month. Consider adding yoga for better recovery.</p>
            </div>
          </div>
        )}
        
        {selectedJourney === 'insights' && (
          <div className="space-y-4">
            <div className="bg-gradient-to-r from-gray-50 to-gray-100 p-6 rounded-xl border border-gray-200">
              <h4 className="font-semibold text-gray-700 mb-4">🤖 Personalized AI Recommendations</h4>
              <div className="space-y-3">
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-gray-500 rounded-full mt-2"></div>
                  <p className="text-gray-600">Your energy levels peak between 10 AM - 2 PM. Schedule important activities during this window.</p>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-gray-500 rounded-full mt-2"></div>
                  <p className="text-gray-600">Increase water intake by 15% to optimize your workout performance.</p>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-gray-500 rounded-full mt-2"></div>
                  <p className="text-gray-600">Your sleep quality improves when you avoid screens 1 hour before bedtime.</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </motion.div>
    );
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 via-blue-50/30 to-purple-50/30 py-8 px-4 lg:px-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-10"
        >
          <div className="flex items-center mb-4">
            <div className="w-16 h-16 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl flex items-center justify-center text-white mr-6 shadow-lg">
              <Icons.AIBuddy className="w-8 h-8" />
            </div>
            <div>
              <h1 className="text-4xl font-bold bg-gradient-to-r from-gray-800 to-gray-600 bg-clip-text text-transparent mb-2">
                AI Health Buddy
              </h1>
              <p className="text-gray-600 text-lg">Powered by Google Gemini • Your intelligent wellness companion</p>
            </div>
          </div>
          <div className="bg-white/60 backdrop-blur-sm rounded-2xl p-6 shadow-lg border border-white/50">
            <p className="text-gray-700 leading-relaxed text-lg">
              Get personalized insights, track your wellness journey, and receive AI-powered recommendations 
              tailored to your health goals. Ask me anything about nutrition, fitness, mental wellness, or lifestyle optimization.
            </p>
          </div>
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Journey Navigation */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="lg:col-span-1"
          >
            <div className="bg-white/70 backdrop-blur-sm rounded-2xl p-6 shadow-lg border border-white/50 sticky top-8">
              <div className="flex items-center mb-6">
                <Icons.Insight className="w-6 h-6 text-indigo-600 mr-3" />
                <h2 className="text-xl font-bold text-gray-800">Health Insights</h2>
              </div>
              <div className="space-y-3">
                {journeySteps.map((step, index) => (
                  <motion.button
                    key={step.id}
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1 }}
                    onClick={() => setSelectedJourney(step.id)}
                    className={`w-full text-left p-4 rounded-xl transition-all duration-300 group ${
                      selectedJourney === step.id
                        ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-lg transform scale-105'
                        : 'hover:bg-white/80 text-gray-700 hover:shadow-md hover:transform hover:scale-102'
                    }`}
                  >
                    <div className="flex items-center space-x-4">
                      <div className={`w-10 h-10 rounded-xl flex items-center justify-center transition-all ${
                        selectedJourney === step.id 
                          ? 'bg-white/20 text-white' 
                          : `bg-gradient-to-br ${step.color} text-white group-hover:shadow-md`
                      }`}>
                        {step.icon}
                      </div>
                      <div className="flex-1">
                        <div className="font-semibold text-sm">{step.title}</div>
                        <div className={`text-xs ${
                          selectedJourney === step.id ? 'text-white/80' : 'text-gray-500'
                        }`}>
                          {step.description}
                        </div>
                      </div>
                      {selectedJourney === step.id && (
                        <Icons.ChevronRight className="w-4 h-4 text-white/80" />
                      )}
                    </div>
                  </motion.button>
                ))}
              </div>
            </div>
          </motion.div>

          {/* Main Content */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="lg:col-span-2"
          >
            {renderJourneyContent()}
          </motion.div>
        </div>

        {/* AI Chat Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="mt-8 bg-white/70 backdrop-blur-sm rounded-2xl shadow-lg border border-white/50 h-[700px] flex flex-col overflow-hidden"
        >
          {/* Chat Header */}
          <div className="p-6 border-b border-white/30 bg-gradient-to-r from-indigo-500 to-purple-600">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-4">
                <div className="w-12 h-12 bg-white/20 backdrop-blur-sm rounded-xl flex items-center justify-center">
                  <Icons.AIBuddy className="w-6 h-6 text-white" />
                </div>
                <div>
                  <h3 className="font-bold text-white text-lg">AI Health Assistant</h3>
                  <p className="text-white/80 text-sm">Powered by Google Gemini • Always learning, always helping</p>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <div className="flex items-center space-x-1">
                  <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                  <span className="text-white/80 text-xs">Online</span>
                </div>
              </div>
            </div>
          </div>

          {/* Chat Messages */}
           <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gradient-to-b from-white/50 to-white/30">
             {chatMessages.length === 0 ? (
               <div className="text-center mt-24">
                 <motion.div
                   initial={{ scale: 0.8, opacity: 0 }}
                   animate={{ scale: 1, opacity: 1 }}
                   transition={{ duration: 0.5 }}
                   className="w-20 h-20 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl flex items-center justify-center mx-auto mb-6 shadow-lg"
                 >
                   <Icons.AIBuddy className="w-10 h-10 text-white" />
                 </motion.div>
                 <h4 className="text-xl font-bold text-gray-800 mb-3">Welcome to AI Health Buddy</h4>
                 <p className="text-gray-600 mb-6 max-w-md mx-auto leading-relaxed">
                   I'm here to help you with personalized health insights, nutrition advice, fitness guidance, 
                   and wellness recommendations. What would you like to know?
                 </p>
                 <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 max-w-lg mx-auto">
                   {[
                     "What's a healthy breakfast?",
                     "How can I improve my sleep?",
                     "Best exercises for beginners",
                     "Stress management tips"
                   ].map((suggestion, index) => (
                     <button
                       key={index}
                       onClick={() => setInputMessage(suggestion)}
                       className="p-3 bg-white/60 hover:bg-white/80 rounded-xl text-sm text-gray-700 hover:text-gray-900 transition-all border border-white/50 hover:shadow-md"
                     >
                       {suggestion}
                     </button>
                   ))}
                 </div>
               </div>
             ) : (
               chatMessages.map((message, index) => (
                 <motion.div
                   key={message.id}
                   initial={{ opacity: 0, y: 20 }}
                   animate={{ opacity: 1, y: 0 }}
                   transition={{ delay: index * 0.1 }}
                   className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
                 >
                   <div className={`max-w-[85%] ${message.type === 'user' ? 'order-2' : 'order-1'}`}>
                     <div className={`p-4 rounded-2xl shadow-sm ${
                       message.type === 'user'
                         ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white ml-4'
                         : 'bg-white/80 backdrop-blur-sm text-gray-800 mr-4 border border-white/50'
                     }`}>
                       <p className="text-sm leading-relaxed whitespace-pre-wrap">{message.message}</p>
                       <div className="flex items-center justify-between mt-2">
                         <p className={`text-xs ${
                           message.type === 'user' ? 'text-white/70' : 'text-gray-500'
                         }`}>
                           {message.timestamp}
                         </p>
                         {message.isRetryable && message.type === 'ai' && (
                           <button
                             onClick={retryLastMessage}
                             disabled={isLoading}
                             className="text-xs bg-indigo-500 hover:bg-indigo-600 disabled:bg-gray-400 text-white px-3 py-1 rounded-lg transition-colors flex items-center space-x-1"
                           >
                             <span>🔄</span>
                             <span>Retry</span>
                           </button>
                         )}
                       </div>
                     </div>
                   </div>
                   <div className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
                     message.type === 'user' 
                       ? 'bg-gradient-to-br from-blue-500 to-indigo-600 order-1' 
                       : 'bg-gradient-to-br from-indigo-500 to-purple-600 order-2'
                   }`}>
                     {message.type === 'user' ? (
                       <Icons.User className="w-4 h-4 text-white" />
                     ) : (
                       <Icons.AIBuddy className="w-4 h-4 text-white" />
                     )}
                   </div>
                 </motion.div>
               ))
             )}
             {isTyping && (
               <motion.div
                 initial={{ opacity: 0, scale: 0.8 }}
                 animate={{ opacity: 1, scale: 1 }}
                 className="flex justify-start"
               >
                 <div className="w-8 h-8 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-full flex items-center justify-center flex-shrink-0 mr-3">
                   <Icons.AIBuddy className="w-4 h-4 text-white" />
                 </div>
                 <div className="bg-white/80 backdrop-blur-sm p-4 rounded-2xl border border-white/50 shadow-sm">
                   <div className="flex space-x-1">
                     <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce"></div>
                     <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                     <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                   </div>
                 </div>
               </motion.div>
             )}
             <div ref={chatEndRef} />
           </div>

          {/* Chat Input */}
          <div className="p-6 border-t border-white/30 bg-white/40 backdrop-blur-sm">
            <div className="flex space-x-4">
              <div className="flex-1 relative">
                <input
                  ref={inputRef}
                  type="text"
                  value={inputMessage}
                  onChange={(e) => setInputMessage(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Ask me anything about your health and wellness..."
                  className="w-full p-4 pr-12 bg-white/80 backdrop-blur-sm border border-white/50 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent placeholder-gray-500 text-gray-800 shadow-sm"
                  disabled={isLoading}
                />
                <div className="absolute right-3 top-1/2 transform -translate-y-1/2">
                  <Icons.MessageCircle className="w-5 h-5 text-gray-400" />
                </div>
              </div>
              <button
                onClick={handleSendMessage}
                disabled={isLoading || !inputMessage.trim()}
                className="px-6 py-4 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-xl hover:from-indigo-600 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 shadow-lg hover:shadow-xl transform hover:scale-105 disabled:transform-none"
              >
                {isLoading ? (
                  <Icons.Loading className="w-5 h-5 animate-spin" />
                ) : (
                  <Icons.Send className="w-5 h-5" />
                )}
              </button>
            </div>
          </div>
        </motion.div>
      </div>
    </div>
  );
};

export default AIBuddyPage;