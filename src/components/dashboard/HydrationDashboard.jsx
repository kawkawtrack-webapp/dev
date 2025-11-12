import React, { useState, useEffect } from 'react';
import { Wine, Brain, Zap, User, Leaf, Clock, TrendingUp, Save, CheckCircle, Droplets, Award, Coffee, Sparkles, Target, Activity } from 'lucide-react';

const HydrationDashboard = () => {
    const [activeTab, setActiveTab] = useState('tracker');
    const [waterLevel, setWaterLevel] = useState(0);
    const [glassCount, setGlassCount] = useState(0);
    const [isSaving, setIsSaving] = useState(false);
    const [saveSuccess, setSaveSuccess] = useState(false);
    const [saveError, setSaveError] = useState(null);
    const [showCelebration, setShowCelebration] = useState(false);
    const [selectedBenefit, setSelectedBenefit] = useState(null);
    const [avatarMood, setAvatarMood] = useState('thirsty');
    const [dailyGoal] = useState(8);
    const [streak, setStreak] = useState(0);

    const benefits = [
        { 
            icon: Brain, 
            title: 'Cognitive Boost', 
            description: 'Enhances focus and memory', 
            stat: '75% of brain is water',
            color: 'from-blue-400 to-indigo-500',
            bgColor: 'from-blue-50 to-indigo-50',
            iconColor: 'text-blue-600'
        },
        { 
            icon: Zap, 
            title: 'Energy & Vitality', 
            description: 'Reduces fatigue significantly', 
            stat: '30% metabolic boost',
            color: 'from-amber-400 to-orange-500',
            bgColor: 'from-amber-50 to-orange-50',
            iconColor: 'text-amber-600'
        },
        { 
            icon: User, 
            title: 'Radiant Skin', 
            description: 'Natural glow and elasticity', 
            stat: '64% of skin is water',
            color: 'from-pink-400 to-rose-500',
            bgColor: 'from-pink-50 to-rose-50',
            iconColor: 'text-pink-600'
        },
        { 
            icon: Coffee, 
            title: 'Digestive Health', 
            description: 'Optimal gut function', 
            stat: '80% better digestion',
            color: 'from-emerald-400 to-teal-500',
            bgColor: 'from-emerald-50 to-teal-50',
            iconColor: 'text-emerald-600'
        }
    ];

    const intakeGuide = [
        { group: 'Women', age: '19+', amount: '2.7L', glasses: 8, emoji: '🙋‍♀️', color: 'from-pink-100 to-rose-100' },
        { group: 'Men', age: '19+', amount: '3.7L', glasses: 10, emoji: '🙋‍♂️', color: 'from-blue-100 to-indigo-100' },
        { group: 'Athletes', age: 'Active', amount: '4.5L', glasses: 12, emoji: '💪', color: 'from-orange-100 to-amber-100' },
        { group: 'Pregnant', age: 'Women', amount: '3L', glasses: 9, emoji: '🤰', color: 'from-purple-100 to-violet-100' }
    ];

    const funFacts = [
        { icon: '🧠', title: 'Brain Power', fact: 'Even 2% dehydration affects memory and mood', color: 'from-violet-50 to-purple-50' },
        { icon: '💦', title: 'Daily Loss', fact: 'You lose 2.5L daily through breathing and bodily functions', color: 'from-sky-50 to-blue-50' },
        { icon: '🌊', title: 'Ocean Link', fact: 'Your body water matches ancient ocean salinity', color: 'from-cyan-50 to-teal-50' },
        { icon: '⚡', title: 'Metabolism', fact: 'Water boosts metabolic rate by 30% for an hour', color: 'from-yellow-50 to-amber-50' },
        { icon: '🎯', title: 'Performance', fact: 'Proper hydration improves physical performance by 25%', color: 'from-green-50 to-emerald-50' }
    ];

    const addGlass = () => {
        if (glassCount < dailyGoal) {
            const newCount = glassCount + 1;
            setGlassCount(newCount);
            setWaterLevel(newCount / dailyGoal * 100);
            
            if (newCount === dailyGoal) {
                setShowCelebration(true);
                setAvatarMood('excited');
                setStreak(streak + 1);
                setTimeout(() => {
                    setShowCelebration(false);
                    setAvatarMood('happy');
                }, 3000);
            } else if (newCount >= dailyGoal * 0.75) {
                setAvatarMood('happy');
            } else if (newCount >= dailyGoal * 0.4) {
                setAvatarMood('neutral');
            }
        }
    };

    const removeGlass = () => {
        if (glassCount > 0) {
            const newCount = glassCount - 1;
            setGlassCount(newCount);
            setWaterLevel(newCount / dailyGoal * 100);
            
            if (newCount < dailyGoal * 0.4) {
                setAvatarMood('thirsty');
            } else if (newCount < dailyGoal * 0.75) {
                setAvatarMood('neutral');
            }
        }
    };

    const resetGlasses = () => {
        setGlassCount(0);
        setWaterLevel(0);
        setAvatarMood('thirsty');
        setSaveSuccess(false);
        setSaveError(null);
    };

    const saveHydrationData = async () => {
        if (glassCount === 0) {
            setSaveError('Add some water intake first! 💦');
            setTimeout(() => setSaveError(null), 3000);
            return;
        }

        setIsSaving(true);
        setSaveError(null);
        setSaveSuccess(false);

        // Simulate API call
        setTimeout(() => {
            setSaveSuccess(true);
            setIsSaving(false);
            setTimeout(() => setSaveSuccess(false), 3000);
        }, 1500);
    };

    const Avatar = () => {
        const expressions = {
            thirsty: { 
                face: '🥵', 
                gradient: 'from-orange-400 via-red-400 to-pink-400', 
                message: 'Need water now!',
                shadow: 'shadow-orange-200'
            },
            neutral: { 
                face: '🙂', 
                gradient: 'from-blue-300 via-cyan-400 to-teal-400', 
                message: 'Getting better!',
                shadow: 'shadow-blue-200'
            },
            happy: { 
                face: '😊', 
                gradient: 'from-green-400 via-emerald-400 to-teal-500', 
                message: 'Feeling hydrated!',
                shadow: 'shadow-green-200'
            },
            excited: { 
                face: '🤩', 
                gradient: 'from-green-400 via-emerald-500 to-cyan-500', 
                message: 'Perfectly hydrated!',
                shadow: 'shadow-emerald-300'
            }
        };

        const current = expressions[avatarMood];

        return (
            <div className="relative group">
                <div className={`w-28 h-28 rounded-full bg-gradient-to-br ${current.gradient} flex items-center justify-center shadow-2xl ${current.shadow} transform transition-all duration-500 border-4 border-white/80 backdrop-blur-sm ${showCelebration ? 'scale-110 animate-pulse' : 'group-hover:scale-105'}`}>
                    <span className="text-5xl filter drop-shadow-lg">{current.face}</span>
                </div>
                <div className="absolute -bottom-8 left-1/2 transform -translate-x-1/2 bg-white/90 backdrop-blur-md px-4 py-1.5 rounded-full shadow-lg border border-gray-100 whitespace-nowrap">
                    <p className="text-xs font-bold bg-gradient-to-r from-gray-700 to-gray-900 bg-clip-text text-transparent">
                        {current.message}
                    </p>
                </div>
                {showCelebration && (
                    <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                        {[...Array(6)].map((_, i) => (
                            <span
                                key={i}
                                className="absolute text-2xl animate-ping opacity-75"
                                style={{
                                    animationDelay: `${i * 0.15}s`,
                                    transform: `rotate(${i * 60}deg) translateY(-40px)`,
                                    animationDuration: '1.5s'
                                }}
                            >
                                💧
                            </span>
                        ))}
                    </div>
                )}
            </div>
        );
    };

    const WaterLevelIndicator = () => (
        <div className="relative group">
            <div className="w-16 h-20 bg-white/40 backdrop-blur-sm border-2 border-blue-300/50 rounded-2xl overflow-hidden relative shadow-lg">
                <div 
                    className="absolute bottom-0 w-full bg-gradient-to-t from-blue-500 via-cyan-400 to-blue-300 transition-all duration-700 ease-out"
                    style={{ height: `${waterLevel}%` }}
                >
                    <div className="absolute inset-0 bg-white/20 animate-pulse" />
                </div>
                <div className="absolute inset-0 flex items-center justify-center">
                    <Droplets className="w-10 h-10 text-blue-400/30" />
                </div>
                <div className="absolute inset-0 bg-gradient-to-b from-white/10 to-transparent" />
            </div>
            <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 bg-gradient-to-r from-blue-600 to-cyan-600 text-white px-2.5 py-0.5 rounded-full text-xs font-bold shadow-md">
                {Math.round(waterLevel)}%
            </div>
        </div>
    );

    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-50 via-cyan-50 to-teal-50 p-4 flex items-center justify-center">
            <div 
                className="w-full max-w-2xl bg-white/80 backdrop-blur-xl rounded-3xl shadow-2xl overflow-hidden border border-white/50"
                style={{
                    boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.15), 0 0 0 1px rgba(255, 255, 255, 0.1)'
                }}
            >
                {/* Header */}
                <div className="relative bg-gradient-to-br from-blue-500 via-cyan-500 to-teal-500 p-8 overflow-hidden">
                    {/* Background Pattern */}
                    <div className="absolute inset-0 opacity-10">
                        {[...Array(20)].map((_, i) => (
                            <Droplets 
                                key={i}
                                className="absolute animate-pulse"
                                style={{
                                    left: `${Math.random() * 100}%`,
                                    top: `${Math.random() * 100}%`,
                                    transform: `scale(${Math.random() * 0.5 + 0.5})`,
                                    animationDelay: `${Math.random() * 2}s`
                                }}
                            />
                        ))}
                    </div>

                    <div className="relative z-10">
                        <div className="flex items-start justify-between mb-8">
                            <div className="flex items-center gap-6">
                                <Avatar />
                                <div className="mt-2">
                                    <h1 className="text-3xl font-bold text-white mb-1 flex items-center gap-2">
                                        Hydration Hub
                                        <Sparkles className="w-6 h-6 text-yellow-300 animate-pulse" />
                                    </h1>
                                    <p className="text-blue-100 text-sm font-medium">Track your daily water intake 💦</p>
                                    {streak > 0 && (
                                        <div className="mt-2 inline-flex items-center gap-1 bg-white/20 backdrop-blur-sm px-3 py-1 rounded-full">
                                            <Award className="w-4 h-4 text-yellow-300" />
                                            <span className="text-xs font-bold text-white">{streak} Day Streak! 🔥</span>
                                        </div>
                                    )}
                                </div>
                            </div>
                            <WaterLevelIndicator />
                        </div>

                        {/* Progress Stats */}
                        <div className="bg-white/20 backdrop-blur-md rounded-2xl p-4 border border-white/30 mb-6">
                            <div className="flex items-center justify-between mb-3">
                                <div>
                                    <p className="text-white/80 text-sm font-medium">Today's Progress</p>
                                    <p className="text-3xl font-bold text-white">
                                        {glassCount * 250} <span className="text-lg font-normal text-white/80">ml</span>
                                    </p>
                                </div>
                                <div className="text-right">
                                    <p className="text-white/80 text-sm font-medium">Goal</p>
                                    <p className="text-xl font-bold text-white">{glassCount}/{dailyGoal} glasses</p>
                                </div>
                            </div>
                            <div className="w-full bg-white/20 rounded-full h-3 overflow-hidden backdrop-blur-sm">
                                <div 
                                    className="h-3 bg-gradient-to-r from-yellow-400 via-orange-400 to-pink-400 rounded-full transition-all duration-700 ease-out relative overflow-hidden"
                                    style={{ width: `${waterLevel}%` }}
                                >
                                    <div className="absolute inset-0 bg-white/30 animate-pulse" />
                                </div>
                            </div>
                        </div>

                        {/* Glass Counter */}
                        <div className="grid grid-cols-8 gap-2 mb-6">
                            {[...Array(dailyGoal)].map((_, i) => (
                                <div
                                    key={i}
                                    className={`aspect-square rounded-xl transition-all duration-500 transform ${
                                        i < glassCount
                                            ? 'bg-gradient-to-br from-white via-blue-100 to-cyan-100 shadow-lg scale-105 border-2 border-white'
                                            : 'bg-white/30 backdrop-blur-sm border-2 border-white/40 hover:bg-white/40'
                                    }`}
                                    style={{ transitionDelay: `${i * 50}ms` }}
                                >
                                    <div className="w-full h-full flex items-center justify-center">
                                        <Wine className={`w-5 h-5 ${i < glassCount ? 'text-blue-600' : 'text-white/60'}`} />
                                    </div>
                                </div>
                            ))}
                        </div>

                        {/* Action Buttons */}
                        <div className="flex gap-2">
                            <button
                                onClick={addGlass}
                                disabled={glassCount >= dailyGoal}
                                className="flex-1 bg-white text-blue-600 px-6 py-4 rounded-xl font-bold text-sm shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-2"
                            >
                                <Wine className="w-5 h-5" />
                                Add Glass
                            </button>
                            
                            <button
                                onClick={removeGlass}
                                disabled={glassCount === 0}
                                className="bg-white/80 backdrop-blur-sm text-gray-600 px-4 py-4 rounded-xl font-bold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
                            >
                                −
                            </button>

                            <button
                                onClick={saveHydrationData}
                                disabled={glassCount === 0 || isSaving}
                                className={`flex-1 px-6 py-4 rounded-xl font-bold text-sm shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-2 ${
                                    saveSuccess 
                                        ? 'bg-gradient-to-r from-green-500 to-emerald-500 text-white' 
                                        : 'bg-gradient-to-r from-purple-500 to-indigo-500 text-white'
                                }`}
                            >
                                {isSaving ? (
                                    <>
                                        <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                                        Saving...
                                    </>
                                ) : saveSuccess ? (
                                    <>
                                        <CheckCircle className="w-5 h-5" />
                                        Saved!
                                    </>
                                ) : (
                                    <>
                                        <Save className="w-5 h-5" />
                                        Save
                                    </>
                                )}
                            </button>

                            <button
                                onClick={resetGlasses}
                                className="bg-white/80 backdrop-blur-sm text-gray-600 px-4 py-4 rounded-xl font-bold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200"
                                title="Reset"
                            >
                                🔄
                            </button>
                        </div>

                        {/* Status Messages */}
                        {(saveError || saveSuccess) && (
                            <div className={`mt-4 p-4 rounded-xl backdrop-blur-md border ${
                                saveError 
                                    ? 'bg-red-500/90 border-red-400 text-white' 
                                    : 'bg-green-500/90 border-green-400 text-white'
                            }`}>
                                <p className="text-sm font-medium text-center">
                                    {saveError ? `⚠️ ${saveError}` : '✅ Successfully saved to profile!'}
                                </p>
                            </div>
                        )}

                        {/* Water Volume Legend */}
                        <div className="text-center mt-4">
                            <div className="inline-flex items-center gap-2 bg-white/20 backdrop-blur-md px-4 py-2 rounded-full border border-white/30">
                                <Droplets className="w-4 h-4 text-white" />
                                <span className="text-sm text-white font-medium">1 glass = 250ml</span>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Tabs */}
                <div className="bg-gradient-to-r from-gray-50 to-gray-100 p-3">
                    <div className="flex gap-2 overflow-x-auto scrollbar-hide">
                        {[
                            { key: 'tracker', label: 'Dashboard', icon: Target },
                            { key: 'benefits', label: 'Benefits', icon: Sparkles },
                            { key: 'guide', label: 'Guide', icon: Activity },
                            { key: 'ai', label: 'Insights', icon: Brain },
                            { key: 'facts', label: 'Facts', icon: Leaf }
                        ].map((tab) => {
                            const Icon = tab.icon;
                            return (
                                <button
                                    key={tab.key}
                                    onClick={() => setActiveTab(tab.key)}
                                    className={`flex items-center gap-2 px-4 py-2.5 font-semibold text-sm rounded-xl transition-all duration-300 whitespace-nowrap ${
                                        activeTab === tab.key
                                            ? 'bg-gradient-to-r from-blue-500 to-cyan-500 text-white shadow-lg transform scale-105'
                                            : 'bg-white text-gray-600 hover:bg-gray-50 hover:scale-102'
                                    }`}
                                >
                                    <Icon className="w-4 h-4" />
                                    {tab.label}
                                </button>
                            );
                        })}
                    </div>
                </div>

                {/* Tab Content */}
                <div className="p-6">
                    {/* Tracker Tab */}
                    {activeTab === 'tracker' && (
                        <div className="space-y-6 animate-fadeIn">
                            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                                <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-5 rounded-2xl border border-blue-100 shadow-sm">
                                    <Award className="w-8 h-8 mb-3 text-blue-600" />
                                    <p className="text-sm text-blue-600 font-medium mb-1">Body Composition</p>
                                    <p className="text-2xl font-bold text-blue-900">60%</p>
                                    <p className="text-xs text-blue-600/80 mt-1">Water content</p>
                                </div>
                                
                                <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-5 rounded-2xl border border-green-100 shadow-sm">
                                    <TrendingUp className="w-8 h-8 mb-3 text-green-600" />
                                    <p className="text-sm text-green-600 font-medium mb-1">Performance</p>
                                    <p className="text-2xl font-bold text-green-900">{Math.round(waterLevel)}%</p>
                                    <p className="text-xs text-green-600/80 mt-1">Daily goal</p>
                                </div>

                                <div className="bg-gradient-to-br from-purple-50 to-indigo-50 p-5 rounded-2xl border border-purple-100 shadow-sm">
                                    <Activity className="w-8 h-8 mb-3 text-purple-600" />
                                    <p className="text-sm text-purple-600 font-medium mb-1">Streak</p>
                                    <p className="text-2xl font-bold text-purple-900">{streak} days</p>
                                    <p className="text-xs text-purple-600/80 mt-1">Keep it up!</p>
                                </div>
                            </div>

                            <div className="bg-gradient-to-br from-amber-50 to-orange-50 p-6 rounded-2xl border border-amber-100">
                                <div className="flex items-start gap-3">
                                    <div className="bg-amber-100 p-3 rounded-xl">
                                        <Clock className="w-6 h-6 text-amber-600" />
                                    </div>
                                    <div>
                                        <h3 className="font-bold text-amber-900 mb-2">⏰ Hydration Reminder</h3>
                                        <p className="text-sm text-amber-700">Drink water every 2 hours for optimal hydration. Set reminders to stay on track!</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    )}

                    {/* Benefits Tab */}
                    {activeTab === 'benefits' && (
                        <div className="space-y-4 animate-fadeIn">
                            <h3 className="text-xl font-bold text-gray-800 mb-4">Health Benefits</h3>
                            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                                {benefits.map((benefit, index) => {
                                    const Icon = benefit.icon;
                                    const isSelected = selectedBenefit === index;
                                    
                                    return (
                                        <div
                                            key={index}
                                            onClick={() => setSelectedBenefit(isSelected ? null : index)}
                                            className={`bg-gradient-to-br ${benefit.bgColor} border-2 p-5 rounded-2xl shadow-sm hover:shadow-lg transform hover:scale-102 transition-all duration-300 cursor-pointer ${
                                                isSelected ? 'border-blue-400 scale-102 shadow-lg' : 'border-transparent'
                                            }`}
                                        >
                                            <div className="flex items-start gap-3 mb-3">
                                                <div className="bg-white p-2.5 rounded-xl shadow-sm">
                                                    <Icon className={`w-6 h-6 ${benefit.iconColor}`} />
                                                </div>
                                                <div className="flex-1">
                                                    <h4 className="font-bold text-gray-800 mb-1">{benefit.title}</h4>
                                                    <p className="text-sm text-gray-600">{benefit.description}</p>
                                                </div>
                                            </div>
                                            <div className={`overflow-hidden transition-all duration-500 ${isSelected ? 'max-h-20 opacity-100 mb-0' : 'max-h-0 opacity-0'}`}>
                                                <div className="bg-white/50 backdrop-blur-sm px-3 py-2 rounded-lg mt-2">
                                                    <p className="text-xs font-semibold text-gray-700">📊 {benefit.stat}</p>
                                                </div>
                                            </div>
                                        </div>
                                    );
                                })}
                            </div>
                            <p className="text-center text-gray-500 text-sm mt-4">👆 Tap cards to reveal detailed statistics</p>
                        </div>
                    )}

                    {/* Guide Tab */}
                    {activeTab === 'guide' && (
                        <div className="space-y-4 animate-fadeIn">
                            <h3 className="text-xl font-bold text-gray-800 mb-4">Daily Intake Guidelines</h3>
                            <div className="space-y-3">
                                {intakeGuide.map((item, index) => (
                                    <div
                                        key={index}
                                        className={`bg-gradient-to-br ${item.color} border border-gray-200 p-5 rounded-2xl shadow-sm hover:shadow-md transition-all duration-300 hover:scale-102`}
                                    >
                                        <div className="flex items-center justify-between">
                                            <div className="flex items-center gap-4">
                                                <span className="text-4xl">{item.emoji}</span>
                                                <div>
                                                    <p className="font-bold text-gray-800 text-lg">{item.group}</p>
                                                    <p className="text-sm text-gray-600">{item.age}</p>
                                                </div>
                                            </div>
                                            <div className="text-right">
                                                <p className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-cyan-600 bg-clip-text text-transparent">
                                                    {item.amount}
                                                </p>
                                                <p className="text-sm text-gray-600">{item.glasses} glasses/day</p>
                                            </div>
                                        </div>
                                    </div>
                                ))}
                            </div>
                            
                            <div className="bg-gradient-to-r from-teal-500 to-cyan-600 p-6 rounded-2xl text-white shadow-lg">
                                <div className="flex items-start gap-3">
                                    <Leaf className="w-8 h-8 flex-shrink-0" />
                                    <div>
                                        <p className="font-bold text-lg mb-2">🌿 Pro Tips</p>
                                        <ul className="text-sm space-y-1">
                                            <li>• Start your day with a glass of water</li>
                                            <li>• Add lemon or cucumber for natural flavor</li>
                                            <li>• Drink more during exercise or hot weather</li>
                                        </ul>
                                    </div>
                                </div>
                            </div>
                        </div>
                    )}

                    {/* AI Insights Tab */}
                    {activeTab === 'ai' && (
                        <div className="space-y-4 animate-fadeIn">
                            <h3 className="text-xl font-bold text-gray-800 mb-4">Smart Hydration Insights</h3>
                            
                            <div className="bg-gradient-to-br from-indigo-50 to-purple-50 p-6 rounded-2xl border border-indigo-100 shadow-sm">
                                <div className="flex items-center gap-3 mb-4">
                                    <div className="bg-gradient-to-br from-indigo-500 to-purple-500 p-3 rounded-xl shadow-md">
                                        <Brain className="w-6 h-6 text-white" />
                                    </div>
                                    <div>
                                        <h4 className="font-bold text-indigo-900">AI Analysis</h4>
                                        <p className="text-sm text-indigo-600">Based on {glassCount} glasses today</p>
                                    </div>
                                </div>
                                
                                {glassCount === 0 && (
                                    <div className="bg-red-100 border border-red-200 p-4 rounded-xl">
                                        <p className="text-red-800 font-semibold mb-1">🚰 No hydration tracked</p>
                                        <p className="text-sm text-red-700">Start tracking your water intake to get personalized insights!</p>
                                    </div>
                                )}
                                
                                {glassCount > 0 && glassCount < dailyGoal * 0.4 && (
                                    <div className="bg-orange-100 border border-orange-200 p-4 rounded-xl">
                                        <p className="text-orange-800 font-semibold mb-1">🥵 Critical hydration level</p>
                                        <p className="text-sm text-orange-700">You're only at {Math.round(waterLevel)}% of your goal. Drink water now to boost energy and focus!</p>
                                    </div>
                                )}
                                
                                {glassCount >= dailyGoal * 0.4 && glassCount < dailyGoal * 0.75 && (
                                    <div className="bg-yellow-100 border border-yellow-200 p-4 rounded-xl">
                                        <p className="text-yellow-800 font-semibold mb-1">💪 Good progress!</p>
                                        <p className="text-sm text-yellow-700">You're at {Math.round(waterLevel)}% of your goal. Keep going - just {dailyGoal - glassCount} more glasses!</p>
                                    </div>
                                )}
                                
                                {glassCount >= dailyGoal * 0.75 && glassCount < dailyGoal && (
                                    <div className="bg-green-100 border border-green-200 p-4 rounded-xl">
                                        <p className="text-green-800 font-semibold mb-1">🌟 Excellent hydration!</p>
                                        <p className="text-sm text-green-700">You're almost there at {Math.round(waterLevel)}%! One more push to reach your goal!</p>
                                    </div>
                                )}
                                
                                {glassCount >= dailyGoal && (
                                    <div className="bg-blue-100 border border-blue-200 p-4 rounded-xl">
                                        <p className="text-blue-800 font-semibold mb-1">🏆 Goal achieved!</p>
                                        <p className="text-sm text-blue-700">Perfect hydration! Your body is functioning at optimal levels. Keep it up tomorrow!</p>
                                    </div>
                                )}
                            </div>

                            <div className="grid grid-cols-2 gap-3">
                                <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-4 rounded-xl border border-blue-100">
                                    <Clock className="w-6 h-6 text-blue-600 mb-2" />
                                    <p className="text-xs font-semibold text-blue-800 mb-1">Best Time</p>
                                    <p className="text-sm text-blue-600">Morning & Evening</p>
                                </div>
                                <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-4 rounded-xl border border-green-100">
                                    <TrendingUp className="w-6 h-6 text-green-600 mb-2" />
                                    <p className="text-xs font-semibold text-green-800 mb-1">Efficiency</p>
                                    <p className="text-sm text-green-600">{Math.round(waterLevel)}% Optimal</p>
                                </div>
                            </div>
                        </div>
                    )}

                    {/* Fun Facts Tab */}
                    {activeTab === 'facts' && (
                        <div className="space-y-4 animate-fadeIn">
                            <h3 className="text-xl font-bold text-gray-800 mb-4">Hydration Fun Facts</h3>
                            <div className="space-y-3">
                                {funFacts.map((fact, index) => (
                                    <div
                                        key={index}
                                        className={`bg-gradient-to-br ${fact.color} border border-gray-200 p-5 rounded-2xl shadow-sm hover:shadow-md transition-all duration-300 hover:scale-102`}
                                    >
                                        <div className="flex items-start gap-3">
                                            <span className="text-3xl flex-shrink-0">{fact.icon}</span>
                                            <div>
                                                <h4 className="font-bold text-gray-800 mb-1">{fact.title}</h4>
                                                <p className="text-sm text-gray-700">{fact.fact}</p>
                                            </div>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>
            </div>

            <style jsx>{`
                @keyframes fadeIn {
                    from {
                        opacity: 0;
                        transform: translateY(10px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }
                
                .animate-fadeIn {
                    animation: fadeIn 0.5s ease-out;
                }

                .scrollbar-hide::-webkit-scrollbar {
                    display: none;
                }
                
                .scrollbar-hide {
                    -ms-overflow-style: none;
                    scrollbar-width: none;
                }
            `}</style>
        </div>
    );
};

export default HydrationDashboard;