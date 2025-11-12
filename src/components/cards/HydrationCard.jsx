
import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Brain, Zap, User, Leaf, Clock, TrendingUp, Save, CheckCircle, Droplets, Award, Activity, Sparkles } from 'lucide-react';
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
    const [streak, setStreak] = useState(0);
    const [dailyGoal] = useState(8);

    const benefits = [
        { 
            icon: Brain, 
            title: 'Cognitive Boost', 
            description: 'Enhances focus and memory', 
            stat: '75% of brain is water',
            bgColor: 'from-blue-50 to-indigo-50',
            iconColor: 'text-blue-500'
        },
        { 
            icon: Zap, 
            title: 'Energy & Vitality', 
            description: 'Reduces fatigue significantly', 
            stat: '30% metabolic boost',
            bgColor: 'from-amber-50 to-orange-50',
            iconColor: 'text-amber-500'
        },
        { 
            icon: User, 
            title: 'Radiant Skin', 
            description: 'Natural glow and elasticity', 
            stat: '64% of skin is water',
            bgColor: 'from-pink-50 to-rose-50',
            iconColor: 'text-pink-500'
        },
        { 
            icon: Activity, 
            title: 'Digestive Health', 
            description: 'Optimal gut function', 
            stat: '80% better digestion',
            bgColor: 'from-emerald-50 to-teal-50',
            iconColor: 'text-emerald-500'
        }
    ];

    const intakeGuide = [
        { group: 'Women', age: '19+', amount: '2.7L', glasses: 8, emoji: '🙋‍♀️', color: 'from-pink-50 to-rose-50' },
        { group: 'Men', age: '19+', amount: '3.7L', glasses: 10, emoji: '🙋‍♂️', color: 'from-blue-50 to-indigo-50' },
        { group: 'Athletes', age: 'Active', amount: '4.5L', glasses: 12, emoji: '💪', color: 'from-orange-50 to-amber-50' },
        { group: 'Pregnant', age: 'Women', amount: '3L', glasses: 9, emoji: '🤰', color: 'from-purple-50 to-violet-50' }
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

        try {
            const amountMl = glassCount * 250;
            await hydrationService.saveWaterIntake(amountMl);
            
            setSaveSuccess(true);
            setTimeout(() => setSaveSuccess(false), 3000);
        } catch (error) {
            console.error('Failed to save hydration data:', error);
            setSaveError(error.message || 'Failed to save hydration data');
            setTimeout(() => setSaveError(null), 5000);
        } finally {
            setIsSaving(false);
        }
    };

    const Avatar = () => {
        const expressions = {
            thirsty: { 
                face: '🥵', 
                gradient: 'from-orange-300 via-red-300 to-pink-300', 
                message: 'Need water now!',
                shadow: 'shadow-orange-200'
            },
            neutral: { 
                face: '🙂', 
                gradient: 'from-blue-200 via-cyan-200 to-teal-200', 
                message: 'Getting better!',
                shadow: 'shadow-blue-200'
            },
            happy: { 
                face: '😊', 
                gradient: 'from-green-200 via-emerald-200 to-teal-300', 
                message: 'Feeling hydrated!',
                shadow: 'shadow-green-200'
            },
            excited: { 
                face: '🤩', 
                gradient: 'from-green-200 via-emerald-300 to-cyan-300', 
                message: 'Perfectly hydrated!',
                shadow: 'shadow-emerald-200'
            }
        };

        const current = expressions[avatarMood];

        return (
            <div className="relative group">
                <div className={`w-20 h-20 rounded-full bg-gradient-to-br ${current.gradient} flex items-center justify-center shadow-lg ${current.shadow} transform transition-all duration-500 border-4 border-white/80 backdrop-blur-sm ${showCelebration ? 'scale-110 animate-pulse' : 'group-hover:scale-105'}`}>
                    <span className="text-4xl filter drop-shadow-lg">{current.face}</span>
                </div>
                <div className="absolute -bottom-6 left-1/2 transform -translate-x-1/2 bg-white/90 backdrop-blur-md px-3 py-1 rounded-full shadow-lg border border-gray-100 whitespace-nowrap">
                    <p className="text-xs font-bold bg-gradient-to-r from-gray-700 to-gray-900 bg-clip-text text-transparent">
                        {current.message}
                    </p>
                </div>
                {showCelebration && (
                    <div className="absolute inset-0 flex items-center justify-center pointer-events-none">
                        {[...Array(6)].map((_, i) => (
                            <span
                                key={i}
                                className="absolute text-xl animate-ping opacity-75"
                                style={{
                                    animationDelay: `${i * 0.15}s`,
                                    transform: `rotate(${i * 60}deg) translateY(-30px)`,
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
            <div className="w-12 h-16 bg-white/40 backdrop-blur-sm border-2 border-blue-200/50 rounded-xl overflow-hidden relative shadow-md">
                <div 
                    className="absolute bottom-0 w-full bg-gradient-to-t from-blue-300 via-cyan-200 to-blue-100 transition-all duration-700 ease-out"
                    style={{ height: `${waterLevel}%` }}
                >
                    <div className="absolute inset-0 bg-white/20 animate-pulse" />
                </div>
                <div className="absolute inset-0 flex items-center justify-center">
                    <Droplets className="w-8 h-8 text-blue-300/30" />
                </div>
                <div className="absolute inset-0 bg-gradient-to-b from-white/10 to-transparent" />
            </div>
            <div className="absolute -bottom-5 left-1/2 transform -translate-x-1/2 bg-gradient-to-r from-blue-400 to-cyan-400 text-white px-2 py-0.5 rounded-full text-xs font-bold shadow-md">
                {Math.round(waterLevel)}%
            </div>
        </div>
    );

    // Bottle SVG component
    const BottleIcon = ({ filled, className }) => (
        <svg 
            className={className} 
            width="24" 
            height="24" 
            viewBox="0 0 24 24" 
            fill="none" 
            xmlns="http://www.w3.org/2000/svg"
        >
            <path 
                d="M12 2C10.8954 2 10 2.89543 10 4V6C10 6.20914 11.7909 8 14 8C16.2091 8 18 6.20914 18 4V4C18 2.89543 17.1046 2 16 2H12Z" 
                stroke={filled ? "currentColor" : "none"} 
                strokeWidth="1.5" 
                strokeLinecap="round" 
                strokeLinejoin="round"
            />
            <path 
                d="M10 4V6C10 6.20914 11.7909 8 14 8C16.2091 8 18 6.20914 18 4" 
                fill={filled ? "currentColor" : "none"}
            />
            <path 
                d="M12 10C11.4477 10 11 10.4477 11 11V13C11 13.2091 11.7909 15 10 15C8.20914 15 7 13.2091 7 11V11C7 10.4477 6.55228 10 6 10H12Z" 
                fill={filled ? "currentColor" : "none"}
            />
            <path 
                d="M12 15C11.4477 15 11 15.4477 11 16V18C11 18.2091 11.7909 20 10 20C8.20914 20 7 18.2091 7 16V16C7 15.4477 6.55228 15 6 15H12Z" 
                fill={filled ? "currentColor" : "none"}
            />
            <path 
                d="M12 20C11.4477 20 11 20.4477 11 21V22C11 22.1046 11.8954 23 13 23H14C15.2091 23 17 21.2091 17 19V21C17 20.4477 16.5523 21 16 21H12Z" 
                fill={filled ? "currentColor" : "none"}
            />
        </svg>
    );

    return (
        <motion.div 
            className="bg-white/90 backdrop-blur-xl rounded-2xl shadow-xl overflow-hidden border border-white/50"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            style={{
                boxShadow: '0 20px 40px -12px rgba(0, 0, 0, 0.1), 0 0 0 1px rgba(255, 255, 255, 0.1)'
            }}
        >
            {/* Header with Pastel Theme */}
            <div className="relative bg-gradient-to-br from-blue-100 via-cyan-50 to-teal-50 p-6 overflow-hidden">
                {/* Background Pattern */}
                <div className="absolute inset-0 opacity-10">
                    {[...Array(10)].map((_, i) => (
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
                    <div className="flex items-start justify-between mb-6">
                        <div className="flex items-center gap-6">
                            <Avatar />
                            <div className="mt-1">
                                <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-500 to-cyan-500 bg-clip-text text-transparent flex items-center gap-2">
                                    Hydration Hub
                                    <Sparkles className="w-5 h-5 text-yellow-400 animate-pulse" />
                                </h2>
                                <p className="text-blue-100 text-sm font-medium">Track your daily water intake 💦</p>
                                {streak > 0 && (
                                    <div className="mt-2 inline-flex items-center gap-2 bg-white/30 backdrop-blur-sm px-3 py-1 rounded-full">
                                        <Award className="w-4 h-4 text-yellow-400" />
                                        <span className="text-sm font-bold text-blue-700">{streak} Day Streak! 🔥</span>
                                    </div>
                                )}
                            </div>
                        </div>
                        <WaterLevelIndicator />
                    </div>

                    {/* Progress Stats */}
                    <div className="bg-white/30 backdrop-blur-md rounded-xl p-4 border border-white/40 mb-6">
                        <div className="flex items-center justify-between mb-3">
                            <div>
                                <p className="text-blue-100/80 text-sm font-medium">Today's Progress</p>
                                <p className="text-xl font-bold text-blue-700">
                                    {glassCount * 250} <span className="text-base font-normal text-blue-600">ml</span>
                                </p>
                            </div>
                            <div className="text-right">
                                <p className="text-blue-100/80 text-sm font-medium">Goal</p>
                                <p className="text-base font-bold text-blue-700">{glassCount}/{dailyGoal} glasses</p>
                            </div>
                        </div>
                        <div className="w-full bg-white/20 rounded-full h-3 overflow-hidden backdrop-blur-sm">
                            <div 
                                className="h-3 bg-gradient-to-r from-yellow-300 via-orange-300 to-pink-300 rounded-full transition-all duration-700 ease-out relative overflow-hidden"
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
                                        ? 'bg-gradient-to-br from-white via-blue-50 to-cyan-50 shadow-lg scale-105 border border-white'
                                        : 'bg-white/30 backdrop-blur-sm border border-white/40 hover:bg-white/40'
                                }`}
                                style={{ transitionDelay: `${i * 50}ms` }}
                            >
                                <div className="w-full h-full flex items-center justify-center">
                                    <BottleIcon 
                                        filled={i < glassCount} 
                                        className={`w-6 h-6 ${i < glassCount ? 'text-blue-500' : 'text-white/60'}`} 
                                    />
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* Action Buttons */}
                    <div className="flex gap-3">
                        <button
                            onClick={addGlass}
                            disabled={glassCount >= dailyGoal}
                            className="flex-1 bg-white text-blue-500 px-4 py-3 rounded-xl font-bold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-2"
                        >
                            <BottleIcon filled={false} className="w-5 h-5" />
                            Add Glass
                        </button>
                        
                        <button
                            onClick={removeGlass}
                            disabled={glassCount === 0}
                            className="bg-white/80 backdrop-blur-sm text-gray-500 px-3 py-3 rounded-xl font-bold text-sm shadow-md hover:shadow-lg transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            −
                        </button>

                        <button
                            onClick={saveHydrationData}
                            disabled={glassCount === 0 || isSaving}
                            className={`flex-1 px-4 py-3 rounded-xl font-bold text-sm shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-2 ${
                                saveSuccess 
                                    ? 'bg-gradient-to-r from-green-300 to-emerald-300 text-white' 
                                    : 'bg-gradient-to-r from-purple-300 to-indigo-300 text-white'
                            }`}
                        >
                            {isSaving ? (
                                <>
                                    <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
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
                                    Save
                                </>
                            )}
                        </button>

                        <button
                            onClick={resetGlasses}
                            className="bg-white/80 backdrop-blur-sm text-gray-500 px-3 py-3 rounded-xl font-bold text-sm shadow-md hover:shadow-lg transform hover:scale-105 transition-all duration-200"
                            title="Reset"
                        >
                            🔄
                        </button>
                    </div>

                    {/* Status Messages */}
                    {(saveError || saveSuccess) && (
                        <div className={`mt-4 p-3 rounded-xl backdrop-blur-md border ${
                            saveError 
                                ? 'bg-red-300/90 border-red-200 text-white' 
                                : 'bg-green-300/90 border-green-200 text-white'
                        }`}>
                            <p className="text-sm font-medium text-center">
                                {saveError ? `⚠️ ${saveError}` : '✅ Successfully saved to profile!'}
                            </p>
                        </div>
                    )}

                    {/* Water Volume Legend */}
                    <div className="text-center mt-4">
                        <div className="inline-flex items-center gap-2 bg-white/20 backdrop-blur-md px-4 py-2 rounded-full border border-white/30">
                            <BottleIcon filled={true} className="w-4 h-4 text-blue-500" />
                            <span className="text-sm text-blue-600 font-medium">1 glass = 250ml</span>
                        </div>
                    </div>
                </div>
            </div>

            {/* Tabs */}
            <div className="bg-gradient-to-r from-gray-50 to-gray-100 p-3">
                <div className="flex gap-2 overflow-x-auto scrollbar-hide">
                    {[
                        { key: 'tracker', label: 'Dashboard', icon: TrendingUp },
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
                                className={`flex items-center gap-2 px-3 py-2 font-semibold text-sm rounded-xl transition-all duration-300 whitespace-nowrap ${
                                    activeTab === tab.key
                                        ? 'bg-gradient-to-r from-blue-300 to-cyan-300 text-white shadow-md transform scale-105'
                                        : 'bg-white text-gray-500 hover:bg-gray-50 hover:scale-102'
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
            <div className="p-4">
                {/* Tracker Tab */}
                {activeTab === 'tracker' && (
                    <div className="space-y-4 animate-fadeIn">
                        <div className="grid grid-cols-3 gap-3">
                            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-4 rounded-xl border border-blue-100 shadow-sm">
                                <Award className="w-6 h-6 mb-2 text-blue-500" />
                                <p className="text-sm text-blue-500 font-medium mb-1">Body Composition</p>
                                <p className="text-base font-bold text-blue-700">60%</p>
                                <p className="text-sm text-blue-500/80">Water content</p>
                            </div>
                            
                            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-4 rounded-xl border border-green-100 shadow-sm">
                                <TrendingUp className="w-6 h-6 mb-2 text-green-500" />
                                <p className="text-sm text-green-500 font-medium mb-1">Performance</p>
                                <p className="text-base font-bold text-green-700">{Math.round(waterLevel)}%</p>
                                <p className="text-sm text-green-500/80">Daily goal</p>
                            </div>

                            <div className="bg-gradient-to-br from-purple-50 to-indigo-50 p-4 rounded-xl border border-purple-100 shadow-sm">
                                <Activity className="w-6 h-6 mb-2 text-purple-500" />
                                <p className="text-sm text-purple-500 font-medium mb-1">Streak</p>
                                <p className="text-base font-bold text-purple-700">{streak} days</p>
                                <p className="text-sm text-purple-500/80">Keep it up!</p>
                            </div>
                        </div>

                        <div className="bg-gradient-to-br from-amber-50 to-orange-50 p-4 rounded-xl border border-amber-100">
                            <div className="flex items-start gap-3">
                                <div className="bg-amber-100 p-3 rounded-xl">
                                    <Clock className="w-5 h-5 text-amber-500" />
                                </div>
                                <div>
                                    <h3 className="font-bold text-amber-700 text-base mb-1">⏰ Hydration Reminder</h3>
                                    <p className="text-sm text-amber-600">Drink water every 2 hours for optimal hydration. Set reminders to stay on track!</p>
                                </div>
                            </div>
                        </div>
                    </div>
                )}

                {/* Benefits Tab */}
                {activeTab === 'benefits' && (
                    <div className="space-y-3 animate-fadeIn">
                        <h3 className="text-base font-bold text-gray-700 mb-3">Health Benefits</h3>
                        <div className="grid grid-cols-2 gap-3">
                            {benefits.map((benefit, index) => {
                                const Icon = benefit.icon;
                                const isSelected = selectedBenefit === index;
                                
                                return (
                                    <div
                                        key={index}
                                        onClick={() => setSelectedBenefit(isSelected ? null : index)}
                                        className={`bg-gradient-to-br ${benefit.bgColor} border p-4 rounded-xl shadow-sm hover:shadow-md transform hover:scale-102 transition-all duration-300 cursor-pointer ${
                                            isSelected ? 'border-blue-300 scale-102 shadow-md' : 'border-transparent'
                                        }`}
                                    >
                                        <div className="flex items-start gap-3 mb-3">
                                            <div className="bg-white p-2 rounded-xl shadow-sm">
                                                <Icon className={`w-5 h-5 ${benefit.iconColor}`} />
                                            </div>
                                            <div className="flex-1">
                                                <h4 className="font-bold text-gray-700 text-sm mb-1">{benefit.title}</h4>
                                                <p className="text-sm text-gray-600">{benefit.description}</p>
                                            </div>
                                        </div>
                                        {isSelected && (
                                            <div className="bg-white/50 backdrop-blur-sm px-3 py-2 rounded-xl mt-2">
                                                <p className="text-sm font-semibold text-gray-600">📊 {benefit.stat}</p>
                                            </div>
                                        )}
                                    </div>
                                );
                            })}
                        </div>
                        <p className="text-center text-gray-400 text-sm mt-3">👆 Tap cards to reveal detailed statistics</p>
                    </div>
                )}

                {/* Guide Tab */}
                {activeTab === 'guide' && (
                    <div className="space-y-3 animate-fadeIn">
                        <h3 className="text-base font-bold text-gray-700 mb-3">Daily Intake Guidelines</h3>
                        <div className="space-y-3">
                            {intakeGuide.map((item, index) => (
                                <div
                                    key={index}
                                    className={`bg-gradient-to-br ${item.color} border border-gray-100 p-4 rounded-xl shadow-sm hover:shadow-md transition-all duration-300 hover:scale-102`}
                                >
                                    <div className="flex items-center justify-between">
                                        <div className="flex items-center gap-3">
                                            <span className="text-3xl">{item.emoji}</span>
                                            <div>
                                                <p className="font-bold text-gray-700 text-base">{item.group}</p>
                                                <p className="text-sm text-gray-500">{item.age}</p>
                                            </div>
                                        </div>
                                        <div className="text-right">
                                            <p className="text-xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
                                                {item.amount}
                                            </p>
                                            <p className="text-sm text-gray-500">{item.glasses} glasses/day</p>
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>
                        
                        <div className="bg-gradient-to-r from-teal-100 to-cyan-100 p-4 rounded-xl text-blue-700 shadow-md">
                            <div className="flex items-start gap-3">
                                <Leaf className="w-6 h-6 flex-shrink-0 text-teal-500" />
                                <div>
                                    <p className="font-bold text-base mb-1">🌿 Pro Tips</p>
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
                    <div className="space-y-3 animate-fadeIn">
                        <h3 className="text-base font-bold text-gray-700 mb-3">Smart Hydration Insights</h3>
                        
                        <div className="bg-gradient-to-br from-indigo-50 to-purple-50 p-4 rounded-xl border border-indigo-100 shadow-sm">
                            <div className="flex items-center gap-3 mb-3">
                                <div className="bg-gradient-to-br from-indigo-200 to-purple-200 p-3 rounded-xl shadow-sm">
                                    <Brain className="w-5 h-5 text-indigo-500" />
                                </div>
                                <div>
                                    <h4 className="font-bold text-indigo-700 text-base">AI Analysis</h4>
                                    <p className="text-sm text-indigo-500">Based on {glassCount} glasses today</p>
                                </div>
                            </div>
                            
                            {glassCount === 0 && (
                                <div className="bg-red-100 border border-red-100 p-3 rounded-xl">
                                    <p className="text-red-600 font-semibold text-sm mb-1">🚰 No hydration tracked</p>
                                    <p className="text-sm text-red-500">Start tracking your water intake to get personalized insights!</p>
                                </div>
                            )}
                            
                            {glassCount > 0 && glassCount < dailyGoal * 0.4 && (
                                <div className="bg-orange-100 border border-orange-100 p-3 rounded-xl">
                                    <p className="text-orange-600 font-semibold text-sm mb-1">🥵 Critical hydration level</p>
                                    <p className="text-sm text-orange-500">You're only at {Math.round(waterLevel)}% of your goal. Drink water now to boost energy and focus!</p>
                                </div>
                            )}
                            
                            {glassCount >= dailyGoal * 0.4 && glassCount < dailyGoal * 0.75 && (
                                <div className="bg-yellow-100 border border-yellow-100 p-3 rounded-xl">
                                    <p className="text-yellow-600 font-semibold text-sm mb-1">💪 Good progress!</p>
                                    <p className="text-sm text-yellow-500">You're at {Math.round(waterLevel)}% of your goal. Keep going - just {dailyGoal - glassCount} more glasses!</p>
                                </div>
                            )}
                            
                            {glassCount >= dailyGoal * 0.75 && glassCount < dailyGoal && (
                                <div className="bg-green-100 border border-green-100 p-3 rounded-xl">
                                    <p className="text-green-600 font-semibold text-sm mb-1">🌟 Excellent hydration!</p>
                                    <p className="text-sm text-green-500">You're almost there at {Math.round(waterLevel)}%! One more push to reach your goal!</p>
                                </div>
                            )}
                            
                            {glassCount >= dailyGoal && (
                                <div className="bg-blue-100 border border-blue-100 p-3 rounded-xl">
                                    <p className="text-blue-600 font-semibold text-sm mb-1">🏆 Goal achieved!</p>
                                    <p className="text-sm text-blue-500">Perfect hydration! Your body is functioning at optimal levels. Keep it up tomorrow!</p>
                                </div>
                            )}
                        </div>

                        <div className="grid grid-cols-2 gap-3">
                            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-3 rounded-xl border border-blue-100">
                                <Clock className="w-5 h-5 text-blue-500 mb-2" />
                                <p className="text-sm font-semibold text-blue-700 mb-1">Best Time</p>
                                <p className="text-sm text-blue-500">Morning & Evening</p>
                            </div>
                            <div className="bg-gradient-to-br from-green-50 to-emerald-50 p-3 rounded-xl border border-green-100">
                                <TrendingUp className="w-5 h-5 text-green-500 mb-2" />
                                <p className="text-sm font-semibold text-green-700 mb-1">Efficiency</p>
                                <p className="text-sm text-green-500">{Math.round(waterLevel)}% Optimal</p>
                            </div>
                        </div>
                    </div>
                )}

                {/* Fun Facts Tab */}
                {activeTab === 'facts' && (
                    <div className="space-y-3 animate-fadeIn">
                        <h3 className="text-base font-bold text-gray-700 mb-3">Hydration Fun Facts</h3>
                        <div className="space-y-3">
                            {funFacts.map((fact, index) => (
                                <div
                                    key={index}
                                    className={`bg-gradient-to-br ${fact.color} border border-gray-100 p-4 rounded-xl shadow-sm hover:shadow-md transition-all duration-300 hover:scale-102`}
                                >
                                    <div className="flex items-start gap-3">
                                        <span className="text-3xl flex-shrink-0">{fact.icon}</span>
                                        <div>
                                            <p className="text-sm text-gray-600">{fact.fact}</p>
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                )}
            </div>
        </motion.div>
    );
};

export default HydrationCard;