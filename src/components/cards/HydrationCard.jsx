import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Wine, Brain, Zap, User, Scale, Leaf, Clock, Bell, Coffee, Award, TrendingUp, Smile, Save, CheckCircle } from 'lucide-react';
import hydrationService from '../../services/hydrationService';

const HydrationCard = () => {
    const [activeTab, setActiveTab] = useState('tracker');
    const [waterLevel, setWaterLevel] = useState(0);
    const [glassCount, setGlassCount] = useState(0);
    const [isSaving, setIsSaving] = useState(false);
    const [saveSuccess, setSaveSuccess] = useState(false);
    const [saveError, setSaveError] = useState(null);
    const [showCelebration, setShowCelebration] = useState(false);
    const [selectedBenefit, setSelectedBenefit] = useState(null);
    const [avatarMood, setAvatarMood] = useState('thirsty');

    const benefits = [
        { 
            icon: Brain, 
            title: 'Brain Function', 
            color: 'bg-blue-500', 
            description: 'Improves concentration and memory', 
            gradient: 'from-blue-400 to-blue-600',
            stats: '75% of brain is water'
        },
        { 
            icon: Zap, 
            title: 'Energy Boost', 
            color: 'bg-yellow-500', 
            description: 'Increases energy and reduces fatigue', 
            gradient: 'from-yellow-400 to-yellow-600',
            stats: '20% drop in energy when dehydrated'
        },
        { 
            icon: User, 
            title: 'Skin Health', 
            color: 'bg-pink-500', 
            description: 'Promotes healthy, glowing skin', 
            gradient: 'from-pink-400 to-pink-600',
            stats: 'Skin is 64% water'
        },
        { 
            icon: Coffee, 
            title: 'Digestion', 
            color: 'bg-orange-500', 
            description: 'Aids in proper digestion', 
            gradient: 'from-orange-400 to-orange-600',
            stats: 'Prevents 80% of constipation cases'
        }
    ];

    const intakeGuide = [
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

    const saveHydrationData = async () => {
        if (glassCount === 0) {
            setSaveError('No hydration data to save');
            return;
        }

        setIsSaving(true);
        setSaveError(null);
        setSaveSuccess(false);

        try {
            const amountMl = glassCount * 250; // Each glass is 250ml
            await hydrationService.saveWaterIntake(amountMl);
            
            setSaveSuccess(true);
            setTimeout(() => setSaveSuccess(false), 3000); // Hide success message after 3 seconds
        } catch (error) {
            console.error('Failed to save hydration data:', error);
            setSaveError(error.message || 'Failed to save hydration data');
            setTimeout(() => setSaveError(null), 5000); // Hide error message after 5 seconds
        } finally {
            setIsSaving(false);
        }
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
                <div className={`w-32 h-32 rounded-full bg-gradient-to-br ${current.color} flex items-center justify-center shadow-xl transform transition-all duration-500 hover:scale-110 ${showCelebration ? 'animate-bounce' : ''} border-4 border-white`}>
                    <span className="text-5xl animate-pulse">{current.face}</span>
                </div>
                <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 bg-white px-2 py-1 rounded-full shadow-md whitespace-nowrap">
                    <p className="text-xs font-bold text-gray-700">{current.message}</p>
                </div>
                {showCelebration && (
                    <div className="absolute inset-0 flex items-center justify-center">
                        {[...Array(4)].map((_, i) => (
                            <span
                                key={i}
                                className="absolute text-lg animate-ping"
                                style={{
                                    animationDelay: `${i * 0.2}s`,
                                    transform: `rotate(${i * 90}deg) translateY(-30px)`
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
        <motion.div 
            className="bg-white rounded-3xl shadow-2xl overflow-hidden border border-gray-100"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            style={{
                boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(255, 255, 255, 0.05)'
            }}
        >
            {/* Header with Avatar */}
            <div className="bg-gradient-to-br from-blue-50 via-white to-cyan-50 p-6">
                <div className="flex items-center justify-between mb-6">
                    <div className="flex items-center gap-4">
                        <Avatar />
                        {/* 10px padding between avatar and glass */}
                        <div style={{ width: '10px' }}></div>
                        <div>
                            <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-cyan-600 bg-clip-text text-transparent">
                                Hydration Hub
                            </h2>
                            <p className="text-gray-500 text-sm font-medium">Stay healthy, stay hydrated! 🥤</p>
                        </div>
                    </div>
                    
                    {/* Water Level Indicator - Made bigger (50px) with no background */}
                    <div className="relative">
                        <div className="w-12 h-16 border-2 border-blue-300 rounded-lg overflow-hidden relative bg-transparent">
                            <div 
                                className="absolute bottom-0 w-full bg-gradient-to-t from-blue-500 via-blue-400 to-cyan-300 transition-all duration-700 ease-out"
                                style={{ height: `${waterLevel}%` }}
                            />
                            <div className="absolute inset-0 flex items-center justify-center z-10">
                                <Wine className="w-8 h-8 text-blue-400 opacity-30" />
                            </div>
                        </div>
                        <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 text-xs text-gray-600 font-medium">
                            {Math.round(waterLevel)}%
                        </div>
                    </div>
                </div>

                {/* Glass Counter */}
                <div className="flex items-center justify-center gap-2 mb-6">
                    {[...Array(8)].map((_, i) => (
                        <div
                            key={i}
                            className={`w-8 h-10 rounded-lg transition-all duration-500 ${
                                i < glassCount
                                    ? 'bg-gradient-to-t from-blue-500 to-cyan-400 shadow-lg'
                                    : 'bg-gray-100 border border-gray-200'
                            }`}
                            style={{ transitionDelay: `${i * 50}ms` }}
                        >
                            <Wine className={`w-full h-full p-1.5 ${i < glassCount ? 'text-white' : 'text-gray-400'}`} />
                        </div>
                    ))}
                </div>

                <div className="flex justify-center gap-2 flex-wrap">
                    <button
                        onClick={addGlass}
                        disabled={glassCount >= 8}
                        className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white px-4 py-3 rounded-2xl font-semibold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
                    >
                        + Add Glass 🥤
                    </button>
                    <button
                        onClick={saveHydrationData}
                        disabled={glassCount === 0 || isSaving}
                        className={`px-4 py-3 rounded-2xl font-semibold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center gap-2 ${
                            saveSuccess 
                                ? 'bg-gradient-to-r from-green-500 to-emerald-500 text-white' 
                                : 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white'
                        }`}
                    >
                        {isSaving ? (
                            <>
                                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                                Saving...
                            </>
                        ) : saveSuccess ? (
                            <>
                                <CheckCircle className="w-4 h-4" />
                                Saved!
                            </>
                        ) : (
                            <>
                                <Save className="w-4 h-4" />
                                Save to Profile
                            </>
                        )}
                    </button>
                    <button
                        onClick={resetGlasses}
                        className="bg-gradient-to-r from-gray-400 to-gray-500 text-white px-4 py-3 rounded-2xl font-semibold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200"
                    >
                        Reset 🔄
                    </button>
                </div>

                {/* Save Status Messages */}
                {saveError && (
                    <div className="mt-3 p-3 bg-red-100 border border-red-200 rounded-lg">
                        <p className="text-red-700 text-sm text-center font-medium">❌ {saveError}</p>
                    </div>
                )}
                
                {saveSuccess && (
                    <div className="mt-3 p-3 bg-green-100 border border-green-200 rounded-lg">
                        <p className="text-green-700 text-sm text-center font-medium">✅ Hydration data saved to your profile!</p>
                    </div>
                )}
                
                {/* Legend */}
                <div className="text-center mt-4">
                    <div className="text-sm text-gray-600 bg-blue-50 px-4 py-2 rounded-full inline-block border border-blue-100">
                        💧 1 glass = 500ml
                    </div>
                </div>
            </div>

            {/* Tabs */}
            <div className="flex bg-gradient-to-r from-blue-50 to-cyan-50 p-2 gap-1">
                {[
                    { key: 'tracker', label: 'Tracker', color: 'from-blue-100 to-blue-200', activeColor: 'from-blue-400 to-blue-500' },
                    { key: 'benefits', label: 'Benefits', color: 'from-green-100 to-green-200', activeColor: 'from-green-400 to-green-500' },
                    { key: 'guide', label: 'Guide', color: 'from-purple-100 to-purple-200', activeColor: 'from-purple-400 to-purple-500' },
                    { key: 'ai', label: 'AI Analysis', color: 'from-pink-100 to-pink-200', activeColor: 'from-pink-400 to-pink-500' },
                    { key: 'facts', label: 'Fun Facts', color: 'from-yellow-100 to-yellow-200', activeColor: 'from-yellow-400 to-yellow-500' }
                ].map((tab) => (
                    <button
                        key={tab.key}
                        onClick={() => setActiveTab(tab.key)}
                        className={`flex-1 py-2 px-3 font-semibold text-xs rounded-xl transition-all duration-300 ${
                            activeTab === tab.key
                                ? `bg-gradient-to-r ${tab.activeColor} text-white shadow-md transform scale-105`
                                : `bg-gradient-to-r ${tab.color} text-gray-600 hover:scale-102`
                        }`}
                    >
                        {tab.label}
                    </button>
                ))}
            </div>

            <div className="p-4">
                {/* Tracker Tab */}
                {activeTab === 'tracker' && (
                    <div className="space-y-4">
                        <div className="text-center">
                            <p className="text-2xl font-bold text-gray-800">{glassCount * 250} <span className="text-lg font-normal">ml</span></p>
                            <p className="text-sm text-gray-500">{glassCount} / 8 glasses</p>
                            
                            <div className="w-full bg-gray-200 rounded-full h-2 mt-2">
                                <motion.div 
                                    className="h-2 bg-gradient-to-r from-blue-500 to-cyan-400 rounded-full"
                                    initial={{ width: 0 }}
                                    animate={{ width: `${(glassCount / 8) * 100}%` }}
                                    transition={{ duration: 0.8, ease: "easeInOut" }}
                                />
                            </div>
                        </div>

                        <div className="grid grid-cols-2 gap-3 text-center">
                            <div className="bg-blue-100 p-3 rounded-lg">
                                <Award className="w-6 h-6 mx-auto mb-1 text-blue-600" />
                                <p className="text-sm font-bold text-blue-800">60%</p>
                                <p className="text-xs text-blue-600">Body is water</p>
                            </div>
                            <div className="bg-cyan-100 p-3 rounded-lg">
                                <TrendingUp className="w-6 h-6 mx-auto mb-1 text-cyan-600" />
                                <p className="text-sm font-bold text-cyan-800">Boosts</p>
                                <p className="text-xs text-cyan-600">Performance</p>
                            </div>
                        </div>
                    </div>
                )}

                {/* Benefits Tab */}
                {activeTab === 'benefits' && (
                    <div className="space-y-3">
                        <h3 className="text-lg font-bold text-gray-800 text-center mb-3">Health Benefits</h3>
                        <div className="grid grid-cols-2 gap-3">
                            {benefits.map((benefit, index) => {
                                const Icon = benefit.icon;
                                const pastelColors = [
                                    'from-blue-100 to-blue-200 border-blue-200',
                                    'from-yellow-100 to-yellow-200 border-yellow-200', 
                                    'from-pink-100 to-pink-200 border-pink-200',
                                    'from-orange-100 to-orange-200 border-orange-200'
                                ];
                                const iconColors = ['text-blue-500', 'text-yellow-500', 'text-pink-500', 'text-orange-500'];
                                const textColors = ['text-blue-700', 'text-yellow-700', 'text-pink-700', 'text-orange-700'];
                                
                                return (
                                    <div
                                        key={index}
                                        onClick={() => setSelectedBenefit(selectedBenefit === index ? null : index)}
                                        className={`bg-gradient-to-br ${pastelColors[index]} border p-3 rounded-xl shadow-sm hover:shadow-md transform hover:scale-102 transition-all duration-300 cursor-pointer ${
                                            selectedBenefit === index ? 'ring-2 ring-blue-300 scale-105 shadow-lg' : ''
                                        }`}
                                    >
                                        <div className="bg-white w-8 h-8 rounded-full flex items-center justify-center mb-2 mx-auto shadow-sm">
                                            <Icon className={`w-4 h-4 ${iconColors[index]}`} />
                                        </div>
                                        <h4 className={`text-sm font-semibold ${textColors[index]} text-center mb-1`}>{benefit.title}</h4>
                                        <div className={`overflow-hidden transition-all duration-500 ${selectedBenefit === index ? 'max-h-10 opacity-100' : 'max-h-0 opacity-0'}`}>
                                            <p className={`${textColors[index]} text-center text-xs opacity-80`}>{benefit.stats}</p>
                                        </div>
                                    </div>
                                );
                            })}
                        </div>
                        <p className="text-center text-gray-500 text-xs mt-2">💡 Tap any card to see detailed stats</p>
                    </div>
                )}

                {/* Guide Tab */}
                {activeTab === 'guide' && (
                    <div className="space-y-3">
                        <h3 className="text-lg font-bold text-gray-800 text-center mb-3">Daily Intake Guide</h3>
                        <div className="space-y-2">
                            {intakeGuide.map((item, index) => (
                                <div
                                    key={index}
                                    className="bg-white p-3 rounded-lg shadow-sm border border-blue-100 flex items-center justify-between"
                                >
                                    <div className="flex items-center gap-3">
                                        <span className="text-2xl">{item.emoji}</span>
                                        <div>
                                            <p className="font-bold text-gray-800">{item.group}</p>
                                            <p className="text-xs text-gray-500">{item.age}</p>
                                        </div>
                                    </div>
                                    <div className="text-right">
                                        <p className="font-bold text-blue-600">{item.amount}</p>
                                        <p className="text-xs text-gray-500">{item.glasses} glasses</p>
                                    </div>
                                </div>
                            ))}
                        </div>
                        
                        <div className="bg-gradient-to-r from-teal-400 to-teal-600 p-3 rounded-lg text-white text-center">
                            <Leaf className="w-6 h-6 mx-auto mb-1" />
                            <p className="text-sm font-bold">Pro Tip</p>
                            <p className="text-xs">Add lemon or cucumber for natural flavor!</p>
                        </div>
                    </div>
                )}

                {/* AI Analysis Tab */}
                {activeTab === 'ai' && (
                    <div className="space-y-3">
                        <h3 className="text-lg font-bold text-gray-800 text-center mb-3">AI Hydration Analysis</h3>
                        
                        <div className="bg-gradient-to-r from-pink-50 to-rose-50 p-4 rounded-xl border border-pink-100">
                            <div className="flex items-center gap-2 mb-2">
                                <Brain className="w-5 h-5 text-pink-600" />
                                <span className="font-semibold text-pink-800">Smart Insights</span>
                            </div>
                            <p className="text-sm text-gray-700 mb-2">
                                Based on your current intake of <strong>{glassCount} glasses</strong>:
                            </p>
                            
                            {glassCount < 3 && (
                                <div className="bg-red-100 p-2 rounded-lg">
                                    <p className="text-xs text-red-700">⚠️ <strong>Low hydration detected!</strong> Your body needs more water to function optimally.</p>
                                </div>
                            )}
                            
                            {glassCount >= 3 && glassCount < 6 && (
                                <div className="bg-yellow-100 p-2 rounded-lg">
                                    <p className="text-xs text-yellow-700">📈 <strong>Good progress!</strong> You're on track, but aim for 2-3 more glasses today.</p>
                                </div>
                            )}
                            
                            {glassCount >= 6 && glassCount < 8 && (
                                <div className="bg-green-100 p-2 rounded-lg">
                                    <p className="text-xs text-green-700">✅ <strong>Excellent hydration!</strong> You're almost at your daily goal. Keep it up!</p>
                                </div>
                            )}
                            
                            {glassCount >= 8 && (
                                <div className="bg-blue-100 p-2 rounded-lg">
                                    <p className="text-xs text-blue-700">🎉 <strong>Perfect hydration!</strong> You've reached your daily goal. Your body thanks you!</p>
                                </div>
                            )}
                        </div>

                        <div className="grid grid-cols-2 gap-2">
                            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-3 rounded-lg border border-blue-100">
                                <Clock className="w-4 h-4 text-blue-600 mb-1" />
                                <p className="text-xs font-semibold text-blue-800">Optimal Time</p>
                                <p className="text-xs text-blue-600">Morning & Evening</p>
                            </div>
                            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-3 rounded-lg border border-green-100">
                                <TrendingUp className="w-4 h-4 text-green-600 mb-1" />
                                <p className="text-xs font-semibold text-green-800">Performance</p>
                                <p className="text-xs text-green-600">{Math.round((glassCount/8) * 100)}% Efficiency</p>
                            </div>
                        </div>
                    </div>
                )}

                {/* Fun Facts Tab */}
                {activeTab === 'facts' && (
                    <div className="space-y-3">
                        <h3 className="text-lg font-bold text-gray-800 text-center mb-3">Hydration Fun Facts</h3>
                        
                        <div className="space-y-2">
                            <div className="bg-gradient-to-r from-yellow-50 to-orange-50 p-3 rounded-lg border border-yellow-100">
                                <div className="flex items-start gap-2">
                                    <span className="text-lg">🧠</span>
                                    <div>
                                        <p className="text-sm font-semibold text-yellow-800">Brain Power</p>
                                        <p className="text-xs text-yellow-700">Your brain is 73% water! Even 2% dehydration can affect memory and mood.</p>
                                    </div>
                                </div>
                            </div>

                            <div className="bg-gradient-to-r from-blue-50 to-indigo-50 p-3 rounded-lg border border-blue-100">
                                <div className="flex items-start gap-2">
                                    <span className="text-lg">💧</span>
                                    <div>
                                        <p className="text-sm font-semibold text-blue-800">Daily Loss</p>
                                        <p className="text-xs text-blue-700">You lose about 2.5 liters of water daily through breathing, sweating, and other bodily functions.</p>
                                    </div>
                                </div>
                            </div>

                            <div className="bg-gradient-to-r from-green-50 to-teal-50 p-3 rounded-lg border border-green-100">
                                <div className="flex items-start gap-2">
                                    <span className="text-lg">🌊</span>
                                    <div>
                                        <p className="text-sm font-semibold text-green-800">Ocean Connection</p>
                                        <p className="text-xs text-green-700">The water in your body has the same salt concentration as ancient oceans!</p>
                                    </div>
                                </div>
                            </div>

                            <div className="bg-gradient-to-r from-purple-50 to-pink-50 p-3 rounded-lg border border-purple-100">
                                <div className="flex items-start gap-2">
                                    <span className="text-lg">⚡</span>
                                    <div>
                                        <p className="text-sm font-semibold text-purple-800">Energy Boost</p>
                                        <p className="text-xs text-purple-700">Drinking water can increase your metabolic rate by up to 30% for about an hour!</p>
                                    </div>
                                </div>
                            </div>

                            <div className="bg-gradient-to-r from-rose-50 to-red-50 p-3 rounded-lg border border-rose-100">
                                <div className="flex items-start gap-2">
                                    <span className="text-lg">❄️</span>
                                    <div>
                                        <p className="text-sm font-semibold text-rose-800">Cool Fact</p>
                                        <p className="text-xs text-rose-700">Hot water freezes faster than cold water - it's called the Mpemba effect!</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                )}
            </div>
        </motion.div>
    );
};

export default HydrationCard;