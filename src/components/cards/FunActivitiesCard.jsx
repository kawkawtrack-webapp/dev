import React from 'react';
import { Icons } from '../../assets';

const FunActivitiesCard = () => (
    <div className="space-y-2">
        {['Mall Shopping Spree', 'Deep House Cleaning', 'Dance Party in House'].map(activity => (
            <div key={activity} className="bg-gray-100 p-3 rounded-lg flex justify-between items-center text-sm shadow-md hover:shadow-lg transition-all duration-300">
                <p className="text-gray-700">{activity}</p>
                <button className="btn btn--pastel-pink rounded-full w-8 h-8 flex items-center justify-center p-0"><Icons.Plus /></button>
            </div>
        ))}
    </div>
);

export default FunActivitiesCard;