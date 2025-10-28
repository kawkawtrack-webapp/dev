import React from 'react';
import { motion } from 'framer-motion';
import { PieChart, Pie, Cell, Tooltip, Legend, ScatterChart, Scatter, XAxis, YAxis, ZAxis, ResponsiveContainer } from 'recharts';
import { useAuth } from '../../contexts/AuthContext';
import { demoUser } from '../../data/demo-user-data';

const AnalyticsDashboardCard = () => {
    const { user, isDemoMode } = useAuth();
    const [activeTab, setActiveTab] = React.useState('Daily');
    
    // Use demo user data if in demo mode, otherwise use authenticated user or default data
    const currentUser = isDemoMode ? demoUser : user;
    
    const data = {
        Daily: {
            calorieData: currentUser?.weeklyProgress?.dailyCalories || [{ meal: 'Breakfast', calories: 420 }, { meal: 'Lunch', calories: 850 }, { meal: 'Dinner', calories: 580 }, { meal: 'Snacks', calories: 250 }],
            moodCorrelationData: currentUser?.moodData?.correlations || [{ calories: 1550, mood: 6 }, { calories: 1680, mood: 7 }, { calories: 1950, mood: 9.5 }, { calories: 2000, mood: 8 }, { calories: 2150, mood: 4 }, { calories: 2500, mood: 3 }],
            moodDistributionData: currentUser?.moodData?.distribution || [{ name: 'Happy', value: 5 }, { name: 'Neutral', value: 2 }, { name: 'Sad', value: 1 }],
        },
        Weekly: {
            calorieData: [{ meal: 'Mon', calories: 1900 }, { meal: 'Tue', calories: 2100 }, { meal: 'Wed', calories: 1850 }, { meal: 'Thu', calories: 2200 }, { meal: 'Fri', calories: 2400 }, { meal: 'Sat', calories: 2600 }, { meal: 'Sun', calories: 2300 }],
            moodCorrelationData: [{ calories: 1900, mood: 7 }, { calories: 2100, mood: 8 }, { calories: 1850, mood: 9 }, { calories: 2200, mood: 7 }, { calories: 2400, mood: 6 }, { calories: 2600, mood: 5 }, { calories: 2300, mood: 8 }],
            moodDistributionData: [{ name: 'Happy', value: 30 }, { name: 'Neutral', value: 15 }, { name: 'Sad', value: 5 }, { name: 'Stressed', value: 10 }],
        },
        Monthly: {
            calorieData: [{ meal: 'Week 1', calories: 14500 }, { meal: 'Week 2', calories: 15200 }, { meal: 'Week 3', calories: 14800 }, { meal: 'Week 4', calories: 15500 }],
            moodCorrelationData: [{ calories: 14500, mood: 7.5 }, { calories: 15200, mood: 8 }, { calories: 14800, mood: 7 }, { calories: 15500, mood: 8.5 }],
            moodDistributionData: [{ name: 'Happy', value: 120 }, { name: 'Neutral', value: 60 }, { name: 'Sad', value: 20 }, { name: 'Stressed', value: 40 }, { name: 'Energetic', value: 50 }],
        }
    };
    
    const COLORS = ['#76c14b', '#a0d981', '#fdd70a', '#eb9447', '#eb114d', '#ff0000'];

    const currentData = data[activeTab];

    return (
        <>
            <div className="flex justify-between items-center mb-6">
                <div className="flex space-x-2">
                    {['Daily', 'Weekly', 'Monthly'].map(tab => (
                        <button key={tab} onClick={() => setActiveTab(tab)} className={`px-4 py-2 rounded-full font-semibold transition-all duration-200 ${activeTab === tab ? 'btn btn--pastel-orange' : 'btn btn--pastel-blue'}`}>{tab}</button> 
                    ))}
                </div>
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-5 hover:shadow-xl transition-all duration-300">
                    <h3 className="font-semibold text-gray-700 mb-4">Calorie Intake ({activeTab})</h3>
                    <div className="h-64">
                         <ResponsiveContainer width="100%" height="100%">
                            <PieChart>
                                <Pie data={currentData.calorieData} dataKey="calories" nameKey="meal" cx="50%" cy="50%" outerRadius={80} label>
                                    {currentData.calorieData.map((entry, index) => <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />)}
                                </Pie>
                                <Tooltip />
                            </PieChart>
                         </ResponsiveContainer>
                    </div>
                </div>
                <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-5 hover:shadow-xl transition-all duration-300">
                    <h3 className="font-semibold text-gray-700 mb-4">{activeTab}'s Summary</h3>
                    <div className="space-y-4">
                        <div className="flex justify-between items-center">
                            <p className="text-gray-700">Total Calories</p>
                            <span className="font-bold text-lg bg-orange-100 text-orange-700 px-3 py-1 rounded-full shadow-sm">1,850 cal</span>
                        </div>
                        <div className="flex justify-between items-center">
                            <p className="text-gray-700">Goal Progress</p>
                            <span className="font-bold text-lg bg-green-100 text-green-700 px-3 py-1 rounded-full shadow-sm">92.5%</span>
                        </div>
                        <div className="flex justify-between items-center">
                            <p className="text-gray-700">Meals Logged</p>
                             <span className="font-bold text-lg bg-blue-100 text-blue-700 px-3 py-1 rounded-full shadow-sm">4/5</span>
                        </div>
                        <div className="flex justify-between items-center">
                            <p className="text-gray-700">Average Mood</p>
                             <span className="font-bold text-lg bg-yellow-100 text-yellow-700 px-3 py-1 rounded-full shadow-sm">😊 Happy</span>
                        </div>
                    </div>
                </div>
                <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-5 hover:shadow-xl transition-all duration-300">
                     <h3 className="font-semibold text-gray-700 mb-4">Mood vs Calorie Correlation</h3>
                    <div className="h-64">
                        <ResponsiveContainer>
                            <ScatterChart margin={{ top: 20, right: 20, bottom: 20, left: -20 }}>
                                <XAxis type="number" dataKey="calories" name="calories" unit="cal" />
                                <YAxis type="number" dataKey="mood" name="mood" unit="/10"/>
                                <ZAxis range={[100]} />
                                <Tooltip cursor={{ strokeDasharray: '3 3' }} />
                                <Scatter name="Mood vs Calories" data={currentData.moodCorrelationData} fill="#eb9447" />
                            </ScatterChart>
                        </ResponsiveContainer>
                    </div>
                     <p className="text-sm text-center text-gray-600 mt-2">Higher mood scores often correlate with balanced calorie intake.</p>
                </div>
                <div className="bg-gray-50 rounded-xl shadow-lg border border-gray-200 p-5 hover:shadow-xl transition-all duration-300">
                    <h3 className="font-semibold text-gray-700 mb-4">Mood Distribution</h3>
                    <div className="h-64">
                         <ResponsiveContainer>
                            <PieChart>
                                <Pie data={currentData.moodDistributionData} cx="50%" cy="50%" labelLine={false} outerRadius={80} fill="#8884d8" dataKey="value">
                                    {currentData.moodDistributionData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                    ))}
                                </Pie>
                                <Legend />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </>
    );
};

export default AnalyticsDashboardCard;