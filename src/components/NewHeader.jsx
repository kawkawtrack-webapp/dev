import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Search, Sun, Moon, Bell, Settings, UserCircle, Star, Sparkle, Utensils, Smile, Bot, X } from 'lucide-react';
import { useTheme } from '../contexts/ThemeContext';
import { useAuth } from '../contexts/AuthContext';
import MealScannerModal from './MealScannerModal';
import AvatarSettingsModal from './AvatarSettingsModal';
import NewMoodScannerModal from './modals/NewMoodScannerModal';
import AIBuddyChatModal from './modals/AIBuddyChatModal';
import { formatTimestamp } from '../utils/dateUtils';

const NewHeader = ({ onLogout, onNavClick }) => {
  const { isDarkMode, toggleTheme } = useTheme();
  const { user, updateAvatar } = useAuth();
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
  
  // Simple modal states for exploding buttons
  const [activeModal, setActiveModal] = useState(null);

  // Get current user avatar
  const userAvatar = user?.avatar_url || "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1887&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D";
  const userName = user?.firstName ? `${user.firstName} ${user.lastName || ''}`.trim() : user?.username || 'User';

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
      <header className="modern-header bg-gray-100 flex items-center justify-between h-24 px-8 sticky top-0 z-20" style={{ paddingTop: '20px' }}>
        {/* Search */}
        <div className="modern-search-container">
          <Search className="absolute top-1/2 left-4 -translate-y-1/2 text-slate-400 dark:text-slate-500" size={20} />
          <input
            type="text"
            placeholder="Search health data..."
            className="modern-search"
          />
        </div>
        
        {/* Action Buttons */}
        <div className="flex items-center gap-4">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => {
              setActiveModal('meal');
              setIsFoodScannerOpen(true);
            }}
            className="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition-colors flex items-center gap-2"
          >
            <Utensils size={18} />
            Meal Scanner
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => {
              setActiveModal('mood');
              setIsMoodScannerOpen(true);
            }}
            className="px-4 py-2 bg-purple-500 text-white rounded-lg hover:bg-purple-600 transition-colors flex items-center gap-2"
          >
            <Smile size={18} />
            Mood Tracker
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => {
              setActiveModal('ai');
              setIsAIAssistantOpen(true);
            }}
            className="px-4 py-2 bg-indigo-500 text-white rounded-lg hover:bg-indigo-600 transition-colors flex items-center gap-2"
          >
            <Bot size={18} />
            AI Buddy
          </motion.button>
        </div>

        
        {/* Right Side Controls */}
        <div className="flex items-center gap-3">
          {/* Theme Toggle */}
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={toggleTheme}
            className="p-3 rounded-theme bg-surface hover:bg-surface-hover text-text-secondary transition-theme"
          >
            {isDarkMode ? <Sun /> : <Moon />}
          </motion.button>

          {/* Notifications */}
          <div className="relative" ref={notificationRef}>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setIsNotificationOpen(!isNotificationOpen)}
              className="p-3 rounded-theme bg-surface hover:bg-surface-hover text-text-secondary transition-theme relative"
            >
              <Bell />
              {unreadCount > 0 &&
                <span className="absolute -top-1 -right-1 w-5 h-5 bg-danger text-on-danger text-xs rounded-full flex items-center justify-center">
                  {unreadCount > 9 ? '9+' : unreadCount}
                </span>
              }
            </motion.button>

            <AnimatePresence>
              {isNotificationOpen &&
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
                    {notifications.map((notification) =>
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
                    )}
                  </div>
                  <div className="p-3 border-t border-surface-border">
                    <button className="btn btn--ghost w-full text-sm">
                      View All Notifications
                    </button>
                  </div>
                </motion.div>
              }
            </AnimatePresence>
          </div>

          {/* User Profile */}
          <div className="relative" ref={profileRef}>
            <button
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              className="user-profile-btn"
            >
              <img
                src={userAvatar}
                alt={userName}
                className="user-avatar-img"
              />
              <div className="user-info hidden lg:flex">
                <span className="user-greeting">Welcome back</span>
                <span className="user-name">{userName}</span>
              </div>
            </button>

            {isProfileOpen && (
              <div className="dropdown-modern profile-dropdown-modern">
                {/* Enhanced Profile Header */}
                <div className="profile-header-card">
                  <div className="profile-user-badge">
                    <img
                      src={userAvatar}
                      alt={userName}
                      className="profile-avatar-large"
                    />
                    <div className="profile-user-details">
                      <div className="profile-welcome-text">Hello,</div>
                      <div className="profile-user-name">{userName}</div>
                      <div className="profile-user-email">{user?.email}</div>
                    </div>
                  </div>
                  <div className="profile-status-badge">
                    <span className="status-dot"></span>
                    Active Now
                  </div>
                </div>

                {/* Menu Items */}
                <div>
                  <button
                    className="dropdown-item"
                    onClick={() => {
                      setIsAvatarSettingsOpen(true);
                      setIsProfileOpen(false);
                    }}
                  >
                    <Settings size={18} />
                    Avatar Settings
                  </button>
                  <button
                    className="dropdown-item"
                    onClick={() => {
                      onNavClick?.('UserProfile');
                      setIsProfileOpen(false);
                    }}
                  >
                    <UserCircle size={18} />
                    View Profile
                  </button>
                  <button className="dropdown-item">
                    <Star size={18} />
                    Subscription Status
                  </button>
                  <button
                    className="dropdown-item danger"
                    onClick={() => {
                      logout();
                      onLogout();
                    }}
                  >
                    <svg className="w-[18px] h-[18px]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                    </svg>
                    Logout
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Food Scanner Modal */}
      <AnimatePresence>
        {isFoodScannerOpen &&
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
                <FoodScannerModal
                  isOpen={isFoodScannerOpen}
                  onClose={() => setIsFoodScannerOpen(false)}
                  onScanComplete={handleScanComplete}
                />
              </div>
            </motion.div>
          </motion.div>
        }
      </AnimatePresence>

      {/* New Mood Scanner Modal */}
      <NewMoodScannerModal
        isOpen={isMoodScannerOpen}
        onClose={() => setIsMoodScannerOpen(false)}
      />

      {/* AI Buddy Chat Modal */}
      <AIBuddyChatModal
        isOpen={isAIAssistantOpen}
        onClose={() => setIsAIAssistantOpen(false)}
      />

      {/* Results Modal */}
      <AnimatePresence>
        {isResultsModalOpen && scanResults &&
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
                  {scanResults.type === 'food' &&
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
                  }

                  {/* Mood Results */}
                  {scanResults.type === 'mood' &&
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
                  }

                  {/* AI Results */}
                  {scanResults.type === 'ai' &&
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
                              Review recommendations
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
                  }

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
        }
      </AnimatePresence>

      {/* Avatar Settings Modal */}
      <AvatarSettingsModal
        isOpen={isAvatarSettingsOpen}
        onClose={() => setIsAvatarSettingsOpen(false)}
        currentAvatar={userAvatar}
        onSave={handleAvatarSave}
      />

      {/* Styles */}
      <style>{`
        /* Modern Header Styles */
        .modern-header {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          backdrop-filter: blur(20px) saturate(180%);
          border-bottom: 1px solid rgba(255, 255, 255, 0.1);
          box-shadow: 0 8px 32px rgba(102, 126, 234, 0.15);
          position: relative;
          overflow: hidden;
        }

        .modern-header::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
          pointer-events: none;
        }

        .dark .modern-header {
          background: linear-gradient(135deg, #1a1c3d 0%, #2d3561 100%);
          border-bottom: 1px solid rgba(255, 255, 255, 0.05);
          box-shadow: 0 8px 32px rgba(26, 28, 61, 0.4);
        }

        .dark .modern-header::before {
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.02) 100%);
        }

        /* Modern Search */
        .modern-search-container {
          position: relative;
          width: 320px;
        }

        .modern-search {
          width: 100%;
          padding: 12px 16px 12px 48px;
          background: rgba(255, 255, 255, 0.15);
          border: 2px solid rgba(255, 255, 255, 0.2);
          border-radius: 16px;
          font-size: 14px;
          color: white;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
          backdrop-filter: blur(10px);
        }

        .modern-search::placeholder {
          color: rgba(255, 255, 255, 0.7);
        }

        .modern-search:focus {
          background: rgba(255, 255, 255, 0.25);
          border-color: rgba(255, 255, 255, 0.4);
          box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.1);
          outline: none;
        }

        .dark .modern-search {
          background: rgba(255, 255, 255, 0.1);
          border-color: rgba(255, 255, 255, 0.15);
          color: white;
        }

        .dark .modern-search:focus {
          background: rgba(255, 255, 255, 0.2);
          border-color: rgba(255, 255, 255, 0.3);
          box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.05);
        }

        .modern-search-container .text-slate-400,
        .modern-search-container .text-slate-500 {
          color: rgba(255, 255, 255, 0.7) !important;
        }

        /* Exploding Buttons */
        .exploding-btn {
          position: relative;
          display: flex;
          align-items: center;
          gap: 10px;
          padding: 14px 28px;
          font-size: 15px;
          font-weight: 600;
          color: white;
          border: none;
          border-radius: 16px;
          cursor: pointer;
          overflow: hidden;
          box-shadow: 0 4px 14px rgba(0, 0, 0, 0.15);
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .exploding-btn:hover {
          box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2);
          transform: scale(1.05) translateY(-2px);
        }

        .exploding-btn:active {
          transform: scale(0.95);
        }

        .exploding-btn .btn-icon {
          width: 22px;
          height: 22px;
          stroke-width: 2.5;
        }

        .exploding-btn .btn-text {
          font-size: 15px;
          letter-spacing: 0.3px;
        }

        .gradient-meal {
          background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
          box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
        }

        .gradient-mood {
          background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
          box-shadow: 0 4px 15px rgba(79, 172, 254, 0.3);
        }

        .gradient-ai {
          background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
          box-shadow: 0 4px 15px rgba(67, 233, 123, 0.3);
        }

        .exploding-btn:hover {
          box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
          transform: scale(1.05) translateY(-2px);
        }



        /* User Profile Button */
        .user-profile-btn {
          display: flex;
          align-items: center;
          gap: 12px;
          padding: 8px 16px 8px 8px;
          background: rgba(255, 255, 255, 0.15);
          border: 1px solid rgba(255, 255, 255, 0.2);
          border-radius: 14px;
          cursor: pointer;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
          backdrop-filter: blur(10px);
        }

        .user-profile-btn:hover {
          background: rgba(255, 255, 255, 0.25);
          border-color: rgba(255, 255, 255, 0.4);
          transform: translateY(-2px);
          box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }

        .dark .user-profile-btn {
          background: rgba(255, 255, 255, 0.1);
          border-color: rgba(255, 255, 255, 0.15);
        }

        .dark .user-profile-btn:hover {
          background: rgba(255, 255, 255, 0.2);
          border-color: rgba(255, 255, 255, 0.3);
        }

        .user-avatar-img {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          object-fit: cover;
          border: 2px solid rgba(255, 255, 255, 0.5);
          box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        }

        .dark .user-avatar-img {
          border-color: rgba(71, 85, 105, 0.5);
        }

        .user-info {
          display: flex;
          flex-direction: column;
          align-items: flex-start;
        }

        .user-greeting {
          font-size: 11px;
          font-weight: 500;
          color: rgba(255, 255, 255, 0.8);
          text-transform: uppercase;
          letter-spacing: 0.5px;
        }

        .dark .user-greeting {
          color: rgba(255, 255, 255, 0.7);
        }

        .user-name {
          font-size: 14px;
          font-weight: 600;
          color: white;
          line-height: 1.2;
        }

        .dark .user-name {
          color: white;
        }

        /* Dropdown Menus */
        .dropdown-modern {
          position: absolute;
          top: calc(100% + 12px);
          right: 0;
          min-width: 280px;
          background: white;
          border-radius: 18px;
          box-shadow: 0 20px 60px rgba(0, 0, 0, 0.12);
          border: 1px solid rgba(226, 232, 240, 0.8);
          overflow: hidden;
          z-index: 50;
        }

        .dark .dropdown-modern {
          background: #1e293b;
          border-color: rgba(51, 65, 85, 0.8);
        }

        .dropdown-item {
          display: flex;
          align-items: center;
          gap: 12px;
          width: 100%;
          padding: 14px 20px;
          background: transparent;
          border: none;
          cursor: pointer;
          transition: all 0.2s ease;
          font-size: 14px;
          font-weight: 500;
          color: #334155;
        }

        .dark .dropdown-item {
          color: #e2e8f0;
        }

        .dropdown-item:hover {
          background: rgba(241, 245, 249, 0.8);
        }

        .dark .dropdown-item:hover {
          background: rgba(51, 65, 85, 0.8);
        }

        .dropdown-item.danger {
          color: #ef4444;
        }

        .dropdown-item.danger:hover {
          background: rgba(254, 226, 226, 0.5);
        }

        .dark .dropdown-item.danger:hover {
          background: rgba(127, 29, 29, 0.3);
        }

        /* Profile Dropdown Enhancement */
        .profile-dropdown-modern {
          min-width: 260px;
        }

        .profile-header-card {
          padding: 20px;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          border-bottom: none;
          position: relative;
          overflow: hidden;
        }

        .profile-header-card::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          right: 0;
          bottom: 0;
          background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
          pointer-events: none;
        }

        .profile-user-badge {
          display: flex;
          align-items: center;
          gap: 14px;
          margin-bottom: 12px;
        }

        .profile-avatar-large {
          width: 56px;
          height: 56px;
          border-radius: 16px;
          object-fit: cover;
          border: 3px solid rgba(255, 255, 255, 0.3);
          box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }

        .profile-user-details {
          flex: 1;
        }

        .profile-welcome-text {
          font-size: 12px;
          font-weight: 600;
          color: rgba(255, 255, 255, 0.9);
          text-transform: uppercase;
          letter-spacing: 0.8px;
          margin-bottom: 4px;
        }

        .profile-user-name {
          font-size: 18px;
          font-weight: 700;
          color: white;
          line-height: 1.2;
        }

        .profile-user-email {
          font-size: 12px;
          color: rgba(255, 255, 255, 0.8);
          margin-top: 4px;
        }

        .profile-status-badge {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          padding: 6px 12px;
          background: rgba(255, 255, 255, 0.2);
          border-radius: 20px;
          font-size: 11px;
          font-weight: 600;
          color: white;
          backdrop-filter: blur(10px);
        }

        .status-dot {
          width: 6px;
          height: 6px;
          background: #10b981;
          border-radius: 50%;
          animation: pulse-dot 2s ease-in-out infinite;
        }

        @keyframes pulse-dot {
          0%, 100% { opacity: 1; transform: scale(1); }
          50% { opacity: 0.7; transform: scale(1.2); }
        }
      `}</style>
    </>
  );
};

export default NewHeader;