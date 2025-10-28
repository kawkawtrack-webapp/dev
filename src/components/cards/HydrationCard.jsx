import React from 'react';
import { Icons } from '../../assets';

const HydrationCard = () => {
    const [glasses, setGlasses] = React.useState(6);
    const totalGlasses = 8;
    
    const getHydrationMessage = () => {
        if (glasses < 3) return "Let's get sipping! Your body is craving that H2O goodness.";
        if (glasses < 6) return "You're halfway there! Keep up the great work, hydration hero.";
        if (glasses < 8) return "Water you waiting for? You're just a couple of glasses away from your goal!";
        return "Goal unlocked! You're a true hydro-homie. Your body thanks you!";
    };

    return (
        <div className="bg-gray-50 p-6 rounded-3xl h-full flex flex-col shadow-lg hover:shadow-xl transition-all duration-300">
            <h2 className="font-bold text-xl mb-4">Hydration</h2>
            <div className="flex items-center space-x-2">
                {[...Array(totalGlasses)].map((_, i) => (
                     <svg key={i} className={`w-8 h-8 ${i < glasses ? 'text-[#4ebbde]' : 'text-gray-300'}`} viewBox="0 0 24 24" fill="currentColor"><path d="M4 2h16v2l-2 16H6L4 4V2Z" /></svg>
                ))}
            </div>
            <p className="text-sm text-gray-600 my-4">{glasses} / {totalGlasses} glasses today</p>
            <p className="text-sm bg-white/80 p-3 rounded-lg flex-1"> <Icons.Sparkle className="inline mr-2 text-[#4ebbde]"/>{getHydrationMessage()}</p>
            <button 
                onClick={() => setGlasses(g => Math.min(g + 1, totalGlasses))}
                className="w-full mt-4 btn btn--pastel-blue font-semibold py-2 rounded-full transition-all duration-300 transform hover:-translate-y-0.5"
            >
                Log Water
            </button>
        </div>
    );
};

export default HydrationCard;