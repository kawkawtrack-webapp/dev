
import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Routes, Route, Navigate } from 'react-router-dom';

// Providers
import { useAuth } from './contexts/AuthContext';

// Layout Components
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import RightPanel from './components/RightPanel';
import ErrorBoundary from './components/ErrorBoundary';
import { PageLoader } from './components/LoadingSpinner';

// Pages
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
import HydrationDashboard from './components/dashboard/HydrationDashboard';

const AppRoutes = () => {
    const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false);
    const { isAuthenticated, isLoading, login, logout } = useAuth();

    if (isLoading) {
        return <PageLoader />;
    }

    // Wrapper function to handle login and navigation
    const handleLogin = (userData, accessToken) => {
        console.log('🎯 App handleLogin called with:', { userData, accessToken: accessToken ? 'Present' : 'Missing' });
        login(userData, accessToken);
        console.log('✅ App handleLogin completed');
    };

    return (
        <ErrorBoundary>
            <AnimatePresence mode="wait">
                <Routes>
                {/* Public Routes - Full screen without dashboard layout */}
                <Route path="/" element={<LandingPage />} />
                <Route path="/login" element={!isAuthenticated ?
                    <ErrorBoundary>
                        <LoginPage onLogin={handleLogin} />
                    </ErrorBoundary> : <Navigate to="/dashboard" />}
                />
                <Route path="/signup" element={!isAuthenticated ?
                    <ErrorBoundary>
                        <SignupPage />
                    </ErrorBoundary> : <Navigate to="/dashboard" />}
                />
                
                {/* Protected Routes - With dashboard layout */}
                <Route path="/dashboard" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} isSidebarCollapsed={isSidebarCollapsed} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <DashboardPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/activities" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <ActivitiesPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/community" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <CommunityPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/rewards" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <RewardsPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/mood" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <JoyMoodPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/meal-tracking" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <MealTrackingPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/meal-scanner" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <ErrorBoundary>
                                            <MealScannerPage />
                                        </ErrorBoundary>
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/recipe-suggestions" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <RecipeSuggestionsPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/meal-planning" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <MealPlanningPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/generated-plans" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <GeneratedPlansPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/pantry" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <PantryInventoryPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/wellness-journal" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <WellnessJournalPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/insights" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <InsightsPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/ai-buddy" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <AIBuddyPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/settings" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <SettingsPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/hydration" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} isSidebarCollapsed={isSidebarCollapsed} />
                                <div className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                    <HydrationDashboard />
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/support" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <CustomerSupportPage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                <Route path="/profile" element={
                    isAuthenticated ?
                        <div className="flex h-screen bg-gray-100">
                            <Sidebar isCollapsed={isSidebarCollapsed} setIsCollapsed={setIsSidebarCollapsed} />
                            <div className="flex-1 flex flex-col min-w-0">
                                <Header onSidebarToggle={() => setIsSidebarCollapsed(!isSidebarCollapsed)} onLogout={logout} />
                                <div className="flex flex-1 overflow-hidden">
                                    <main className="flex-1 overflow-y-auto bg-gray-100 p-2 sm:p-4 lg:p-6">
                                        <UserProfilePage />
                                    </main>
                                    <div className="hidden lg:block">
                                        <RightPanel isSidebarCollapsed={isSidebarCollapsed} />
                                    </div>
                                </div>
                            </div>
                        </div>
                     : <Navigate to="/login" />
                } />
                
                    {/* Fallback Route */}
                    <Route path="*" element={<Navigate to="/" />} />
                </Routes>
            </AnimatePresence>
        </ErrorBoundary>
    );
};

export default AppRoutes;