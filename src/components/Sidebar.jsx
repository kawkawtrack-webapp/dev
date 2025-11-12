import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import {
    Home,
    BarChart2,
    BookOpen,
    Coffee,
    Smile,
    Zap,
    Bot,
    Gift,
    Users,
    ChevronLeft,
    ChevronRight,
    HelpCircle,
    Settings
} from 'lucide-react';

const NavItem = ({ icon, text, active, isCollapsed, to, animateIcon = false, iconRotation = 0 }) =>
    <Link
        to={to}
        className={`flex items-center ${isCollapsed ? 'justify-center' : ''} p-2 sm:p-3 my-1 rounded-lg transition-all duration-300 relative group transform hover:scale-105 ${active ? 'bg-gradient-to-r from-[#76c14b]/20 to-[#76c14b]/10 text-[#76c14b] shadow-md' : 'text-gray-600 hover:bg-gradient-to-r hover:from-green-50 hover:to-blue-50 hover:text-green-600 hover:shadow-lg'}`}
    >
      <motion.span
          className={isCollapsed ? '' : 'flex-shrink-0'}
          whileHover={animateIcon ? { rotate: iconRotation } : { rotate: [0, -10, 10, 0] }}
          transition={{ duration: animateIcon ? 0.6 : 0.5 }}
      >
        {icon}
      </motion.span>
      <AnimatePresence>
      {!isCollapsed &&
          <motion.span
              initial={{ opacity: 0, width: 0 }}
              animate={{ opacity: 1, width: 'auto', marginLeft: '0.5rem' }}
              exit={{ opacity: 0, width: 0, marginLeft: 0 }}
              transition={{ duration: 0.2 }}
              className="font-semibold text-sm sm:text-base overflow-hidden whitespace-nowrap ml-2 sm:ml-4"
          >
              {text}
          </motion.span>
      }
      </AnimatePresence>
      {isCollapsed &&
          <motion.span
              className="absolute left-full ml-2 sm:ml-4 px-3 py-2 bg-gradient-to-r from-gray-800 to-gray-700 text-white text-xs rounded-lg opacity-0 group-hover:opacity-100 transition-all duration-300 whitespace-nowrap pointer-events-none z-40 shadow-lg"
              initial={{ scale: 0.8, y: 10 }}
              animate={{ scale: 1, y: 0 }}
              transition={{ duration: 0.2 }}
          >
              {text}
          </motion.span>
      }
    </Link>
;

