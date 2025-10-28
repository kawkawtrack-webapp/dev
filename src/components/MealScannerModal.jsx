import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import MealScannerPage from '../pages/MealScannerPage';

const MealScannerModal = ({ isOpen, onClose }) => {
  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            className="absolute inset-0 bg-black/50"
            onClick={onClose}
          />
          
          {/* Modal Content */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95, y: 20 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.95, y: 20 }}
            transition={{ duration: 0.2 }}
            className="relative bg-surface w-full max-w-6xl mx-4 max-h-[90vh] rounded-theme-xl shadow-theme-xl border border-surface-border flex flex-col"
          >
            {/* Modal Header - Fixed */}
            <div className="flex items-center justify-between p-6 border-b border-surface-border flex-shrink-0">
              <div className="flex items-center gap-3">
                <button
                  onClick={onClose}
                  className="p-2 rounded-theme text-text-secondary hover:text-text-primary hover:bg-surface-hover transition-theme"
                  title="Back"
                >
                  <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
                  </svg>
                </button>
                <h2 className="text-xl font-semibold text-text-primary">Meal Scanner</h2>
              </div>
              <button
                onClick={onClose}
                className="p-2 rounded-theme text-text-secondary hover:text-text-primary hover:bg-surface-hover transition-theme"
                title="Close"
              >
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>
            
            {/* Modal Body - Scrollable */}
            <div className="p-6 overflow-y-auto flex-1">
              <MealScannerPage embedded={true} onClose={onClose} />
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};

export default MealScannerModal;