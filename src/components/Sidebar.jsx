import React from 'react';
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

const NavItem = ({ icon, text, active, isCollapsed, to }) => (
    <Link 
        to={to} 
        className={`flex items-center ${isCollapsed ? 'justify-center' : ''} p-3 my-1 rounded-lg transition-colors duration-200 relative group ${active ? 'bg-[#76c14b]/10 text-[#76c14b]' : 'text-gray-600 hover:bg-gray-100'}`}
    >
      <span className={isCollapsed ? '' : 'flex-shrink-0'}>
        {icon}
      </span>
      <AnimatePresence>
      {!isCollapsed && (
          <motion.span 
              initial={{ opacity: 0, width: 0 }}
              animate={{ opacity: 1, width: 'auto', marginLeft: '1rem' }}
              exit={{ opacity: 0, width: 0, marginLeft: 0 }}
              transition={{ duration: 0.2 }}
              className="font-semibold overflow-hidden whitespace-nowrap"
          >
              {text}
          </motion.span>
      )}
      </AnimatePresence>
      {isCollapsed && (
          <span className="absolute left-full ml-4 px-2 py-1 bg-gray-800 text-white text-xs rounded-md opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none z-40">
              {text}
          </span>
      )}
    </Link>
);

const Sidebar = ({ isCollapsed, setIsCollapsed, activePage }) => {
    const navigate = useNavigate();
    
    const onNavClick = (page) => {
        if (page === 'Landing') {
            navigate('/');
        }
    };
    
    const navItems = [
      { id: 'Dashboard', icon: <Home size={20} />, text: 'Dashboard', path: '/dashboard' },
      { id: 'Insight', icon: <BarChart2 size={20} />, text: 'Insight', path: '/insights' },
      { id: 'WellnessJournal', icon: <BookOpen size={20} />, text: 'Wellness Journal', path: '/wellness-journal' },
      { id: 'MealTracking', icon: <Coffee size={20} />, text: 'Meal Tracking', path: '/meal-tracking' },
      { id: 'JoyMood', icon: <Smile size={20} />, text: 'JoyMood', path: '/mood' },
      { id: 'Activities', icon: <Zap size={20} />, text: 'Activities', path: '/activities' },
      { id: 'AIBuddy', icon: <Bot size={20} />, text: 'AI Buddy', path: '/ai-buddy' },
      { id: 'Rewards', icon: <Gift size={20} />, text: 'Rewards', path: '/rewards' },
      { id: 'Community', icon: <Users size={20} />, text: 'Community', path: '/community' },
    ];
  
    return (
      <motion.div
        animate={{ width: isCollapsed ? "5.5rem" : "16rem" }}
        transition={{ duration: 0.3, ease: "easeInOut" }}
        className="bg-gray-100 flex flex-col h-screen py-4 px-4 sticky top-0"
      >
          <div 
              className={`flex items-center h-16 shrink-0 ${isCollapsed ? 'justify-center' : 'pl-2'} cursor-pointer hover:bg-gray-50 rounded-lg transition-colors duration-200`}
              onClick={() => onNavClick('Landing')}
          >
               <div 
                   className="w-12 h-12 bg-gradient-to-r from-green-400 to-blue-500 rounded-lg flex items-center justify-center text-white font-bold text-xl hover:from-green-500 hover:to-blue-600 transition-all duration-200 shadow-lg"
               >
                   K
               </div>
              <AnimatePresence>
                  {!isCollapsed && (
                      <motion.div 
                          initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
                          className="ml-3"
                      >
                          <h1 className="text-md font-bold text-gray-800 hover:text-green-600 transition-colors duration-200">Kawkaw Track</h1>
                          <p className="text-xs text-gray-500">Wellness Platform</p>
                      </motion.div>
                  )}
              </AnimatePresence>
          </div>
        
          <nav className="mt-8 space-y-1">
              {navItems.map(item => (
                  <NavItem 
                      key={item.id}
                      icon={item.icon}
                      text={item.text}
                      active={activePage === item.id}
                      isCollapsed={isCollapsed}
                      to={item.path}
                  />
              ))}
          </nav>
          
          {/* Bottom Section */}
          <div className="mt-auto">
              <div className="border-t my-2"></div>
              
              <div 
                  className={`flex items-center ${isCollapsed ? 'justify-center' : ''} p-3 my-1 rounded-lg transition-colors duration-200 relative group text-gray-600 hover:bg-gray-100 cursor-pointer`}
                  onClick={() => setIsCollapsed(!isCollapsed)}
              >
                  <span className={isCollapsed ? '' : 'flex-shrink-0'}>
                      {isCollapsed ? <ChevronRight size={20} /> : <ChevronLeft size={20} />}
                  </span>
                  <AnimatePresence>
                  {!isCollapsed && (
                      <motion.span 
                          initial={{ opacity: 0, width: 0 }}
                          animate={{ opacity: 1, width: 'auto', marginLeft: '1rem' }}
                          exit={{ opacity: 0, width: 0, marginLeft: 0 }}
                          transition={{ duration: 0.2 }}
                          className="font-semibold overflow-hidden whitespace-nowrap"
                      >
                          {isCollapsed ? "Show" : "Hide"}
                      </motion.span>
                  )}
                  </AnimatePresence>
              </div>

              {/* Settings and Support */}
              <div className="space-y-1">
                  <NavItem icon={<HelpCircle size={20} />} text="Support" to="/support" isCollapsed={isCollapsed} active={activePage === 'Support'}/>
                  <NavItem icon={<Settings size={20} />} text="Settings" to="/settings" isCollapsed={isCollapsed} active={activePage === 'Settings'}/>
              </div>
          </div>
      </motion.div>
    );
};

export default Sidebar;