import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Search, Sun, Moon, Bell, Settings, UserCircle, Star, Sparkle, Utensils, Smile, Bot } from 'lucide-react';
import { useTheme } from '../contexts/ThemeContext';
import { useAuth } from '../contexts/AuthContext';
import MealScannerModal from './MealScannerModal';
import AvatarSettingsModal from './AvatarSettingsModal';
import NewMoodScannerModal from './modals/NewMoodScannerModal';
import AIBuddyChatModal from './modals/AIBuddyChatModal';
import { formatTimestamp } from '../utils/dateUtils';


const Header = ({ onLogout, onNavClick }) => {
  const { isDarkMode, toggleTheme } = useTheme();
  const { user, updateAvatar, isDemoMode } = useAuth();
  const [isNotificationOpen, setIsNotificationOpen] = useState(false);
  const [isProfileOpen, setIsProfileOpen] = useState(false);
  const [unreadCount] = useState(3);

  // Modal states
  const [isFoodScannerOpen, setIsFoodScannerOpen] = useState(false);
  const [isNewMoodScannerOpen, setIsNewMoodScannerOpen] = useState(false);
  const [isAIAssistantOpen, setIsAIAssistantOpen] = useState(false);
  const [isResultsModalOpen, setIsResultsModalOpen] = useState(false);
  const [isAvatarSettingsOpen, setIsAvatarSettingsOpen] = useState(false);
  const [scanResults, setScanResults] = useState(null);

  // Get current user avatar
  const userAvatar = user?.avatar || "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1887&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D";

  const notificationRef = useRef(null);
  const profileRef = useRef(null);

  const notifications = [
    {
      id: 1,
      type: 'reminder',
      title: 'Meal Reminder',
      message: 'Time for your afternoon snack! 🍎',
      time: '5 minutes ago'
    },
    {
      id: 2,
      type: 'success',
      title: 'Goal Achieved!',
      message: 'You\'ve reached your daily water intake goal.',
      time: '1 hour ago'
    },
    {
      id: 3,
      type: 'progress',
      title: 'Weekly Progress',
      message: 'You\'re 80% to your weekly activity goal.',
      time: '2 hours ago'
    }
  ];

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (notificationRef.current && !notificationRef.current.contains(event.target)) {
        setIsNotificationOpen(false);
      }
      if (profileRef.current && !profileRef.current.contains(event.target)) {
        setIsProfileOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  // Avatar save handler
  const handleAvatarSave = (avatarUrl) => {
    updateAvatar(avatarUrl);
    // Also save to localStorage for persistence
    localStorage.setItem('userAvatar', avatarUrl);
  };

  // Prevent body scroll when modal is open
  useEffect(() => {
    if (isFoodScannerOpen || isNewMoodScannerOpen || isAIAssistantOpen || isResultsModalOpen || isAvatarSettingsOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'unset';
    }
    return () => {
      document.body.style.overflow = 'unset';
    };
  }, [isFoodScannerOpen, isNewMoodScannerOpen, isAIAssistantOpen, isResultsModalOpen, isAvatarSettingsOpen]);

  // Handle scan results
  const handleScanComplete = (results) => {
    setScanResults(results);
    setIsFoodScannerOpen(false);
    setIsNewMoodScannerOpen(false);
    setIsAIAssistantOpen(false);
    setIsResultsModalOpen(true);
  };

  return (
    <>
      <header className="flex items-center justify-between h-20 px-8 bg-surface/80 backdrop-blur-sm sticky top-0 z-20 border-b border-surface-border">
        <div className="relative">
          <Search className="absolute top-1/2 left-4 -translate-y-1/2 text-text-tertiary" />
          <input
            type="text"
            placeholder="Search..."
            className="input w-full md:w-64 pl-12 pr-4 py-3 rounded-theme-xl"
          />
        </div>
        
        {/* Modal Buttons */}
        <div className="flex items-center space-x-3">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsFoodScannerOpen(true)}
            className="btn btn--xl bg-gradient-to-r from-green-400 to-blue-500 hover:from-green-500 hover:to-blue-600 text-white"
          >
            <Utensils style={{ fontSize: '60px' }} className="btn-icon mr-2 text-white hover:text-gray-200" />
            Meal Scanner
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsNewMoodScannerOpen(true)}
            className="btn btn--xl bg-gradient-to-r from-purple-400 to-pink-500 hover:from-purple-500 hover:to-pink-600 text-white"
          >
            <Smile style={{ fontSize: '60px' }} className="btn-icon mr-2 text-white hover:text-gray-200" />
            Mood Scanner
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsAIAssistantOpen(true)}
            className="btn btn--xl bg-gradient-to-r from-indigo-400 to-purple-500 hover:from-indigo-500 hover:to-purple-600 text-white"
          >
            <Bot style={{ fontSize: '60px' }} className="btn-icon mr-2 text-white hover:text-gray-200" />
            AI Buddy
          </motion.button>
        </div>

        
        <div className="flex items-center space-x-4">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={toggleTheme}
            className="p-3 rounded-theme bg-surface hover:bg-surface-hover text-text-secondary transition-theme"
          >
            {isDarkMode ? <Sun /> : <Moon />}
          </motion.button>

          <div className="relative" ref={notificationRef}>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setIsNotificationOpen(!isNotificationOpen)}
              className="p-3 rounded-theme bg-surface hover:bg-surface-hover text-text-secondary transition-theme relative"
            >
              <Bell />
              {unreadCount > 0 && (
                <span className="absolute -top-1 -right-1 w-5 h-5 bg-danger text-on-danger text-xs rounded-full flex items-center justify-center">
                  {unreadCount > 9 ? '9+' : unreadCount}
                </span>
              )}
            </motion.button>

            <AnimatePresence>
              {isNotificationOpen && (
                <motion.div
                  initial={{ opacity: 0, y: -10, scale: 0.95 }}
                  animate={{ opacity: 1, y: 0, scale: 1 }}
                  exit={{ opacity: 0, y: -10, scale: 0.95 }}
                  transition={{ duration: 0.2 }}
                  className="absolute right-0 mt-2 w-80 rounded-theme-lg shadow-theme-lg border z-50 bg-surface border-surface-border"
                >
                  <div className="p-4 border-b border-surface-border">
                    <h3 className="font-semibold text-text-primary">
                      Notifications ({unreadCount})
                    </h3>
                  </div>
                  <div className="max-h-96 overflow-y-auto">
                    {notifications.map((notification) => (
                      <div
                        key={notification.id}
                        className="p-4 border-b last:border-b-0 hover:bg-surface-hover transition-theme border-surface-border"
                      >
                        <div className="flex items-start space-x-3">
                          <div className={`w-2 h-2 rounded-full mt-2 ${
                            notification.type === 'reminder' ? 'bg-primary' :
                            notification.type === 'success' ? 'bg-success' :
                            notification.type === 'progress' ? 'bg-warning' :
                            notification.type === 'social' ? 'bg-secondary' :
                            'bg-accent'
                          }`}></div>
                          <div className="flex-1">
                            <h4 className="font-medium text-sm text-text-primary">
                              {notification.title}
                            </h4>
                            <p className="text-sm mt-1 text-text-secondary">
                              {notification.message}
                            </p>
                            <p className="text-xs mt-2 text-text-tertiary">
                              {notification.time}
                            </p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                  <div className="p-3 border-t border-surface-border">
                    <button className="btn btn--ghost w-full text-sm">
                      View All Notifications
                    </button>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>

          <div className="relative" ref={profileRef}>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              className="flex items-center gap-3 p-3 rounded-theme bg-surface hover:bg-surface-hover text-text-secondary transition-theme"
            >
              <UserCircle />
              <span className="hidden md:block text-sm font-medium">{user?.name || 'User'}</span>
            </motion.button>
            <AnimatePresence>
              {isProfileOpen && (
                <motion.div 
                  initial={{ opacity: 0, y: -10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -10 }}
                  className="absolute top-full right-0 mt-2 w-48 rounded-theme-lg shadow-theme-xl py-2 z-30 bg-surface border border-surface-border"
                >
                  <button
                    onClick={() => {
                        console.log('Avatar Setting button clicked');
                        setIsAvatarSettingsOpen(true);
                        setIsProfileOpen(false);
                    }}
                    className="w-full flex items-center px-4 py-2 transition-theme text-text-primary hover:bg-surface-hover"
                  >
                    <Settings className="mr-3" /> Avatar Setting
                  </button>
                  <button
                    onClick={() => {
                        console.log('User Profile button clicked');
                        onNavClick('UserProfile');
                        setIsProfileOpen(false);
                    }}
                    className="w-full flex items-center px-4 py-2 transition-theme text-text-primary hover:bg-surface-hover"
                  >
                    <UserCircle className="mr-3" /> User Profile
                  </button>
                  <button
                    onClick={() => {
                        console.log('Subs Status button clicked');
                        // TODO: Implement subscription status functionality
                        setIsProfileOpen(false);
                    }}
                    className="w-full flex items-center px-4 py-2 transition-theme text-text-primary hover:bg-surface-hover"
                  >
                    <Star className="mr-3" /> Subs Status
                  </button>
                  <button
                    onClick={onLogout}
                    className="w-full flex items-center px-4 py-2 transition-theme text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20"
                  >
                    <svg className="mr-3 w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                    </svg>
                    Logout
                  </button>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </div>
      </header>

      {/* Food Scanner Modal */}
      <AnimatePresence>
        {isFoodScannerOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm overflow-y-auto"
            onClick={() => setIsFoodScannerOpen(false)}
          >
            <motion.div
              initial={{ scale: 0.9, opacity: 0, y: 20 }}
              animate={{ scale: 1, opacity: 1, y: 0 }}
              exit={{ scale: 0.9, opacity: 0, y: 20 }}
              transition={{ type: 'spring', damping: 25, stiffness: 300 }}
              onClick={(e) => e.stopPropagation()}
              className="relative w-full max-w-6xl my-8"
            >
              <div className="bg-surface rounded-theme-xl shadow-theme-xl max-h-[85vh] overflow-y-auto">
                <MealScannerModal 
                  isOpen={isFoodScannerOpen} 
                  onClose={() => setIsFoodScannerOpen(false)}
                  onScanComplete={handleScanComplete}
                />
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* New Mood Scanner Modal */}
      <NewMoodScannerModal 
        isOpen={isNewMoodScannerOpen} 
        onClose={() => setIsNewMoodScannerOpen(false)} 
      />

      {/* AI Buddy Chat Modal */}
      <AIBuddyChatModal
        isOpen={isAIAssistantOpen}
        onClose={() => setIsAIAssistantOpen(false)}
      />

      {/* Results Modal */}
      <AnimatePresence>
        {isResultsModalOpen && scanResults && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-black/60 backdrop-blur-md overflow-y-auto"
            onClick={() => setIsResultsModalOpen(false)}
          >
            <motion.div
              initial={{ scale: 0.8, opacity: 0, y: 50 }}
              animate={{ scale: 1, opacity: 1, y: 0 }}
              exit={{ scale: 0.8, opacity: 0, y: 50 }}
              transition={{ type: 'spring', damping: 20, stiffness: 300 }}
              onClick={(e) => e.stopPropagation()}
              className="relative w-full max-w-4xl my-8"
            >
              <div className="bg-surface rounded-theme-xl shadow-theme-xl overflow-hidden max-h-[85vh] overflow-y-auto">
                {/* Header */}
                <div className="bg-gradient-to-r from-primary to-secondary p-6 text-white">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <div className="w-12 h-12 bg-white/20 rounded-full flex items-center justify-center">
                        {scanResults.type === 'food' && '🍽️'}
                        {scanResults.type === 'mood' && '😊'}
                        {scanResults.type === 'ai' && '🤖'}
                      </div>
                      <div>
                        <h2 className="text-2xl font-bold">
                          {scanResults.type === 'food' && 'Food Analysis Results'}
                          {scanResults.type === 'mood' && 'Mood Analysis'}
                          {scanResults.type === 'ai' && 'AI Analysis Complete'}
                        </h2>
                        <p className="text-white/80 text-sm">
                          {new Date().toLocaleString()}
                        </p>
                      </div>
                    </div>
                    <button 
                      onClick={() => setIsResultsModalOpen(false)}
                      className="text-white/80 hover:text-white transition-theme"
                    >
                      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                      </svg>
                    </button>
                  </div>
                </div>

                {/* Content */}
                <div className="p-6 space-y-6">
                  {/* Food Results */}
                  {scanResults.type === 'food' && (
                    <>
                      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <div className="p-4 bg-success/10 rounded-theme border border-success/20">
                          <p className="text-sm text-text-secondary mb-1">Calories</p>
                          <p className="text-2xl font-bold text-success">{scanResults.calories || '450'} kcal</p>
                        </div>
                        <div className="p-4 bg-primary/10 rounded-theme border border-primary/20">
                          <p className="text-sm text-text-secondary mb-1">Protein</p>
                          <p className="text-2xl font-bold text-primary">{scanResults.protein || '25'}g</p>
                        </div>
                        <div className="p-4 bg-warning/10 rounded-theme border border-warning/20">
                          <p className="text-sm text-text-secondary mb-1">Carbs</p>
                          <p className="text-2xl font-bold text-warning">{scanResults.carbs || '45'}g</p>
                        </div>
                      </div>

                      <div className="p-4 bg-surface-hover rounded-theme">
                        <h3 className="font-semibold text-text-primary mb-3 flex items-center gap-2">
                          <Sparkle className="text-primary" />
                          AI Nutritional Insights
                        </h3>
                        <ul className="space-y-2 text-sm text-text-secondary">
                          <li className="flex items-start gap-2">
                            <span className="text-success mt-1">✓</span>
                            <span>Good source of lean protein for muscle recovery</span>
                          </li>
                          <li className="flex items-start gap-2">
                            <span className="text-success mt-1">✓</span>
                            <span>Balanced macronutrient profile</span>
                          </li>
                          <li className="flex items-start gap-2">
                            <span className="text-warning mt-1">⚠</span>
                            <span>Consider adding more vegetables for fiber</span>
                          </li>
                        </ul>
                      </div>
                    </>
                  )}

                  {/* Mood Results */}
                  {scanResults.type === 'mood' && (
                    <>
                      <div className="text-center p-6 bg-gradient-to-br from-warning/10 to-secondary/10 rounded-theme">
                        <div className="text-6xl mb-4">{scanResults.mood?.split(' ')[0]}</div>
                        <h3 className="text-2xl font-bold text-text-primary mb-2">
                          You're feeling {scanResults.mood?.split(' ')[1]}
                        </h3>
                        <p className="text-text-secondary">Logged at {formatTimestamp(scanResults.timestamp)}</p>
                      </div>

                      <div className="p-4 bg-surface-hover rounded-theme">
                        <h3 className="font-semibold text-text-primary mb-3 flex items-center gap-2">
                          <Sparkle className="text-secondary" />
                          Personalized Recommendations
                        </h3>
                        <ul className="space-y-3 text-sm text-text-secondary">
                          <li className="flex items-start gap-3 p-3 bg-surface rounded-theme">
                            <span className="text-2xl">🧘</span>
                            <div>
                              <p className="font-medium text-text-primary">Try a 10-minute meditation</p>
                              <p className="text-xs">Helps improve mood and reduce stress</p>
                            </div>
                          </li>
                          <li className="flex items-start gap-3 p-3 bg-surface rounded-theme">
                            <span className="text-2xl">🚶</span>
                            <div>
                              <p className="font-medium text-text-primary">Take a short walk</p>
                              <p className="text-xs">Physical activity boosts endorphins</p>
                            </div>
                          </li>
                          <li className="flex items-start gap-3 p-3 bg-surface rounded-theme">
                            <span className="text-2xl">💧</span>
                            <div>
                              <p className="font-medium text-text-primary">Stay hydrated</p>
                              <p className="text-xs">Dehydration can affect mood</p>
                            </div>
                          </li>
                        </ul>
                      </div>
                    </>
                  )}

                  {/* AI Results */}
                  {scanResults.type === 'ai' && (
                    <>
                      <div className="p-4 bg-primary/10 rounded-theme border-l-4 border-primary">
                        <h3 className="font-semibold text-text-primary mb-2">
                          {scanResults.action}
                        </h3>
                        <p className="text-text-secondary">{scanResults.result}</p>
                      </div>

                      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div className="p-4 bg-surface-hover rounded-theme">
                          <h4 className="font-semibold text-text-primary mb-3">Key Highlights</h4>
                          <ul className="space-y-2 text-sm text-text-secondary">
                            <li className="flex items-center gap-2">
                              <span className="w-2 h-2 bg-success rounded-full"></span>
                              Personalized to your goals
                            </li>
                            <li className="flex items-center gap-2">
                              <span className="w-2 h-2 bg-primary rounded-full"></span>
                              Based on latest health data
                            </li>
                            <li className="flex items-center gap-2">
                              <span className="w-2 h-2 bg-warning rounded-full"></span>
                              Scientifically backed
                            </li>
                          </ul>
                        </div>

                        <div className="p-4 bg-surface-hover rounded-theme">
                          <h4 className="font-semibold text-text-primary mb-3">Next Steps</h4>
                          <ul className="space-y-2 text-sm text-text-secondary">
                            <li className="flex items-center gap-2">
                              <span className="text-primary">1.</span>
                              Review the recommendations
                            </li>
                            <li className="flex items-center gap-2">
                              <span className="text-primary">2.</span>
                              Add to your calendar
                            </li>
                            <li className="flex items-center gap-2">
                              <span className="text-primary">3.</span>
                              Track your progress
                            </li>
                          </ul>
                        </div>
                      </div>
                    </>
                  )}

                  {/* Action Buttons */}
                  <div className="flex gap-3 pt-4 border-t border-surface-border">
                    <button className="btn btn--primary flex-1">
                      <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4" />
                      </svg>
                      Save Results
                    </button>
                    <button className="btn btn--secondary flex-1">
                      <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
                      </svg>
                      Share
                    </button>
                    <button 
                      onClick={() => setIsResultsModalOpen(false)}
                      className="btn btn--ghost"
                    >
                      Close
                    </button>
                  </div>
                </div>
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Avatar Settings Modal */}
      <AvatarSettingsModal
        isOpen={isAvatarSettingsOpen}
        onClose={() => setIsAvatarSettingsOpen(false)}
        currentAvatar={userAvatar}
        onSave={handleAvatarSave}
      />
    </>
  );
};

export default Header;