import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Icons } from '../assets';

const NavItem = ({ icon, text, active, isCollapsed, onClick }) => (
    <a 
        href="#" 
        onClick={onClick} 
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
    </a>
);



const Sidebar = ({ isCollapsed, setIsCollapsed, activePage, onNavClick }) => {
    
    const navItems = [
      { id: 'Dashboard', icon: <Icons.Home />, text: 'Dashboard' },
      { id: 'Insight', icon: <Icons.Insight />, text: 'Insight' },
      { id: 'WellnessJournal', icon: <Icons.WellnessJournal />, text: 'Wellness Journal' },
      { id: 'MealTracking', icon: <Icons.MealTracking />, text: 'Meal Tracking' },
      { id: 'JoyMood', icon: <Icons.JoyMood />, text: 'JoyMood' },
      { id: 'Activities', icon: <Icons.Activities />, text: 'Activities' },
      { id: 'AIBuddy', icon: <Icons.AIBuddy />, text: 'AI Buddy' },
      { id: 'Rewards', icon: <Icons.Rewards />, text: 'Rewards' },
      { id: 'Community', icon: <Icons.Community />, text: 'Community' },
    ];
  
    return (
      <motion.div
        animate={{ width: isCollapsed ? "5.5rem" : "16rem" }}
        transition={{ duration: 0.3, ease: "easeInOut" }}
        className="bg-gray-100 flex flex-col h-screen py-4 px-4 sticky top-0"
      >
          <div className={`flex items-center h-16 shrink-0 ${isCollapsed ? 'justify-center' : 'pl-2'}`}>
               <div 
                   className="w-12 h-12 bg-gradient-to-r from-green-400 to-blue-500 rounded-lg flex items-center justify-center text-white font-bold text-xl cursor-pointer hover:from-green-500 hover:to-blue-600 transition-all duration-200 shadow-lg"
                   onClick={() => onNavClick('Landing')}
               >
                   K
               </div>
              <AnimatePresence>
                  {!isCollapsed && (
                      <motion.div 
                          initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
                          className="ml-3 cursor-pointer"
                          onClick={() => onNavClick('Landing')}
                      >
                          <h1 className="text-md font-bold text-gray-800 hover:text-green-600 transition-colors duration-200">Kawkaw Track</h1>
                          <p className="text-xs text-gray-500">Wellness Platform</p>
                      </motion.div>
                  )}
              </AnimatePresence>
          </div>
        
          <nav className="flex-1 mt-8 space-y-1">
              {navItems.map(item => (
                  <NavItem 
                      key={item.id}
                      icon={item.icon}
                      text={item.text}
                      active={activePage === item.id}
                      isCollapsed={isCollapsed}
                      onClick={(e) => { e.preventDefault(); onNavClick(item.id); }}
                  />
              ))}
              
              <div className="border-t my-2"></div>
              
              <NavItem 
                  icon={isCollapsed ? <Icons.ChevronRight /> : <Icons.ChevronLeft />} 
                  text={isCollapsed ? "Show" : "Hide"}
                  isCollapsed={isCollapsed} 
                  onClick={(e) => { e.preventDefault(); setIsCollapsed(!isCollapsed); }}
              />
          </nav>
          
          {/* Settings and Support */}
          <div className="mt-auto space-y-1">
              <NavItem icon={<Icons.HelpCircle />} text="Support" isCollapsed={isCollapsed} onClick={(e) => { e.preventDefault(); onNavClick('Support'); }}/>
              <NavItem icon={<Icons.Settings />} text="Settings" isCollapsed={isCollapsed} onClick={(e) => { e.preventDefault(); onNavClick('Settings'); }}/>
          </div>
      </motion.div>
    );
};

export default Sidebar;