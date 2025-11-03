import React, { useState, useEffect } from 'react';
import { Droplet, Brain, Zap, User, Scale, Leaf, Clock, Bell, Coffee, Award, TrendingUp, Smile } from 'lucide-react';

export default function WaterConsumptionCard() {
  const [activeTab, setActiveTab] = useState('overview');
  const [waterLevel, setWaterLevel] = useState(0);
  const [glassCount, setGlassCount] = useState(0);
  const [showCelebration, setShowCelebration] = useState(false);
  const [selectedBenefit, setSelectedBenefit] = useState(null);
  const [avatarMood, setAvatarMood] = useState('happy');

  const benefits = [
    { 
      icon: Brain, 
      title: 'Brain Function', 
      color: 'bg-blue-500', 
      description: 'Improves concentration and memory', 
      gradient: 'from-blue-400 to-blue-600',
      details: 'Your brain is 75% water. Even mild dehydration (1-2% fluid loss) can impair concentration, mood, and memory. Staying hydrated helps maintain cognitive performance, reaction time, and mental clarity throughout the day.',
      stats: '75% of brain is water'
    },
    { 
      icon: Zap, 
      title: 'Energy Boost', 
      color: 'bg-yellow-500', 
      description: 'Increases energy and reduces fatigue', 
      gradient: 'from-yellow-400 to-yellow-600',
      details: 'Dehydration causes blood volume to decrease, making your heart work harder to pump oxygen and nutrients. This leads to fatigue. Proper hydration ensures efficient oxygen delivery to muscles and organs, boosting energy levels naturally.',
      stats: '20% drop in energy when dehydrated'
    },
    { 
      icon: User, 
      title: 'Skin Health', 
      color: 'bg-pink-500', 
      description: 'Promotes healthy, glowing skin', 
      gradient: 'from-pink-400 to-pink-600',
      details: 'Water helps maintain skin elasticity, flush out toxins, and deliver essential nutrients to skin cells. It reduces the appearance of wrinkles, prevents dryness, and gives your skin a natural, healthy glow from within.',
      stats: 'Skin is 64% water'
    },
    { 
      icon: Coffee, 
      title: 'Digestion', 
      color: 'bg-orange-500', 
      description: 'Aids in proper digestion', 
      gradient: 'from-orange-400 to-orange-600',
      details: 'Water is essential for breaking down food and absorbing nutrients. It helps dissolve fats and soluble fiber, prevents constipation, and maintains healthy bowel movements. Adequate hydration supports your entire digestive system.',
      stats: 'Prevents 80% of constipation cases'
    },
    { 
      icon: Scale, 
      title: 'Weight Management', 
      color: 'bg-green-500', 
      description: 'Helps maintain healthy weight', 
      gradient: 'from-green-400 to-green-600',
      details: 'Drinking water before meals can reduce appetite and calorie intake. It boosts metabolism by up to 30% for about an hour, helps burn calories, and replaces high-calorie beverages. Water has zero calories yet increases satiety.',
      stats: 'Boosts metabolism by 30%'
    },
    { 
      icon: Leaf, 
      title: 'Detoxification', 
      color: 'bg-teal-500', 
      description: 'Flushes out toxins naturally', 
      gradient: 'from-teal-400 to-teal-600',
      details: 'Your kidneys need water to filter waste from blood and excrete it through urine. Water helps remove toxins, prevents kidney stones, supports liver function, and maintains optimal pH balance for cellular processes.',
      stats: 'Kidneys filter 200L of blood daily'
    }
  ];

  const intakeGuide = [
    { group: 'Children', age: '(4-8 yrs)', amount: '1-1.2L', glasses: 3, emoji: '👶' },
    { group: 'Women', age: '19+', amount: '2L', glasses: 8, emoji: '👩' },
    { group: 'Men', age: '19+', amount: '2L', glasses: 8, emoji: '👨' },
    { group: 'Athletes', age: '19+', amount: '2.5L', glasses: 10, emoji: '🏃' }
  ];

  const addGlass = () => {
    if (glassCount < 8) {
      const newCount = glassCount + 1;
      setGlassCount(newCount);
      setWaterLevel((newCount / 8) * 100);
      
      if (newCount === 8) {
        setShowCelebration(true);
        setAvatarMood('excited');
        setTimeout(() => {
          setShowCelebration(false);
          setAvatarMood('happy');
        }, 3000);
      } else if (newCount >= 6) {
        setAvatarMood('happy');
      } else if (newCount >= 3) {
        setAvatarMood('neutral');
      }
    }
  };

  const resetGlasses = () => {
    setGlassCount(0);
    setWaterLevel(0);
    setAvatarMood('thirsty');
  };

  useEffect(() => {
    if (glassCount === 0) {
      setAvatarMood('thirsty');
    }
  }, [glassCount]);

  const Avatar = () => {
    const expressions = {
      thirsty: { face: '😓', color: 'from-orange-400 to-red-400', message: 'I need water!' },
      neutral: { face: '😊', color: 'from-blue-300 to-blue-400', message: 'Getting better!' },
      happy: { face: '😄', color: 'from-green-300 to-green-500', message: 'Feeling great!' },
      excited: { face: '🤩', color: 'from-green-400 to-emerald-500', message: 'Perfectly hydrated!' }
    };

    const current = expressions[avatarMood];

    return (
      <div className="relative">
        <div className={`w-32 h-32 rounded-full bg-gradient-to-br ${current.color} flex items-center justify-center shadow-2xl transform transition-all duration-500 hover:scale-110 ${showCelebration ? 'animate-bounce' : ''}`}>
          <span className="text-6xl animate-pulse">{current.face}</span>
        </div>
        <div className="absolute -bottom-8 left-1/2 transform -translate-x-1/2 bg-white px-4 py-2 rounded-full shadow-lg whitespace-nowrap">
          <p className="text-sm font-bold text-gray-700">{current.message}</p>
        </div>
        {showCelebration && (
          <div className="absolute inset-0 flex items-center justify-center">
            {[...Array(6)].map((_, i) => (
              <span
                key={i}
                className="absolute text-3xl animate-ping"
                style={{
                  animationDelay: `${i * 0.2}s`,
                  transform: `rotate(${i * 60}deg) translateY(-60px)`
                }}
              >
                ⭐
              </span>
            ))}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-100 via-cyan-50 to-teal-100 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header with Avatar */}
        <div className="bg-white rounded-3xl shadow-2xl p-8 mb-6 transform hover:shadow-3xl transition-all duration-300">
          <div className="flex flex-col md:flex-row items-center justify-between gap-6">
            <div className="flex items-center gap-6">
              <div className="relative">
                <Avatar />
              </div>
              <div>
                <h1 className="text-5xl font-bold bg-gradient-to-r from-blue-600 to-cyan-600 bg-clip-text text-transparent mb-2">
                  Hydration Tracker
                </h1>
                <p className="text-gray-600 text-lg">Stay healthy, stay hydrated! 💧</p>
              </div>
            </div>
            
            {/* Water Level Indicator */}
            <div className="relative">
              <div className="w-40 h-40 rounded-full border-8 border-blue-200 overflow-hidden relative shadow-inner">
                <div 
                  className="absolute bottom-0 w-full bg-gradient-to-t from-blue-500 to-cyan-400 transition-all duration-700 ease-out flex items-end justify-center"
                  style={{ height: `${waterLevel}%` }}
                >
                  <div className="absolute inset-0 overflow-hidden">
                    <div className="absolute top-0 left-0 w-full h-4 bg-white opacity-20 animate-pulse"></div>
                  </div>
                </div>
                <div className="absolute inset-0 flex items-center justify-center z-10">
                  <div className="text-center">
                    <span className="text-4xl font-bold text-gray-700">{glassCount}</span>
                    <span className="text-xl text-gray-600">/8</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Glass Counter */}
          <div className="mt-8 flex items-center justify-center gap-4 flex-wrap">
            {[...Array(8)].map((_, i) => (
              <div
                key={i}
                className={`w-12 h-16 rounded-lg transition-all duration-500 transform hover:scale-110 ${
                  i < glassCount
                    ? 'bg-gradient-to-t from-blue-500 to-cyan-400 shadow-lg animate-pulse'
                    : 'bg-gray-200'
                }`}
                style={{ transitionDelay: `${i * 50}ms` }}
              >
                <Droplet className={`w-full h-full p-2 ${i < glassCount ? 'text-white' : 'text-gray-400'}`} />
              </div>
            ))}
          </div>

          <div className="mt-6 flex justify-center gap-4">
            <button
              onClick={addGlass}
              disabled={glassCount >= 8}
              className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white px-8 py-4 rounded-full font-bold text-lg shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
            >
              + Add Glass 💧
            </button>
            <button
              onClick={resetGlasses}
              className="bg-gradient-to-r from-gray-400 to-gray-500 text-white px-8 py-4 rounded-full font-bold text-lg shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200"
            >
              Reset 🔄
            </button>
          </div>
        </div>

        {/* Material Style Tabs */}
        <div className="bg-white rounded-3xl shadow-2xl overflow-hidden mb-6">
          <div className="flex overflow-x-auto bg-gradient-to-r from-blue-500 to-cyan-500">
            {['overview', 'intake', 'benefits', 'tips'].map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`flex-1 py-5 px-6 font-bold text-lg transition-all duration-300 relative ${
                  activeTab === tab
                    ? 'text-white'
                    : 'text-blue-100 hover:text-white'
                }`}
              >
                {tab.charAt(0).toUpperCase() + tab.slice(1)}
                {activeTab === tab && (
                  <div className="absolute bottom-0 left-0 right-0 h-1 bg-white rounded-t-full animate-pulse"></div>
                )}
              </button>
            ))}
          </div>

          <div className="p-8">
            {/* Overview Tab */}
            {activeTab === 'overview' && (
              <div className="space-y-6 animate-fadeIn">
                <div className="text-center mb-8">
                  <div className="inline-block bg-gradient-to-r from-blue-500 to-cyan-500 p-6 rounded-full mb-4 shadow-lg animate-bounce">
                    <Droplet className="w-16 h-16 text-white" />
                  </div>
                  <h2 className="text-4xl font-bold text-gray-800 mb-4">Daily Goal: 8 Glasses</h2>
                  <p className="text-xl text-gray-600">Essential for optimal health and well-being</p>
                </div>

                <div className="grid md:grid-cols-3 gap-6">
                  <div className="bg-gradient-to-br from-blue-500 to-blue-600 p-6 rounded-2xl shadow-xl text-white transform hover:scale-105 transition-all duration-300">
                    <Award className="w-12 h-12 mb-4" />
                    <h3 className="text-2xl font-bold mb-2">60%</h3>
                    <p>Your body is made of water</p>
                  </div>
                  <div className="bg-gradient-to-br from-cyan-500 to-cyan-600 p-6 rounded-2xl shadow-xl text-white transform hover:scale-105 transition-all duration-300">
                    <TrendingUp className="w-12 h-12 mb-4" />
                    <h3 className="text-2xl font-bold mb-2">Boosts</h3>
                    <p>Performance & energy levels</p>
                  </div>
                  <div className="bg-gradient-to-br from-teal-500 to-teal-600 p-6 rounded-2xl shadow-xl text-white transform hover:scale-105 transition-all duration-300">
                    <Smile className="w-12 h-12 mb-4" />
                    <h3 className="text-2xl font-bold mb-2">Improves</h3>
                    <p>Mood & brain function</p>
                  </div>
                </div>
              </div>
            )}

            {/* Intake Guide Tab */}
            {activeTab === 'intake' && (
              <div className="animate-fadeIn">
                <h2 className="text-4xl font-bold text-gray-800 mb-8 text-center">Personalized Intake Guide</h2>
                <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
                  {intakeGuide.map((item, index) => (
                    <div
                      key={index}
                      className="bg-gradient-to-br from-white to-blue-50 p-6 rounded-2xl shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all duration-300 border-2 border-blue-200"
                      style={{ animationDelay: `${index * 100}ms` }}
                    >
                      <div className="text-6xl text-center mb-4 animate-bounce">{item.emoji}</div>
                      <h3 className="text-2xl font-bold text-gray-800 text-center mb-1">{item.group}</h3>
                      <p className="text-gray-500 text-center mb-4">{item.age}</p>
                      <div className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white py-3 px-4 rounded-xl text-center shadow-lg">
                        <p className="text-3xl font-bold">{item.amount}</p>
                        <p className="text-sm">{item.glasses} glasses/day</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Benefits Tab */}
            {activeTab === 'benefits' && (
              <div className="animate-fadeIn">
                <h2 className="text-4xl font-bold text-gray-800 mb-8 text-center">Amazing Health Benefits</h2>
                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {benefits.map((benefit, index) => {
                    const Icon = benefit.icon;
                    return (
                      <div
                        key={index}
                        onClick={() => setSelectedBenefit(selectedBenefit === index ? null : index)}
                        className={`bg-gradient-to-br ${benefit.gradient} p-8 rounded-2xl shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all duration-300 cursor-pointer ${
                          selectedBenefit === index ? 'ring-4 ring-white scale-105' : ''
                        }`}
                        style={{ animationDelay: `${index * 100}ms` }}
                      >
                        <div className="bg-white bg-opacity-20 w-20 h-20 rounded-full flex items-center justify-center mb-4 mx-auto backdrop-blur">
                          <Icon className="w-10 h-10 text-white" />
                        </div>
                        <h3 className="text-2xl font-bold text-white text-center mb-2">{benefit.title}</h3>
                        <div className={`overflow-hidden transition-all duration-500 ${selectedBenefit === index ? 'max-h-20 opacity-100' : 'max-h-0 opacity-0'}`}>
                          <p className="text-white text-center text-sm mt-2">{benefit.description}</p>
                        </div>
                      </div>
                    );
                  })}
                </div>
                <p className="text-center text-gray-600 mt-6 text-lg">Click any card to learn more! 👆</p>
              </div>
            )}

            {/* Tips Tab */}
            {activeTab === 'tips' && (
              <div className="animate-fadeIn space-y-6">
                <h2 className="text-4xl font-bold text-gray-800 mb-8 text-center">Pro Hydration Tips</h2>
                {[
                  { icon: Droplet, text: 'Carry a reusable bottle everywhere', color: 'from-blue-400 to-blue-600' },
                  { icon: Coffee, text: 'Eat water-rich foods like cucumbers', color: 'from-green-400 to-green-600' },
                  { icon: Clock, text: 'Drink water every hour consistently', color: 'from-purple-400 to-purple-600' },
                  { icon: Bell, text: 'Set reminders on your phone', color: 'from-orange-400 to-orange-600' },
                  { icon: Leaf, text: 'Add natural flavors like lemon', color: 'from-teal-400 to-teal-600' }
                ].map((tip, index) => {
                  const Icon = tip.icon;
                  return (
                    <div
                      key={index}
                      className={`flex items-center gap-6 bg-gradient-to-r ${tip.color} p-6 rounded-2xl shadow-xl hover:shadow-2xl transform hover:scale-102 transition-all duration-300`}
                      style={{ animationDelay: `${index * 100}ms` }}
                    >
                      <div className="bg-white bg-opacity-20 p-4 rounded-full backdrop-blur flex-shrink-0">
                        <Icon className="w-8 h-8 text-white" />
                      </div>
                      <p className="text-xl text-white font-semibold">{tip.text}</p>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </div>
      </div>

      <style jsx>{`
        @keyframes fadeIn {
          from {
            opacity: 0;
            transform: translateY(20px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
        .animate-fadeIn {
          animation: fadeIn 0.5s ease-out;
        }
      `}</style>
    </div>
  );
}