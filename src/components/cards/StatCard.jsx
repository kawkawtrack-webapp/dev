import React from 'react';

const StatCard = ({ icon: Icon, value, label, color = 'blue', size = 'normal' }) => (
  <div className={`bg-white rounded-lg p-4 shadow-sm border ${size === 'large' ? 'col-span-2' : ''}`}>
    <div className="flex items-center space-x-3">
      <div className={`p-2 rounded-lg bg-${color === 'orange' ? 'orange' : color === 'green' ? 'green' : 'blue'}-100`}>
        <Icon className={`w-5 h-5 text-${color === 'orange' ? 'orange' : color === 'green' ? 'green' : 'blue'}-600`} />
      </div>
      <div>
        <div className="text-2xl font-bold text-gray-900">{value}</div>
        <div className="text-sm text-gray-600">{label}</div>
      </div>
    </div>
  </div>
);

export default StatCard;