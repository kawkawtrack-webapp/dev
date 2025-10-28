import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

import { ThemeProvider } from './contexts/ThemeContext';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import RightPanel from './components/RightPanel';
import LandingPage from './pages/LandingPage';
import LoginPage from './pages/auth/LoginPage';
import SignupPage from './pages/auth/SignupPage';
import DashboardPage from './pages/DashboardPage';
import ActivitiesPage from './pages/ActivitiesPage';
import CommunityPage from './pages/CommunityPage';
import RewardsPage from './pages/RewardsPage';
import JoyMoodPage from './pages/JoyMoodPage';
import MealTrackingPage from './pages/MealTrackingPage';
import MealScannerPage from './pages/MealScannerPage';
import RecipeSuggestionsPage from './pages/RecipeSuggestionsPage';
import MealPlanningPage from './pages/MealPlanningPage';
import GeneratedPlansPage from './pages/GeneratedPlansPage';
import PantryInventoryPage from './pages/PantryInventoryPage';
import FoodInsightsPage from './pages/FoodInsightsPage';
import AICoachingPage from './pages/AICoachingPage';
import WellnessJournalPage from './pages/WellnessJournalPage';
import InsightsPage from './pages/InsightsPage';
import AIBuddyPage from './pages/AIBuddyPage';
import SettingsPage from './pages/SettingsPage';
import CustomerSupportPage from './pages/CustomerSupportPage';
import UserProfilePage from './pages/UserProfilePage';
import ComingSoonPage from './pages/ComingSoonPage';
import { PageLoader } from './components/LoadingSpinner';

