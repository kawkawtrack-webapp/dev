import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Rocket,
  Smile,
  Calendar,
  ChevronLeft,
  ChevronRight,
  Sparkle,
  Activity,
} from 'lucide-react';

import NewMoodScannerModal from './modals/NewMoodScannerModal';

const UpgradeCard = () => (
    <motion.div
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        className="p-4 bg-[#76c14b]/10 rounded-lg text-center mb-4"
    >
        <div className="w-12 h-12 bg-[#76c14b]/20 text-[#76c14b] rounded-full flex items-center justify-center mx-auto">
            <Rocket />
        </div>
        <h4 className="font-bold mt-3">Upgrade to Pro</h4>
        <p className="text-xs mt-1">Get access to all features and premium content.</p>
        <button className="w-full mt-3 bg-[#76c14b] text-white font-semibold py-2 rounded-full hover:bg-opacity-90 transition-colors">Upgrade</button>
    </motion.div>
);

const MoodTracker = () => {
    const [mood, setMood] = useState('Happy');
    const [isMoodModalOpen, setIsMoodModalOpen] = useState(false);
    const moods = ['Happy', 'Calm', 'Tired', 'Stressed', 'Sad', 'Energetic'];
    const emojis = {'Happy': '😊', 'Calm': '😌', 'Tired': '😫', 'Stressed': '😥', 'Sad': '😢', 'Energetic': '🔥'};

    return (
        <div className="mt-4">
            <h3 className="font-semibold mb-2 flex items-center text-text-primary"><Smile className="mr-2 text-warning"/>Mood Tracker</h3>
            <p className="text-sm text-text-secondary mb-4">How are you feeling today?</p>
            <div className="grid grid-cols-3 gap-2">
                {moods.map(m => (
                    <button 
                        key={m}
                        onClick={() => setMood(m)}
                        className={`p-2 rounded-theme text-center text-sm border-2 transition-theme ${mood === m ? 'border-warning bg-warning/10' : 'border-transparent bg-surface-hover'}`}
                    >
                        <span className="text-2xl">{emojis[m]}</span>
                        <p className="font-semibold mt-1 text-text-primary">{m}</p>
                    </button>
                ))}
            </div>
            <div className="bg-surface-hover p-3 rounded-theme mt-4 text-sm">
                <strong className="text-text-primary">Current Status:</strong> <span className="font-semibold text-warning">{mood}</span> | Energy: 7.5/10 | Stress: 4.2/10
            </div>
            <div className="mt-4 space-y-3 text-sm">
                <div>
                    <label className="font-semibold text-text-primary">Energy Level: 7.5/10</label>
                    <input type="range" min="0" max="10" defaultValue="7.5" className="w-full h-2 bg-surface-border rounded-theme appearance-none cursor-pointer"/>
                </div>
                 <div>
                    <label className="font-semibold text-text-primary">Stress Level: 4.2/10</label>
                    <input type="range" min="0" max="10" defaultValue="4.2" className="w-full h-2 bg-surface-border rounded-theme appearance-none cursor-pointer"/>
                </div>
            </div>
            <textarea className="w-full border border-surface-border rounded-theme p-2 mt-4 text-sm bg-surface text-text-primary" placeholder="Notes (optional)..."></textarea>
            <button onClick={() => setIsMoodModalOpen(true)} className="btn btn--warning w-full mt-2">Log Mood & Wellness</button>
      <NewMoodScannerModal isOpen={isMoodModalOpen} onClose={() => setIsMoodModalOpen(false)} />
        </div>
    );
};

const CalendarComponent = () => {
    const days = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
    const dates = [30, 31, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 1, 2, 3];
    const today = 12;

    return (
        <div className="mt-4">
            <div className="flex items-center justify-between mb-2">
                <h3 className="font-semibold flex items-center text-text-primary"><Calendar className="mr-2" />October 2025</h3>
            </div>
            <div className="grid grid-cols-7 gap-y-2 text-center text-xs text-text-tertiary">
                {days.map((day, index) => <div key={`day-${index}`}>{day}</div>)}
            </div>
            <div className="grid grid-cols-7 gap-1 mt-2 text-center text-sm">
                {dates.map((date, i) => {
                    const isCurrentMonth = i > 1 && i < 32;
                    const isToday = date === today && isCurrentMonth;
                    return (
                        <div key={`date-${i}`} className={`p-1.5 rounded-full cursor-pointer transition-theme ${isCurrentMonth ? 'text-text-primary' : 'text-text-tertiary'} ${isToday ? 'bg-primary text-on-primary' : 'hover:bg-surface-hover'}`}>{date}</div>
                    );
                })}
            </div>
        </div>
    );
}

