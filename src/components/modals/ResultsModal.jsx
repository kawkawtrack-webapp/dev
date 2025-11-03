import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Sparkle } from 'lucide-react';
import { formatTimestamp } from '../../utils/dateUtils';

const ResultsModal = ({ isOpen, onClose, scanResults }) => {
  return (
    <AnimatePresence>
      {isOpen && scanResults && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-[60] flex items-center justify-center p-4 bg-black/60 backdrop-blur-md overflow-y-auto"
          onClick={onClose}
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
                    onClick={onClose}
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
                      <p className="text-text-secondary">Logged at {formatTimestamp(new Date())}</p>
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
                    onClick={onClose}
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
  );
};

export default ResultsModal;