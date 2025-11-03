import React from 'react';
import { motion } from 'framer-motion';
import LoadingScreen from './LoadingScreen';

const LoadingSpinner = ({ 
  size = 'medium', 
  text = 'Loading...',
  fullScreen = false,
  className = '' 
}) => {
  const sizeClasses = {
    small: 'h-6 w-6',
    medium: 'h-12 w-12',
    large: 'h-16 w-16'
  };

  const textSizeClasses = {
    small: 'text-sm',
    medium: 'text-base',
    large: 'text-lg'
  };

  const containerClasses = fullScreen 
    ? 'fixed inset-0 bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm z-50 flex items-center justify-center'
    : 'flex items-center justify-center p-8';

  return (
    <div className={`${containerClasses} ${className}`}>
      <div className="text-center">
        <motion.div
          className={`${sizeClasses[size]} border-4 border-gray-200 dark:border-gray-700 border-t-green-500 rounded-full mx-auto mb-4`}
          animate={{ rotate: 360 }}
          transition={{
            duration: 1,
            repeat: Infinity,
            ease: "linear"
          }}
        />
        {text && (
          <motion.p 
            className={`text-gray-600 dark:text-gray-400 ${textSizeClasses[size]}`}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.2 }}
          >
            {text}
          </motion.p>
        )}
      </div>
    </div>
  );
};

// Page Loading Component - for full page loading states with Lottie animation
export const PageLoader = ({ text = 'Loading your wellness journey...' }) => (
  <LoadingScreen message={text} />
);

// Inline Loading Component - for smaller loading states
export const InlineLoader = ({ text = 'Loading...', size = 'small' }) => (
  <LoadingSpinner 
    size={size} 
    text={text} 
    className="py-4" 
  />
);

// Overlay Loading Component - for full screen overlays
export const OverlayLoader = ({ text = 'Processing...' }) => (
  <LoadingSpinner 
    size="large" 
    text={text} 
    fullScreen={true} 
  />
);

export default LoadingSpinner;