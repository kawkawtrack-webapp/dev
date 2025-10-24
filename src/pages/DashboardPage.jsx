import React, { useState } from 'react';
import CollapsibleCard from '../components/CollapsibleCard';
import { Icons } from '../assets';
import { useAuth } from '../contexts/AuthContext';
import { demoUser } from '../data/demo-user-data';

// Import extracted card components
import WelcomeCard from '../components/cards/WelcomeCard';
import AnalyticsDashboardCard from '../components/cards/AnalyticsDashboardCard';
import NutritionOverviewCard from '../components/cards/NutritionOverviewCard';
import HydrationCard from '../components/cards/HydrationCard';
import VoiceActivatedLoggingCard from '../components/cards/VoiceActivatedLoggingCard';
import FunActivitiesCard from '../components/cards/FunActivitiesCard';
import RightPanel from '../components/RightPanel';

const DashboardPage = () => {
    const { user, isDemoMode } = useAuth();
    const [isPanelOpen, setIsPanelOpen] = useState(false);
    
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
    <div className="space-y-6 p-6">
        {/* Dashboard Section with Professional Styling */}
        <section className="dashboard-container">
            {/* Welcome Card - Professional Header */}
            <CollapsibleCard title={`Welcome Back, ${currentUser?.name || 'User'}!`} icon={null} defaultOpen={true}>
                <div className="mb-4">
                    <p className="text-lg text-gray-700 dark:text-gray-300 leading-relaxed font-medium">
                        {todaysGreeting}
                    </p>
                </div>
                <WelcomeCard onTogglePanel={() => setIsPanelOpen(!isPanelOpen)} />
            </CollapsibleCard>
        </section>

        {/* Analytics Dashboard - Full Width Professional Card */}
        <section className="analytics-section">
            <CollapsibleCard title="Analytics Dashboard" icon={<Icons.Insight className="mr-2"/>} defaultOpen={true}>
                <AnalyticsDashboardCard />
            </CollapsibleCard>
        </section>

        {/* Nutrition & Hydration Section - Side by Side Professional Cards */}
        <section className="nutrition-hydration-section">
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <CollapsibleCard title="Today's Nutrition Overview" icon={<Icons.MealTracking className="mr-2"/>} defaultOpen={true}>
                    <NutritionOverviewCard />
                </CollapsibleCard>
                <CollapsibleCard title="Hydration" icon={<svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>} defaultOpen={true}>
                    <HydrationCard />
                </CollapsibleCard>
            </div>
        </section>

        {/* Voice-Activated Logging - Professional Full Width Card */}
        <section className="voice-logging-section">
            <CollapsibleCard title="Voice-Activated Logging" icon={<svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11a7 7 0 01-14 0m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" /></svg>} defaultOpen={false}>
                <VoiceActivatedLoggingCard />
            </CollapsibleCard>
        </section>

        {/* Fun Activities - Professional Full Width Card */}
        <section className="activities-section">
            <CollapsibleCard title="Fun Ways to Burn Calories" icon={<Icons.Running className="mr-2"/>} defaultOpen={false}>
                <FunActivitiesCard />
            </CollapsibleCard>
        </section>
    </div>
)}

export default DashboardPage;