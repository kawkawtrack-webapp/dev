import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { 
  Mail, 
  Lock, 
  Eye, 
  EyeOff, 
  LogIn, 
  UserPlus,
  AlertCircle,
  Loader
} from 'lucide-react';
import { authService } from '../../services/auth/authService';

import { AuthAlert } from '../../components/auth/AuthAlert';
import { handleAuthError, AUTH_ERROR_TYPES } from '../../utils/authErrors';
import LoadingScreen from '../../components/LoadingScreen';
import '../../styles/oauth.css';

const LoginPage = ({ onLogin, onSwitchToSignup, onSignupClick }) => {
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  });
  const [showPassword, setShowPassword] = useState(false);
  const [errors, setErrors] = useState({});
  const [isLoading, setIsLoading] = useState(false);
  const [oauthLoading, setOAuthLoading] = useState('');
  const [alert, setAlert] = useState(null);
  
  useEffect(() => {
    // Initialize OAuth providers
    const initOAuth = async () => {
      try {
        await authService.initializeOAuth();
      } catch (error) {
        console.error('Failed to initialize OAuth:', error);
      }
    };
    
    initOAuth();
    
    // Check last login method
    const lastMethod = authService.getLastLoginMethod();
    if (lastMethod) {
      setFormData(prev => ({
        ...prev,
        loginMethod: lastMethod
      }));
    }
  }, []);

  const handleInputChange = (field, value) => {
    setFormData(prev => ({ ...prev, [field]: value }));
    if (errors[field]) {
      setErrors(prev => ({ ...prev, [field]: '' }));
    }
  };

  const validateForm = () => {
    const newErrors = {};
    
    if (!formData.email) {
      newErrors.email = 'Email is required';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'Email is invalid';
    }
    
    if (!formData.password) {
      newErrors.password = 'Password is required';
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleGoogleLogin = async () => {
    setOAuthLoading('google');
    setAlert(null);
    
    try {
      const { success, data } = await authService.loginWithGoogle();
      
      if (success && data.access_token) {
        // Fetch user profile
        const profileResponse = await fetch('/auth/profile', {
          headers: {
            'Authorization': `Bearer ${data.access_token}`
          }
        });

        if (!profileResponse.ok) {
          throw { status: profileResponse.status };
        }

        const userProfile = await profileResponse.json();
        
        // Show success message
        setAlert({
          type: 'success',
          message: 'Successfully signed in with Google'
        });

        // Slight delay to show success message
        setTimeout(() => {
          onLogin(userProfile, data.access_token);
        }, 1000);
      }
    } catch (error) {
      const handledError = handleAuthError(error);
      
      setAlert({
        type: 'error',
        message: handledError.message
      });

      // Clear error after 5 seconds
      setTimeout(() => setAlert(null), 5000);
    } finally {
      setOAuthLoading('');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    console.log('🔐 Login form submitted');
    
    if (!validateForm()) {
      console.log('❌ Form validation failed');
      return;
    }
    
    setIsLoading(true);
    console.log('📤 Sending login request with data:', formData);
    
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/auth/token`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: new URLSearchParams({
          username: formData.email,
          password: formData.password,
        }).toString(),
      });

      console.log('📥 Login response status:', response.status);

      if (response.ok) {
        const data = await response.json();
        console.log('✅ Login successful, token received:', data.access_token ? 'Yes' : 'No');
        localStorage.setItem('access_token', data.access_token);
        
        // Get user profile
        const profileResponse = await fetch(`${import.meta.env.VITE_API_URL}/auth/profile`, {
          headers: {
            'Authorization': `Bearer ${data.access_token}`
          }
        });
        
        console.log('👤 Profile response status:', profileResponse.status);
        
        if (profileResponse.ok) {
          const userProfile = await profileResponse.json();
          console.log('👤 User profile received:', userProfile);
          console.log('🚀 Calling onLogin function...');
          onLogin(userProfile, data.access_token);
          console.log('✅ onLogin function called');
        } else {
          console.log('❌ Profile fetch failed');
          const profileError = await profileResponse.json();
          console.log('Profile error:', profileError);
          setErrors({ submit: 'Failed to get user profile' });
        }
      } else {
        const errorData = await response.json();
        console.log('❌ Login failed:', errorData);
        setErrors({ submit: errorData.detail || 'Login failed' });
      }
    } catch (error) {
      console.log('❌ Network error:', error);
      setErrors({ submit: 'Network error. Please try again.' });
    } finally {
      setIsLoading(false);
      console.log('🔄 Login process completed');
    }
  };

  // Show loading screen during authentication
  if (isLoading) {
    return <LoadingScreen message="Signing you in..." />;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="text-center"
        >
          <div className="mx-auto h-12 w-12 bg-blue-500 rounded-full flex items-center justify-center">
            <LogIn className="h-6 w-6 text-white" />
          </div>
          <h2 className="mt-6 text-3xl font-extrabold text-gray-900">
            Welcome back
          </h2>
          <p className="mt-2 text-sm text-gray-600">
            Sign in to your KawKaw Track account
          </p>
        </motion.div>

        {/* Alert Messages */}
        <AnimatePresence>
          {alert && (
            <AuthAlert
              type={alert.type}
              message={alert.message}
              onClose={() => setAlert(null)}
            />
          )}
        </AnimatePresence>

        {/* Google OAuth Button */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.2 }}
          className="flex justify-center"
        >
          <button
            type="button"
            onClick={handleGoogleLogin}
            disabled={isLoading || oauthLoading}
            className="oauth-button group"
          >
            <div className="relative flex items-center justify-center gap-3">
              <img 
                src="/google-icon.svg" 
                alt="" 
                className="oauth-button__icon"
              />
              <span className="flex-1">
                {oauthLoading === 'google' ? (
                  <div className="flex items-center justify-center gap-2">
                    <Loader className="animate-spin h-5 w-5" />
                    <span>Signing in...</span>
                  </div>
                ) : (
                  'Sign in with Google'
                )}
              </span>
            </div>
          </button>
        </motion.div>

        <div className="relative py-4">
          <div className="absolute inset-0 flex items-center">
            <div className="w-full border-t border-gray-300"></div>
          </div>
          <div className="relative flex justify-center text-sm">
            <span className="px-2 bg-gradient-to-br from-blue-50 to-indigo-100 text-gray-500">
              Or continue with email
            </span>
          </div>
        </div>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.1 }}
          className="bg-white rounded-lg shadow-lg p-8"
        >
          <form className="space-y-6" onSubmit={handleSubmit}>
            <div>
              <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
                Email Address
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                  <Mail className="h-5 w-5 text-gray-400" />
                </div>
                <input
                  id="email"
                  name="email"
                  type="email"
                  autoComplete="email"
                  value={formData.email}
                  onChange={(e) => handleInputChange('email', e.target.value)}
                  className={`block w-full pl-10 pr-3 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent bg-gray-50 transition-shadow duration-300 focus:shadow-md ${
                    errors.email ? 'border-red-500' : 'border-gray-300'
                  }`}
                  placeholder="Enter your email address"
                />
              </div>
              {errors.email && (
                <p className="mt-1 text-sm text-red-600">{errors.email}</p>
              )}
            </div>

            <div>
              <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-2">
                Password
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                  <Lock className="h-5 w-5 text-gray-400" />
                </div>
                <input
                  id="password"
                  name="password"
                  type={showPassword ? 'text' : 'password'}
                  value={formData.password}
                  onChange={(e) => handleInputChange('password', e.target.value)}
                  className={`block w-full pl-10 pr-10 py-3 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent bg-gray-50 transition-shadow duration-300 focus:shadow-md ${
                    errors.password ? 'border-red-500' : 'border-gray-300'
                  }`}
                  placeholder="Enter your password"
                />
                <button
                  type="button"
                  className="absolute inset-y-0 right-0 pr-3 flex items-center"
                  onClick={() => setShowPassword(!showPassword)}
                >
                  {showPassword ? (
                    <EyeOff className="h-5 w-5 text-gray-400" />
                  ) : (
                    <Eye className="h-5 w-5 text-gray-400" />
                  )}
                </button>
              </div>
              {errors.password && (
                <p className="mt-1 text-sm text-red-600">{errors.password}</p>
              )}
            </div>

            {errors.submit && (
              <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                <div className="flex items-center space-x-2">
                  <AlertCircle className="w-5 h-5 text-red-500" />
                  <p className="text-red-700 text-sm">{errors.submit}</p>
                </div>
              </div>
            )}

            <div>
              <button
                type="submit"
                disabled={isLoading}
                className="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-300 ease-in-out"
              >
                {isLoading ? (
                  <Loader className="w-5 h-5 animate-spin" />
                ) : (
                  <>
                    <LogIn className="w-5 h-5 mr-2" />
                    Sign in
                  </>
                )}
              </button>
            </div>

            <div className="text-center mt-4">
              <button
                type="button"
                onClick={onSignupClick}
                className="text-sm text-green-600 hover:text-green-700 font-medium underline transition-colors duration-300"
              >
                Don't have an account? Sign up
              </button>
            </div>
          </form>
        </motion.div>

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="text-center"
        >
          <p className="text-xs text-gray-500">
            By signing in, you agree to our Terms of Service and Privacy Policy
          </p>
        </motion.div>
      </div>
    </div>
  );
};

export default LoginPage;