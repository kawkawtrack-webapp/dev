// Header responsiveness test component
// This file demonstrates the improved header responsiveness

import React from 'react';
import Header from './Header';

const HeaderTest = () => {
  return (
    <div className="min-h-screen bg-gray-100">
      <div className="text-center p-8">
        <h1 className="text-2xl font-bold mb-4">Header Responsiveness Test</h1>
        <p className="text-gray-600 mb-2">Resize your browser to test the responsive header</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 max-w-4xl mx-auto text-left">
          <div className="bg-white p-4 rounded-lg shadow">
            <h3 className="font-semibold mb-2">Mobile (< 768px)</h3>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>✅ Compact search (240px width)</li>
              <li>✅ Hamburger menu for actions</li>
              <li>✅ Smaller buttons and avatars</li>
              <li>✅ Reduced padding</li>
            </ul>
          </div>
          <div className="bg-white p-4 rounded-lg shadow">
            <h3 className="font-semibold mb-2">Tablet (768px - 1024px)</h3>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>✅ Medium search (280px width)</li>
              <li>✅ Inline action buttons</li>
              <li>✅ Shortened button text</li>
              <li>✅ Medium padding</li>
            </ul>
          </div>
          <div className="bg-white p-4 rounded-lg shadow">
            <h3 className="font-semibold mb-2">Desktop (> 1024px)</h3>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>✅ Full search (320px+ width)</li>
              <li>✅ Full button text visible</li>
              <li>✅ User info displayed</li>
              <li>✅ Maximum padding</li>
            </ul>
          </div>
        </div>
      </div>
      
      {/* Test the actual header */}
      <Header />
    </div>
  );
};

export default HeaderTest;