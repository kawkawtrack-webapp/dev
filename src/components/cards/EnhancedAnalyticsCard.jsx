import React, { useState } from 'react';
import { motion } from 'framer-motion';
import ReactECharts from 'echarts-for-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { useAuth } from '../../contexts/AuthContext';
import { demoUser } from '../../data/demo-user-data';
import { Brain, Zap, TrendingUp, Target, Award, Info } from 'lucide-react';

const EnhancedAnalyticsCard = () => {
    const { user, isDemoMode } = useAuth();
    const [activeTab, setActiveTab] = useState('Weekly');

    const currentUser = isDemoMode ? demoUser : user;

    const data = {
        Daily: {
            macronutrients: [
                { name: 'Protein', value: 80 }, 
                { name: 'Carbs', value: 250 }, 
                { name: 'Fats', value: 60 },
                { name: 'Sugar', value: 45 },
                { name: 'Fiber', value: 25 }
            ],
            calorieTrend: [{ name: '6am', calories: 420 }, { name: '12pm', calories: 850 }, { name: '6pm', calories: 580 }, { name: '9pm', calories: 250 }],
            moodEnergyCorrelation: [{ mood: 7, energy: 8, calories: 2100 }],
            aiInsight: "Your calorie intake is well-distributed today. Great job!"
        },
        Weekly: {
            macronutrients: [
                { name: 'Protein', value: 550 }, 
                { name: 'Carbs', value: 1800 }, 
                { name: 'Fats', value: 450 },
                { name: 'Sugar', value: 315 },
                { name: 'Fiber', value: 175 }
            ],
            calorieTrend: [{ name: 'Mon', calories: 1900 }, { name: 'Tue', calories: 2100 }, { name: 'Wed', calories: 1850 }, { name: 'Thu', calories: 2200 }, { name: 'Fri', calories: 2400 }, { name: 'Sat', calories: 2600 }, { name: 'Sun', calories: 2300 }],
            moodEnergyCorrelation: [{ mood: 7, energy: 8, calories: 1900 }, { mood: 8, energy: 7, calories: 2100 }, { mood: 9, energy: 9, calories: 1850 }, { mood: 7, energy: 6, calories: 2200 }, { mood: 6, energy: 5, calories: 2400 }, { mood: 5, energy: 4, calories: 2600 }, { mood: 8, energy: 7, calories: 2300 }],
            aiInsight: "You tend to have more energy on days with higher protein intake. Consider a protein-rich breakfast."
        },
        Monthly: {
            macronutrients: [
                { name: 'Protein', value: 2200 }, 
                { name: 'Carbs', value: 7200 }, 
                { name: 'Fats', value: 1800 },
                { name: 'Sugar', value: 1260 },
                { name: 'Fiber', value: 700 }
            ],
            calorieTrend: [{ name: 'Week 1', calories: 14500 }, { name: 'Week 2', calories: 15200 }, { name: 'Week 3', calories: 14800 }, { name: 'Week 4', calories: 15500 }],
            moodEnergyCorrelation: [{ mood: 7.5, energy: 8, calories: 14500 }, { mood: 8, energy: 7.5, calories: 15200 }, { mood: 7, energy: 7, calories: 14800 }, { mood: 8.5, energy: 8, calories: 15500 }],
            aiInsight: "Your calorie intake has been consistent this month. You might see a mood boost by adding more complex carbs."
        }
    };

    const COLORS = { 
        'Protein': '#3b82f6', 
        'Carbs': '#10b981', 
        'Fats': '#f97316',
        'Sugar': '#ec4899',
        'Fiber': '#8b5cf6'
    };
    const currentData = data[activeTab];

    const getRoseChartOption = () => {
        return {
            tooltip: {
                trigger: 'item',
                formatter: '{a} <br/>{b} : {c}g ({d}%)'
            },
            legend: {
                left: 'center',
                top: 'bottom',
                data: currentData.macronutrients.map(item => item.name),
                textStyle: {
                    color: '#333'
                },
                icon: 'circle',
                itemGap: 10
            },
            series: [
                {
                    name: 'Macronutrients',
                    type: 'pie',
                    radius: ['30%', '80%'],
                    center: ['50%', '45%'], // Adjust center to make space for legend
                    roseType: 'area',
                    itemStyle: {
                        borderRadius: 8
                    },
                    label: {
                        show: false
                    },
                    data: currentData.macronutrients.map(item => ({
                        ...item,
                        itemStyle: {
                            color: COLORS[item.name]
                        }
                    })),
                }
            ]
        };
    };

    return (
        <div className="bg-white rounded-2xl p-6 shadow-lg border border-gray-200 hover:shadow-xl transition-all duration-300">
            <div className="flex justify-between items-center mb-6">
                <h3 className="text-xl font-bold text-gray-800 flex items-center"><TrendingUp className="mr-2 text-indigo-500"/> Enhanced Analytics</h3>
                <div className="flex space-x-2 bg-gray-100 p-1 rounded-full">
                    {['Daily', 'Weekly', 'Monthly'].map(tab => (
                        <button key={tab} onClick={() => setActiveTab(tab)} className={`px-4 py-2 rounded-full font-semibold text-sm transition-all duration-300 ${activeTab === tab ? 'bg-indigo-500 text-white shadow' : 'text-gray-600 hover:bg-gray-200'}`}>{tab}</button>
                    ))}
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6">
                {/* Macronutrient Breakdown */}
                <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5 }} className="bg-gray-50 rounded-xl p-5 shadow-md">
                    <h4 className="font-semibold text-gray-700 mb-4">Macronutrient Breakdown</h4>
                    <ReactECharts option={getRoseChartOption()} style={{ height: 250 }} />
                </motion.div>

                {/* Calorie Trends */}
                <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5, delay: 0.1 }} className="bg-gray-50 rounded-xl p-5 shadow-md">
                    <h4 className="font-semibold text-gray-700 mb-4">Calorie Trends</h4>
                    <ResponsiveContainer width="100%" height={200}>
                        <LineChart data={currentData.calorieTrend} margin={{ top: 5, right: 20, left: -10, bottom: 5 }}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="name" />
                            <YAxis />
                            <Tooltip />
                            <Line type="monotone" dataKey="calories" stroke="#8884d8" strokeWidth={2} />
                        </LineChart>
                    </ResponsiveContainer>
                </motion.div>

                {/* AI-Powered Insights */}
                <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5, delay: 0.3 }} className="lg:col-span-2 xl:col-span-1 bg-indigo-50 rounded-xl p-5 shadow-md flex flex-col justify-center items-center text-center">
                    <Brain className="text-indigo-500 mb-3" size={32} />
                    <h4 className="font-semibold text-indigo-800 mb-2">AI-Powered Insight</h4>
                    <p className="text-sm text-indigo-700">{currentData.aiInsight}</p>
                </motion.div>
            </div>
        </div>
    );
};

export default EnhancedAnalyticsCard;