import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import MealScannerModal from '../MealScannerModal';

const FoodScannerModal = ({ isOpen, onClose, onScanComplete }) => {
  return (
    <AnimatePresence>
      {isOpen && 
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
            className="relative w-full max-w-6xl my-8"
          >
            <div className="bg-surface rounded-theme-xl shadow-theme-xl max-h-[85vh] overflow-y-auto border border-health-sage">
              <MealScannerModal 
                isOpen={isOpen} 
                onClose={onClose}
                onScanComplete={onScanComplete}
              />
            </div>
          </motion.div>
        </motion.div>
      }
    </AnimatePresence>
  );
};

export default FoodScannerModal;