const AppContent = () => {
    const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false);
    const [activePage, setActivePage] = useState('Landing');
    const [currentAuthPage, setCurrentAuthPage] = useState('landing'); // 'landing', 'login', 'signup'
    const [isPageLoading, setIsPageLoading] = useState(false);
    const { isAuthenticated, isLoading, logout, login } = useAuth();

    // Wrapper function to handle login and navigation
    const handleLogin = (userData, accessToken) => {
        console.log('🎯 App handleLogin called with:', { userData, accessToken: accessToken ? 'Present' : 'Missing' });
        login(userData, accessToken);
        console.log('📍 Setting activePage to Dashboard');
        setActivePage('Dashboard');
        console.log('🏠 Setting currentAuthPage to landing');
        setCurrentAuthPage('landing');
        console.log('✅ App handleLogin completed');
    };

    // URL to page mapping
    const getPageFromURL = () => {
        const path = window.location.pathname;
        const urlToPageMap = {
            '/': 'Landing',
            '/dashboard': 'Dashboard',
            '/activities': 'Activities',
            '/insights': 'Insight',
            '/wellness-journal': 'WellnessJournal',
            '/meal-tracking': 'MealTracking',
            '/meal-scanner': 'MealScanner',
            '/recipe-suggestions': 'RecipeSuggestions',
            '/meal-planning': 'MealPlanning',
            '/generated-plans': 'GeneratedPlans',
            '/pantry-inventory': 'PantryInventory',
            '/food-insights': 'FoodInsights',
            '/ai-coaching': 'AICoaching',
            '/joy-mood': 'JoyMood',
            '/ai-buddy': 'AIBuddy',
            '/rewards': 'Rewards',
            '/community': 'Community',
            '/support': 'Support',
            '/settings': 'Settings',
            '/profile': 'UserProfile'
        };
        return urlToPageMap[path] || 'Landing';
    };

    // Initialize page based on URL
    useEffect(() => {
        const pageFromURL = getPageFromURL();
        setActivePage(pageFromURL);
    }, []);

    // Handle page navigation with scroll reset and loading
    const handlePageNavigation = (page) => {
        setIsPageLoading(true);
        
        // Set flag to indicate intentional navigation to landing page
        if (page === 'Landing') {
            sessionStorage.setItem('intentionalLandingNavigation', 'true');
        }
        
        // Update URL based on page
        const pageToUrlMap = {
            'Landing': '/',
            'Dashboard': '/dashboard',
            'Activities': '/activities',
            'Insight': '/insights',
            'WellnessJournal': '/wellness-journal',
            'MealTracking': '/meal-tracking',
            'MealScanner': '/meal-scanner',
            'RecipeSuggestions': '/recipe-suggestions',
            'MealPlanning': '/meal-planning',
            'GeneratedPlans': '/generated-plans',
            'PantryInventory': '/pantry-inventory',
            'FoodInsights': '/food-insights',
            'AICoaching': '/ai-coaching',
            'JoyMood': '/joy-mood',
            'AIBuddy': '/ai-buddy',
            'Rewards': '/rewards',
            'Community': '/community',
            'Support': '/support',
            'Settings': '/settings',
            'UserProfile': '/profile'
        };
        
        const newUrl = pageToUrlMap[page] || '/';
        window.history.pushState({}, '', newUrl);
        
        // Scroll to top immediately
        window.scrollTo({ top: 0, left: 0, behavior: 'smooth' });
        
        // Small delay to show loading state
        setTimeout(() => {
            setActivePage(page);
            setIsPageLoading(false);
        }, 300);
    };

    // Reset scroll position when page changes
    useEffect(() => {
        window.scrollTo(0, 0);
    }, [activePage]);

    // Navigate to Dashboard when user becomes authenticated (only on initial login, not intentional navigation)
    useEffect(() => {
        if (isAuthenticated && 
            activePage === 'Landing' && 
            !sessionStorage.getItem('hasRedirectedToDashboard') &&
            !sessionStorage.getItem('intentionalLandingNavigation')) {
            sessionStorage.setItem('hasRedirectedToDashboard', 'true');
            handlePageNavigation('Dashboard');
        }
        
        // Clear the intentional navigation flag after checking
        if (sessionStorage.getItem('intentionalLandingNavigation')) {
            sessionStorage.removeItem('intentionalLandingNavigation');
        }
    }, [isAuthenticated, activePage]);

    const renderPage = () => {
        switch(activePage) {
            case 'Landing': 
                // Landing page is accessible to both authenticated and unauthenticated users
                return (
                    <LandingPage 
                        onNavigate={handlePageNavigation}
                        onLoginClick={() => setCurrentAuthPage('login')}
                        onSignupClick={() => setCurrentAuthPage('signup')}
                    />
                );
            case 'Dashboard': 
                // Allow Dashboard access for authenticated users or demo mode
                const isDemoMode = localStorage.getItem('demo_mode') === 'true';
                if (!isAuthenticated && !isDemoMode) {
                    setCurrentAuthPage('login');
                    return (
                        <LandingPage 
                            onNavigate={handlePageNavigation}
                            onLoginClick={() => setCurrentAuthPage('login')}
                            onSignupClick={() => setCurrentAuthPage('signup')}
                        />
                    );
                }
                return <DashboardPage />;
            case 'Activities': return <ActivitiesPage />;
            case 'Insight': return <InsightsPage />;
            case 'WellnessJournal': return <WellnessJournalPage />;
            case 'MealTracking': return <MealTrackingPage onNavClick={setActivePage} />;
            case 'MealScanner': 
                // Allow MealScanner access for authenticated users or demo mode
                const isMealScannerDemoMode = localStorage.getItem('demo_mode') === 'true';
                if (!isAuthenticated && !isMealScannerDemoMode) {
                    setCurrentAuthPage('login');
                    return (
                        <LandingPage 
                            onNavigate={handlePageNavigation}
                            onLoginClick={() => setCurrentAuthPage('login')}
                            onSignupClick={() => setCurrentAuthPage('signup')}
                        />
                    );
                }
                return <MealScannerPage onNavClick={setActivePage} />;
            case 'RecipeSuggestions': return <RecipeSuggestionsPage onNavClick={setActivePage} />;
            case 'MealPlanning': return <MealPlanningPage onNavClick={setActivePage} />;
            case 'GeneratedPlans': return <GeneratedPlansPage onNavClick={setActivePage} />;
            case 'PantryInventory': return <PantryInventoryPage onNavClick={setActivePage} />;
            case 'FoodInsights': return <FoodInsightsPage onNavClick={setActivePage} />;
            case 'AICoaching': return <AICoachingPage onNavClick={setActivePage} />;
            case 'JoyMood': return <JoyMoodPage />;
            case 'AIBuddy': return <AIBuddyPage />;
            case 'Rewards': return <RewardsPage />;
            case 'Community': return <CommunityPage />;
            case 'Support': return <CustomerSupportPage />;
            case 'Settings': return <SettingsPage />;
            case 'UserProfile': return <UserProfilePage />;
            // For pages that don't exist yet, show Coming Soon page
            case 'ComingSoon': return <ComingSoonPage pageName={activePage} />;
            default: 
                return (
                    <LandingPage 
                        onNavigate={handlePageNavigation}
                        onLoginClick={() => setCurrentAuthPage('login')}
                        onSignupClick={() => setCurrentAuthPage('signup')}
                    />
                );
        }
    };

    // Show loading spinner while checking authentication
    if (isLoading) {
        return (
            <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 flex items-center justify-center">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-500 mx-auto mb-4"></div>
                    <p className="text-gray-600">Loading...</p>
                </div>
            </div>
        );
    }

    // Show authentication pages if not authenticated
    if (!isAuthenticated) {
        console.log('🚫 User not authenticated, showing auth pages. currentAuthPage:', currentAuthPage);
        switch (currentAuthPage) {
            case 'login':
                return <LoginPage onLogin={handleLogin} onSignupClick={() => setCurrentAuthPage('signup')} />;
            case 'signup':
                return <SignupPage onLoginClick={() => setCurrentAuthPage('login')} />;
            default:
                return (
                    <LandingPage 
                        onNavigate={handlePageNavigation}
                        onLoginClick={() => setCurrentAuthPage('login')}
                        onSignupClick={() => setCurrentAuthPage('signup')}
                    />
                );
        }
    }

    console.log('✅ User authenticated! activePage:', activePage, 'isAuthenticated:', isAuthenticated);

    // Show Landing page without sidebar/header for authenticated users when they click logo
    if (activePage === 'Landing') {
        return (
            <LandingPage 
                onNavigate={handlePageNavigation}
                onLoginClick={() => setCurrentAuthPage('login')}
                onSignupClick={() => setCurrentAuthPage('signup')}
            />
        );
    }

    // Show dashboard layout with sidebar and header for other pages
    return (
        <div className="min-h-screen bg-gray-100 dark:bg-gray-900 font-sans text-gray-800 dark:text-gray-200 flex text-[17px] transition-colors duration-300">
                <Sidebar
                    isCollapsed={isSidebarCollapsed}
                    setIsCollapsed={setIsSidebarCollapsed}
                    activePage={activePage}
                    onNavClick={handlePageNavigation}
                />

                <div className="flex-1 flex flex-col">
                    <Header onLogout={logout} onNavClick={handlePageNavigation} />
                    <main className="flex-1 p-8 flex flex-col lg:flex-row overflow-hidden">
                        <div className="flex-1 overflow-y-auto pr-0 lg:pr-8">
                           <AnimatePresence mode="wait">
                               <motion.div
                                    key={activePage}
                                    initial={{ opacity: 0, y: 20 }}
                                    animate={{ opacity: 1, y: 0 }}
                                    exit={{ opacity: 0, y: -20 }}
                                    transition={{ duration: 0.3 }}
                                >
                                   {isPageLoading ? <PageLoader text={`Loading ${activePage}...`} /> : renderPage()}
                               </motion.div>
                           </AnimatePresence>
                        </div>
                        <div className="w-full lg:w-auto shrink-0 mt-8 lg:mt-0 h-full">
                           <RightPanel />
                        </div>
                    </main>
                </div>
            </div>
    );
};

const App = () => {
    return (
        <AuthProvider>
            <ThemeProvider>
                <AppContent />
            </ThemeProvider>
        </AuthProvider>
    );
};

export default App;