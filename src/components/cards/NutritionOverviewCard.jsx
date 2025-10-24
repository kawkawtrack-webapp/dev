import React from 'react';
import { motion } from 'framer-motion';
import { useAuth } from '../../contexts/AuthContext';
import { demoUser } from '../../data/demo-user-data';

const NutritionOverviewCard = () => {
    const { user, isDemoMode } = useAuth();
    
    // Use demo user data if in demo mode, otherwise use authenticated user or default data
    const currentUser = isDemoMode ? demoUser : user;
    const nutritionGoals = currentUser?.nutritionGoals || {};
    
    const nutrients = [
        { name: 'Calories', value: nutritionGoals.calories?.current || 1850, goal: nutritionGoals.calories?.target || 2200, color: 'bg-[#eb9447]' },
        { name: 'Protein', value: nutritionGoals.protein?.current || 120, goal: nutritionGoals.protein?.target || 150, color: 'bg-[#76c14b]' },
        { name: 'Carbs', value: nutritionGoals.carbs?.current || 180, goal: nutritionGoals.carbs?.target || 220, color: 'bg-[#4ebbde]' },
        { name: 'Fat', value: nutritionGoals.fat?.current || 65, goal: nutritionGoals.fat?.target || 80, color: 'bg-[#eb114d]' },
        { name: 'Fiber', value: nutritionGoals.fiber?.current || 15, goal: nutritionGoals.fiber?.target || 30, color: 'bg-[#fdd70a]' },
    ];

    return (
         <div className="space-y-4">
             {nutrients.map(nutrient => (
                 <div key={nutrient.name} className="bg-gray-50 p-3 rounded-lg shadow-sm hover:shadow-md transition-all duration-300">
                     <div className="flex justify-between items-center mb-2">
                         <span className="font-semibold text-gray-700">{nutrient.name}</span>
                         <span className="text-sm text-gray-600">{nutrient.value}g / {nutrient.goal}g</span>
                     </div>
                     <div className="w-full bg-gray-200 rounded-full h-3 shadow-inner">
                        <motion.div 
                            className={`h-3 rounded-full ${nutrient.color} shadow-sm`}
                            initial={{ width: 0 }}
                            animate={{ width: `${(nutrient.value / nutrient.goal) * 100}%` }}
                            transition={{ duration: 1, ease: "easeOut" }}
                        />
                     </div>
                 </div>
             ))}
         </div>
    );
};

export default NutritionOverviewCard;