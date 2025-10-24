import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
    FaGoogle,
    FaFacebook,
    FaEnvelope,
    FaLock,
    FaUser,
    FaTimes,
    FaCheck,
    FaStar,
    FaQuoteLeft,
    FaQuoteRight,
    FaArrowRight,
    FaChartLine,
    FaUtensils,
    FaHeart,
    FaBrain,
    FaUsers,
    FaDumbbell,
    FaAppleAlt,
    FaCalendarCheck,
    FaRobot,
    FaTwitter,
    FaInstagram,
    FaLinkedin,
    FaYoutube,
    FaPlay,
    FaPhone,
    FaMapMarkerAlt,
    FaRocket,
    FaShieldAlt,
    FaHeadset,
    FaGithub,
    FaTiktok
} from 'react-icons/fa';
import { useAuth } from '../contexts/AuthContext';
import LoginModal from '../components/modals/LoginModal';

const LandingPage = ({ onNavigate, onLoginClick, onSignupClick }) => {
    const { loginAsDemo } = useAuth();
    const [isLoginModalOpen, setIsLoginModalOpen] = useState(false);
    const [loginModalMode, setLoginModalMode] = useState('login');

    const handleOpenLogin = () => {
        setLoginModalMode('login');
        setIsLoginModalOpen(true);
    };

    const handleOpenRegister = () => {
        setLoginModalMode('register');
        setIsLoginModalOpen(true);
    };

    const features = [
        {
            icon: <FaUtensils className="text-4xl text-green-500" />,
            title: "Smart Meal Tracking",
            description: "AI-powered meal recognition and nutrition tracking with instant insights",
            details: ["Photo-based meal logging", "Automatic calorie calculation", "Macro nutrient breakdown", "Meal suggestions"],
            color: "green"
        },
        {
            icon: <FaBrain className="text-4xl text-purple-500" />,
            title: "AI Wellness Coach",
            description: "Personalized health recommendations powered by advanced AI technology",
            details: ["Custom meal plans", "Health goal tracking", "Progress analytics", "Smart recommendations"],
            color: "purple"
        },
        {
            icon: <FaHeart className="text-4xl text-red-500" />,
            title: "Health Monitoring",
            description: "Comprehensive health tracking with real-time insights and alerts",
            details: ["Mood tracking", "Sleep patterns", "Energy levels", "Health trends"],
            color: "red"
        },
        {
            icon: <FaUsers className="text-4xl text-blue-500" />,
            title: "Community Support",
            description: "Connect with like-minded individuals on your wellness journey",
            details: ["Discussion forums", "Recipe sharing", "Challenge groups", "Expert advice"],
            color: "blue"
        },
        {
            icon: <FaDumbbell className="text-4xl text-orange-500" />,
            title: "Fitness Integration",
            description: "Seamlessly integrate your fitness routine with nutrition planning",
            details: ["Workout tracking", "Calorie burn calculation", "Exercise recommendations", "Progress monitoring"],
            color: "orange"
        },
        {
            icon: <FaRobot className="text-4xl text-indigo-500" />,
            title: "Smart Assistant",
            description: "24/7 AI companion for all your health and wellness queries",
            details: ["Instant Q&A", "Meal planning help", "Health tips", "Motivation support"],
            color: "indigo"
        },
        {
            icon: <FaChartLine className="text-4xl text-teal-500" />,
            title: "Advanced Analytics",
            description: "Deep insights into your health patterns and progress over time",
            details: ["Trend analysis", "Goal progress", "Habit tracking", "Performance metrics"],
            color: "teal"
        },
        {
            icon: <FaCalendarCheck className="text-4xl text-pink-500" />,
            title: "Meal Planning",
            description: "Intelligent meal planning that adapts to your preferences and goals",
            details: ["Weekly meal plans", "Shopping lists", "Recipe suggestions", "Dietary preferences"],
            color: "pink"
        },
        {
            icon: <FaAppleAlt className="text-4xl text-yellow-500" />,
            title: "Nutrition Database",
            description: "Comprehensive food database with detailed nutritional information",
            details: ["100,000+ foods", "Barcode scanning", "Custom recipes", "Nutritional facts"],
            color: "yellow"
        }
    ];

    const testimonials = [
        {
            name: "Sarah Johnson",
            role: "Fitness Enthusiast",
            content: "This platform transformed my approach to health. The AI recommendations are spot-on!",
            rating: 5,
            avatar: "SJ"
        },
        {
            name: "Michael Chen",
            role: "Busy Professional",
            content: "Finally, a health app that understands my lifestyle. The meal planning is a game-changer.",
            rating: 5,
            avatar: "MC"
        },
        {
            name: "Emily Rodriguez",
            role: "Health Coach",
            content: "I recommend this to all my clients. The comprehensive tracking features are unparalleled.",
            rating: 5,
            avatar: "ER"
        }
    ];



    return (
        <div className="min-h-screen bg-gradient-to-br from-green-50 via-white to-blue-50">
            {/* Header Ribbon */}
            <div className="fixed top-0 w-full bg-gradient-to-r from-green-600 to-blue-600 text-white py-2 px-4 z-50">
                <div className="max-w-7xl mx-auto flex flex-col sm:flex-row justify-between items-center text-sm">
                    <div className="flex items-center space-x-4 mb-2 sm:mb-0">
                        <span className="flex items-center">
                            <FaEnvelope className="mr-2" />
                            support@kawkawtrack.com
                        </span>
                        <span className="hidden sm:flex items-center">
                            <FaPhone className="mr-2" />
                            +1-800-KAWKAWT
                        </span>
                    </div>
                    <div className="flex items-center space-x-4">
                        <a href="https://twitter.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaTwitter />
                        </a>
                        <a href="https://facebook.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaFacebook />
                        </a>
                        <a href="https://instagram.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaInstagram />
                        </a>
                        <a href="https://linkedin.com/company/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaLinkedin />
                        </a>
                        <a href="https://youtube.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaYoutube />
                        </a>
                        <a href="https://tiktok.com/@kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaTiktok />
                        </a>
                        <a href="https://github.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition">
                            <FaGithub />
                        </a>
                    </div>
                </div>
            </div>

            {/* Navigation */}
            <nav className="fixed w-full bg-white/90 backdrop-blur-md shadow-sm z-40" style={{ top: '40px' }}>
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="flex justify-between items-center h-16">
                        <div className="flex items-center space-x-2 cursor-pointer" onClick={() => onNavigate('Dashboard')}>
                            <div className="w-8 h-8 bg-gradient-to-r from-green-500 to-blue-500 rounded-lg flex items-center justify-center">
                                <span className="text-white font-bold">K</span>
                            </div>
                            <span className="text-xl font-bold text-gray-800">KawKawTrack</span>
                        </div>
                        <div className="hidden md:flex items-center space-x-8">
                            <a href="#features" className="text-gray-600 hover:text-gray-900 transition">Features</a>
                            <a href="#testimonials" className="text-gray-600 hover:text-gray-900 transition">Testimonials</a>
                            <a href="#pricing" className="text-gray-600 hover:text-gray-900 transition">Pricing</a>
                            <button
                                onClick={onLoginClick}
                                className="text-gray-600 hover:text-gray-900 transition"
                            >
                                Login
                            </button>
                            <button
                                onClick={onSignupClick}
                                className="bg-gradient-to-r from-green-500 to-blue-500 text-white px-6 py-2 rounded-full hover:shadow-lg transition"
                            >
                                Get Started
                            </button>
                        </div>
                        <div className="md:hidden">
                            <button className="text-gray-600 hover:text-gray-900">
                                <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                                </svg>
                            </button>
                        </div>
                    </div>
                </div>
            </nav>

            {/* Hero Section */}
            <section className="pt-40 pb-16 px-4 sm:px-6 lg:px-8">
                <div className="max-w-7xl mx-auto">
                    <div className="grid md:grid-cols-2 gap-12 items-center">
                        <motion.div
                            initial={{ opacity: 0, x: -50 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ duration: 0.6 }}
                        >
                            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 leading-tight mb-6">
                                Transform Your
                                <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Health Journey</span>
                            </h1>
                            <p className="text-xl text-gray-600 mb-8">
                                Experience the future of wellness tracking with AI-powered insights, personalized meal plans, and comprehensive health monitoring.
                            </p>
                            <div className="flex flex-col sm:flex-row gap-4 mb-4">
                                <button
                                    onClick={handleOpenRegister}
                                    className="bg-gradient-to-r from-green-500 to-blue-500 text-white px-8 py-4 rounded-full text-lg font-semibold hover:shadow-xl transition flex items-center justify-center space-x-2"
                                >
                                    <span>Start Free Trial</span>
                                    <FaArrowRight />
                                </button>
                                <button
                                    onClick={handleOpenLogin}
                                    className="border-2 border-gray-300 text-gray-700 px-8 py-4 rounded-full text-lg font-semibold hover:border-gray-400 transition"
                                >
                                    Sign In
                                </button>
                            </div>
                            <button
                                onClick={async () => {
                                    try {
                                        await loginAsDemo();
                                        onNavigate('Dashboard');
                                    } catch (error) {
                                        console.error('Demo login failed:', error);
                                    }
                                }}
                                className="group flex items-center space-x-3 text-gray-600 hover:text-green-600 transition-colors"
                            >
                                <div className="w-12 h-12 bg-green-100 group-hover:bg-green-200 rounded-full flex items-center justify-center transition-colors">
                                    <FaPlay className="text-green-600 ml-1" />
                                </div>
                                <div className="text-left">
                                    <p className="font-semibold">Start Demo</p>
                                    <p className="text-sm">Explore without signing up</p>
                                </div>
                            </button>
                            <div className="mt-8 flex items-center space-x-8">
                                <div>
                                    <p className="text-3xl font-bold text-gray-900">50K+</p>
                                    <p className="text-gray-600">Active Users</p>
                                </div>
                                <div>
                                    <p className="text-3xl font-bold text-gray-900">4.9★</p>
                                    <p className="text-gray-600">App Rating</p>
                                </div>
                                <div>
                                    <p className="text-3xl font-bold text-gray-900">1M+</p>
                                    <p className="text-gray-600">Meals Tracked</p>
                                </div>
                            </div>
                        </motion.div>
                        <motion.div
                            initial={{ opacity: 0, y: 50 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ duration: 0.6, delay: 0.2 }}
                            className="relative"
                        >
                            <div className="relative z-10">
                                <div className="bg-white rounded-2xl shadow-2xl p-8">
                                    <div className="space-y-4">
                                        <div className="flex items-center space-x-4">
                                            <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
                                                <FaAppleAlt className="text-green-500 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold">Breakfast</p>
                                                <p className="text-sm text-gray-600">Oatmeal with fruits</p>
                                            </div>
                                            <span className="text-green-500 font-semibold">320 cal</span>
                                        </div>
                                        <div className="flex items-center space-x-4">
                                            <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
                                                <FaUtensils className="text-blue-500 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold">Lunch</p>
                                                <p className="text-sm text-gray-600">Grilled chicken salad</p>
                                            </div>
                                            <span className="text-blue-500 font-semibold">450 cal</span>
                                        </div>
                                        <div className="flex items-center space-x-4">
                                            <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center">
                                                <FaHeart className="text-purple-500 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold">Snack</p>
                                                <p className="text-sm text-gray-600">Protein shake</p>
                                            </div>
                                            <span className="text-purple-500 font-semibold">180 cal</span>
                                        </div>
                                    </div>
                                    <div className="mt-6 pt-6 border-t">
                                        <div className="flex justify-between items-center">
                                            <span className="text-gray-600">Today's Total</span>
                                            <span className="text-2xl font-bold text-gray-900">950 cal</span>
                                        </div>
                                        <div className="mt-2 bg-gray-200 rounded-full h-3">
                                            <div className="bg-gradient-to-r from-green-500 to-blue-500 h-3 rounded-full" style={{ width: '47%' }}></div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            <div className="absolute -top-4 -right-4 w-24 h-24 bg-gradient-to-r from-green-400 to-blue-400 rounded-full opacity-20 blur-2xl"></div>
                            <div className="absolute -bottom-4 -left-4 w-32 h-32 bg-gradient-to-r from-purple-400 to-pink-400 rounded-full opacity-20 blur-2xl"></div>
                        </motion.div>
                    </div>
                </div>
            </section>

            {/* Features Section */}
            <section id="features" className="py-20 bg-gradient-to-br from-gray-50 to-white">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-16"
                    >
                        <h2 className="text-4xl font-bold text-gray-900 mb-4">
                            Everything You Need for
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Better Health</span>
                        </h2>
                        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
                            Our comprehensive platform combines cutting-edge AI with proven wellness strategies to help you achieve your health goals.
                        </p>
                    </motion.div>
                    
                    <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
                        {features.map((feature, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, y: 30 }}
                                whileInView={{ opacity: 1, y: 0 }}
                                viewport={{ once: true }}
                                transition={{ delay: index * 0.1 }}
                                className="group bg-white rounded-2xl p-8 hover:shadow-2xl transition-all duration-300 border border-gray-100 hover:border-gray-200 hover:-translate-y-2"
                            >
                                <div className="mb-6 flex items-center justify-center w-16 h-16 bg-gradient-to-br from-gray-50 to-gray-100 rounded-2xl group-hover:scale-110 transition-transform duration-300">
                                    {feature.icon}
                                </div>
                                <h3 className="text-xl font-bold text-gray-900 mb-3">{feature.title}</h3>
                                <p className="text-gray-600 mb-6">{feature.description}</p>
                                
                                {/* Feature Details */}
                                <div className="space-y-2">
                                    {feature.details.map((detail, detailIndex) => (
                                        <div key={detailIndex} className="flex items-center text-sm text-gray-500">
                                            <div className={`w-2 h-2 rounded-full bg-${feature.color}-500 mr-3 flex-shrink-0`}></div>
                                            <span>{detail}</span>
                                        </div>
                                    ))}
                                </div>
                                
                                {/* Hover Effect Overlay */}
                                <div className={`absolute inset-0 bg-gradient-to-br from-${feature.color}-500/5 to-${feature.color}-600/5 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300 pointer-events-none`}></div>
                            </motion.div>
                        ))}
                    </div>

                    {/* Feature Highlights Banner */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="mt-20 bg-gradient-to-r from-green-500 to-blue-500 rounded-3xl p-8 md:p-12 text-white text-center"
                    >
                        <h3 className="text-3xl font-bold mb-6">Why Choose KawKawTrack?</h3>
                        <div className="grid md:grid-cols-4 gap-8">
                            <div className="flex flex-col items-center">
                                <div className="w-16 h-16 bg-white/20 rounded-full flex items-center justify-center mb-4">
                                    <FaRocket className="text-2xl" />
                                </div>
                                <h4 className="font-semibold mb-2">Fast & Easy</h4>
                                <p className="text-white/90 text-sm">Log meals in seconds with AI-powered recognition</p>
                            </div>
                            <div className="flex flex-col items-center">
                                <div className="w-16 h-16 bg-white/20 rounded-full flex items-center justify-center mb-4">
                                    <FaShieldAlt className="text-2xl" />
                                </div>
                                <h4 className="font-semibold mb-2">Secure & Private</h4>
                                <p className="text-white/90 text-sm">Your health data is encrypted and protected</p>
                            </div>
                            <div className="flex flex-col items-center">
                                <div className="w-16 h-16 bg-white/20 rounded-full flex items-center justify-center mb-4">
                                    <FaBrain className="text-2xl" />
                                </div>
                                <h4 className="font-semibold mb-2">AI-Powered</h4>
                                <p className="text-white/90 text-sm">Smart insights and personalized recommendations</p>
                            </div>
                            <div className="flex flex-col items-center">
                                <div className="w-16 h-16 bg-white/20 rounded-full flex items-center justify-center mb-4">
                                    <FaHeadset className="text-2xl" />
                                </div>
                                <h4 className="font-semibold mb-2">24/7 Support</h4>
                                <p className="text-white/90 text-sm">Get help whenever you need it</p>
                            </div>
                        </div>
                    </motion.div>
                </div>
            </section>

            {/* Testimonials Section */}
            <section id="testimonials" className="py-20 bg-gray-50">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-16"
                    >
                        <h2 className="text-4xl font-bold text-gray-900 mb-4">
                            Loved by
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> 50,000+ Users</span>
                        </h2>
                        <p className="text-xl text-gray-600">See what our community has to say about their experience</p>
                    </motion.div>
                    <div className="grid md:grid-cols-3 gap-8">
                        {testimonials.map((testimonial, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, y: 30 }}
                                whileInView={{ opacity: 1, y: 0 }}
                                viewport={{ once: true }}
                                transition={{ delay: index * 0.1 }}
                                className="bg-white rounded-2xl p-8 shadow-sm hover:shadow-xl transition"
                            >
                                <div className="flex items-center mb-4">
                                    {[...Array(testimonial.rating)].map((_, i) => (
                                        <FaStar key={i} className="text-yellow-400 text-xl" />
                                    ))}
                                </div>
                                <div className="relative mb-6">
                                    <FaQuoteLeft className="absolute -top-2 -left-2 text-gray-200 text-3xl" />
                                    <p className="text-gray-700 italic relative z-10">{testimonial.content}</p>
                                    <FaQuoteRight className="absolute -bottom-2 -right-2 text-gray-200 text-3xl" />
                                </div>
                                <div className="flex items-center">
                                    <div className="w-12 h-12 bg-gradient-to-r from-green-500 to-blue-500 rounded-full flex items-center justify-center text-white font-bold mr-4">
                                        {testimonial.avatar}
                                    </div>
                                    <div>
                                        <p className="font-semibold text-gray-900">{testimonial.name}</p>
                                        <p className="text-sm text-gray-600">{testimonial.role}</p>
                                    </div>
                                </div>
                            </motion.div>
                        ))}
                    </div>
                </div>
            </section>

            {/* Pricing Section */}
            <section id="pricing" className="py-20 bg-white">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-16"
                    >
                        <h2 className="text-4xl font-bold text-gray-900 mb-4">
                            Choose Your
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Perfect Plan</span>
                        </h2>
                        <p className="text-xl text-gray-600 max-w-3xl mx-auto">
                            Start your wellness journey for free, or unlock powerful AI features with our premium plans.
                        </p>
                    </motion.div>

                    <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto">
                        {/* Free Plan */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.1 }}
                            className="bg-gray-50 rounded-2xl p-8 hover:shadow-lg transition-all duration-300"
                        >
                            <div className="text-center mb-8">
                                <h3 className="text-2xl font-bold text-gray-900 mb-2">Free</h3>
                                <div className="mb-4">
                                    <span className="text-4xl font-bold text-gray-900">RM0</span>
                                    <span className="text-gray-600 ml-2">/month</span>
                                </div>
                                <p className="text-gray-600">Perfect for getting started</p>
                            </div>
                            <ul className="space-y-4 mb-8">
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Basic Meal Logging</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Mood Tracking (3 entries/day)</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Calorie & Macro Goals</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Community Access</span>
                                </li>
                            </ul>
                            <button
                                onClick={handleOpenRegister}
                                className="w-full bg-gray-200 text-gray-800 py-3 rounded-lg font-semibold hover:bg-gray-300 transition"
                            >
                                Start for Free
                            </button>
                        </motion.div>

                        {/* Basic Plan - Most Popular */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.2 }}
                            className="bg-gradient-to-br from-green-500 to-blue-500 rounded-2xl p-8 text-white relative hover:shadow-xl transition-all duration-300 transform hover:scale-105"
                        >
                            <div className="absolute -top-4 left-1/2 transform -translate-x-1/2">
                                <span className="bg-yellow-400 text-gray-900 px-4 py-1 rounded-full text-sm font-semibold">
                                    Most Popular
                                </span>
                            </div>
                            <div className="text-center mb-8">
                                <h3 className="text-2xl font-bold mb-2">Basic</h3>
                                <div className="mb-4">
                                    <span className="text-4xl font-bold">RM15</span>
                                    <span className="text-white/80 ml-2">/month</span>
                                </div>
                                <p className="text-white/90">For serious health enthusiasts</p>
                            </div>
                            <ul className="space-y-4 mb-8">
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>Unlimited Meal Logging</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>Unlimited Mood Tracking</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>Advanced Nutrient Tracking</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>AI-Powered Meal Suggestions</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>Personalized Health Insights</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-white mr-3 flex-shrink-0" />
                                    <span>Export Data</span>
                                </li>
                            </ul>
                            <button
                                onClick={handleOpenRegister}
                                className="w-full bg-white text-gray-900 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
                            >
                                Get Started
                            </button>
                        </motion.div>

                        {/* Premium Plan */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.3 }}
                            className="bg-gray-50 rounded-2xl p-8 hover:shadow-lg transition-all duration-300"
                        >
                            <div className="text-center mb-8">
                                <h3 className="text-2xl font-bold text-gray-900 mb-2">Premium</h3>
                                <div className="mb-4">
                                    <span className="text-4xl font-bold text-gray-900">RM30</span>
                                    <span className="text-gray-600 ml-2">/month</span>
                                </div>
                                <p className="text-gray-600">For the ultimate experience</p>
                            </div>
                            <ul className="space-y-4 mb-8">
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">All Basic Features</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Advanced AI Chatbot (Gemini)</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Mood Scanner with Selfie</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Customizable Meal Plans</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Priority Support</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-green-500 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Exclusive Content & Recipes</span>
                                </li>
                            </ul>
                            <button
                                onClick={handleOpenRegister}
                                className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-3 rounded-lg font-semibold hover:shadow-lg transition"
                            >
                                Go Premium
                            </button>
                        </motion.div>
                    </div>

                    {/* Money Back Guarantee */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mt-12"
                    >
                        <div className="inline-flex items-center space-x-2 text-gray-600">
                            <FaShieldAlt className="text-green-500" />
                            <span>30-day money-back guarantee</span>
                        </div>
                        <p className="text-sm text-gray-500 mt-2">
                            Not satisfied? Get a full refund within 30 days, no questions asked.
                        </p>
                    </motion.div>
                </div>
            </section>

            {/* CTA Section */}
            <section className="py-20 bg-gradient-to-r from-green-500 to-blue-500">
                <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                    >
                        <h2 className="text-4xl font-bold text-white mb-6">
                            Ready to Transform Your Health?
                        </h2>
                        <p className="text-xl text-white/90 mb-8">
                            Join thousands of users who have already transformed their health journey with KawKawTrack.
                        </p>
                        <button
                            onClick={handleOpenRegister}
                            className="bg-white text-gray-900 px-8 py-4 rounded-full text-lg font-semibold hover:shadow-xl transition inline-flex items-center space-x-2"
                        >
                            <span>Start Your Free Trial</span>
                            <FaArrowRight />
                        </button>
                        <p className="text-white/80 mt-4">No credit card required • 14-day free trial</p>
                    </motion.div>
                </div>
            </section>

            {/* Login Modal */}
            <LoginModal
                isOpen={isLoginModalOpen}
                onClose={() => setIsLoginModalOpen(false)}
                mode={loginModalMode}
                onModeChange={setLoginModalMode}
            />

            {/* Emphasized Footer */}
            <footer className="bg-gray-900 text-white">
                {/* Main Footer Content */}
                <div className="bg-gradient-to-r from-green-600 to-blue-600 py-12">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                        <div className="grid md:grid-cols-3 gap-8">
                            <div>
                                <div className="flex items-center space-x-2 mb-4">
                                    <div className="w-10 h-10 bg-white rounded-lg flex items-center justify-center">
                                        <span className="text-green-600 font-bold text-xl">K</span>
                                    </div>
                                    <span className="text-2xl font-bold">KawKawTrack</span>
                                </div>
                                <p className="text-white/90 mb-4">
                                    Your complete wellness companion powered by AI. Track meals, monitor health, and achieve your fitness goals with personalized insights.
                                </p>
                                <div className="flex space-x-4">
                                    <a href="https://twitter.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaTwitter />
                                    </a>
                                    <a href="https://facebook.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaFacebook />
                                    </a>
                                    <a href="https://instagram.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaInstagram />
                                    </a>
                                    <a href="https://linkedin.com/company/kawkawtrack" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaLinkedin />
                                    </a>
                                </div>
                            </div>

                            <div>
                                <h3 className="text-xl font-bold mb-4">Quick Links</h3>
                                <ul className="space-y-2">
                                    <li><a href="#features" className="text-white/90 hover:text-white transition">Features</a></li>
                                    <li><a href="#testimonials" className="text-white/90 hover:text-white transition">Testimonials</a></li>
                                    <li><a href="#pricing" className="text-white/90 hover:text-white transition">Pricing</a></li>
                                    <li><a href="#" className="text-white/90 hover:text-white transition">About Us</a></li>
                                    <li><a href="#" className="text-white/90 hover:text-white transition">Blog</a></li>
                                    <li><a href="#" className="text-white/90 hover:text-white transition">Careers</a></li>
                                </ul>
                            </div>

                            <div>
                                <h3 className="text-xl font-bold mb-4">Contact & Support</h3>
                                <div className="space-y-3">
                                    <div className="flex items-center space-x-3">
                                        <FaEnvelope className="text-white/90" />
                                        <a href="mailto:support@kawkawtrack.com" className="text-white/90 hover:text-white transition">
                                            support@kawkawtrack.com
                                        </a>
                                    </div>
                                    <div className="flex items-center space-x-3">
                                        <FaPhone className="text-white/90" />
                                        <span className="text-white/90">+1-800-KAWKAWT</span>
                                    </div>
                                    <div className="flex items-center space-x-3">
                                        <FaHeadset className="text-white/90" />
                                        <span className="text-white/90">24/7 Customer Support</span>
                                    </div>
                                    <div className="flex items-center space-x-3">
                                        <FaShieldAlt className="text-white/90" />
                                        <span className="text-white/90">GDPR & HIPAA Compliant</span>
                                    </div>
                                </div>
                                <div className="mt-6">
                                    <button className="w-full bg-white text-green-600 px-6 py-3 rounded-full font-semibold hover:bg-gray-100 transition flex items-center justify-center space-x-2">
                                        <FaRocket />
                                        <span>Start Free Trial</span>
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Bottom Footer */}
                <div className="bg-gray-950 py-6">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                        <div className="flex flex-col md:flex-row justify-between items-center">
                            <p className="text-gray-400 text-sm mb-4 md:mb-0">
                                © 2024 KawKawTrack. All rights reserved.
                            </p>
                            <div className="flex flex-wrap items-center space-x-6 text-sm">
                                <a href="#" className="text-gray-400 hover:text-white transition">Privacy Policy</a>
                                <a href="#" className="text-gray-400 hover:text-white transition">Terms of Service</a>
                                <a href="#" className="text-gray-400 hover:text-white transition">Cookie Policy</a>
                                <a href="#" className="text-gray-400 hover:text-white transition">Sitemap</a>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Trust Badges */}
                <div className="bg-gray-900 py-8 border-t border-gray-800">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                        <div className="flex flex-wrap justify-center items-center space-x-8 space-y-4">
                            <div className="flex items-center space-x-2 text-gray-400">
                                <FaShieldAlt className="text-green-500" />
                                <span className="text-sm">Secured by SSL</span>
                            </div>
                            <div className="flex items-center space-x-2 text-gray-400">
                                <FaHeart className="text-red-500" />
                                <span className="text-sm">Made with ❤</span>
                            </div>
                            <div className="flex items-center space-x-2 text-gray-400">
                                <span className="text-sm">ISO 27001 Certified</span>
                            </div>
                            <div className="flex items-center space-x-2 text-gray-400">
                                <span className="text-sm">SOC 2 Compliant</span>
                            </div>
                        </div>
                    </div>
                </div>
            </footer>
        </div>
    );
};

export default LandingPage;