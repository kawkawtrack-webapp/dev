import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Search, Sun, Moon, Bell, ChevronDown, User, Settings, HelpCircle, LogOut, Bot, Utensils, Smile } from 'lucide-react';
import { useTheme } from '../contexts/ThemeContext';
import { useAuth } from '../contexts/AuthContext';
import AvatarSettingsModal from './AvatarSettingsModal';
import FoodScannerModal from './modals/FoodScannerModal';
import NewMoodScannerModal from './modals/NewMoodScannerModal';
import AIAssistantModal from './modals/AIAssistantModal';
import ResultsModal from './modals/ResultsModal';

const NewHeader = ({ onLogout }) => {
  const { isDarkMode, toggleTheme } = useTheme();
  const { user, isLoading, logout } = useAuth();
  const [isNotificationOpen, setIsNotificationOpen] = useState(false);
  const [isProfileOpen, setIsProfileOpen] = useState(false);
  const [unreadCount] = useState(3);

  // Modal states
  const [isFoodScannerOpen, setIsFoodScannerOpen] = useState(false);
  const [isMoodScannerOpen, setIsMoodScannerOpen] = useState(false);
  const [isAIAssistantOpen, setIsAIAssistantOpen] = useState(false);
  const [isAvatarSettingsOpen, setIsAvatarSettingsOpen] = useState(false);

  // Results modal states
  const [isResultsModalOpen, setIsResultsModalOpen] = useState(false);
  const [scanResults, setScanResults] = useState(null);

  // Avatar state - use user's avatar from context or fallback
  const [userAvatar, setUserAvatar] = useState(() => {
    return localStorage.getItem('userAvatar') || "https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?q=80&w=1887&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D";
  });

  // Update avatar when user data changes
  useEffect(() => {
    if (user && user.avatar_url) {
      setUserAvatar(user.avatar_url);
    }
  }, [user]);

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
    setUserAvatar(avatarUrl);
    localStorage.setItem('userAvatar', avatarUrl);
  };

  // Prevent body scroll when modal is open
  useEffect(() => {
    if (isFoodScannerOpen || isMoodScannerOpen || isAIAssistantOpen || isResultsModalOpen || isAvatarSettingsOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'unset';
    }
    return () => {
      document.body.style.overflow = 'unset';
    };
  }, [isFoodScannerOpen, isMoodScannerOpen, isAIAssistantOpen, isResultsModalOpen, isAvatarSettingsOpen]);

  // Handle scan results
  const handleScanComplete = (results) => {
    setScanResults(results);
    setIsFoodScannerOpen(false);
    setIsMoodScannerOpen(false);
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
            className="btn btn--success btn--xl"
          >
            <Utensils className="btn-icon mr-2" />
            Meal Scanner
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsMoodScannerOpen(true)}
            className="btn btn--secondary btn--xl"
          >
            <Smile className="btn-icon mr-2" />
            Mood Scanner
          </motion.button>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsAIAssistantOpen(true)}
            className="btn btn--primary btn--xl"
          >
            <Bot className="btn-icon mr-2" />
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
                            'bg-info'
                          }`}></div>
                          <div className="flex-1">
                            <h4 className="font-semibold text-text-primary text-sm">{notification.title}</h4>
                            <p className="text-text-secondary text-sm">{notification.message}</p>
                            <p className="text-text-tertiary text-xs mt-1">{notification.time}</p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                  <div className="p-2 bg-surface-hover/50">
                    <button className="w-full text-center text-sm py-2 text-primary font-semibold hover:bg-primary/10 rounded-theme-md transition-theme">
                      Mark all as read
                    </button>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>

          <div className="h-8 w-px bg-surface-border"></div>

          <div className="relative" ref={profileRef}>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => setIsProfileOpen(!isProfileOpen)}
              className="flex items-center space-x-3"
            >
              <img
                src={userAvatar}
                alt="User Avatar"
                className="w-10 h-10 rounded-full object-cover border-2 border-primary"
              />
              <div>
                <p className="font-semibold text-sm text-text-primary">
                  {user ? user.full_name || user.email : 'Loading...'}
                </p>
                <p className="text-xs text-text-secondary">Premium User</p>
              </div>
              <ChevronDown className={`transition-transform ${isProfileOpen ? 'rotate-180' : ''}`} />
            </motion.button>

            <AnimatePresence>
              {isProfileOpen && (
                <motion.div
                  initial={{ opacity: 0, y: -10, scale: 0.95 }}
                  animate={{ opacity: 1, y: 0, scale: 1 }}
                  exit={{ opacity: 0, y: -10, scale: 0.95 }}
                  transition={{ duration: 0.2 }}
                  className="absolute right-0 mt-2 w-64 rounded-theme-lg shadow-theme-lg border z-50 bg-surface border-surface-border"
                >
                  <div className="p-4 border-b border-surface-border">
                    <p className="font-semibold text-text-primary">
                      {user ? user.full_name || user.email : 'Loading...'}
                    </p>
                    <p className="text-sm text-text-secondary">
                      {user ? user.email : 'Loading...'}
                    </p>
                  </div>
                  <div className="p-2">
                    <button className="w-full text-left px-3 py-2 rounded-theme-md hover:bg-surface-hover transition-theme flex items-center">
                      <User className="mr-3" /> Profile
                    </button>
                    <button 
                      onClick={() => setIsAvatarSettingsOpen(true)}
                      className="w-full text-left px-3 py-2 rounded-theme-md hover:bg-surface-hover transition-theme flex items-center"
                    >
                      <Settings className="mr-3" /> Avatar Settings
                    </button>
                    <button className="w-full text-left px-3 py-2 rounded-theme-md hover:bg-surface-hover transition-theme flex items-center">
                      <HelpCircle className="mr-3" /> Help & Support
                    </button>
                  </div>
                  <div className="p-2 border-t border-surface-border">
                    <button 
                      onClick={() => {
                        logout();
                        onLogout();
                      }}
                      className="w-full text-left px-3 py-2 rounded-theme-md hover:bg-danger/10 text-danger transition-theme flex items-center"
                    >
                      <LogOut className="mr-3" /> Logout
                    </button>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </div>
      </header>

      {/* Modals */}
      <FoodScannerModal 
        isOpen={isFoodScannerOpen} 
        onClose={() => setIsFoodScannerOpen(false)} 
        onScanComplete={handleScanComplete} 
      />
      
      <NewMoodScannerModal 
        isOpen={isMoodScannerOpen} 
        onClose={() => setIsMoodScannerOpen(false)} 
        onScanComplete={handleScanComplete} 
      />

      <AIAssistantModal 
        isOpen={isAIAssistantOpen} 
        onClose={() => setIsAIAssistantOpen(false)} 
        onScanComplete={handleScanComplete}
      />

      <ResultsModal 
        isOpen={isResultsModalOpen} 
        onClose={() => setIsResultsModalOpen(false)} 
        scanResults={scanResults} 
      />

      <AvatarSettingsModal
        isOpen={isAvatarSettingsOpen}
        onClose={() => setIsAvatarSettingsOpen(false)}
        currentAvatar={userAvatar}
        onSave={handleAvatarSave}
      />
    </>
  );
};

export default NewHeader;