const RightPanel = () => {
    const [isOpen, setIsOpen] = useState(true);
    const [activeSection, setActiveSection] = useState('calendar');
    
    const scrollToSection = (section) => {
        setActiveSection(section);
        if (!isOpen) {
            setIsOpen(true);
        }
    };

    return (
        <motion.div 
            animate={{ width: isOpen ? '24rem' : '5rem' }}
            transition={{ duration: 0.3, ease: 'easeInOut' }}
            className="bg-gray-100 rounded-theme flex flex-col py-4 px-3 shadow-theme border border-surface-border relative"
            style={{ minHeight: '400px' }}
        >
            {/* Toggle Button - Similar to Sidebar */}
            <div className="mb-4">
                <button 
                    onClick={() => setIsOpen(!isOpen)}
                    className={`flex items-center ${!isOpen ? 'justify-center' : ''} p-3 my-1 rounded-lg transition-colors duration-200 relative group w-full text-gray-600 hover:bg-gray-100`}
                >
                    <span className={!isOpen ? '' : 'flex-shrink-0'}>
                        {isOpen ? <ChevronRight /> : <ChevronLeft />}
                    </span>
                    <AnimatePresence>
                        {isOpen && (
                            <motion.span 
                                initial={{ opacity: 0, width: 0 }}
                                animate={{ opacity: 1, width: 'auto', marginLeft: '1rem' }}
                                exit={{ opacity: 0, width: 0, marginLeft: 0 }}
                                transition={{ duration: 0.2 }}
                                className="font-semibold overflow-hidden whitespace-nowrap"
                            >
                                Hide
                            </motion.span>
                        )}
                    </AnimatePresence>
                    {!isOpen && (
                        <span className="absolute right-full mr-4 px-2 py-1 bg-gray-800 text-white text-xs rounded-md opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap pointer-events-none z-40">
                            Show
                        </span>
                    )}
                </button>
            </div>

            {/* Collapsed State - Icon Buttons */}
            <AnimatePresence>
                {!isOpen && (
                    <motion.div 
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        transition={{ duration: 0.3, delay: 0.1 }}
                        className="flex flex-col items-center gap-3 flex-1"
                    >
                        <button
                            onClick={() => scrollToSection('calendar')}
                            className={`w-11 h-11 rounded-theme flex flex-col items-center justify-center transition-all duration-200 ${
                                activeSection === 'calendar'
                                    ? 'text-primary'
                                    : 'text-gray-500 hover:text-primary'
                            }`}
                            title="Calendar"
                        >
                            <Calendar style={{ fontSize: '36px' }} />
                            <span className="text-[10px] font-semibold mt-0.5">12</span>
                        </button>

                        <button
                            onClick={() => scrollToSection('mood')}
                            className={`w-11 h-11 rounded-theme flex flex-col items-center justify-center transition-all duration-200 ${
                                activeSection === 'mood'
                                    ? 'text-warning'
                                    : 'text-gray-500 hover:text-warning'
                            }`}
                            title="Mood Tracker"
                        >
                            <Smile style={{ fontSize: '36px' }} />
                            <span className="text-sm">😊</span>
                        </button>

                        <button
                            onClick={() => scrollToSection('ai')}
                            className={`w-11 h-11 rounded-theme flex flex-col items-center justify-center transition-all duration-200 ${
                                activeSection === 'ai'
                                    ? 'text-danger'
                                    : 'text-gray-500 hover:text-danger'
                            }`}
                            title="AI Insights"
                        >
                            <Sparkle style={{ fontSize: '36px' }} />
                            <span className="text-[9px] font-semibold mt-0.5">AI</span>
                        </button>

                        <button
                            onClick={() => scrollToSection('events')}
                            className={`w-11 h-11 rounded-theme flex flex-col items-center justify-center transition-all duration-200 ${
                                activeSection === 'events'
                                    ? 'text-info'
                                    : 'text-gray-500 hover:text-info'
                            }`}
                            title="Events"
                        >
                            <Activity className="w-6 h-6" />
                            <span className="text-[9px] font-semibold mt-0.5">Events</span>
                        </button>

                        <div className="border-t border-surface-border w-full my-2"></div>

                        <button
                            onClick={() => scrollToSection('contacts')}
                            className={`w-11 h-11 rounded-theme flex flex-col items-center justify-center transition-all duration-200 ${
                                activeSection === 'contacts'
                                    ? 'text-success'
                                    : 'text-gray-500 hover:text-success'
                            }`}
                            title="Emergency Contacts"
                        >
                            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 2.493A1 1 0 018.618 7h2.764a1 1 0 01.948-.684l1.498-2.493A1 1 0 0114.28 5H17a2 2 0 012 2v10a2 2 0 01-2 2H5a2 2 0 01-2-2V5z" />
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 8h2M8 8h2m-4 0h.01M12 16h.01" />
                            </svg>
                            <span className="text-[9px] font-semibold mt-0.5">SOS</span>
                        </button>
                    </motion.div>
                )}
            </AnimatePresence>

            {/* Expanded State - Full Content */}
            <AnimatePresence>
                {isOpen && (
                    <motion.div
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0, transition: { delay: 0.2, duration: 0.3 } }}
                        exit={{ opacity: 0, x: 20 }}
                        className="flex-1 overflow-y-auto pr-2 scrollbar-thin scrollbar-thumb-surface-border scrollbar-track-transparent mt-4"
                    >
                        {/* Upgrade Card at the top */}
                        <UpgradeCard />
                        
                        <div className="flex justify-between items-center mt-4">
                            <div>
                                <h2 className="font-bold text-xl text-text-primary">Today's Wellness</h2>
                                <p className="text-sm text-text-secondary">Wed, Oct 12, 2025</p>
                            </div>
                            <button className="btn btn--primary text-sm">Submit</button>
                        </div>
                        
                        <div id="ai-section" className="mt-4 border-t border-surface-border pt-4">
                            <h3 className="font-semibold mb-2 flex items-center text-text-primary">
                                <Sparkle className="mr-2 text-danger"/>AI Insights
                            </h3>
                            <div className="text-sm text-text-secondary bg-surface-hover p-3 rounded-theme space-y-2">
                                <p><strong className="text-text-primary">Nutrition:</strong> Your mood seems lower on days with less protein. Try Greek yogurt or almonds.</p>
                                <p><strong className="text-text-primary">Hydration:</strong> Almost at your goal! Try lemon or mint water.</p>
                                <p><strong className="text-text-primary">Stress:</strong> Level is high. Try a 5-min breathing exercise.</p>
                            </div>
                        </div>
                        
                        <div id="mood-section">
                            <MoodTracker />
                        </div>

                        <div className="border-t border-surface-border my-4"></div>

                        <div id="calendar-section">
                            <CalendarComponent />
                        </div>

                        <div id="events-section" className="mt-4">
                            <h3 className="font-semibold mb-2 text-text-primary">Upcoming Events</h3>
                            <div className="text-sm bg-surface-hover p-3 rounded-theme">
                                <p className="font-bold text-text-primary">Weekly Yoga Class</p>
                                <p className="text-xs text-text-secondary">October 15, 2025, 6:00 PM</p>
                            </div>
                        </div>

                        <div id="contacts-section" className="mt-4 border-t border-surface-border pt-4">
                            <h3 className="font-semibold mb-2 text-text-primary">Emergency Contacts</h3>
                            <div className="text-sm space-y-2 text-text-secondary">
                                <p className="text-text-primary">Dr. Sarah Johnson - <span className="text-text-secondary">555-1234</span></p>
                                <p className="text-text-primary">Michael Chen - <span className="text-text-secondary">555-5678</span></p>
                            </div>
                            <button className="text-sm font-semibold text-primary mt-2 hover:text-primary-hover transition-theme">+ Add Contact</button>
                        </div>
                    </motion.div>
                )}
            </AnimatePresence>
        </motion.div>
    );
};

export default RightPanel;