import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const AIAssistantModal = ({ isOpen, onClose, handleScanComplete }) => {
  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm overflow-y-auto"
          onClick={onClose}
        >
          <motion.div
            initial={{ scale: 0.9, opacity: 0, y: 20 }}
            animate={{ scale: 1, opacity: 1, y: 0 }}
            exit={{ scale: 0.9, opacity: 0, y: 20 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
            onClick={(e) => e.stopPropagation()}
            className="relative w-full max-w-4xl my-8"
          >
            <div className="bg-surface rounded-theme-xl shadow-theme-xl p-8 max-h-[85vh] overflow-y-auto">
              <div className="flex items-center justify-between mb-6">
                <button 
                  onClick={onClose}
                  className="flex items-center gap-2 text-text-secondary hover:text-text-primary transition-theme"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                  </svg>
                  <span>Back</span>
                </button>
                <h2 className="text-2xl font-bold text-text-primary">AI Buddy Assistant</h2>
                <button 
                  onClick={onClose}
                  className="text-text-secondary hover:text-text-primary transition-theme"
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>
              <div className="space-y-4 mb-6">
                <div className="p-4 bg-primary/10 rounded-theme border-l-4 border-primary">
                  <p className="text-text-primary font-semibold mb-2">💡 Quick Actions</p>
                  <div className="grid grid-cols-2 gap-3 mt-3">
                    <button 
                      onClick={() => handleScanComplete({ 
                        type: 'ai', 
                        action: 'Meal Plan',
                        result: 'Generated personalized meal plan based on your goals'
                      })}
                      className="btn btn--primary"
                    >
                      Generate Meal Plan
                    </button>
                    <button 
                      onClick={() => handleScanComplete({ 
                        type: 'ai', 
                        action: 'Workout',
                        result: 'Created custom workout routine'
                      })}
                      className="btn btn--secondary"
                    >
                      Create Workout
                    </button>
                    <button 
                      onClick={() => handleScanComplete({ 
                        type: 'ai', 
                        action: 'Health Tips',
                        result: 'Analyzed your health data and provided recommendations'
                      })}
                      className="btn btn--success"
                    >
                      Get Health Tips
                    </button>
                    <button 
                      onClick={() => handleScanComplete({ 
                        type: 'ai', 
                        action: 'Progress Analysis',
                        result: 'Detailed analysis of your weekly progress'
                      })}
                      className="btn btn--warning"
                    >
                      Analyze Progress
                    </button>
                  </div>
                </div>
                
                <div className="p-4 bg-surface-hover rounded-theme">
                  <p className="text-text-secondary text-sm">
                    Ask me anything about nutrition, fitness, wellness, or your health goals!
                  </p>
                  <textarea 
                    className="w-full mt-3 p-3 rounded-theme border border-surface-border bg-surface text-text-primary"
                    rows="4"
                    placeholder="Type your question here..."
                  ></textarea>
                  <button 
                    onClick={() => handleScanComplete({ 
                      type: 'ai', 
                      action: 'Custom Query',
                      result: 'AI analyzed your question and provided detailed response'
                    })}
                    className="btn btn--primary mt-3 w-full"
                  >
                    Ask AI Buddy
                  </button>
                </div>
              </div>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
};

export default AIAssistantModal;