import React, { useState, useEffect } from 'react';
import { Apple, Utensils, Zap, Heart, Clock, TrendingUp } from 'lucide-react';

const NutritionCarousel = () => {
    const [currentIndex, setCurrentIndex] = useState(0);

    // 12 different nutrition info cards with varied meal examples
    const nutritionCards = [
        {
            meal: "Chicken Salad with Avocado",
            calories: 420,
            protein: 35,
            carbs: 12,
            fat: 28,
            fiber: 8,
            benefits: ["High protein for muscle building", "Healthy fats from avocado", "Rich in vitamins A & K"],
            icon: <Utensils className="w-6 h-6" />,
            color: "from-green-400 to-emerald-500"
        },
        {
            meal: "Quinoa Buddha Bowl",
            calories: 380,
            protein: 18,
            carbs: 45,
            fat: 15,
            fiber: 12,
            benefits: ["Complete protein source", "High fiber content", "Rich in antioxidants"],
            icon: <Apple className="w-6 h-6" />,
            color: "from-purple-400 to-pink-500"
        },
        {
            meal: "Grilled Salmon & Sweet Potato",
            calories: 450,
            protein: 40,
            carbs: 35,
            fat: 18,
            fiber: 6,
            benefits: ["Omega-3 fatty acids", "Complex carbohydrates", "Heart-healthy nutrients"],
            icon: <Heart className="w-6 h-6" />,
            color: "from-orange-400 to-red-500"
        },
        {
            meal: "Greek Yogurt Parfait",
            calories: 280,
            protein: 20,
            carbs: 35,
            fat: 8,
            fiber: 5,
            benefits: ["Probiotics for gut health", "Calcium for bones", "Natural energy boost"],
            icon: <Zap className="w-6 h-6" />,
            color: "from-blue-400 to-cyan-500"
        },
        {
            meal: "Turkey & Hummus Wrap",
            calories: 350,
            protein: 25,
            carbs: 40,
            fat: 12,
            fiber: 7,
            benefits: ["Lean protein source", "Plant-based protein", "Sustained energy"],
            icon: <TrendingUp className="w-6 h-6" />,
            color: "from-yellow-400 to-orange-500"
        },
        {
            meal: "Vegetable Stir-Fry with Tofu",
            calories: 320,
            protein: 22,
            carbs: 25,
            fat: 16,
            fiber: 9,
            benefits: ["Plant-based protein", "Colorful antioxidants", "Low calorie density"],
            icon: <Apple className="w-6 h-6" />,
            color: "from-green-400 to-teal-500"
        },
        {
            meal: "Overnight Oats with Berries",
            calories: 300,
            protein: 12,
            carbs: 50,
            fat: 8,
            fiber: 10,
            benefits: ["Slow-release energy", "Antioxidant-rich berries", "Heart-healthy oats"],
            icon: <Clock className="w-6 h-6" />,
            color: "from-indigo-400 to-purple-500"
        },
        {
            meal: "Tuna Poke Bowl",
            calories: 400,
            protein: 35,
            carbs: 30,
            fat: 15,
            fiber: 6,
            benefits: ["High-quality protein", "Omega-3 rich", "Fresh vegetables"],
            icon: <Utensils className="w-6 h-6" />,
            color: "from-teal-400 to-blue-500"
        },
        {
            meal: "Lentil Soup with Bread",
            calories: 340,
            protein: 18,
            carbs: 55,
            fat: 6,
            fiber: 15,
            benefits: ["High fiber content", "Plant-based protein", "Iron and folate rich"],
            icon: <Heart className="w-6 h-6" />,
            color: "from-amber-400 to-orange-500"
        },
        {
            meal: "Egg & Spinach Scramble",
            calories: 250,
            protein: 20,
            carbs: 8,
            fat: 16,
            fiber: 3,
            benefits: ["Complete protein", "Iron from spinach", "Vitamin D and B12"],
            icon: <Zap className="w-6 h-6" />,
            color: "from-lime-400 to-green-500"
        },
        {
            meal: "Chicken & Rice Bowl",
            calories: 480,
            protein: 42,
            carbs: 45,
            fat: 14,
            fiber: 4,
            benefits: ["Muscle building protein", "Energy from carbs", "Post-workout recovery"],
            icon: <TrendingUp className="w-6 h-6" />,
            color: "from-rose-400 to-pink-500"
        },
        {
            meal: "Smoothie Bowl with Nuts",
            calories: 360,
            protein: 15,
            carbs: 42,
            fat: 18,
            fiber: 12,
            benefits: ["Antioxidant powerhouse", "Healthy fats", "Natural fruit sugars"],
            icon: <Apple className="w-6 h-6" />,
            color: "from-violet-400 to-purple-500"
        }
    ];

    // Auto-rotate carousel every 5 seconds
    useEffect(() => {
        const interval = setInterval(() => {
            setCurrentIndex((prevIndex) => 
                prevIndex === nutritionCards.length - 1 ? 0 : prevIndex + 1
            );
        }, 5000);

        return () => clearInterval(interval);
    }, [nutritionCards.length]);

    const currentCard = nutritionCards[currentIndex];
    
    const goToNext = () => {
        setCurrentIndex((prevIndex) => (prevIndex + 1) % nutritionCards.length);
    };

    return (
        <div className="relative overflow-hidden bg-white rounded-2xl shadow-lg border border-gray-100">
            {/* Main Card */}
            <div 
                className="transition-all duration-500 ease-in-out p-6 cursor-pointer hover:bg-gray-50 active:bg-gray-100"
                onClick={goToNext}
                title="Click to see next nutrition insight"
            >
                <div className="bg-white rounded-xl">
                    {/* Header */}
                    <div className="flex items-center justify-between mb-4">
                        <div className="flex items-center space-x-3">
                            <div className="bg-gradient-to-br from-blue-100 to-purple-100 p-3 rounded-xl">
                                <div className="text-blue-600">
                                    {currentCard.icon}
                                </div>
                            </div>
                            <div>
                                <h3 className="font-bold text-lg text-gray-800">{currentCard.meal}</h3>
                                <p className="text-gray-500 text-sm">Nutritional Breakdown</p>
                            </div>
                        </div>
                        <div className="text-right">
                            <div className="text-2xl font-bold text-gray-800">{currentCard.calories}</div>
                            <div className="text-gray-500 text-sm">calories</div>
                        </div>
                    </div>

                    {/* Macros Grid */}
                    <div className="grid grid-cols-4 gap-3 mb-4">
                        <div className="bg-gradient-to-br from-rose-50 to-pink-100 rounded-lg p-3 text-center border border-rose-100">
                            <div className="font-bold text-lg text-rose-600">{currentCard.protein}g</div>
                            <div className="text-rose-500 text-xs">Protein</div>
                        </div>
                        <div className="bg-gradient-to-br from-amber-50 to-yellow-100 rounded-lg p-3 text-center border border-amber-100">
                            <div className="font-bold text-lg text-amber-600">{currentCard.carbs}g</div>
                            <div className="text-amber-500 text-xs">Carbs</div>
                        </div>
                        <div className="bg-gradient-to-br from-emerald-50 to-green-100 rounded-lg p-3 text-center border border-emerald-100">
                            <div className="font-bold text-lg text-emerald-600">{currentCard.fat}g</div>
                            <div className="text-emerald-500 text-xs">Fat</div>
                        </div>
                        <div className="bg-gradient-to-br from-violet-50 to-purple-100 rounded-lg p-3 text-center border border-violet-100">
                            <div className="font-bold text-lg text-violet-600">{currentCard.fiber}g</div>
                            <div className="text-violet-500 text-xs">Fiber</div>
                        </div>
                    </div>

                    {/* Benefits */}
                    <div className="space-y-2">
                        <h4 className="font-semibold text-sm text-gray-700">Key Benefits:</h4>
                        <div className="space-y-1">
                            {currentCard.benefits.map((benefit, index) => (
                                <div key={index} className="flex items-center space-x-2">
                                    <div className="w-1.5 h-1.5 bg-blue-400 rounded-full"></div>
                                    <span className="text-gray-600 text-sm">{benefit}</span>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </div>

            {/* Progress Indicators */}
            <div className="flex justify-center pb-4 space-x-2">
                {nutritionCards.map((_, index) => (
                    <div
                        key={index}
                        className={`h-2 rounded-full transition-all duration-300 ${
                            index === currentIndex 
                                ? 'bg-gradient-to-r from-blue-400 to-purple-500 w-6' 
                                : 'bg-gray-200 w-2'
                        }`}
                    />
                ))}
            </div>

            {/* Card Counter */}
            <div className="text-center pb-4">
                <span className="text-gray-400 text-sm">
                    {currentIndex + 1} of {nutritionCards.length}
                </span>
            </div>
        </div>
    );
};

export default NutritionCarousel;