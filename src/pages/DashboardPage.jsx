import React, { useState } from 'react';
import WelcomeCard from '../components/cards/WelcomeCard';
import { useAuth } from '../contexts/AuthContext';
import { demoUser } from '../data/demo-user-data';
import EnhancedAnalyticsCard from '../components/cards/EnhancedAnalyticsCard';
import HydrationCard from '../components/cards/HydrationCard';
import AnnouncementCard from '../components/cards/AnnouncementCard';
import FunActivitiesCard from '../components/cards/FunActivitiesCard';
import NutritionCarousel from '../components/cards/NutritionCarousel';
import TriviaCard from '../components/cards/TriviaCard';
import { Zap } from 'lucide-react';

const DashboardPage = () => {
    const { user, isDemoMode } = useAuth();
    
    // Use demo user data if in demo mode, otherwise use authenticated user
    const currentUser = isDemoMode ? demoUser : user;

    // Mood-boosting greetings array
    const moodBoostingGreetings = [
        "🌟 You're doing amazing! Every small step counts towards your wellness journey.",
        "💪 Today is a fresh start - you've got the power to make it incredible!",
        "🌈 Your commitment to health is inspiring. Keep shining bright!",
        "✨ Remember: progress, not perfection. You're exactly where you need to be.",
        "🚀 Ready to conquer today? Your future self will thank you for every healthy choice!",
        "🌸 Take a moment to appreciate how far you've come. You're stronger than you think!",
        "🎯 Focus on the positive changes you're making. Every day is a victory!",
        "🌞 Your wellness journey is unique and beautiful. Embrace every moment of it!",
        "💎 You are capable of incredible things. Let's make today count!",
        "🦋 Transform your day with intention and self-love. You deserve all the good things!"
    ];

    // Get a random greeting (you can also make this change daily)
    const todaysGreeting = moodBoostingGreetings[Math.floor(Math.random() * moodBoostingGreetings.length)];

    return (
        <div className="min-h-screen bg-gray-50">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                {/* Header */}
                <div className="mb-8">
                    <h1 className="text-3xl font-bold text-gray-700 mb-2">Dashboard</h1>
                    <p className="text-gray-600">Your personalized wellness overview</p>
                </div>

                <div className="space-y-6">
                    <WelcomeCard />

                    {/* Analytics Dashboard */}
                    <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
                        <h3 className="text-lg font-bold text-gray-700 mb-4">Analytics Dashboard</h3>
                        <EnhancedAnalyticsCard />
                    </div>

                    {/* Nutrition Insights Carousel */}
                    <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
                        <h3 className="text-lg font-bold text-gray-700 mb-4">Nutrition Insights</h3>
                        <NutritionCarousel />
                    </div>

                    {/* Hydration Section */}
                    <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
                        <h3 className="text-lg font-bold text-gray-700 mb-4">Hydration Hub</h3>
                        <HydrationCard />
                    </div>

                    {/* Voice Activated Logging Announcement */}
                    <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
                        <AnnouncementCard />
                    </div>

                    {/* Fun Activities */}
                    <div className="bg-gray-100 rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
                        <h3 className="text-lg font-bold text-gray-700 mb-4">Fun Ways to Burn Calories</h3>
                        <FunActivitiesCard />
                    </div>
                </div>
            </div>
        </div>
    );
}

export default DashboardPage;