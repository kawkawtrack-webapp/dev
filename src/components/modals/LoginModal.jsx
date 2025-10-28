import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
    FaGoogle,
    FaFacebook,
    FaEnvelope,
    FaLock,
    FaUser,
    FaTimes,
    FaArrowLeft,
    FaPlay,
    FaEye,
    FaEyeSlash,
    FaSpinner
} from 'react-icons/fa';
import { useAuth } from '../../contexts/AuthContext';

const LoginModal = ({ isOpen, onClose, initialMode = 'login', onLogin }) => {
    const { loginAsDemo, login } = useAuth();
    const [mode, setMode] = useState(initialMode); // 'login', 'register', 'profile-setup'
    const [showPassword, setShowPassword] = useState(false);
    const [showConfirmPassword, setShowConfirmPassword] = useState(false);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [formData, setFormData] = useState({
        email: '',
        password: '',
        fullName: '',
        confirmPassword: '',
        age: '',
        height: '',
        weight: '',
        activityLevel: 'moderate',
        dietaryPreferences: [],
        healthGoals: []
    });
    const [errors, setErrors] = useState({});
    const googleButtonRef = useRef(null);

    // Reset form when modal opens/closes
    useEffect(() => {
        if (!isOpen) {
            setFormData({
                email: '',
                password: '',
                fullName: '',
                confirmPassword: '',
                age: '',
                height: '',
                weight: '',
                activityLevel: 'moderate',
                dietaryPreferences: [],
                healthGoals: []
            });
            setErrors({});
            setMode(initialMode);
        }
    }, [isOpen, initialMode]);

    // Initialize Google Sign-In
    useEffect(() => {
        if (isOpen) {
            const loadGoogleScript = () => {
                if (window.google) return;
                
                const script = document.createElement('script');
                script.src = 'https://accounts.google.com/gsi/client';
                script.async = true;
                script.defer = true;
                script.onload = initializeGoogleSignIn;
                document.body.appendChild(script);
            };

            const initializeGoogleSignIn = () => {
                if (window.google) {
                    window.google.accounts.id.initialize({
                        client_id: 'YOUR_GOOGLE_CLIENT_ID.apps.googleusercontent.com',
                        callback: handleGoogleSignIn,
                        auto_select: false,
                    });
                }
            };

            loadGoogleScript();
        }
    }, [isOpen]);

    const handleInputChange = (e) => {
        const { name, value, type, checked } = e.target;
        
        if (type === 'checkbox') {
            if (name === 'dietaryPreferences' || name === 'healthGoals') {
                setFormData(prev => ({
                    ...prev,
                    [name]: checked 
                        ? [...prev[name], value]
                        : prev[name].filter(item => item !== value)
                }));
            }
        } else {
            setFormData(prev => ({
                ...prev,
                [name]: value
            }));
        }

        // Clear error when user starts typing
        if (errors[name]) {
            setErrors(prev => ({
                ...prev,
                [name]: ''
            }));
        }
    };

    const validateForm = () => {
        const newErrors = {};

        if (mode === 'register' || mode === 'profile-setup') {
            if (!formData.fullName.trim()) {
                newErrors.fullName = 'Full name is required';
            }
        }

        if (mode === 'login' || mode === 'register') {
            if (!formData.email) {
                newErrors.email = 'Email is required';
            } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
                newErrors.email = 'Email is invalid';
            }

            if (!formData.password) {
                newErrors.password = 'Password is required';
            } else if (formData.password.length < 6) {
                newErrors.password = 'Password must be at least 6 characters';
            }

            if (mode === 'register') {
                if (!formData.confirmPassword) {
                    newErrors.confirmPassword = 'Please confirm your password';
                } else if (formData.password !== formData.confirmPassword) {
                    newErrors.confirmPassword = 'Passwords do not match';
                }
            }
        }

        if (mode === 'profile-setup') {
            if (!formData.age || formData.age < 13 || formData.age > 120) {
                newErrors.age = 'Please enter a valid age (13-120)';
            }
            if (!formData.height || formData.height < 100 || formData.height > 250) {
                newErrors.height = 'Please enter a valid height in cm (100-250)';
            }
            if (!formData.weight || formData.weight < 30 || formData.weight > 300) {
                newErrors.weight = 'Please enter a valid weight in kg (30-300)';
            }
        }

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        
        if (!validateForm()) return;

        setIsSubmitting(true);
        
        try {
            if (mode === 'login') {
                console.log('🔐 LoginModal: Starting authentication for:', formData.email);
                
                // Prepare login data
                const loginData = {
                    username: formData.email, // Backend expects username field
                    password: formData.password
                };

                // Make authentication request
                const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
                
                const response = await fetch(`${API_BASE_URL}/auth/token`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/x-www-form-urlencoded',
                    },
                    body: new URLSearchParams(loginData).toString(),
                });

                console.log('📥 LoginModal: Auth response status:', response.status);

                if (response.ok) {
                    const data = await response.json();
                    console.log('✅ LoginModal: Authentication successful');
                    localStorage.setItem('access_token', data.access_token);
                    
                    // Get user profile
                    const profileResponse = await fetch(`${API_BASE_URL}/auth/profile`, {
                        headers: {
                            'Authorization': `Bearer ${data.access_token}`
                        }
                    });
                    
                    console.log('👤 LoginModal: Profile response status:', profileResponse.status);

                    if (profileResponse.ok) {
                        const userProfile = await profileResponse.json();
                        console.log('✅ LoginModal: Profile fetched successfully');
                        
                        // Use onLogin prop if provided, otherwise fallback to auth context
                        if (onLogin) {
                            console.log('🎯 Using onLogin prop for navigation');
                            onLogin(userProfile, data.access_token);
                        } else {
                            console.log('🔄 Using auth context and page reload');
                            // Update auth context
                            login(userProfile, data.access_token);
                            
                            // Close modal and refresh page
                            onClose();
                            window.location.reload();
                        }
                    } else {
                        console.error('❌ LoginModal: Failed to fetch user profile');
                        setErrors({ general: 'Failed to fetch user profile' });
                    }
                } else {
                    const errorData = await response.json();
                    console.error('❌ LoginModal: Authentication failed:', errorData);
                    setErrors({ general: 'Invalid email or password' });
                }
            } else if (mode === 'register') {
                console.log('Register attempt:', { 
                    email: formData.email, 
                    fullName: formData.fullName 
                });
                // Move to profile setup
                setMode('profile-setup');
            } else if (mode === 'profile-setup') {
                console.log('Profile setup:', formData);
                // Handle profile setup completion
                onClose();
            }
        } catch (error) {
            console.error('❌ LoginModal: Form submission error:', error);
            setErrors({ general: 'Network error. Please try again.' });
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleGoogleSignIn = async (response) => {
        try {
            setIsSubmitting(true);
            setErrors({});
            
            // Send Google credential to backend
            const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
            
            const authResponse = await fetch(`${API_BASE_URL}/auth/google-login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    credential: response.credential
                }),
            });

            if (authResponse.ok) {
                const data = await authResponse.json();
                
                // Store token
                localStorage.setItem('access_token', data.access_token);
                
                // Fetch user profile
                const profileResponse = await fetch(`${API_BASE_URL}/auth/profile`, {
                    headers: {
                        'Authorization': `Bearer ${data.access_token}`,
                    },
                });

                if (profileResponse.ok) {
                    const userData = await profileResponse.json();
                    login(userData);
                    onClose();
                } else {
                    throw new Error('Failed to fetch user profile');
                }
            } else {
                const errorData = await authResponse.json();
                setErrors({ general: errorData.detail || 'Google authentication failed' });
            }
        } catch (error) {
            console.error('Google Sign-In Error:', error);
            setErrors({ general: 'Google authentication failed. Please try again.' });
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleFacebookSignIn = () => {
        // Initialize Facebook SDK
        window.fbAsyncInit = function() {
            window.FB.init({
                appId: 'YOUR_FACEBOOK_APP_ID', // Replace with your actual Facebook App ID
                cookie: true,
                xfbml: true,
                version: 'v18.0'
            });

            window.FB.login(async function(response) {
                if (response.authResponse) {
                    try {
                        setIsSubmitting(true);
                        setErrors({});
                        
                        // Send Facebook access token to backend
                        const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
                        
                        const authResponse = await fetch(`${API_BASE_URL}/auth/facebook-login`, {
                            method: 'POST',
                            headers: {
                                'Content-Type': 'application/json',
                            },
                            body: JSON.stringify({
                                access_token: response.authResponse.accessToken
                            }),
                        });

                        if (authResponse.ok) {
                            const data = await authResponse.json();
                            
                            // Store token
                            localStorage.setItem('access_token', data.access_token);
                            
                            // Fetch user profile
                            const profileResponse = await fetch(`${API_BASE_URL}/auth/profile`, {
                                headers: {
                                    'Authorization': `Bearer ${data.access_token}`,
                                },
                            });

                            if (profileResponse.ok) {
                                const userData = await profileResponse.json();
                                login(userData);
                                onClose();
                            } else {
                                throw new Error('Failed to fetch user profile');
                            }
                        } else {
                            const errorData = await authResponse.json();
                            setErrors({ general: errorData.detail || 'Facebook authentication failed' });
                        }
                    } catch (error) {
                        console.error('Facebook Sign-In Error:', error);
                        setErrors({ general: 'Facebook authentication failed. Please try again.' });
                    } finally {
                        setIsSubmitting(false);
                    }
                } else {
                    console.log('Facebook Login Cancelled');
                }
            }, {scope: 'email,public_profile'});
        };

        // Load Facebook SDK
        (function(d, s, id) {
            var js, fjs = d.getElementsByTagName(s)[0];
            if (d.getElementById(id)) return;
            js = d.createElement(s); js.id = id;
            js.src = 'https://connect.facebook.net/en_US/sdk.js';
            fjs.parentNode.insertBefore(js, fjs);
        }(document, 'script', 'facebook-jssdk'));
    };

    // Demo handlers for testing (since we don't have real OAuth apps configured)
    const handleDemoGoogleLogin = async () => {
        try {
            setIsSubmitting(true);
            setErrors({});
            
            // Simulate Google login with demo credential
            const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
            
            const authResponse = await fetch(`${API_BASE_URL}/auth/google-login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    credential: 'demo_google_credential'
                }),
            });

            if (authResponse.ok) {
                const data = await authResponse.json();
                
                // Store token
                localStorage.setItem('access_token', data.access_token);
                
                // Fetch user profile
                const profileResponse = await fetch(`${API_BASE_URL}/auth/profile`, {
                    headers: {
                        'Authorization': `Bearer ${data.access_token}`,
                    },
                });

                if (profileResponse.ok) {
                    const userData = await profileResponse.json();
                    login(userData);
                    onClose();
                } else {
                    throw new Error('Failed to fetch user profile');
                }
            } else {
                const errorData = await authResponse.json();
                setErrors({ general: errorData.detail || 'Google authentication failed' });
            }
        } catch (error) {
            console.error('Demo Google Sign-In Error:', error);
            setErrors({ general: 'Google authentication failed. Please try again.' });
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleDemoFacebookLogin = async () => {
        try {
            setIsSubmitting(true);
            setErrors({});
            
            // Simulate Facebook login with demo access token
            const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
            
            const authResponse = await fetch(`${API_BASE_URL}/auth/facebook-login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    access_token: 'demo_facebook_access_token'
                }),
            });

            if (authResponse.ok) {
                const data = await authResponse.json();
                
                // Store token
                localStorage.setItem('access_token', data.access_token);
                
                // Fetch user profile
                const profileResponse = await fetch(`${API_BASE_URL}/auth/profile`, {
                    headers: {
                        'Authorization': `Bearer ${data.access_token}`,
                    },
                });

                if (profileResponse.ok) {
                    const userData = await profileResponse.json();
                    login(userData);
                    onClose();
                } else {
                    throw new Error('Failed to fetch user profile');
                }
            } else {
                const errorData = await authResponse.json();
                setErrors({ general: errorData.detail || 'Facebook authentication failed' });
            }
        } catch (error) {
            console.error('Demo Facebook Sign-In Error:', error);
            setErrors({ general: 'Facebook authentication failed. Please try again.' });
        } finally {
            setIsSubmitting(false);
        }
    };

    const handleDemoLogin = () => {
        loginAsDemo();
        onClose();
    };

    const handleBack = () => {
        setErrors({}); // Clear errors when navigating between modes
        if (mode === 'profile-setup') {
            setMode('register');
        } else if (mode === 'register') {
            setMode('login');
        }
    };

    const getModalTitle = () => {
        switch (mode) {
            case 'login': return 'Welcome Back';
            case 'register': return 'Create Account';
            case 'profile-setup': return 'Complete Your Profile';
            default: return 'Welcome';
        }
    };

    const dietaryOptions = [
        'vegetarian', 'vegan', 'gluten-free', 'dairy-free', 'keto', 'paleo', 'mediterranean'
    ];

    const healthGoalOptions = [
        'weight-loss', 'muscle-gain', 'maintain-weight', 'improve-energy', 'better-sleep', 'reduce-stress'
    ];

    const activityLevels = [
        { value: 'sedentary', label: 'Sedentary (little/no exercise)' },
        { value: 'light', label: 'Light (light exercise 1-3 days/week)' },
        { value: 'moderate', label: 'Moderate (moderate exercise 3-5 days/week)' },
        { value: 'active', label: 'Active (hard exercise 6-7 days/week)' },
        { value: 'very-active', label: 'Very Active (very hard exercise, physical job)' }
    ];

    if (!isOpen) return null;

    return (
        <AnimatePresence>
            <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4"
                onClick={onClose}
            >
                <motion.div
                    initial={{ scale: 0.9, opacity: 0 }}
                    animate={{ scale: 1, opacity: 1 }}
                    exit={{ scale: 0.9, opacity: 0 }}
                    className="bg-white rounded-2xl p-8 max-w-md w-full max-h-[90vh] overflow-y-auto"
                    onClick={(e) => e.stopPropagation()}
                >
                    {/* Header */}
                    <div className="flex justify-between items-center mb-6">
                        <div className="flex items-center space-x-3">
                            {(mode === 'register' || mode === 'profile-setup') && (
                                <button
                                    onClick={handleBack}
                                    className="text-gray-400 hover:text-gray-600 transition-colors"
                                >
                                    <FaArrowLeft />
                                </button>
                            )}
                            <h2 className="text-2xl font-bold text-gray-900">{getModalTitle()}</h2>
                        </div>
                        <button
                            onClick={onClose}
                            className="text-gray-400 hover:text-gray-600 transition-colors"
                        >
                            <FaTimes />
                        </button>
                    </div>

                    {/* Demo Button - Show on login mode */}
                    {mode === 'login' && (
                        <div className="mb-6">
                            <button
                                onClick={handleDemoLogin}
                                className="w-full group flex items-center justify-center space-x-3 p-4 border-2 border-dashed border-green-300 rounded-lg text-green-600 hover:border-green-400 hover:bg-green-50 transition-all"
                            >
                                <div className="w-10 h-10 bg-green-100 group-hover:bg-green-200 rounded-full flex items-center justify-center transition-colors">
                                    <FaPlay className="text-green-600 ml-1" />
                                </div>
                                <div className="text-left">
                                    <p className="font-semibold">Try Demo Mode</p>
                                    <p className="text-sm text-green-500">Explore without signing up</p>
                                </div>
                            </button>
                        </div>
                    )}

                    {/* Form */}
                    <form onSubmit={handleSubmit} className="space-y-4">
                        {/* General Error Display */}
                        {errors.general && (
                            <div className="bg-red-50 border border-red-200 rounded-lg p-3 mb-4">
                                <p className="text-red-600 text-sm">{errors.general}</p>
                            </div>
                        )}
                        
                        {/* Login & Register Fields */}
                        {(mode === 'register' || mode === 'profile-setup') && (
                            <div>
                                <label className="block text-sm font-medium text-gray-700 mb-2">Full Name</label>
                                <div className="relative">
                                    <FaUser className="absolute left-3 top-3 text-gray-400" />
                                    <input
                                        type="text"
                                        name="fullName"
                                        value={formData.fullName}
                                        onChange={handleInputChange}
                                        className={`w-full pl-10 pr-4 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.fullName ? 'border-red-500' : 'border-gray-300'}`}
                                        placeholder="Enter your full name"
                                    />
                                </div>
                                {errors.fullName && <p className="text-red-500 text-sm mt-1">{errors.fullName}</p>}
                            </div>
                        )}

                        {(mode === 'login' || mode === 'register') && (
                            <>
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
                                    <div className="relative">
                                        <FaEnvelope className="absolute left-3 top-3 text-gray-400" />
                                        <input
                                            type="email"
                                            name="email"
                                            value={formData.email}
                                            onChange={handleInputChange}
                                            className={`w-full pl-10 pr-4 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.email ? 'border-red-500' : 'border-gray-300'}`}
                                            placeholder="Enter your email"
                                        />
                                    </div>
                                    {errors.email && <p className="text-red-500 text-sm mt-1">{errors.email}</p>}
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-2">Password</label>
                                    <div className="relative">
                                        <FaLock className="absolute left-3 top-3 text-gray-400" />
                                        <input
                                            type={showPassword ? 'text' : 'password'}
                                            name="password"
                                            value={formData.password}
                                            onChange={handleInputChange}
                                            className={`w-full pl-10 pr-12 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.password ? 'border-red-500' : 'border-gray-300'}`}
                                            placeholder={mode === 'login' ? 'Enter your password' : 'Create a password'}
                                        />
                                        <button
                                            type="button"
                                            onClick={() => setShowPassword(!showPassword)}
                                            className="absolute right-3 top-3 text-gray-400 hover:text-gray-600"
                                        >
                                            {showPassword ? <FaEyeSlash /> : <FaEye />}
                                        </button>
                                    </div>
                                    {errors.password && <p className="text-red-500 text-sm mt-1">{errors.password}</p>}
                                </div>

                                {mode === 'register' && (
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 mb-2">Confirm Password</label>
                                        <div className="relative">
                                            <FaLock className="absolute left-3 top-3 text-gray-400" />
                                            <input
                                                type={showConfirmPassword ? 'text' : 'password'}
                                                name="confirmPassword"
                                                value={formData.confirmPassword}
                                                onChange={handleInputChange}
                                                className={`w-full pl-10 pr-12 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.confirmPassword ? 'border-red-500' : 'border-gray-300'}`}
                                                placeholder="Confirm your password"
                                            />
                                            <button
                                                type="button"
                                                onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                                                className="absolute right-3 top-3 text-gray-400 hover:text-gray-600"
                                            >
                                                {showConfirmPassword ? <FaEyeSlash /> : <FaEye />}
                                            </button>
                                        </div>
                                        {errors.confirmPassword && <p className="text-red-500 text-sm mt-1">{errors.confirmPassword}</p>}
                                    </div>
                                )}
                            </>
                        )}

                        {/* Profile Setup Fields */}
                        {mode === 'profile-setup' && (
                            <>
                                <div className="grid grid-cols-3 gap-4">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 mb-2">Age</label>
                                        <input
                                            type="number"
                                            name="age"
                                            value={formData.age}
                                            onChange={handleInputChange}
                                            className={`w-full px-3 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.age ? 'border-red-500' : 'border-gray-300'}`}
                                            placeholder="25"
                                            min="13"
                                            max="120"
                                        />
                                        {errors.age && <p className="text-red-500 text-xs mt-1">{errors.age}</p>}
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 mb-2">Height (cm)</label>
                                        <input
                                            type="number"
                                            name="height"
                                            value={formData.height}
                                            onChange={handleInputChange}
                                            className={`w-full px-3 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.height ? 'border-red-500' : 'border-gray-300'}`}
                                            placeholder="170"
                                            min="100"
                                            max="250"
                                        />
                                        {errors.height && <p className="text-red-500 text-xs mt-1">{errors.height}</p>}
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 mb-2">Weight (kg)</label>
                                        <input
                                            type="number"
                                            name="weight"
                                            value={formData.weight}
                                            onChange={handleInputChange}
                                            className={`w-full px-3 py-3 border rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent ${errors.weight ? 'border-red-500' : 'border-gray-300'}`}
                                            placeholder="70"
                                            min="30"
                                            max="300"
                                        />
                                        {errors.weight && <p className="text-red-500 text-xs mt-1">{errors.weight}</p>}
                                    </div>
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-2">Activity Level</label>
                                    <select
                                        name="activityLevel"
                                        value={formData.activityLevel}
                                        onChange={handleInputChange}
                                        className="w-full px-3 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                                    >
                                        {activityLevels.map(level => (
                                            <option key={level.value} value={level.value}>
                                                {level.label}
                                            </option>
                                        ))}
                                    </select>
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-2">Dietary Preferences (Optional)</label>
                                    <div className="grid grid-cols-2 gap-2">
                                        {dietaryOptions.map(option => (
                                            <label key={option} className="flex items-center space-x-2">
                                                <input
                                                    type="checkbox"
                                                    name="dietaryPreferences"
                                                    value={option}
                                                    checked={formData.dietaryPreferences.includes(option)}
                                                    onChange={handleInputChange}
                                                    className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                                                />
                                                <span className="text-sm text-gray-700 capitalize">{option.replace('-', ' ')}</span>
                                            </label>
                                        ))}
                                    </div>
                                </div>

                                <div>
                                    <label className="block text-sm font-medium text-gray-700 mb-2">Health Goals (Optional)</label>
                                    <div className="grid grid-cols-2 gap-2">
                                        {healthGoalOptions.map(goal => (
                                            <label key={goal} className="flex items-center space-x-2">
                                                <input
                                                    type="checkbox"
                                                    name="healthGoals"
                                                    value={goal}
                                                    checked={formData.healthGoals.includes(goal)}
                                                    onChange={handleInputChange}
                                                    className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                                                />
                                                <span className="text-sm text-gray-700 capitalize">{goal.replace('-', ' ')}</span>
                                            </label>
                                        ))}
                                    </div>
                                </div>
                            </>
                        )}

                        {/* Terms checkbox for register */}
                        {mode === 'register' && (
                            <div className="flex items-start">
                                <input
                                    type="checkbox"
                                    id="terms"
                                    className="mt-1 mr-2 rounded border-gray-300 text-green-600 focus:ring-green-500"
                                    required
                                />
                                <label htmlFor="terms" className="text-sm text-gray-600">
                                    I agree to the Terms of Service and Privacy Policy
                                </label>
                            </div>
                        )}

                        {/* Submit Button */}
                        <button
                            type="submit"
                            disabled={isSubmitting}
                            className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-3 rounded-lg font-semibold hover:shadow-lg transition disabled:opacity-50 flex items-center justify-center space-x-2"
                        >
                            {isSubmitting && <FaSpinner className="animate-spin" />}
                            <span>
                                {isSubmitting 
                                    ? (mode === 'login' ? 'Signing in...' : mode === 'register' ? 'Creating account...' : 'Setting up profile...')
                                    : (mode === 'login' ? 'Sign In' : mode === 'register' ? 'Create Account' : 'Complete Setup')
                                }
                            </span>
                        </button>
                    </form>

                    {/* Social Login - Only show for login and register */}
                    {(mode === 'login' || mode === 'register') && (
                        <div className="mt-6">
                            <div className="relative">
                                <div className="absolute inset-0 flex items-center">
                                    <div className="w-full border-t border-gray-300"></div>
                                </div>
                                <div className="relative flex justify-center text-sm">
                                    <span className="px-2 bg-white text-gray-500">
                                        Or {mode === 'login' ? 'continue' : 'sign up'} with
                                    </span>
                                </div>
                            </div>

                            <div className="mt-6 grid grid-cols-2 gap-3">
                                <button
                                    type="button"
                                    onClick={handleDemoGoogleLogin}
                                    disabled={isSubmitting}
                                    className="flex items-center justify-center px-4 py-3 border border-gray-300 rounded-lg hover:bg-gray-50 transition disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    {isSubmitting ? (
                                        <FaSpinner className="animate-spin text-gray-500 mr-2" />
                                    ) : (
                                        <FaGoogle className="text-red-500 mr-2" />
                                    )}
                                    Google (Demo)
                                </button>
                                <button
                                    type="button"
                                    onClick={handleDemoFacebookLogin}
                                    disabled={isSubmitting}
                                    className="flex items-center justify-center px-4 py-3 border border-gray-300 rounded-lg hover:bg-gray-50 transition disabled:opacity-50 disabled:cursor-not-allowed"
                                >
                                    {isSubmitting ? (
                                        <FaSpinner className="animate-spin text-gray-500 mr-2" />
                                    ) : (
                                        <FaFacebook className="text-blue-600 mr-2" />
                                    )}
                                    Facebook (Demo)
                                </button>
                            </div>
                            <div ref={googleButtonRef} className="hidden"></div>
                        </div>
                    )}

                    {/* Footer Links */}
                    {(mode === 'login' || mode === 'register') && (
                        <p className="text-center text-sm text-gray-600 mt-6">
                            {mode === 'login' ? "Don't have an account?" : "Already have an account?"}
                            <button
                                type="button"
                                onClick={() => {
                                    setErrors({});
                                    setMode(mode === 'login' ? 'register' : 'login');
                                }}
                                className="text-green-500 hover:text-green-600 font-semibold ml-1"
                            >
                                {mode === 'login' ? 'Sign up' : 'Sign in'}
                            </button>
                        </p>
                    )}
                </motion.div>
            </motion.div>
        </AnimatePresence>
    );
};

export default LoginModal;