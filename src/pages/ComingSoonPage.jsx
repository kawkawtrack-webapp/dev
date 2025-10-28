import React from 'react';
import { motion } from 'framer-motion';
import { FaRocket, FaHeart, FaClock, FaBell } from 'react-icons/fa';

const ComingSoonPage = ({ pageName = "This Feature" }) => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 dark:from-gray-900 dark:to-gray-800 flex items-center justify-center p-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
        className="max-w-2xl mx-auto text-center"
      >
        {/* Main Icon */}
        <motion.div
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          transition={{ delay: 0.2, type: "spring", stiffness: 200 }}
          className="mb-8"
        >
          <div className="w-24 h-24 mx-auto bg-gradient-to-r from-green-400 to-blue-500 rounded-full flex items-center justify-center shadow-lg">
            <FaRocket className="text-white text-4xl" />
          </div>
        </motion.div>

        {/* Title */}
        <motion.h1
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
          className="text-4xl md:text-5xl font-bold text-gray-800 dark:text-white mb-4"
        >
          {pageName} Coming Soon!
        </motion.h1>

        {/* Subtitle */}
        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
          className="text-xl text-gray-600 dark:text-gray-300 mb-8 leading-relaxed"
        >
          We're working hard to bring you an amazing experience. 
          This feature will be available soon with exciting new capabilities!
        </motion.p>

        {/* Features Preview */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.8 }}
          className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8"
        >
          <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
            <FaHeart className="text-red-500 text-2xl mb-3 mx-auto" />
            <h3 className="font-semibold text-gray-800 dark:text-white mb-2">Enhanced Experience</h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">Better user interface and smoother interactions</p>
          </div>
          
          <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
            <FaClock className="text-blue-500 text-2xl mb-3 mx-auto" />
            <h3 className="font-semibold text-gray-800 dark:text-white mb-2">Real-time Updates</h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">Live data synchronization and instant feedback</p>
          </div>
          
          <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-md">
            <FaBell className="text-green-500 text-2xl mb-3 mx-auto" />
            <h3 className="font-semibold text-gray-800 dark:text-white mb-2">Smart Notifications</h3>
            <p className="text-sm text-gray-600 dark:text-gray-300">Personalized alerts and reminders</p>
          </div>
        </motion.div>

        {/* Progress Indicator */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.0 }}
          className="mb-8"
        >
          <div className="bg-gray-200 dark:bg-gray-700 rounded-full h-3 mb-4">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: "75%" }}
              transition={{ delay: 1.2, duration: 1.5 }}
              className="bg-gradient-to-r from-green-400 to-blue-500 h-3 rounded-full"
            />
          </div>
          <p className="text-sm text-gray-600 dark:text-gray-400">Development Progress: 75% Complete</p>
        </motion.div>

        {/* Call to Action */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.4 }}
          className="space-y-4"
        >
          <p className="text-gray-600 dark:text-gray-300">
            Want to be notified when this feature launches?
          </p>
          <button className="bg-gradient-to-r from-green-500 to-blue-600 hover:from-green-600 hover:to-blue-700 text-white font-semibold py-3 px-8 rounded-lg transition-all duration-300 transform hover:scale-105 shadow-lg">
            Get Notified
          </button>
        </motion.div>

        {/* Back to Dashboard Link */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.6 }}
          className="mt-8"
        >
          <button
            onClick={() => window.history.back()}
            className="text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 transition-colors duration-200 underline"
          >
            ← Go Back
          </button>
        </motion.div>
      </motion.div>
    </div>
  );
};

export default ComingSoonPage;