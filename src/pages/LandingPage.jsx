import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence, useScroll, useTransform } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import NutritionProgress from '../components/NutritionProgress';
import {
    FaGoogle,
    FaFacebook,
    FaEnvelope,
    FaLock,
    FaUser,
    FaXmark,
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
    FaApple,
    FaCalendarCheck,
    FaRobot,
    FaXTwitter,
    FaInstagram,
    FaLinkedin,
    FaYoutube,
    FaPhone,
    FaLocationDot,
    FaRocket,
    FaShield,
    FaHeadset,
    FaGithub,
    FaTiktok,
    FaChevronDown,
    FaPlay,
    FaMobile,
    FaCloud,
    FaBolt,
    FaAward,
    FaClock,
    FaCircleCheck,
    FaArrowUp,
    FaBars,
} from 'react-icons/fa6';
import { useAuth } from '../contexts/AuthContext';
import LoginModal from '../components/modals/LoginModal';

// Fallback component for icon errors
const SafeIcon = ({ icon: IconComponent, ...props }) => {
  try {
    return <IconComponent {...props} />;
  } catch (error) {
    console.error('Icon rendering error:', error);
    return <div className={`w-6 h-6 bg-gray-300 rounded`} {...props} />;
  }
};


const LandingPage = ({ onLoginClick, onSignupClick }) => {
    const { login } = useAuth();
    const navigate = useNavigate();
    const [isLoginModalOpen, setIsLoginModalOpen] = useState(false);
    const [loginModalMode, setLoginModalMode] = useState('login');
    const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
    const [scrollY, setScrollY] = useState(0);
    const { scrollYProgress } = useScroll();
    
    // Parallax effects for hero section
    const heroY = useTransform(scrollYProgress, [0, 1], [0, -50]);
    const heroOpacity = useTransform(scrollYProgress, [0, 0.5], [1, 0]);

    useEffect(() => {
        const handleScroll = () => setScrollY(window.scrollY);
        window.addEventListener('scroll', handleScroll);
        return () => window.removeEventListener('scroll', handleScroll);
    }, []);

    const handleOpenLogin = () => {
        setLoginModalMode('login');
        setIsLoginModalOpen(true);
        setIsMobileMenuOpen(false);
    };

    const handleOpenRegister = () => {
        setLoginModalMode('register');
        setIsLoginModalOpen(true);
        setIsMobileMenuOpen(false);
    };

    const handleLoginSuccess = () => {
        setIsLoginModalOpen(false);
        navigate('/dashboard');
    };

    const scrollToSection = (sectionId) => {
        const element = document.getElementById(sectionId);
        if (element) {
            element.scrollIntoView({ behavior: 'smooth' });
            setIsMobileMenuOpen(false);
        }
    };

    const scrollToTop = () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    // Add scroll to top button visibility
    const [showScrollTop, setShowScrollTop] = useState(false);
    
    useEffect(() => {
        const handleScroll = () => {
            setShowScrollTop(window.scrollY > 300);
        };
        
        window.addEventListener('scroll', handleScroll);
        return () => window.removeEventListener('scroll', handleScroll);
    }, []);
    

    const features = [
        {
            icon: <img src="/assets/smartmealtracker.png" alt="Smart Meal Tracker icon showing a plate with food items and nutritional information" className="w-50 h-50" />,
            title: "Smart Meal Tracking",
            description: "AI-powered meal recognition and nutrition tracking with instant insights",
            details: ["Photo-based meal logging", "Automatic calorie calculation", "Macro nutrient breakdown", "Meal suggestions"],
            color: "from-green-400 to-green-600",
            bgColor: "from-green-50/50 to-emerald-50/50",
            borderColor: "border-green-200"
        },
        {
            icon: <FaBrain className="text-5xl" />,
            title: "AI Wellness Coach",
            description: "Personalized health recommendations powered by advanced AI technology",
            details: ["Custom meal plans", "Health goal tracking", "Progress analytics", "Smart recommendations"],
            color: "from-purple-400 to-purple-600",
            bgColor: "from-purple-50/50 to-violet-50/50",
            borderColor: "border-purple-200"
        },
        {
            icon: <FaHeart className="text-5xl" />,
            title: "Health Monitoring",
            description: "Comprehensive health tracking with real-time insights and alerts",
            details: ["Mood tracking", "Sleep patterns", "Energy levels", "Health trends"],
            color: "from-red-400 to-red-600",
            bgColor: "from-red-50/50 to-rose-50/50",
            borderColor: "border-red-200"
        },
        {
            icon: <FaUsers className="text-5xl" />,
            title: "Community Support",
            description: "Connect with like-minded individuals on your wellness journey",
            details: ["Discussion forums", "Recipe sharing", "Challenge groups", "Expert advice"],
            color: "from-blue-400 to-blue-600",
            bgColor: "from-blue-50/50 to-indigo-50/50",
            borderColor: "border-blue-200"
        },
        {
            icon: <FaDumbbell className="text-5xl" />,
            title: "Fitness Integration",
            description: "Seamlessly integrate your fitness routine with nutrition planning",
            details: ["Workout tracking", "Calorie burn calculation", "Exercise recommendations", "Progress monitoring"],
            color: "from-orange-400 to-orange-600",
            bgColor: "from-orange-50/50 to-amber-50/50",
            borderColor: "border-orange-200"
        },
        {
            icon: <FaRobot className="text-5xl" />,
            title: "Smart Assistant",
            description: "24/7 AI companion for all your health and wellness queries",
            details: ["Instant Q&A", "Meal planning help", "Health tips", "Motivation support"],
            color: "from-indigo-400 to-indigo-600",
            bgColor: "from-indigo-50/50 to-blue-50/50",
            borderColor: "border-indigo-200"
        }
    ];

    const testimonials = [
        {
            name: "Sarah Johnson",
            role: "Fitness Enthusiast",
            content: "This platform transformed my approach to health. The AI recommendations are spot-on! I've lost 15kg in 3 months.",
            rating: 5,
            avatar: "SJ",
            image: "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=100&h=100&fit=crop&crop=face"
        },
        {
            name: "Michael Chen",
            role: "Busy Professional",
            content: "Finally, a health app that understands my lifestyle. The meal planning is a game-changer. Saved me 5 hours per week.",
            rating: 5,
            avatar: "MC",
            image: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&h=100&fit=crop&crop=face"
        },
        {
            name: "Emily Rodriguez",
            role: "Health Coach",
            content: "I recommend this to all my clients. The comprehensive tracking features are unparalleled. Best health tech I've used.",
            rating: 5,
            avatar: "ER",
            image: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100&h=100&fit=crop&crop=face"
        }
    ];

    const stats = [
        { value: "50K+", label: "Active Users", icon: <FaUsers className="text-2xl" /> },
        { value: "4.9★", label: "App Rating", icon: <FaStar className="text-2xl" /> },
        { value: "1M+", label: "Meals Tracked", icon: <FaUtensils className="text-2xl" /> },
        { value: "95%", label: "Success Rate", icon: <FaChartLine className="text-2xl" /> }
    ];

    const benefits = [
        { icon: <FaBolt />, title: "Lightning Fast", description: "Track meals in seconds with AI" },
        { icon: <FaShield />, title: "100% Secure", description: "Your data is encrypted and protected" },
        { icon: <FaMobile />, title: "Mobile First", description: "Perfect experience on any device" },
        { icon: <FaCloud />, title: "Cloud Sync", description: "Access your data anywhere, anytime" }
    ];



    return (
        <div className="min-h-screen bg-gradient-to-br from-green-50 via-white to-blue-50 overflow-x-hidden">
            {/* Progress Bar */}
            <motion.div
                className="fixed top-0 left-0 right-0 h-1 bg-gradient-to-r from-green-500 to-blue-500 z-50 origin-left"
                style={{ scaleX: scrollYProgress }}
            />
            
            <div className={`sticky top-0 z-40 transition-all duration-300 ${scrollY > 50 ? 'bg-white/95 backdrop-blur-lg shadow-lg' : 'bg-white/90 backdrop-blur-md'}`}>
                {/* Header Ribbon */}
                <div className="bg-gradient-to-r from-green-600 to-blue-600 text-white py-2 px-4">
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
                            <a href="https://twitter.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <SafeIcon icon={FaXTwitter} />
                            </a>
                            <a href="https://facebook.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaFacebook />
                            </a>
                            <a href="https://instagram.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaInstagram />
                            </a>
                            <a href="https://linkedin.com/company/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaLinkedin />
                            </a>
                            <a href="https://youtube.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaYoutube />
                            </a>
                            <a href="https://tiktok.com/@kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaTiktok />
                            </a>
                            <a href="https://github.com/kawkawtrack" target="_blank" rel="noopener noreferrer" className="hover:text-green-200 transition transform hover:scale-110">
                                <FaGithub />
                            </a>
                        </div>
                    </div>
                </div>

                {/* Navigation */}
                <nav className="relative">
                    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                        <div className="flex justify-between items-center h-16">
                            <div className="flex items-center space-x-2 cursor-pointer group" onClick={() => navigate('/dashboard')}>
                                <motion.div
                                    className="w-10 h-10 bg-gradient-to-r from-green-500 to-blue-500 rounded-xl flex items-center justify-center shadow-lg group-hover:shadow-xl transition-shadow"
                                    whileHover={{ rotate: 360 }}
                                    transition={{ duration: 0.5 }}
                                >
                                    <span className="text-white font-bold text-lg">K</span>
                                </motion.div>
                                <span className="text-xl font-bold text-gray-800 group-hover:text-transparent group-hover:bg-gradient-to-r group-hover:from-green-500 group-hover:to-blue-500 group-hover:bg-clip-text transition-all">KawKawTrack</span>
                            </div>
                            
                            {/* Desktop Navigation */}
                            <div className="hidden md:flex items-center space-x-8">
                                <button onClick={() => scrollToSection('features')} className="text-gray-600 hover:text-gray-900 transition font-medium">Features</button>
                                <button onClick={() => scrollToSection('testimonials')} className="text-gray-600 hover:text-gray-900 transition font-medium">Testimonials</button>
                                <button onClick={() => scrollToSection('pricing')} className="text-gray-600 hover:text-gray-900 transition font-medium">Pricing</button>
                                <button onClick={() => scrollToSection('contact')} className="text-gray-600 hover:text-gray-900 transition font-medium">Contact</button>
                            </div>
                            
                            <div className="flex items-center space-x-4">
                                <button
                                    onClick={handleOpenLogin}
                                    className="hidden sm:block text-gray-600 hover:text-gray-900 transition font-medium"
                                >
                                    Login
                                </button>
                                
                                {/* Mobile Menu Toggle */}
                                <button
                                    onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
                                    className="md:hidden text-gray-600 hover:text-gray-900 transition"
                                >
                                    {isMobileMenuOpen ? <FaXmark className="text-2xl" /> : <FaBars className="text-2xl" />}
                                </button>
                            </div>
                        </div>
                    </div>
                    
                    {/* Mobile Menu */}
                    <AnimatePresence>
                        {isMobileMenuOpen && (
                            <motion.div
                                initial={{ opacity: 0, height: 0 }}
                                animate={{ opacity: 1, height: 'auto' }}
                                exit={{ opacity: 0, height: 0 }}
                                className="md:hidden bg-white border-t border-gray-200"
                            >
                                <div className="px-4 py-4 space-y-3">
                                    <button onClick={() => scrollToSection('features')} className="block w-full text-left text-gray-600 hover:text-gray-900 transition font-medium py-2">Features</button>
                                    <button onClick={() => scrollToSection('testimonials')} className="block w-full text-left text-gray-600 hover:text-gray-900 transition font-medium py-2">Testimonials</button>
                                    <button onClick={() => scrollToSection('pricing')} className="block w-full text-left text-gray-600 hover:text-gray-900 transition font-medium py-2">Pricing</button>
                                    <button onClick={() => scrollToSection('contact')} className="block w-full text-left text-gray-600 hover:text-gray-900 transition font-medium py-2">Contact</button>
                                    <button onClick={handleOpenLogin} className="block w-full text-left text-gray-600 hover:text-gray-900 transition font-medium py-2">Login</button>
                                </div>
                            </motion.div>
                        )}
                    </AnimatePresence>
                </nav>
            </div>

            {/* Hero Section */}
            <section className="relative pt-32 pb-20 px-4 sm:px-6 lg:px-8 overflow-hidden">
                {/* Background Elements */}
                <div className="absolute inset-0 overflow-hidden pointer-events-none">
                    <motion.div
                        className="absolute top-20 left-10 w-72 h-72 bg-green-200 rounded-full mix-blend-multiply filter blur-xl opacity-30"
                        animate={{ x: [0, 100, 0], y: [0, -50, 0] }}
                        transition={{ repeat: Infinity, duration: 20, ease: "linear" }}
                    />
                    <motion.div
                        className="absolute top-40 right-10 w-72 h-72 bg-blue-200 rounded-full mix-blend-multiply filter blur-xl opacity-30"
                        animate={{ x: [0, -100, 0], y: [0, 50, 0] }}
                        transition={{ repeat: Infinity, duration: 25, ease: "linear" }}
                    />
                </div>
                
                <div className="max-w-7xl mx-auto relative z-10">
                    <div className="grid lg:grid-cols-2 gap-12 items-center">
                        <motion.div
                            initial={{ opacity: 0, x: -50 }}
                            animate={{ opacity: 1, x: 0 }}
                            transition={{ duration: 0.6 }}
                            style={{ y: heroY, opacity: heroOpacity }}
                        >
                            {/* Badge */}
                            <motion.div
                                initial={{ opacity: 0, scale: 0.8 }}
                                animate={{ opacity: 1, scale: 1 }}
                                transition={{ delay: 0.2, duration: 0.5 }}
                                className="inline-flex items-center bg-green-100 text-green-800 px-4 py-2 rounded-full text-sm font-medium mb-6"
                            >
                                <FaCircleCheck className="mr-2" />
                                Trusted by 50,000+ users worldwide
                            </motion.div>
                            
                            <h1 className="text-5xl md:text-6xl lg:text-7xl font-bold text-gray-900 leading-tight mb-6">
                                Transform Your
                                <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Health Journey</span>
                            </h1>
                            <p className="text-xl md:text-xl text-gray-600 mb-8 leading-relaxed">
                                Experience the future of wellness tracking with AI-powered insights, personalized meal plans, and comprehensive health monitoring.
                            </p>
                            
                            <div className="flex flex-col sm:flex-row gap-4 mb-8">
                                <motion.button
                                    onClick={handleOpenRegister}
                                    className="bg-gradient-to-r from-green-500 to-blue-500 text-white px-8 py-4 rounded-full text-lg font-semibold hover:shadow-xl transition-all flex items-center justify-center space-x-2 group"
                                    whileHover={{ scale: 1.05 }}
                                    whileTap={{ scale: 0.95 }}
                                >
                                    <span>Start Free Trial</span>
                                    <FaArrowRight className="group-hover:translate-x-1 transition-transform" />
                                </motion.button>
                            </div>
                            
                            {/* Stats */}
                            <div className="grid grid-cols-2 sm:grid-cols-4 gap-6">
                                {stats.map((stat, index) => (
                                    <motion.div
                                        key={index}
                                        initial={{ opacity: 0, y: 20 }}
                                        animate={{ opacity: 1, y: 0 }}
                                        transition={{ delay: 0.3 + index * 0.1, duration: 0.5 }}
                                        className="text-center"
                                    >
                                        <div className="flex items-center justify-center mb-2 text-green-500">
                                            {stat.icon}
                                        </div>
                                        <p className="text-3xl font-bold text-gray-900">{stat.value}</p>
                                        <p className="text-sm text-gray-600">{stat.label}</p>
                                    </motion.div>
                                ))}
                            </div>
                        </motion.div>
                        
                        <motion.div
                            initial={{ opacity: 0, y: 50 }}
                            animate={{ opacity: 1, y: 0 }}
                            transition={{ duration: 0.6, delay: 0.2 }}
                            className="relative"
                        >
                            <motion.div
                                className="relative z-10"
                                whileHover={{ y: -5 }}
                                transition={{ duration: 0.3 }}
                            >
                                <div className="bg-white rounded-3xl shadow-2xl p-8 border border-gray-100">
                                    <div className="flex items-center justify-between mb-6">
                                        <h3 className="text-lg font-semibold text-gray-900">Today's Nutrition</h3>
                                        <span className="bg-green-100 text-green-800 px-3 py-1 rounded-full text-sm font-medium">On Track</span>
                                    </div>
                                    
                                    <div className="space-y-4">
                                        <motion.div
                                            className="flex items-center space-x-4 p-3 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer"
                                            whileHover={{ x: 5 }}
                                        >
                                            <div className="w-12 h-12 bg-gradient-to-br from-green-100 to-emerald-100 rounded-xl flex items-center justify-center">
                                                <FaApple className="text-green-600 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold text-gray-900">Breakfast</p>
                                                <p className="text-sm text-gray-600">Oatmeal with fresh fruits</p>
                                            </div>
                                            <span className="text-green-600 font-bold text-lg">320</span>
                                        </motion.div>
                                        
                                        <motion.div
                                            className="flex items-center space-x-4 p-3 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer"
                                            whileHover={{ x: 5 }}
                                        >
                                            <div className="w-12 h-12 bg-gradient-to-br from-blue-100 to-indigo-100 rounded-xl flex items-center justify-center">
                                                <FaUtensils className="text-blue-600 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold text-gray-900">Lunch</p>
                                                <p className="text-sm text-gray-600">Grilled chicken salad</p>
                                            </div>
                                            <span className="text-blue-600 font-bold text-lg">450</span>
                                        </motion.div>
                                        
                                        <motion.div
                                            className="flex items-center space-x-4 p-3 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer"
                                            whileHover={{ x: 5 }}
                                        >
                                            <div className="w-12 h-12 bg-gradient-to-br from-purple-100 to-pink-100 rounded-xl flex items-center justify-center">
                                                <FaHeart className="text-purple-600 text-xl" />
                                            </div>
                                            <div className="flex-1">
                                                <p className="font-semibold text-gray-900">Snack</p>
                                                <p className="text-sm text-gray-600">Protein energy shake</p>
                                            </div>
                                            <span className="text-purple-600 font-bold text-lg">180</span>
                                        </motion.div>
                                    </div>
                                    
                                    <div className="mt-6 pt-6 border-t border-gray-100">
                                        <NutritionProgress
                                            calories={950}
                                            dailyGoal={2000}
                                            animationDelay={1}
                                            animationDuration={1}
                                        />
                                    </div>
                                </div>
                            </motion.div>
                            
                            {/* Floating Elements */}
                            <motion.div
                                className="absolute -top-8 -right-8 w-32 h-32 bg-gradient-to-br from-green-400 to-emerald-400 rounded-full opacity-20 blur-2xl"
                                animate={{ scale: [1, 1.2, 1] }}
                                transition={{ repeat: Infinity, duration: 4, ease: "easeInOut" }}
                            />
                            <motion.div
                                className="absolute -bottom-8 -left-8 w-40 h-40 bg-gradient-to-br from-blue-400 to-indigo-400 rounded-full opacity-20 blur-2xl"
                                animate={{ scale: [1, 1.2, 1] }}
                                transition={{ repeat: Infinity, duration: 4, ease: "easeInOut", delay: 2 }}
                            />
                        </motion.div>
                    </div>
                </div>
                
                {/* Scroll Indicator */}
                <motion.div
                    className="absolute bottom-8 left-1/2 transform -translate-x-1/2 text-gray-400"
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 1.5, duration: 0.5 }}
                >
                    <motion.div
                        animate={{ y: [0, 10, 0] }}
                        transition={{ repeat: Infinity, duration: 2, ease: "easeInOut" }}
                    >
                        <FaChevronDown className="text-2xl" />
                    </motion.div>
                </motion.div>
            </section>

            {/* Features Section */}
            <section id="features" className="py-24 bg-gradient-to-br from-gray-50 to-white relative overflow-hidden">
                {/* Background Pattern */}
                <div className="absolute inset-0 opacity-5">
                    <div className="absolute top-0 left-0 w-full h-full" style={{
                        backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23000000' fill-opacity='0.1'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
                    }}></div>
                </div>
                
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-20"
                    >
                        <motion.div
                            className="inline-flex items-center bg-blue-100 text-blue-800 px-4 py-2 rounded-full text-sm font-medium mb-6"
                            initial={{ opacity: 0, scale: 0.8 }}
                            whileInView={{ opacity: 1, scale: 1 }}
                            transition={{ delay: 0.2 }}
                        >
                            <FaAward className="mr-2" />
                            Award-winning features
                        </motion.div>
                        
                        <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
                            Everything You Need for
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Better Health</span>
                        </h2>
                        <p className="text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed">
                            Our comprehensive platform combines cutting-edge AI with proven wellness strategies to help you achieve your health goals faster and more effectively.
                        </p>
                    </motion.div>
                     
                    <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8 mb-20">
                        {features.map((feature, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, y: 30 }}
                                whileInView={{ opacity: 1, y: 0 }}
                                viewport={{ once: true }}
                                transition={{ delay: index * 0.1 }}
                                whileHover={{ y: -5 }}
                                className="group relative"
                            >
                                <div className={`bg-gradient-to-br ${feature.bgColor} rounded-3xl p-8 h-full border ${feature.borderColor} transition-all duration-300 hover:shadow-2xl relative overflow-hidden`}>
                                    {/* Background decoration */}
                                    <div className={`absolute top-0 right-0 w-32 h-32 bg-gradient-to-br ${feature.color} opacity-10 rounded-full blur-2xl`}></div>
                                    
                                    <div className="relative z-10">
                                        <motion.div
                                            className={`mb-6 flex items-center justify-center w-20 h-20 bg-white rounded-2xl shadow-lg transition-all duration-300 group-hover:shadow-xl group-hover:scale-110`}
                                            whileHover={{ rotate: 360 }}
                                            transition={{ duration: 0.5 }}
                                        >
                                            <div className={`bg-gradient-to-br ${feature.color} bg-clip-text text-transparent`}>
                                                {feature.icon}
                                            </div>
                                        </motion.div>
                                        
                                        <h3 className="text-xl font-bold text-gray-900 mb-3">{feature.title}</h3>
                                        <p className="text-gray-600 mb-6 leading-relaxed">{feature.description}</p>
                                        
                                        {/* Feature Details */}
                                        <div className="space-y-3">
                                            {feature.details.map((detail, detailIndex) => (
                                                <motion.div
                                                    key={detailIndex}
                                                    className="flex items-center text-sm text-gray-700"
                                                    initial={{ opacity: 0, x: -10 }}
                                                    whileInView={{ opacity: 1, x: 0 }}
                                                    transition={{ delay: index * 0.1 + detailIndex * 0.05 }}
                                                >
                                                    <FaCircleCheck className="text-green-500 mr-3 flex-shrink-0" />
                                                    <span>{detail}</span>
                                                </motion.div>
                                            ))}
                                        </div>
                                    </div>
                                    
                                    {/* Hover gradient overlay */}
                                    <div className={`absolute inset-0 bg-gradient-to-br ${feature.color} opacity-0 group-hover:opacity-5 transition-opacity duration-300 rounded-3xl pointer-events-none`}></div>
                                </div>
                            </motion.div>
                        ))}
                    </div>

                    {/* Benefits Section */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="bg-gradient-to-r from-green-500 to-blue-500 rounded-3xl p-8 md:p-12 text-white text-center relative overflow-hidden"
                    >
                        {/* Background decoration */}
                        <div className="absolute top-0 left-0 w-full h-full opacity-10">
                            <div className="absolute top-10 left-10 w-40 h-40 bg-white rounded-full blur-3xl"></div>
                            <div className="absolute bottom-10 right-10 w-60 h-60 bg-white rounded-full blur-3xl"></div>
                        </div>
                        
                        <div className="relative z-10">
                            <h3 className="text-3xl md:text-4xl font-bold mb-8">Why Choose KawKawTrack?</h3>
                            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
                                {benefits.map((benefit, index) => (
                                    <motion.div
                                        key={index}
                                        initial={{ opacity: 0, y: 20 }}
                                        whileInView={{ opacity: 1, y: 0 }}
                                        transition={{ delay: index * 0.1 }}
                                        className="flex flex-col items-center group"
                                    >
                                        <motion.div
                                            className="w-16 h-16 bg-white/20 backdrop-blur-sm rounded-2xl flex items-center justify-center mb-4 group-hover:bg-white/30 transition-all"
                                            whileHover={{ scale: 1.1, rotate: 5 }}
                                        >
                                            <div className="text-2xl">{benefit.icon}</div>
                                        </motion.div>
                                        <h4 className="font-semibold mb-2 text-lg">{benefit.title}</h4>
                                        <p className="text-white/90 text-sm leading-relaxed">{benefit.description}</p>
                                    </motion.div>
                                ))}
                            </div>
                        </div>
                    </motion.div>
                </div>
            </section>

            {/* Testimonials Section */}
            <section id="testimonials" className="py-24 bg-gradient-to-br from-gray-50 to-white relative overflow-hidden">
                {/* Background decoration */}
                <div className="absolute inset-0 opacity-5">
                    <div className="absolute top-0 right-0 w-96 h-96 bg-gradient-to-br from-blue-100 to-indigo-100 rounded-full blur-3xl"></div>
                    <div className="absolute bottom-0 left-0 w-96 h-96 bg-gradient-to-br from-green-100 to-emerald-100 rounded-full blur-3xl"></div>
                </div>
                
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-20"
                    >
                        <motion.div
                            className="inline-flex items-center bg-yellow-100 text-yellow-800 px-4 py-2 rounded-full text-sm font-medium mb-6"
                            initial={{ opacity: 0, scale: 0.8 }}
                            whileInView={{ opacity: 1, scale: 1 }}
                            transition={{ delay: 0.2 }}
                        >
                            <FaStar className="mr-2" />
                            Real user success stories
                        </motion.div>
                        
                        <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
                            Loved by
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> 50,000+ Users</span>
                        </h2>
                        <p className="text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed">
                            Discover how KawKawTrack has transformed lives through real stories from our amazing community
                        </p>
                    </motion.div>
                    
                    <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8 mb-16">
                        {testimonials.map((testimonial, index) => (
                            <motion.div
                                key={index}
                                initial={{ opacity: 0, y: 30 }}
                                whileInView={{ opacity: 1, y: 0 }}
                                viewport={{ once: true }}
                                transition={{ delay: index * 0.1 }}
                                whileHover={{ y: -10 }}
                                className="group relative"
                            >
                                <div className="bg-white rounded-3xl p-8 shadow-lg hover:shadow-2xl transition-all duration-300 h-full flex flex-col relative overflow-hidden border border-gray-100">
                                    {/* Background decoration */}
                                    <div className="absolute top-0 right-0 w-24 h-24 bg-gradient-to-br from-green-100 to-blue-100 rounded-full opacity-20 blur-xl"></div>
                                    
                                    <div className="relative z-10 flex-1 flex flex-col">
                                        <div className="flex items-center justify-between mb-6">
                                            <div className="flex items-center">
                                                {[...Array(testimonial.rating)].map((_, i) => (
                                                    <motion.div
                                                        key={i}
                                                        initial={{ opacity: 0, scale: 0 }}
                                                        whileInView={{ opacity: 1, scale: 1 }}
                                                        transition={{ delay: index * 0.1 + i * 0.05 }}
                                                    >
                                                        <FaStar className="text-yellow-400 text-xl" />
                                                    </motion.div>
                                                ))}
                                            </div>
                                            <div className="bg-green-100 text-green-800 px-3 py-1 rounded-full text-xs font-medium">
                                                Verified
                                            </div>
                                        </div>
                                        
                                        <div className="relative mb-6 flex-1">
                                            <FaQuoteLeft className="absolute -top-2 -left-2 text-gray-200 text-3xl" />
                                            <p className="text-gray-700 italic relative z-10 text-lg leading-relaxed">{testimonial.content}</p>
                                            <FaQuoteRight className="absolute -bottom-2 -right-2 text-gray-200 text-3xl" />
                                        </div>
                                        
                                        <div className="flex items-center mt-auto">
                                            <div className="relative">
                                                <img
                                                    src={testimonial.image}
                                                    alt={testimonial.name}
                                                    className="w-14 h-14 rounded-full object-cover border-2 border-white shadow-lg"
                                                    onError={(e) => {
                                                        e.target.style.display = 'none';
                                                        e.target.nextElementSibling.style.display = 'flex';
                                                    }}
                                                />
                                                <div className="w-14 h-14 bg-gradient-to-r from-green-500 to-blue-500 rounded-full flex items-center justify-center text-white font-bold shadow-lg" style={{ display: 'none' }}>
                                                    {testimonial.avatar}
                                                </div>
                                            </div>
                                            <div className="ml-4">
                                                <p className="font-semibold text-gray-900 text-lg">{testimonial.name}</p>
                                                <p className="text-sm text-gray-600">{testimonial.role}</p>
                                            </div>
                                        </div>
                                    </div>
                                    
                                    {/* Hover gradient overlay */}
                                    <div className="absolute inset-0 bg-gradient-to-br from-green-500/5 to-blue-500/5 rounded-3xl opacity-0 group-hover:opacity-10 transition-opacity duration-300 pointer-events-none"></div>
                                </div>
                            </motion.div>
                        ))}
                    </div>
                    
                    {/* Additional Trust Elements */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="bg-gradient-to-r from-green-50 to-blue-50 rounded-3xl p-8 text-center"
                    >
                        <h3 className="text-2xl font-bold text-gray-900 mb-6">Join Our Thriving Community</h3>
                        <div className="grid md:grid-cols-3 gap-8">
                            <div className="text-center">
                                <div className="text-4xl font-bold text-green-600 mb-2">4.9★</div>
                                <p className="text-gray-600">App Store Rating</p>
                            </div>
                            <div className="text-center">
                                <div className="text-4xl font-bold text-blue-600 mb-2">98%</div>
                                <p className="text-gray-600">Customer Satisfaction</p>
                            </div>
                            <div className="text-center">
                                <div className="text-4xl font-bold text-purple-600 mb-2">2M+</div>
                                <p className="text-gray-600">Meals Logged Daily</p>
                            </div>
                        </div>
                    </motion.div>
                </div>
            </section>

            {/* Pricing Section */}
            <section id="pricing" className="py-24 bg-gradient-to-br from-white to-gray-50 relative overflow-hidden">
                {/* Background decoration */}
                <div className="absolute inset-0 opacity-5">
                    <div className="absolute top-20 left-20 w-64 h-64 bg-gradient-to-br from-green-100 to-blue-100 rounded-full blur-3xl"></div>
                    <div className="absolute bottom-20 right-20 w-64 h-64 bg-gradient-to-br from-purple-100 to-pink-100 rounded-full blur-3xl"></div>
                </div>
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center mb-20"
                    >
                        <motion.div
                            className="inline-flex items-center bg-purple-100 text-purple-800 px-4 py-2 rounded-full text-sm font-medium mb-6"
                            initial={{ opacity: 0, scale: 0.8 }}
                            whileInView={{ opacity: 1, scale: 1 }}
                            transition={{ delay: 0.2 }}
                        >
                            <FaRocket className="mr-2" />
                            Flexible pricing for everyone
                        </motion.div>
                        
                        <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
                            Choose Your
                            <span className="bg-gradient-to-r from-green-500 to-blue-500 bg-clip-text text-transparent"> Perfect Plan</span>
                        </h2>
                        <p className="text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed">
                            Start your wellness journey for free, or unlock powerful AI features with our premium plans. No hidden fees, cancel anytime.
                        </p>
                    </motion.div>

                    <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto mb-16">
                        {/* Free Plan */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.1 }}
                            whileHover={{ y: -10 }}
                            className="relative"
                        >
                            <div className="bg-white rounded-3xl p-8 h-full border border-gray-200 shadow-lg hover:shadow-2xl transition-all duration-300 relative overflow-hidden">
                                {/* Background decoration */}
                                <div className="absolute top-0 right-0 w-32 h-32 bg-gradient-to-br from-gray-100 to-gray-200 rounded-full opacity-50 blur-2xl"></div>
                                
                                <div className="relative z-10">
                                    <div className="text-center mb-8">
                                        <h3 className="text-2xl font-bold text-gray-900 mb-2">Free</h3>
                                        <div className="mb-4">
                                            <span className="text-5xl font-bold text-gray-900">RM0</span>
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
                                    
                                    <div className="space-y-3">
                                        <button
                                            onClick={handleOpenRegister}
                                            className="w-full bg-gray-100 text-gray-800 py-3 rounded-xl font-semibold hover:bg-gray-200 transition-all"
                                        >
                                            Start for Free
                                        </button>
                                        <p className="text-center text-sm text-gray-500">No credit card required</p>
                                    </div>
                                </div>
                            </div>
                        </motion.div>

                        {/* Basic Plan - Most Popular */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.2 }}
                            whileHover={{ y: -15, scale: 1.02 }}
                            className="relative"
                        >
                            <div className="bg-gradient-to-br from-green-500 to-blue-500 rounded-3xl p-8 text-white relative hover:shadow-2xl transition-all duration-300 h-full overflow-hidden">
                                {/* Background decoration */}
                                <div className="absolute top-0 right-0 w-40 h-40 bg-white/10 rounded-full blur-3xl"></div>
                                
                                <div className="absolute -top-4 left-1/2 transform -translate-x-1/2 z-20">
                                    <motion.div
                                        className="bg-yellow-400 text-gray-900 px-6 py-2 rounded-full text-sm font-bold shadow-lg"
                                        animate={{ scale: [1, 1.05, 1] }}
                                        transition={{ repeat: Infinity, duration: 2, ease: "easeInOut" }}
                                    >
                                        <FaStar className="mr-2" />
                                        Most Popular
                                    </motion.div>
                                </div>
                                
                                <div className="relative z-10">
                                    <div className="text-center mb-8">
                                        <h3 className="text-2xl font-bold mb-2">Basic</h3>
                                        <div className="mb-4">
                                            <span className="text-5xl font-bold">RM15</span>
                                            <span className="text-white/80 ml-2">/month</span>
                                        </div>
                                        <p className="text-white/90">For serious health enthusiasts</p>
                                    </div>
                                    
                                    <ul className="space-y-4 mb-8">
                                        <li className="flex items-center">
                                            <FaCheck className="text-white mr-3 flex-shrink-0" />
                                            <span>Everything in Free, plus:</span>
                                        </li>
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
                                        className="w-full bg-white text-gray-900 py-3 rounded-xl font-semibold hover:bg-gray-100 transition-all shadow-lg"
                                    >
                                        Get Started
                                    </button>
                                </div>
                            </div>
                        </motion.div>

                        {/* Premium Plan */}
                        <motion.div
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: 0.3 }}
                            className="bg-white rounded-3xl p-8 h-full border-2 border-purple-200 shadow-lg hover:shadow-2xl transition-all duration-300 relative overflow-hidden"
                        >
                            <div className="text-center mb-8">
                                <div className="inline-flex items-center bg-purple-100 text-purple-800 px-3 py-1 rounded-full text-xs font-semibold mb-3">
                                    <FaAward className="mr-1" />
                                    BEST VALUE
                                </div>
                                <h3 className="text-2xl font-bold text-gray-900 mb-2">Premium</h3>
                                <div className="mb-4">
                                    <span className="text-4xl font-bold text-gray-900">RM30</span>
                                    <span className="text-gray-600 ml-2">/month</span>
                                </div>
                                <p className="text-gray-600">For the ultimate experience</p>
                            </div>
                            <ul className="space-y-4 mb-8">
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Everything in Basic, plus:</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Advanced AI Chatbot (Gemini)</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Mood Scanner with Selfie</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Customizable Meal Plans</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Priority Support</span>
                                </li>
                                <li className="flex items-center">
                                    <FaCheck className="text-purple-600 mr-3 flex-shrink-0" />
                                    <span className="text-gray-700">Exclusive Content & Recipes</span>
                                </li>
                            </ul>
                            <button
                                onClick={handleOpenRegister}
                                className="w-full bg-gradient-to-r from-purple-600 to-pink-600 text-white py-3 rounded-xl font-semibold hover:shadow-lg transition-all"
                            >
                                Go Premium
                            </button>
                        </motion.div>
                    </div>

                    {/* Comparison Table */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="bg-white rounded-3xl p-8 shadow-lg border border-gray-200 mb-16"
                    >
                        <h3 className="text-2xl font-bold text-center text-gray-900 mb-8">Compare Features</h3>
                        <div className="overflow-x-auto">
                            <table className="w-full">
                                <thead>
                                    <tr className="border-b border-gray-200">
                                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Feature</th>
                                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Free</th>
                                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Basic</th>
                                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Premium</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr className="border-b border-gray-100">
                                        <td className="py-3 px-4 text-gray-700">Meal Logging</td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                    </tr>
                                    <tr className="border-b border-gray-100">
                                        <td className="py-3 px-4 text-gray-700">AI Suggestions</td>
                                        <td className="py-3 px-4 text-center"><FaXmark className="text-gray-400 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                    </tr>
                                    <tr className="border-b border-gray-100">
                                        <td className="py-3 px-4 text-gray-700">Advanced Analytics</td>
                                        <td className="py-3 px-4 text-center"><FaXmark className="text-gray-400 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                    </tr>
                                    <tr>
                                        <td className="py-3 px-4 text-gray-700">Priority Support</td>
                                        <td className="py-3 px-4 text-center"><FaXmark className="text-gray-400 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaXmark className="text-gray-400 mx-auto" /></td>
                                        <td className="py-3 px-4 text-center"><FaCheck className="text-green-500 mx-auto" /></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </motion.div>
 
                    {/* Money Back Guarantee */}
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        className="text-center"
                    >
                        <div className="inline-flex items-center bg-green-100 text-green-800 px-6 py-3 rounded-full">
                            <FaShield className="mr-3 text-xl" />
                            <div className="text-left">
                                <div className="font-bold text-lg">30-Day Money-Back Guarantee</div>
                                <p className="text-sm">Not satisfied? Get a full refund, no questions asked.</p>
                            </div>
                        </div>
                    </motion.div>
                </div>
            </section>

            {/* Enhanced CTA Section */}
            <section className="py-20 bg-gradient-to-r from-green-500 to-blue-500 relative overflow-hidden">
                {/* Background decoration */}
                <div className="absolute inset-0 opacity-10">
                    <div className="absolute top-10 left-10 w-72 h-72 bg-white/10 rounded-full blur-3xl"></div>
                    <div className="absolute bottom-10 right-10 w-96 h-96 bg-white/5 rounded-full blur-3xl"></div>
                </div>
                
                <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
                    <motion.div
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                    >
                        <div className="mb-8">
                            <motion.div
                                initial={{ scale: 0.8, opacity: 0 }}
                                whileInView={{ scale: 1, opacity: 1 }}
                                transition={{ duration: 0.5, delay: 0.2 }}
                                className="inline-block"
                            >
                                <h2 className="text-4xl md:text-5xl font-bold text-white mb-4">
                                    Ready to Transform Your
                                    <span className="bg-gradient-to-r from-yellow-300 to-yellow-100 text-transparent bg-clip-text">Health?</span>
                                </h2>
                            </motion.div>
                        </div>
                        
                        <motion.p
                            initial={{ opacity: 0, y: 20 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            transition={{ duration: 0.6, delay: 0.4 }}
                            className="text-xl md:text-2xl text-white/90 mb-8 max-w-3xl mx-auto"
                        >
                            Join thousands of users who have already transformed their health journey with KawKawTrack.
                        </motion.p>
                        
                        <motion.div
                            initial={{ scale: 0.9, opacity: 0 }}
                            whileInView={{ scale: 1, opacity: 1 }}
                            transition={{ duration: 0.5, delay: 0.6 }}
                            whileHover={{ scale: 1.05 }}
                            whileTap={{ scale: 0.95 }}
                            className="mb-8"
                        >
                            <button
                                onClick={handleOpenRegister}
                                className="group relative bg-white text-gray-900 px-8 py-4 rounded-full text-lg font-semibold hover:shadow-2xl transition-all duration-300 inline-flex items-center space-x-3 overflow-hidden"
                            >
                                <span className="relative z-10">Start Your Free Trial</span>
                                <div className="absolute inset-0 bg-gradient-to-r from-green-50 to-blue-50 opacity-0 group-hover:opacity-20 transition-opacity duration-300 rounded-full"></div>
                                <FaArrowRight className="relative z-10 transition-transform group-hover:translate-x-1" />
                            </button>
                        </motion.div>
                        
                        <motion.div
                            initial={{ opacity: 0 }}
                            whileInView={{ opacity: 1 }}
                            transition={{ duration: 0.6, delay: 0.8 }}
                            className="flex flex-col sm:flex-row items-center justify-center space-y-2 sm:space-y-0 sm:space-x-8 text-white/80"
                        >
                            <div className="flex items-center space-x-3">
                                <div className="w-3 h-3 bg-green-400 rounded-full"></div>
                                <span>No credit card required</span>
                            </div>
                            <div className="w-px h-px bg-white/30"></div>
                            <div className="flex items-center space-x-3">
                                <div className="w-3 h-3 bg-blue-400 rounded-full"></div>
                                <span>14-day free trial</span>
                            </div>
                        </motion.div>
                    </motion.div>
                </div>
            </section>

            {/* Login Modal */}
            <LoginModal
                isOpen={isLoginModalOpen}
                onClose={() => setIsLoginModalOpen(false)}
                mode={loginModalMode}
                onModeChange={setLoginModalMode}
                onLogin={handleLoginSuccess}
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
                                    <a href="#" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <SafeIcon icon={FaXTwitter} />
                                    </a>
                                    <a href="#" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaFacebook />
                                    </a>
                                    <a href="#" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
                                        <FaInstagram />
                                    </a>
                                    <a href="#" target="_blank" rel="noopener noreferrer" className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center hover:bg-white/30 transition">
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
                                        <FaShield className="text-white/90" />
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

            </footer>
        </div>
    );
};

export default LandingPage;