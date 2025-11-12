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
  Coffee,
  Zap,
} from 'lucide-react';

import NewMoodScannerModal from './modals/NewMoodScannerModal';

const UpgradeCard = () =>
    <motion.div
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        whileHover={{ scale: 1.02, y: -2 }}
        className="p-6 bg-gradient-to-r from-green-50 to-blue-50 rounded-2xl text-center mb-6 border border-green-200/50 shadow-lg"
    >
        <motion.div
            className="w-16 h-16 bg-gradient-to-r from-green-400 to-blue-500 text-white rounded-2xl flex items-center justify-center mx-auto shadow-lg"
            whileHover={{ rotate: 360, scale: 1.1 }}
            transition={{ duration: 0.6 }}
        >
            <Rocket size={24} />
        </motion.div>
        <h4 className="font-bold mt-4 text-lg text-gray-800">Upgrade to Pro</h4>
        <p className="text-sm mt-2 text-gray-600">Get access to all features and premium content.</p>
        <motion.button
            className="w-full mt-4 bg-gradient-to-r from-green-500 to-blue-500 text-white font-bold py-3 rounded-2xl hover:from-green-600 hover:to-blue-600 transition-all duration-300 shadow-lg"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
        >
            Upgrade Now
        </motion.button>
    </motion.div>
;

const MoodTracker = () => {
    const [mood, setMood] = useState('Happy');
    const [energy, setEnergy] = useState(7.5);
    const [stress, setStress] = useState(4.2);
    const [notes, setNotes] = useState('');
    const [isMoodModalOpen, setIsMoodModalOpen] = useState(false);
    const moods = [
        { name: 'Happy', emoji: '😊', color: 'from-yellow-400 to-orange-400' },
        { name: 'Calm', emoji: '😌', color: 'from-blue-400 to-cyan-400' },
        { name: 'Tired', emoji: '😫', color: 'from-gray-400 to-slate-400' },
        { name: 'Stressed', emoji: '😥', color: 'from-red-400 to-pink-400' },
        { name: 'Sad', emoji: '😢', color: 'from-indigo-400 to-purple-400' },
        { name: 'Energetic', emoji: '🔥', color: 'from-green-400 to-emerald-400' }
    ];

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="mt-6"
        >
            <h3 className="font-bold mb-3 flex items-center text-gray-800">
                <motion.div
                    className="mr-3 p-2 bg-gradient-to-r from-yellow-100 to-orange-100 rounded-xl"
                    whileHover={{ rotate: 360, scale: 1.1 }}
                    transition={{ duration: 0.6 }}
                >
                    <Smile className="text-orange-500" size={20} />
                </motion.div>
                Mood Tracker
            </h3>
            <p className="text-sm text-gray-600 mb-4">How are you feeling today?</p>
            <div className="grid grid-cols-3 gap-3">
                {moods.map(m =>
                    <motion.button
                        key={m.name}
                        onClick={() => setMood(m.name)}
                        className={`p-3 rounded-2xl text-center text-sm border-2 transition-all duration-300 ${
                            mood === m.name
                                ? `border-transparent bg-gradient-to-r ${m.color} text-white shadow-lg scale-105`
                                : 'border-gray-200 bg-white hover:border-gray-300 hover:shadow-md'
                        }`}
                        whileHover={{ scale: 1.05, y: -2 }}
                        whileTap={{ scale: 0.95 }}
                    >
                        <span className="text-2xl block mb-1">{m.emoji}</span>
                        <p className="font-semibold text-xs">{m.name}</p>
                    </motion.button>
                )}
            </div>
            
            <motion.div
                className="bg-gradient-to-r from-blue-50 to-purple-50 p-4 rounded-2xl mt-6 text-sm border border-blue-200/50"
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.5 }}
            >
                <div className="flex justify-between items-center mb-3">
                    <strong className="text-gray-800">Current Status:</strong>
                    <motion.span
                        className={`font-bold px-3 py-1 rounded-full text-white text-xs ${
                            mood === 'Happy' ? 'bg-gradient-to-r from-yellow-400 to-orange-400' :
                            mood === 'Calm' ? 'bg-gradient-to-r from-blue-400 to-cyan-400' :
                            mood === 'Tired' ? 'bg-gradient-to-r from-gray-400 to-slate-400' :
                            mood === 'Stressed' ? 'bg-gradient-to-r from-red-400 to-pink-400' :
                            mood === 'Sad' ? 'bg-gradient-to-r from-indigo-400 to-purple-400' :
                            'bg-gradient-to-r from-green-400 to-emerald-400'
                        }`}
                        whileHover={{ scale: 1.1 }}
                    >
                        {mood}
                    </motion.span>
                </div>
                <div className="grid grid-cols-2 gap-4 text-xs">
                    <div>
                        <label className="font-semibold text-gray-700 flex items-center">
                            <Zap className="mr-1 text-green-500" size={12} />
                            Energy: {energy}/10
                        </label>
                        <motion.input
                            type="range"
                            min="0"
                            max="10"
                            value={energy}
                            onChange={(e) => setEnergy(parseFloat(e.target.value))}
                            className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer mt-1"
                            whileFocus={{ scale: 1.05 }}
                        />
                    </div>
                    <div>
                        <label className="font-semibold text-gray-700 flex items-center">
                            <Activity className="mr-1 text-red-500" size={12} />
                            Stress: {stress}/10
                        </label>
                        <motion.input
                            type="range"
                            min="0"
                            max="10"
                            value={stress}
                            onChange={(e) => setStress(parseFloat(e.target.value))}
                            className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer mt-1"
                            whileFocus={{ scale: 1.05 }}
                        />
                    </div>
                </div>
            </motion.div>
           
            <motion.textarea
                className="w-full border border-gray-200 rounded-2xl p-3 mt-4 text-sm bg-white text-gray-800 resize-none transition-all duration-300 focus:border-blue-400 focus:ring-2 focus:ring-blue-100"
                placeholder="How are you feeling today? Any thoughts or notes..."
                value={notes}
                onChange={(e) => setNotes(e.target.value)}
                rows={3}
                whileFocus={{ scale: 1.02 }}
            />
            
            <motion.button
                onClick={() => setIsMoodModalOpen(true)}
                className="w-full mt-4 bg-gradient-to-r from-orange-400 to-pink-500 text-white font-bold py-3 rounded-2xl hover:from-orange-500 hover:to-pink-600 transition-all duration-300 shadow-lg"
                whileHover={{ scale: 1.02, y: -2 }}
                whileTap={{ scale: 0.98 }}
            >
                Log Mood & Wellness
            </motion.button>
            <NewMoodScannerModal isOpen={isMoodModalOpen} onClose={() => setIsMoodModalOpen(false)} />
        </motion.div>
    );
};

