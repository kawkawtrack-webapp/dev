import React from 'react';
import Lottie from 'lottie-react';
import slothAnimation from '../assets/sloth-meditation.json';

const LoadingScreen = ({ message = "Loading...", show = true }) => {
  if (!show) return null;

  return (
    <div className="fixed inset-0 bg-gradient-to-br from-green-50 to-blue-50 flex items-center justify-center z-50">
      <div className="text-center">
        {/* Lottie Animation */}
        <div className="w-64 h-64 mx-auto mb-6">
          <Lottie
            animationData={slothAnimation}
            loop={true}
            autoplay={true}
            style={{ width: '100%', height: '100%' }}
          />
        </div>
        
        {/* Loading Text */}
        <div className="space-y-4">
          <h2 className="text-2xl font-semibold text-gray-800">
            {message}
          </h2>
          
          {/* Animated dots */}
          <div className="flex justify-center space-x-1">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-bounce"></div>
            <div className="w-2 h-2 bg-green-500 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
            <div className="w-2 h-2 bg-green-500 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
          </div>
          
          {/* Subtitle */}
          <p className="text-gray-600 text-sm">
            Take a deep breath and relax...
          </p>
        </div>
      </div>
    </div>
  );
};

export default LoadingScreen;