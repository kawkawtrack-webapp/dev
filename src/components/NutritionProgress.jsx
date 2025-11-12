import React, { memo, useMemo } from 'react';
import { motion } from 'framer-motion';
import PropTypes from 'prop-types';

/**
 * NutritionProgress Component
 * 
 * A reusable component to display daily calorie intake with an animated progress bar.
 * Includes error handling, accessibility features, and performance optimizations.
 */
const NutritionProgress = memo(({ 
  calories = 950, 
  dailyGoal = 2000, 
  unit = 'cal',
  animationDelay = 1,
  animationDuration = 1,
  className = '',
  showPercentage = true,
  colorScheme = 'green-blue'
}) => {
  // Calculate percentage with error handling for edge cases
  const percentage = useMemo(() => {
    if (dailyGoal <= 0) return 0;
    const calcPercentage = Math.min((calories / dailyGoal) * 100, 100);
    return Math.round(calcPercentage);
  }, [calories, dailyGoal]);

  // Determine color scheme based on percentage
  const getColorClasses = useMemo(() => {
    if (percentage > 90) {
      return {
        bar: 'bg-gradient-to-r from-red-500 to-orange-500',
        text: 'text-red-600'
      };
    } else if (percentage > 75) {
      return {
        bar: 'bg-gradient-to-r from-yellow-500 to-orange-500',
        text: 'text-yellow-600'
      };
    }
    
    // Default color schemes
    const colorSchemes = {
      'green-blue': {
        bar: 'bg-gradient-to-r from-green-500 to-blue-500',
        text: 'text-green-600'
      },
      'purple-pink': {
        bar: 'bg-gradient-to-r from-purple-500 to-pink-500',
        text: 'text-purple-600'
      },
      'blue-indigo': {
        bar: 'bg-gradient-to-r from-blue-500 to-indigo-500',
        text: 'text-blue-600'
      }
    };
    
    return colorSchemes[colorScheme] || colorSchemes['green-blue'];
  }, [percentage, colorScheme]);

  // Animation variants for the progress bar
  const progressVariants = {
    hidden: { width: 0 },
    visible: { 
      width: `${percentage}%`,
      transition: { 
        delay: animationDelay, 
        duration: animationDuration, 
        ease: "easeOut" 
      }
    }
  };

  // Handle error cases
  if (typeof calories !== 'number' || typeof dailyGoal !== 'number') {
    console.error('NutritionProgress: calories and dailyGoal must be numbers');
    return (
      <div className={`nutrition-progress-error ${className}`}>
        <span className="text-red-500">Invalid nutrition data</span>
      </div>
    );
  }

  return (
    <div className={`nutrition-progress ${className}`}>
      <div className="flex justify-between items-center mb-3">
        <span className="text-gray-600 font-medium">Today's Total</span>
        <span className={`text-2xl font-bold ${getColorClasses.text}`}>
          {calories.toLocaleString()} {unit}
        </span>
      </div>
      
      <div className="relative mt-2" role="progressbar" aria-valuenow={percentage} aria-valuemin="0" aria-valuemax="100">
        <div className="bg-gray-200 rounded-full h-4 overflow-hidden">
          <motion.div
            className={`h-4 rounded-full ${getColorClasses.bar}`}
            variants={progressVariants}
            initial="hidden"
            animate="visible"
          />
        </div>
        
        {showPercentage && (
          <span 
            className="absolute right-0 -top-6 text-sm text-gray-500"
            aria-label={`${percentage}% of daily goal`}
          >
            {percentage}% of daily goal
          </span>
        )}
      </div>
    </div>
  );
});

NutritionProgress.propTypes = {
  /** Current calorie intake */
  calories: PropTypes.number,
  /** Daily calorie goal */
  dailyGoal: PropTypes.number,
  /** Unit to display (cal, kJ, etc.) */
  unit: PropTypes.string,
  /** Animation delay in seconds */
  animationDelay: PropTypes.number,
  /** Animation duration in seconds */
  animationDuration: PropTypes.number,
  /** Additional CSS classes */
  className: PropTypes.string,
  /** Whether to show percentage text */
  showPercentage: PropTypes.bool,
  /** Color scheme for the progress bar */
  colorScheme: PropTypes.oneOf(['green-blue', 'purple-pink', 'blue-indigo'])
};

NutritionProgress.displayName = 'NutritionProgress';

export default NutritionProgress;