const CalendarComponent = () => {
    const [currentDate, setCurrentDate] = useState(new Date());
    const [selectedDate, setSelectedDate] = useState(null);
    const weekDays = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
    
    const getDaysInMonth = (date) => {
        const year = date.getFullYear();
        const month = date.getMonth();
        const firstDay = new Date(year, month, 1).getDay();
        const daysInMonth = new Date(year, month + 1, 0).getDate();
        const days = [];
        
        // Add empty cells for days before month starts
        for (let i = 0; i < firstDay; i++) {
            days.push(null);
        }
        
        // Add days of month
        for (let i = 1; i <= daysInMonth; i++) {
            days.push(i);
        }
        
        return days;
    };
    
    const monthNames = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    const today = new Date();
    const isToday = (day) => {
        return day === today.getDate() &&
               currentDate.getMonth() === today.getMonth() &&
               currentDate.getFullYear() === today.getFullYear();
    };
    
    const hasEvent = (day) => {
        // Simulate some events on specific dates
        const eventDays = [5, 12, 15, 20, 25];
        return eventDays.includes(day);
    };
    
    const monthDays = getDaysInMonth(currentDate);

    return (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
            className="mt-6"
        >
            <div className="flex items-center justify-between mb-4">
                <motion.h3
                    className="font-bold text-lg text-gray-800 flex items-center"
                    whileHover={{ scale: 1.05 }}
                >
                    <motion.div
                        className="mr-3 p-2 bg-gradient-to-r from-blue-100 to-purple-100 rounded-xl"
                        whileHover={{ rotate: 360, scale: 1.1 }}
                        transition={{ duration: 0.6 }}
                    >
                        <Calendar className="text-blue-600" size={20} />
                    </motion.div>
                    {monthNames[currentDate.getMonth()]} {currentDate.getFullYear()}
                </motion.h3>
                <div className="flex gap-2">
                    <motion.button
                        onClick={() => setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() - 1))}
                        className="p-2 rounded-lg hover:bg-gray-100 transition-colors"
                        whileHover={{ scale: 1.1, rotate: -5 }}
                        whileTap={{ scale: 0.9 }}
                    >
                        <ChevronLeft size={16} />
                    </motion.button>
                    <motion.button
                        onClick={() => setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() + 1))}
                        className="p-2 rounded-lg hover:bg-gray-100 transition-colors"
                        whileHover={{ scale: 1.1, rotate: 5 }}
                        whileTap={{ scale: 0.9 }}
                    >
                        <ChevronRight size={16} />
                    </motion.button>
                </div>
            </div>
            
            <div className="grid grid-cols-7 gap-y-2 text-center text-xs text-gray-500 mb-2">
                {weekDays.map((day, index) => (
                    <div key={`day-${index}`} className="font-semibold py-2">{day}</div>
                ))}
            </div>
            
            <div className="grid grid-cols-7 gap-2 text-center">
                {monthDays.map((date, i) => {
                    const isCurrentMonth = date !== null;
                    const today = isToday(date);
                    const event = hasEvent(date);
                    
                    return (
                        <motion.div
                            key={`date-${i}`}
                            className={`
                                relative p-2 rounded-xl cursor-pointer transition-all duration-300 text-sm
                                ${isCurrentMonth ? 'text-gray-800' : 'text-gray-400'}
                                ${today ? 'bg-gradient-to-r from-blue-500 to-purple-500 text-white shadow-lg scale-105' : ''}
                                ${!today && isCurrentMonth ? 'hover:bg-gray-100 hover:scale-105' : ''}
                                ${!isCurrentMonth ? 'cursor-default' : ''}
                            `}
                            whileHover={isCurrentMonth && !today ? { scale: 1.1, y: -2 } : {}}
                            whileTap={isCurrentMonth && !today ? { scale: 0.95 } : {}}
                            onClick={() => isCurrentMonth && setSelectedDate(date)}
                        >
                            {date}
                            {event && isCurrentMonth && (
                                <motion.div
                                    className="absolute bottom-1 left-1/2 transform -translate-x-1/2 w-1 h-1 bg-red-500 rounded-full"
                                    initial={{ scale: 0 }}
                                    animate={{ scale: 1 }}
                                    transition={{ delay: 0.2 }}
                                />
                            )}
                        </motion.div>
                    );
                })}
            </div>
            
            {selectedDate && (
                <motion.div
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                    className="mt-4 p-3 bg-gradient-to-r from-blue-50 to-purple-50 rounded-2xl border border-blue-200"
                >
                    <p className="text-sm font-semibold text-gray-800">
                        Selected: {monthNames[currentDate.getMonth()]} {selectedDate}, {currentDate.getFullYear()}
                    </p>
                </motion.div>
            )}
        </motion.div>
    );
};

