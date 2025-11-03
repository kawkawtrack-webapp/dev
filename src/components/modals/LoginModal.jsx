import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Mail, 
  Lock, 
  Eye, 
  EyeOff, 
  LogIn, 
  UserPlus,
  AlertCircle,
  Loader,
  X
} from 'lucide-react';
import { FaGoogle, FaFacebook } from 'react-icons/fa';
import { useAuth } from '../../contexts/AuthContext';
import LoadingScreen from '../LoadingScreen';

const LoginModal = ({ isOpen, onClose, mode = 'login', onModeChange, onLogin }) => {
  const { login, register } = useAuth();
  const [formData, setFormData] = useState({
    email: '',
    password: '',
    confirmPassword: '',
    firstName: '',
    lastName: ''
  });
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [errors, setErrors] = useState({});
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    if (isOpen) {
      // Get remembered credentials from localStorage
      const rememberedEmail = localStorage.getItem('loginModal_rememberedEmail') || '';
      const rememberedPassword = localStorage.getItem('loginModal_rememberedPassword') || '';
      const wasRemembered = localStorage.getItem('loginModal_rememberMe') === 'true';
      
      // Reset form when modal opens, but include remembered credentials if available
      setFormData({
        email: rememberedEmail,
        password: wasRemembered ? rememberedPassword : '',
        confirmPassword: '',
        firstName: '',
        lastName: ''
      });
      setRememberMe(wasRemembered);
      setErrors({});
    }
  }, [isOpen, mode]);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Save the email to localStorage for easy access (only if it contains @ symbol)
    if (name === 'email' && value.includes('@')) {
      localStorage.setItem('loginModal_rememberedEmail', value);
    }
    
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  const handleRememberMeChange = (e) => {
    const checked = e.target.checked;
    setRememberMe(checked);
    
    // If unchecking, clear stored password
    if (!checked) {
      localStorage.removeItem('loginModal_rememberedPassword');
      localStorage.removeItem('loginModal_rememberMe');
    }
  };

  const saveCredentials = () => {
    if (rememberMe && mode === 'login') {
      localStorage.setItem('loginModal_rememberedEmail', formData.email);
      localStorage.setItem('loginModal_rememberedPassword', formData.password);
      localStorage.setItem('loginModal_rememberMe', 'true');
    } else {
      // Clear stored password if not remembering
      localStorage.removeItem('loginModal_rememberedPassword');
      localStorage.removeItem('loginModal_rememberMe');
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
    } else if (formData.password.length < 6) {
      newErrors.password = 'Password must be at least 6 characters';
    }

    if (mode === 'register') {
      if (!formData.firstName) {
        newErrors.firstName = 'First name is required';
      }
      if (!formData.lastName) {
        newErrors.lastName = 'Last name is required';
      }
      if (!formData.confirmPassword) {
        newErrors.confirmPassword = 'Please confirm your password';
      } else if (formData.password !== formData.confirmPassword) {
        newErrors.confirmPassword = 'Passwords do not match';
      }
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setIsLoading(true);

    try {
      if (mode === 'login') {
        // Make API call to authenticate
        const formDataObj = new FormData();
        formDataObj.append('username', formData.email);
        formDataObj.append('password', formData.password);

        const response = await fetch('/api/auth/token', {
          method: 'POST',
          body: formDataObj
        });

        if (response.ok) {
          const result = await response.json();
          
          // Get user profile with the token
          const profileResponse = await fetch('/api/auth/profile', {
            headers: {
              'Authorization': `Bearer ${result.access_token}`
            }
          });
          
          if (profileResponse.ok) {
             const userData = await profileResponse.json();
             // Save credentials if remember me is checked
             saveCredentials();
             // Call context login with proper parameters
             login(userData, result.access_token);
             onClose(); // Close modal on successful login
           } else {
             throw new Error('Failed to get user profile');
           }
        } else {
          const errorData = await response.json();
          throw new Error(errorData.detail || 'Login failed');
        }
      } else {
        await register({
          email: formData.email,
          password: formData.password,
          firstName: formData.firstName,
          lastName: formData.lastName
        });
        onClose(); // Close modal on successful registration
      }
      
      if (onLogin) {
        onLogin();
      }
    } catch (error) {
      setErrors({
        submit: error.message || `${mode === 'login' ? 'Login' : 'Registration'} failed. Please try again.`
      });
    } finally {
      setIsLoading(false);
    }
  };

  const handleGoogleLogin = async () => {
    try {
      setIsLoading(true);
      setErrors({});
      
      // Check if Google Identity Services is loaded
      if (!window.google || !window.google.accounts) {
        throw new Error('Google Identity Services not loaded. Please refresh the page and try again.');
      }

      // Callback function to handle the credential response
      const handleCredentialResponse = async (response) => {
        try {
          // Send the credential to our backend
          const backendResponse = await fetch(`${import.meta.env.VITE_API_URL}/auth/google`, {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({
              token: response.credential
            }),
          });

          if (!backendResponse.ok) {
            const errorData = await backendResponse.json();
            throw new Error(errorData.detail || 'Google authentication failed');
          }

          const data = await backendResponse.json();
          
          // Store the token and user data
          localStorage.setItem('token', data.access_token);
          localStorage.setItem('user', JSON.stringify(data.user));
          
          // Update auth context
          if (login) {
            login(data.user, data.access_token);
          }

          // Close modal and redirect
          onClose();
          
          console.log('✅ Google login successful');
          
        } catch (error) {
          console.error('❌ Google login error:', error);
          setErrors({
            submit: error.message || 'Google authentication failed. Please try again.'
          });
        } finally {
          setIsLoading(false);
        }
      };

      // Initialize Google Identity Services
      window.google.accounts.id.initialize({
        client_id: import.meta.env.VITE_GOOGLE_CLIENT_ID,
        callback: handleCredentialResponse,
        auto_select: false,
        cancel_on_tap_outside: true,
      });

      // Try One Tap first
      window.google.accounts.id.prompt((notification) => {
        if (notification.isNotDisplayed() || notification.isSkippedMoment()) {
          console.log('One Tap not displayed, trying popup fallback...');
          
          // Fallback to popup
          try {
            window.google.accounts.oauth2.initTokenClient({
              client_id: import.meta.env.VITE_GOOGLE_CLIENT_ID,
              scope: 'email profile openid',
              callback: async (tokenResponse) => {
                try {
                  // Get user info using the access token
                  const userInfoResponse = await fetch(`https://www.googleapis.com/oauth2/v2/userinfo?access_token=${tokenResponse.access_token}`);
                  const userInfo = await userInfoResponse.json();
                  
                  // Send to backend
                  const backendResponse = await fetch(`${import.meta.env.VITE_API_URL}/auth/google`, {
                    method: 'POST',
                    headers: {
                      'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                      access_token: tokenResponse.access_token,
                      user_info: userInfo
                    }),
                  });

                  if (!backendResponse.ok) {
                    const errorData = await backendResponse.json();
                    throw new Error(errorData.detail || 'Google authentication failed');
                  }

                  const data = await backendResponse.json();
                  
                  // Store the token and user data
                  localStorage.setItem('token', data.access_token);
                  localStorage.setItem('user', JSON.stringify(data.user));
                  
                  // Update auth context
                  if (login) {
                    login(data.user, data.access_token);
                  }

                  // Close modal
                  onClose();
                  
                  console.log('✅ Google popup login successful');
                  
                } catch (error) {
                  console.error('❌ Google popup login error:', error);
                  setErrors({
                    submit: error.message || 'Google authentication failed. Please try again.'
                  });
                } finally {
                  setIsLoading(false);
                }
              },
              error_callback: (error) => {
                console.error('❌ Google OAuth error:', error);
                setErrors({
                  submit: 'Google authentication was cancelled or failed. Please try again.'
                });
                setIsLoading(false);
              }
            }).requestAccessToken();
            
          } catch (popupError) {
            console.error('❌ Popup fallback failed:', popupError);
            setErrors({
              submit: 'Please enable popups for this site and try again, or refresh the page.'
            });
            setIsLoading(false);
          }
        }
      });
      
    } catch (error) {
      console.error('❌ Google login error:', error);
      setErrors({
        submit: error.message || 'Google login failed. Please try again.'
      });
      setIsLoading(false);
    }
  };

  if (!isOpen) return null;

  // Show loading screen during authentication
  if (isLoading) {
    return <LoadingScreen message={mode === 'login' ? 'Signing you in...' : 'Creating your account...'} />;
  }

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50"
        onClick={onClose}
      >
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          transition={{ duration: 0.2 }}
          className="bg-white rounded-2xl shadow-2xl w-full max-w-md max-h-[90vh] overflow-y-auto"
          onClick={(e) => e.stopPropagation()}
        >
          {/* Header */}
          <div className="flex items-center justify-between p-6 border-b border-gray-200">
            <h2 className="text-2xl font-bold text-gray-900">
              {mode === 'login' ? 'Welcome Back' : 'Create Account'}
            </h2>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <X className="w-5 h-5 text-gray-500" />
            </button>
          </div>

          {/* Content */}
          <div className="p-6">
            {/* Mode Toggle */}
            <div className="flex bg-gray-100 rounded-lg p-1 mb-6">
              <button
                onClick={() => onModeChange('login')}
                className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-colors ${
                  mode === 'login'
                    ? 'bg-white text-gray-900 shadow-sm'
                    : 'text-gray-600 hover:text-gray-900'
                }`}
              >
                Login
              </button>
              <button
                onClick={() => onModeChange('register')}
                className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-colors ${
                  mode === 'register'
                    ? 'bg-white text-gray-900 shadow-sm'
                    : 'text-gray-600 hover:text-gray-900'
                }`}
              >
                Sign Up
              </button>
            </div>

            {/* Social Login */}
            <div className="space-y-3 mb-6">
              <button
                onClick={handleGoogleLogin}
                disabled={isLoading}
                className="w-full flex items-center justify-center px-4 py-3 border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors disabled:opacity-50"
              >
                <FaGoogle className="w-5 h-5 text-red-500 mr-3" />
                <span className="text-gray-700">Continue with Google</span>
              </button>
            </div>

            <div className="relative mb-6">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-gray-300"></div>
              </div>
              <div className="relative flex justify-center text-sm">
                <span className="px-2 bg-white text-gray-500">Or continue with email</span>
              </div>
            </div>

            {/* Form */}
            <form onSubmit={handleSubmit} className="space-y-4">
              {mode === 'register' && (
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      First Name
                    </label>
                    <input
                      type="text"
                      name="firstName"
                      value={formData.firstName}
                      onChange={handleInputChange}
                      className={`w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${
                        errors.firstName ? 'border-red-500' : 'border-gray-300'
                      }`}
                      placeholder="John"
                    />
                    {errors.firstName && (
                      <p className="mt-1 text-sm text-red-600">{errors.firstName}</p>
                    )}
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Last Name
                    </label>
                    <input
                      type="text"
                      name="lastName"
                      value={formData.lastName}
                      onChange={handleInputChange}
                      className={`w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${
                        errors.lastName ? 'border-red-500' : 'border-gray-300'
                      }`}
                      placeholder="Doe"
                    />
                    {errors.lastName && (
                      <p className="mt-1 text-sm text-red-600">{errors.lastName}</p>
                    )}
                  </div>
                </div>
              )}

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Email Address
                </label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <Mail className="h-5 w-5 text-gray-400" />
                  </div>
                  <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleInputChange}
                    className={`w-full pl-10 pr-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${
                      errors.email ? 'border-red-500' : 'border-gray-300'
                    }`}
                    placeholder="john@example.com"
                  />
                </div>
                {errors.email && (
                  <p className="mt-1 text-sm text-red-600">{errors.email}</p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Password
                </label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <Lock className="h-5 w-5 text-gray-400" />
                  </div>
                  <input
                    type={showPassword ? 'text' : 'password'}
                    name="password"
                    value={formData.password}
                    onChange={handleInputChange}
                    className={`w-full pl-10 pr-10 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${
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

              {mode === 'register' && (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Confirm Password
                  </label>
                  <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                      <Lock className="h-5 w-5 text-gray-400" />
                    </div>
                    <input
                      type={showConfirmPassword ? 'text' : 'password'}
                      name="confirmPassword"
                      value={formData.confirmPassword}
                      onChange={handleInputChange}
                      className={`w-full pl-10 pr-10 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${
                        errors.confirmPassword ? 'border-red-500' : 'border-gray-300'
                      }`}
                      placeholder="Confirm your password"
                    />
                    <button
                      type="button"
                      className="absolute inset-y-0 right-0 pr-3 flex items-center"
                      onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                    >
                      {showConfirmPassword ? (
                        <EyeOff className="h-5 w-5 text-gray-400" />
                      ) : (
                        <Eye className="h-5 w-5 text-gray-400" />
                      )}
                    </button>
                  </div>
                  {errors.confirmPassword && (
                    <p className="mt-1 text-sm text-red-600">{errors.confirmPassword}</p>
                  )}
                </div>
              )}

              {/* Remember Me Checkbox - Only show for login mode */}
               {mode === 'login' && (
                 <div className="flex items-center">
                   <input
                     id="remember-me"
                     name="remember-me"
                     type="checkbox"
                     checked={rememberMe}
                     onChange={handleRememberMeChange}
                     className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                   />
                   <label htmlFor="remember-me" className="ml-2 block text-sm text-gray-700">
                     Remember my password
                   </label>
                 </div>
               )}

               {errors.submit && (
                 <div className="bg-red-50 border border-red-200 rounded-lg p-3">
                   <div className="flex items-center space-x-2">
                     <AlertCircle className="w-5 h-5 text-red-500" />
                     <p className="text-red-700 text-sm">{errors.submit}</p>
                   </div>
                 </div>
               )}

               <button
                type="submit"
                disabled={isLoading}
                className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-3 px-4 rounded-lg font-semibold hover:shadow-lg transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
              >
                {isLoading ? (
                  <Loader className="w-5 h-5 animate-spin" />
                ) : (
                  <>
                    {mode === 'login' ? (
                      <LogIn className="w-5 h-5" />
                    ) : (
                      <UserPlus className="w-5 h-5" />
                    )}
                    <span>{mode === 'login' ? 'Sign In' : 'Create Account'}</span>
                  </>
                )}
              </button>
            </form>

            {/* Footer */}
            <div className="mt-6 text-center">
              <p className="text-xs text-gray-500">
                By continuing, you agree to our Terms of Service and Privacy Policy
              </p>
            </div>
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
};

export default LoginModal;