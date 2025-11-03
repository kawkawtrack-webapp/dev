import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Mic, Clock, Sparkles, ChevronLeft, ChevronRight } from 'lucide-react';

const AnnouncementCard = () => {
    const [currentExampleIndex, setCurrentExampleIndex] = useState(0);
    
    const foodExamples = [
        "I had a chicken salad with avocado for lunch",
        "I just ate a quinoa bowl with grilled salmon",
        "I had oatmeal with berries and honey for breakfast",
        "I enjoyed a turkey sandwich with whole grain bread",
        "I ate a Greek yogurt parfait with granola",
        "I had a veggie stir-fry with brown rice for dinner",
        "I snacked on almonds and an apple",
        "I had a protein smoothie with spinach and banana"
    ];
    
    // Auto-rotate examples every 4 seconds
    useEffect(() => {
        const interval = setInterval(() => {
            setCurrentExampleIndex((prev) => (prev + 1) % foodExamples.length);
        }, 4000);
        
        return () => clearInterval(interval);
    }, [foodExamples.length]);
    
    const nextExample = () => {
        setCurrentExampleIndex((prev) => (prev + 1) % foodExamples.length);
    };
    
    const prevExample = () => {
        setCurrentExampleIndex((prev) => (prev - 1 + foodExamples.length) % foodExamples.length);
    };
    return (
        <motion.div 
            className="bg-gradient-to-br from-purple-50 to-indigo-50 rounded-2xl shadow-lg p-6 border-2 border-purple-200 hover:shadow-xl transition-all duration-300"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
        >
            <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-3">
                    <div className="bg-gradient-to-r from-purple-500 to-indigo-500 p-3 rounded-full">
                        <Mic className="text-white w-6 h-6" />
                    </div>
                    <h2 className="font-bold text-xl text-gray-800">Voice-Activated Logging</h2>
                </div>
                <div className="flex items-center gap-1 bg-yellow-100 px-3 py-1 rounded-full">
                    <Clock className="w-4 h-4 text-yellow-600" />
                    <span className="text-xs font-medium text-yellow-700">Coming Soon</span>
                </div>
            </div>

            <div className="text-center py-8">
                <motion.div
                    animate={{ 
                        scale: [1, 1.1, 1],
                        rotate: [0, 5, -5, 0]
                    }}
                    transition={{ 
                        duration: 2,
                        repeat: Infinity,
                        repeatType: "reverse"
                    }}
                    className="mb-4"
                >
                    <Sparkles className="w-16 h-16 text-purple-500 mx-auto" />
                </motion.div>
                
                <h3 className="text-2xl font-bold text-gray-800 mb-3">
                    Exciting Feature Coming Soon!
                </h3>
                
                <p className="text-gray-600 mb-4 max-w-md mx-auto">
                    Get ready for hands-free nutrition logging! Simply speak your meals and let AI do the rest.
                </p>

                <div className="bg-white rounded-xl p-4 shadow-inner border border-purple-100 relative">
                    <div className="flex items-center justify-center gap-2 mb-3">
                        <div className="w-2 h-2 bg-purple-400 rounded-full animate-pulse"></div>
                        <div className="w-2 h-2 bg-purple-400 rounded-full animate-pulse" style={{ animationDelay: '0.2s' }}></div>
                        <div className="w-2 h-2 bg-purple-400 rounded-full animate-pulse" style={{ animationDelay: '0.4s' }}></div>
                    </div>
                    
                    {/* Carousel Navigation */}
                    <div className="flex items-center justify-between">
                        <button 
                            onClick={prevExample}
                            className="p-1 rounded-full bg-purple-100 hover:bg-purple-200 transition-colors duration-200"
                        >
                            <ChevronLeft className="w-4 h-4 text-purple-600" />
                        </button>
                        
                        <div className="flex-1 mx-3">
                            <motion.p 
                                key={currentExampleIndex}
                                initial={{ opacity: 0, y: 10 }}
                                animate={{ opacity: 1, y: 0 }}
                                exit={{ opacity: 0, y: -10 }}
                                transition={{ duration: 0.3 }}
                                className="text-sm text-gray-500 italic text-center"
                            >
                                "{foodExamples[currentExampleIndex]}"
                            </motion.p>
                        </div>
                        
                        <button 
                            onClick={nextExample}
                            className="p-1 rounded-full bg-purple-100 hover:bg-purple-200 transition-colors duration-200"
                        >
                            <ChevronRight className="w-4 h-4 text-purple-600" />
                        </button>
                    </div>
                    
                    {/* Carousel Indicators */}
                    <div className="flex justify-center gap-1 mt-3">
                        {foodExamples.map((_, index) => (
                            <button
                                key={index}
                                onClick={() => setCurrentExampleIndex(index)}
                                className={`w-2 h-2 rounded-full transition-all duration-200 ${
                                    index === currentExampleIndex 
                                        ? 'bg-purple-500 w-4' 
                                        : 'bg-purple-200 hover:bg-purple-300'
                                }`}
                            />
                        ))}
                    </div>
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-6">
                <div className="text-center p-3 bg-white rounded-lg shadow-sm">
                    <div className="text-2xl mb-2">🎤</div>
                    <p className="text-sm font-medium text-gray-700">Voice Recognition</p>
                    <p className="text-xs text-gray-500">Natural speech processing</p>
                </div>
                <div className="text-center p-3 bg-white rounded-lg shadow-sm">
                    <div className="text-2xl mb-2">🤖</div>
                    <p className="text-sm font-medium text-gray-700">AI Analysis</p>
                    <p className="text-xs text-gray-500">Smart nutrition detection</p>
                </div>
                <div className="text-center p-3 bg-white rounded-lg shadow-sm">
                    <div className="text-2xl mb-2">⚡</div>
                    <p className="text-sm font-medium text-gray-700">Instant Logging</p>
                    <p className="text-xs text-gray-500">Automatic meal tracking</p>
                </div>
            </div>

            <div className="mt-6 text-center">
                <button 
                    className="bg-gradient-to-r from-purple-500 to-indigo-500 text-white px-6 py-3 rounded-full font-medium hover:from-purple-600 hover:to-indigo-600 transform hover:scale-105 transition-all duration-300 shadow-lg"
                    disabled
                >
                    Notify Me When Ready
                </button>
                <p className="text-xs text-gray-500 mt-2">
                    We're working hard to bring you this amazing feature!
                </p>
            </div>
        </motion.div>
    );
};

export default AnnouncementCard;