const RightPanel = ({ isSidebarCollapsed }) => {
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
            animate={{
                width: isOpen ? '24rem' : '5rem',
                x: isSidebarCollapsed ? 0 : 0
            }}
            transition={{ duration: 0.3, ease: 'easeInOut' }}
            className="bg-gradient-to-b from-gray-50 to-gray-100 rounded-2xl flex flex-col py-4 px-4 shadow-2xl border border-gray-200/50 relative backdrop-blur-sm transition-all duration-300"
            style={{
                height: 'calc(100vh - 120px)',
                maxHeight: 'calc(100vh - 120px)',
                marginLeft: isSidebarCollapsed ? '0' : '0'
            }}
        >
            {/* Toggle Button - Always at top when hidden */}
            <div className={`${isOpen ? 'mb-6' : 'mb-auto'}`}>
                <motion.button
                    onClick={() => setIsOpen(!isOpen)}
                    className={`flex items-center ${!isOpen ? 'justify-center' : ''} p-3 my-1 rounded-xl transition-all duration-300 relative group w-full text-gray-600 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 hover:text-blue-600 hover:shadow-lg transform hover:scale-105`}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                >
                    <motion.div
                        className={!isOpen ? '' : 'flex-shrink-0'}
                        whileHover={{
                            rotate: isOpen ? 180 : 0,
                            scale: 1.3,
                            color: '#3b82f6'
                        }}
                        transition={{
                            duration: 0.4,
                            type: 'spring',
                            stiffness: 400,
                            damping: 10
                        }}
                    >
                        {isOpen ? <ChevronRight /> : <ChevronLeft />}
                    </motion.div>
                    <AnimatePresence>
                        {isOpen &&
                            <motion.span
                                initial={{ opacity: 0, width: 0 }}
                                animate={{ opacity: 1, width: 'auto', marginLeft: '1rem' }}
                                exit={{ opacity: 0, width: 0, marginLeft: 0 }}
                                transition={{ duration: 0.2 }}
                                className="font-semibold overflow-hidden whitespace-nowrap"
                            >
                                Hide Panel
                            </motion.span>
                        }
                    </AnimatePresence>
                    {!isOpen &&
                        <motion.div
                            className={`absolute px-3 py-2 bg-black/60 backdrop-blur-lg text-white text-xs rounded-lg opacity-0 group-hover:opacity-100 transition-all duration-300 whitespace-nowrap pointer-events-none z-50 shadow-xl ${
                                isSidebarCollapsed ? 'right-full mr-4' : 'left-full ml-4'
                            }`}
                            initial={{ scale: 0.8, y: 10, opacity: 0 }}
                            animate={{ scale: 1, y: 0, opacity: 1 }}
                            transition={{ duration: 0.2, ease: 'easeOut' }}
                            style={{
                                backdropFilter: 'blur(12px)',
                                WebkitBackdropFilter: 'blur(12px)'
                            }}
                        >
                            <div className="flex items-center gap-2">
                                <motion.div
                                    className="w-2 h-2 bg-green-400 rounded-full shadow-green-400/50 shadow-lg"
                                    animate={{
                                        scale: [1, 1.3, 1],
                                        opacity: [0.7, 1, 0.7]
                                    }}
                                    transition={{
                                        duration: 1.5,
                                        repeat: Infinity,
                                        ease: 'easeInOut'
                                    }}
                                ></motion.div>
                                <span className="font-medium">Show Panel</span>
                            </div>
                            <div className={`absolute -bottom-1 w-2 h-2 bg-black/60 rotate-45 backdrop-blur-lg ${
                                isSidebarCollapsed ? 'right-4' : 'left-4'
                            }`} style={{
                                backdropFilter: 'blur(12px)',
                                WebkitBackdropFilter: 'blur(12px)'
                            }}></div>
                        </motion.div>
                    }
                </motion.button>
            </div>

            {/* Collapsed State - Icon Buttons */}
            <AnimatePresence>
                {!isOpen &&
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        transition={{ duration: 0.3, delay: 0.1 }}
                        className="flex flex-col items-center gap-4 flex-1 justify-start mt-6"
                    >
                        <motion.button
                            onClick={() => scrollToSection('calendar')}
                            className={`w-12 h-12 rounded-2xl flex flex-col items-center justify-center transition-all duration-300 shadow-md ${
                                activeSection === 'calendar'
                                    ? 'text-green-600 shadow-lg border-2 border-green-600'
                                    : 'text-gray-600 hover:text-green-600 hover:shadow-lg hover:border-2 hover:border-green-600'
                            }`}
                            title="Calendar"
                            whileHover={{ scale: 1.1, y: -2 }}
                            whileTap={{ scale: 0.95 }}
                        >
                            <Calendar style={{ fontSize: '20px' }} />
                            <span className="text-[10px] font-bold mt-1">12</span>
                        </motion.button>

                        <motion.button
                            onClick={() => scrollToSection('mood')}
                            className={`w-12 h-12 rounded-2xl flex flex-col items-center justify-center transition-all duration-300 shadow-md ${
                                activeSection === 'mood'
                                    ? 'text-green-600 shadow-lg border-2 border-green-600'
                                    : 'text-gray-600 hover:text-green-600 hover:shadow-lg hover:border-2 hover:border-green-600'
                            }`}
                            title="Mood Tracker"
                            whileHover={{ scale: 1.1, y: -2 }}
                            whileTap={{ scale: 0.95 }}
                        >
                            <Smile style={{ fontSize: '20px' }} />
                            <span className="text-lg">😊</span>
                        </motion.button>

                        <motion.button
                            onClick={() => scrollToSection('ai')}
                            className={`w-12 h-12 rounded-2xl flex flex-col items-center justify-center transition-all duration-300 shadow-md ${
                                activeSection === 'ai'
                                    ? 'text-green-600 shadow-lg border-2 border-green-600'
                                    : 'text-gray-600 hover:text-green-600 hover:shadow-lg hover:border-2 hover:border-green-600'
                            }`}
                            title="AI Insights"
                            whileHover={{ scale: 1.1, rotate: 5 }}
                            whileTap={{ scale: 0.95 }}
                        >
                            <Sparkle style={{ fontSize: '20px' }} />
                            <span className="text-[9px] font-bold mt-1">AI</span>
                        </motion.button>

                        <motion.button
                            onClick={() => scrollToSection('events')}
                            className={`w-12 h-12 rounded-2xl flex flex-col items-center justify-center transition-all duration-300 shadow-md ${
                                activeSection === 'events'
                                    ? 'text-green-600 shadow-lg border-2 border-green-600'
                                    : 'text-gray-600 hover:text-green-600 hover:shadow-lg hover:border-2 hover:border-green-600'
                            }`}
                            title="Events"
                            whileHover={{ scale: 1.1, y: -2 }}
                            whileTap={{ scale: 0.95 }}
                        >
                            <Activity className="w-5 h-5" />
                            <span className="text-[9px] font-bold mt-1">Events</span>
                        </motion.button>

                        <div className="border-t border-surface-border w-full my-2"></div>

                        <motion.button
                            onClick={() => scrollToSection('contacts')}
                            className={`w-12 h-12 rounded-2xl flex flex-col items-center justify-center transition-all duration-300 shadow-md ${
                                activeSection === 'contacts'
                                    ? 'text-green-600 shadow-lg border-2 border-green-600'
                                    : 'text-gray-600 hover:text-green-600 hover:shadow-lg hover:border-2 hover:border-green-600'
                            }`}
                            title="Emergency Contacts"
                            whileHover={{ scale: 1.1, y: -2 }}
                            whileTap={{ scale: 0.95 }}
                        >
                            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 2.493A1 1 0 018.618 7h2.764a1 1 0 01.948-.684l1.498-2.493A1 1 0 0114.28 5H17a2 2 0 012 2v10a2 2 0 01-2 2H5a2 2 0 01-2-2V5z" />
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 8h2M8 8h2m-4 0h.01M12 16h.01" />
                            </svg>
                            <span className="text-[9px] font-bold mt-1">SOS</span>
                        </motion.button>
                    </motion.div>
                }
            </AnimatePresence>

            {/* Expanded State - Full Content */}
            <AnimatePresence>
                {isOpen &&
                    <motion.div
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0, transition: { delay: 0.2, duration: 0.3 } }}
                        exit={{ opacity: 0, x: 20 }}
                        className="flex-1 overflow-y-auto pr-3 scrollbar-thin scrollbar-thumb-gray-400 scrollbar-track-gray-100 hover:scrollbar-thumb-gray-500 mt-6 space-y-6"
                        style={{
                            scrollbarWidth: 'thin',
                            scrollbarColor: '#cbd5e1 #f3f4f6',
                            height: 'calc(100% - 80px)'
                        }}
                    >
                        {/* Upgrade Card at the top */}
                        <UpgradeCard />
                        
                        <motion.div
                            className="flex justify-between items-center p-4 bg-white rounded-2xl shadow-md border border-gray-100"
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: 0.3 }}
                        >
                            <div>
                                <h2 className="font-bold text-xl text-gray-800">Today's Wellness</h2>
                                <p className="text-sm text-gray-500">Wed, Oct 12, 2025</p>
                            </div>
                            <motion.button
                                className="bg-gradient-to-r from-green-500 to-blue-500 text-white font-semibold px-6 py-2 rounded-xl hover:from-green-600 hover:to-blue-600 transition-all duration-300 shadow-md"
                                whileHover={{ scale: 1.05 }}
                                whileTap={{ scale: 0.95 }}
                            >
                                Submit
                            </motion.button>
                        </motion.div>
                        
                        <motion.div
                            id="ai-section"
                            className="mt-6 border-t border-gray-200/50 pt-6"
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ delay: 0.3 }}
                        >
                            <h3 className="font-bold mb-4 flex items-center text-gray-800">
                                <motion.div
                                    className="mr-3 p-2 bg-gradient-to-r from-purple-100 to-pink-100 rounded-xl"
                                    whileHover={{ rotate: 360, scale: 1.1 }}
                                    transition={{ duration: 0.6 }}
                                >
                                    <Sparkle className="text-purple-600" size={20} />
                                </motion.div>
                                AI Wellness Insights
                            </h3>
                            
                            <div className="space-y-4">
                                <motion.div
                                    className="bg-gradient-to-r from-green-50 to-emerald-50 p-4 rounded-2xl border border-green-200/50"
                                    initial={{ opacity: 0, x: -20 }}
                                    animate={{ opacity: 1, x: 0 }}
                                    transition={{ delay: 0.4 }}
                                    whileHover={{ scale: 1.02, y: -2 }}
                                >
                                    <div className="flex items-start">
                                        <div className="w-8 h-8 bg-gradient-to-r from-green-400 to-emerald-500 rounded-lg flex items-center justify-center text-white mr-3 flex-shrink-0">
                                            <Coffee size={16} />
                                        </div>
                                        <div className="flex-1">
                                            <h4 className="font-semibold text-green-800 mb-1">Nutrition Optimization</h4>
                                            <p className="text-sm text-gray-700">Your mood scores are 23% higher on days with protein-rich breakfasts. Try adding Greek yogurt, almonds, or eggs to boost your morning energy.</p>
                                            <div className="mt-2 flex items-center text-xs text-green-600">
                                                <span className="font-semibold">Impact:</span> +15% daily energy levels
                                            </div>
                                        </div>
                                    </div>
                                </motion.div>
                                
                                <motion.div
                                    className="bg-gradient-to-r from-blue-50 to-cyan-50 p-4 rounded-2xl border border-blue-200/50"
                                    initial={{ opacity: 0, x: -20 }}
                                    animate={{ opacity: 1, x: 0 }}
                                    transition={{ delay: 0.5 }}
                                    whileHover={{ scale: 1.02, y: -2 }}
                                >
                                    <div className="flex items-start">
                                        <div className="w-8 h-8 bg-gradient-to-r from-blue-400 to-cyan-500 rounded-lg flex items-center justify-center text-white mr-3 flex-shrink-0">
                                            <Activity size={16} />
                                        </div>
                                        <div className="flex-1">
                                            <h4 className="font-semibold text-blue-800 mb-1">Hydration Pattern</h4>
                                            <p className="text-sm text-gray-700">You're 87% closer to your daily water goal! Adding lemon or mint water can increase intake by 22% according to your patterns.</p>
                                            <div className="mt-2 flex items-center text-xs text-blue-600">
                                                <span className="font-semibold">Recommendation:</span> 2.5L more water today
                                            </div>
                                        </div>
                                    </div>
                                </motion.div>
                                
                                <motion.div
                                    className="bg-gradient-to-r from-purple-50 to-pink-50 p-4 rounded-2xl border border-purple-200/50"
                                    initial={{ opacity: 0, x: -20 }}
                                    animate={{ opacity: 1, x: 0 }}
                                    transition={{ delay: 0.6 }}
                                    whileHover={{ scale: 1.02, y: -2 }}
                                >
                                    <div className="flex items-start">
                                        <div className="w-8 h-8 bg-gradient-to-r from-purple-400 to-pink-500 rounded-lg flex items-center justify-center text-white mr-3 flex-shrink-0">
                                            <Smile size={16} />
                                        </div>
                                        <div className="flex-1">
                                            <h4 className="font-semibold text-purple-800 mb-1">Stress Management</h4>
                                            <p className="text-sm text-gray-700">Your stress levels spike on Tuesdays and Thursdays. A 5-minute breathing exercise at 2 PM could reduce this by 40%.</p>
                                            <div className="mt-2 flex items-center text-xs text-purple-600">
                                                <span className="font-semibold">Best time:</span> 2:00 PM - 3:00 PM
                                            </div>
                                        </div>
                                    </div>
                                </motion.div>
                            </div>
                        </motion.div>
                        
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
                }
            </AnimatePresence>
        </motion.div>
    );
};

export default RightPanel;