const Sidebar = ({ isCollapsed, setIsCollapsed, activePage }) => {
    const navigate = useNavigate();
    const [sidebarWidth, setSidebarWidth] = useState('16rem');
    const [iconSize, setIconSize] = useState(20);
    
    // Responsive sidebar sizing based on viewport width
    useEffect(() => {
        const handleResize = () => {
            const vw = window.innerWidth;
            
            if (vw < 640) { // Mobile
                setSidebarWidth(isCollapsed ? '3.5rem' : '14rem');
                setIconSize(isCollapsed ? 16 : 18);
            } else if (vw < 1024) { // Tablet
                setSidebarWidth(isCollapsed ? '4rem' : '15rem');
                setIconSize(isCollapsed ? 18 : 20);
            } else { // Desktop
                setSidebarWidth(isCollapsed ? '5.5rem' : '16rem');
                setIconSize(isCollapsed ? 20 : 20);
            }
        };
        
        handleResize();
        window.addEventListener('resize', handleResize);
        return () => window.removeEventListener('resize', handleResize);
    }, [isCollapsed]);
    
    const onNavClick = (page) => {
        if (page === 'Landing') {
            navigate('/');
        }
    };
    
    const navItems = [
      { id: 'Dashboard', icon: <Home size={iconSize} />, text: 'Dashboard', path: '/dashboard' },
      { id: 'Hydration', icon: <Coffee size={iconSize} />, text: 'Hydration', path: '/hydration' },
      { id: 'Insight', icon: <BarChart2 size={iconSize} />, text: 'Insight', path: '/insights' },
      { id: 'WellnessJournal', icon: <BookOpen size={iconSize} />, text: 'Wellness Journal', path: '/wellness-journal' },
      { id: 'MealTracking', icon: <Coffee size={iconSize} />, text: 'Meal Tracking', path: '/meal-tracking' },
      { id: 'JoyMood', icon: <Smile size={iconSize} />, text: 'JoyMood', path: '/mood' },
      { id: 'Activities', icon: <Zap size={iconSize} />, text: 'Activities', path: '/activities' },
      { id: 'AIBuddy', icon: <Bot size={iconSize} />, text: 'AI Buddy', path: '/ai-buddy' },
      { id: 'Rewards', icon: <Gift size={iconSize} />, text: 'Rewards', path: '/rewards' },
      { id: 'Community', icon: <Users size={iconSize} />, text: 'Community', path: '/community' },
    ];
  
    return (
      <motion.div
        animate={{ width: sidebarWidth }}
        transition={{ duration: 0.3, ease: "easeInOut" }}
        className="bg-gradient-to-b from-gray-50 to-gray-100 flex flex-col h-screen py-3 sm:py-4 px-3 sm:px-4 sticky top-0 z-30 border-r border-gray-200/50"
      >
          <motion.div
              className={`flex items-center h-12 sm:h-16 shrink-0 ${isCollapsed ? 'justify-center' : 'justify-start px-2'} cursor-pointer rounded-xl transition-all duration-300 mx-auto ${isCollapsed ? 'w-fit' : 'w-full'}`}
              onClick={() => onNavClick('Landing')}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
          >
               <motion.div
                   className="w-8 h-8 sm:w-10 sm:h-10 md:w-12 md:h-12 bg-gradient-to-r from-green-400 to-blue-500 rounded-xl flex items-center justify-center text-white font-bold text-sm sm:text-lg md:text-xl shadow-lg"
                   whileHover={{
                       boxShadow: "0 10px 25px rgba(0,0,0,0.2)",
                       background: "linear-gradient(to right, #10b981, #3b82f6)"
                   }}
                   transition={{ duration: 0.3 }}
               >
                   K
               </motion.div>
              <AnimatePresence>
                  {!isCollapsed &&
                      <motion.div
                          initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
                          className="ml-2 sm:ml-3"
                      >
                          <h1 className="text-sm sm:text-md font-bold text-gray-800 hover:text-green-600 transition-colors duration-200">Kawkaw Track</h1>
                          <p className="text-xs text-gray-500 hidden sm:block">Wellness Platform</p>
                      </motion.div>
                  }
              </AnimatePresence>
          </motion.div>
        
          <nav className="mt-6 sm:mt-8 md:mt-10 space-y-2 px-1">
              {navItems.map(item => 
                  <NavItem 
                      key={item.id}
                      icon={item.icon}
                      text={item.text}
                      active={activePage === item.id}
                      isCollapsed={isCollapsed}
                      to={item.path}
                  />
              )}
          </nav>
          
          {/* Bottom Section */}
          <div className="mt-auto px-1">
              <div className="border-t border-gray-300/50 my-3"></div>
              
              <motion.div
                  className={`flex items-center ${isCollapsed ? 'justify-center' : 'justify-start px-2'} p-2 sm:p-3 my-2 rounded-xl transition-all duration-300 relative group text-gray-600 hover:bg-gradient-to-r hover:from-purple-50 hover:to-pink-50 hover:text-purple-600 cursor-pointer transform hover:scale-105 mx-auto ${isCollapsed ? 'w-fit' : 'w-full'}`}
                  onClick={() => setIsCollapsed(!isCollapsed)}
                  whileHover={{ scale: 1.05 }}
                  whileTap={{ scale: 0.95 }}
              >
                  <motion.span
                      className={isCollapsed ? '' : 'flex-shrink-0'}
                      whileHover={{ x: isCollapsed ? [0, 5, 0] : [0, -5, 0] }}
                      transition={{ duration: 0.3 }}
                  >
                      {isCollapsed ? <ChevronRight size={iconSize} /> : <ChevronLeft size={iconSize} />}
                  </motion.span>
                  <AnimatePresence>
                  {!isCollapsed &&
                      <motion.span
                          initial={{ opacity: 0, width: 0 }}
                          animate={{ opacity: 1, width: 'auto', marginLeft: '1rem' }}
                          exit={{ opacity: 0, width: 0, marginLeft: 0 }}
                          transition={{ duration: 0.2 }}
                          className="font-semibold overflow-hidden whitespace-nowrap"
                      >
                          {isCollapsed ? "Show" : "Hide"}
                      </motion.span>
                  }
                  </AnimatePresence>
              </motion.div>

              {/* Settings and Support */}
              <div className="space-y-2 px-1">
                  <NavItem
                      icon={<HelpCircle size={iconSize} />}
                      text="Support"
                      to="/support"
                      isCollapsed={isCollapsed}
                      active={activePage === 'Support'}
                      animateIcon={true}
                      iconRotation={360}
                  />
                  <NavItem
                      icon={<Settings size={iconSize} />}
                      text="Settings"
                      to="/settings"
                      isCollapsed={isCollapsed}
                      active={activePage === 'Settings'}
                      animateIcon={true}
                      iconRotation={180}
                  />
              </div>
          </div>
      </motion.div>
    );
};

export default Sidebar;