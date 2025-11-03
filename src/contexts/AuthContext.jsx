import React, { createContext, useContext, useState, useEffect } from 'react';
import { demoUser } from '../data/demo-user-data';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [isDemoMode, setIsDemoMode] = useState(false);

  // Check for existing token on app load
  useEffect(() => {
    const checkAuthStatus = async () => {
      console.log('🛡️ AuthContext: Starting authentication check...');
      setIsLoading(true);
      try {
        const storedToken = localStorage.getItem('access_token');
        const storedDemoMode = localStorage.getItem('demo_mode');
        
        console.log('🔍 AuthContext: Retrieved from localStorage', { storedToken, storedDemoMode });

        // Check if user was in demo mode
        if (storedDemoMode === 'true') {
          console.log('🎭 AuthContext: Demo mode detected. Logging in as demo user...');
          await loginAsDemo();
          // This will be set to false inside loginAsDemo or after it completes
          console.log('✅ AuthContext: Demo login process initiated.');
        } else if (storedToken) {
          console.log('🔑 AuthContext: Token found. Verifying token with server...');
          try {
            const response = await fetch('/api/auth/profile', {
              headers: {
                'Authorization': `Bearer ${storedToken}`
              }
            });
            
            console.log('📡 AuthContext: Server response status:', response.status);

            if (response.ok) {
              const userData = await response.json();
              console.log('👤 AuthContext: User data received from server:', userData);
              const storedAvatar = localStorage.getItem('userAvatar');
              const userWithAvatar = storedAvatar 
                ? { ...userData, avatar: storedAvatar }
                : userData;
              setUser(userWithAvatar);
              setToken(storedToken);
              setIsAuthenticated(true);
              console.log('✅ AuthContext: User authenticated successfully.');
            } else {
              console.warn('⚠️ AuthContext: Token verification failed. Status:', response.status);
              // Token is invalid, remove it
              localStorage.removeItem('access_token');
              setIsAuthenticated(false);
            }
          } catch (error) {
            console.error('❌ AuthContext: Auth check failed with error:', error);
            localStorage.removeItem('access_token');
            setIsAuthenticated(false);
          }
        } else {
          console.log('🤷 AuthContext: No token or demo mode found.');
        }
      } finally {
        setIsLoading(false);
        console.log('🏁 AuthContext: Authentication check finished.');
      }
    };

    checkAuthStatus();
  }, []);

  const login = (userData, accessToken) => {
    console.log('🔑 AuthContext login called with:', { userData, accessToken: accessToken ? 'Present' : 'Missing' });
    setUser(userData);
    setToken(accessToken);
    setIsAuthenticated(true);
    setIsDemoMode(false);
    localStorage.setItem('access_token', accessToken);
    localStorage.removeItem('demo_mode');
    console.log('✅ AuthContext state updated - isAuthenticated: true');
  };

  const loginAsDemo = async () => {
    try {
      // First, seed demo data if not exists
      const seedResponse = await fetch('/api/demo/seed-demo-data', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });
      let demoUserId;
      
      if (seedResponse.ok) {
        const seedData = await seedResponse.json();
        demoUserId = seedData.user_id;
        console.log('Demo data seeded/loaded successfully');
      } else {
        // If seeding fails, try to get existing demo user
        console.log('Demo user may already exist, continuing with login...');
        // For now, we'll use a hardcoded demo user ID or create a basic demo user
        demoUserId = 1; // Default demo user ID
      }
      
      // Fetch comprehensive demo user data from backend
      const userResponse = await fetch(`/api/demo/user/${demoUserId}`);
      
      if (userResponse.ok) {
        const demoData = await userResponse.json();
        
        // Transform backend data to match frontend format
        const userWithProfile = {
          id: demoData.user.id,
          username: demoData.user.username,
          email: demoData.user.email,
          firstName: demoData.user.first_name,
          lastName: demoData.user.last_name,
          avatar: demoData.user.avatar_url,
          dateOfBirth: demoData.user.date_of_birth,
          gender: demoData.user.gender,
          height: demoData.user.height,
          weight: demoData.user.weight,
          activityLevel: demoData.user.activity_level,
          healthGoals: demoData.user.health_goals,
          dietaryPreferences: demoData.user.dietary_preferences,
          allergies: demoData.user.allergies,
          medicalConditions: demoData.user.medical_conditions,
          preferredLanguage: demoData.user.preferred_language,
          timezone: demoData.user.timezone,
          meals: demoData.meals,
          badges: demoData.badges,
          totalMeals: demoData.total_meals,
          totalBadges: demoData.total_badges,
          // Add any additional demo-specific data
          isDemoUser: true
        };
        
        setUser(userWithProfile);
        setToken(null);
        setIsAuthenticated(true);
        setIsDemoMode(true);
        localStorage.setItem('demo_mode', 'true');
        localStorage.setItem('demo_user_id', demoUserId);
        localStorage.removeItem('access_token');
        // Clear session storage flags to allow navigation to dashboard
        sessionStorage.removeItem('hasRedirectedToDashboard');
        sessionStorage.removeItem('intentionalLandingNavigation');
        
        console.log('Demo login successful with backend data');
      } else {
        // Fallback to local demo data if backend fails
        console.log('Backend demo data unavailable, using local demo data');
        const storedProfile = localStorage.getItem('demoUserProfile');
        const storedAvatar = localStorage.getItem('userAvatar');
        
        let userWithProfile = demoUser;
        
        if (storedProfile) {
          try {
            userWithProfile = JSON.parse(storedProfile);
          } catch (error) {
            console.error('Error parsing stored profile:', error);
          }
        }
        
        if (storedAvatar) {
          userWithProfile = { ...userWithProfile, avatar: storedAvatar };
        }
        
        setUser(userWithProfile);
        setToken(null);
        setIsAuthenticated(true);
        setIsDemoMode(true);
        localStorage.setItem('demo_mode', 'true');
        localStorage.removeItem('access_token');
        // Clear session storage flags to allow navigation to dashboard
        sessionStorage.removeItem('hasRedirectedToDashboard');
        sessionStorage.removeItem('intentionalLandingNavigation');
      }
    } catch (error) {
      console.error('Demo login error:', error);
      // Fallback to local demo data on any error
      const storedProfile = localStorage.getItem('demoUserProfile');
      const storedAvatar = localStorage.getItem('userAvatar');
      
      let userWithProfile = demoUser;
      
      if (storedProfile) {
        try {
          userWithProfile = JSON.parse(storedProfile);
        } catch (parseError) {
          console.error('Error parsing stored profile:', parseError);
        }
      }
      
      if (storedAvatar) {
        userWithProfile = { ...userWithProfile, avatar: storedAvatar };
      }
      
      setUser(userWithProfile);
      setToken(null);
      setIsAuthenticated(true);
      setIsDemoMode(true);
      localStorage.setItem('demo_mode', 'true');
      localStorage.removeItem('access_token');
      // Clear session storage flags to allow navigation to dashboard
      sessionStorage.removeItem('hasRedirectedToDashboard');
      sessionStorage.removeItem('intentionalLandingNavigation');
    }
    setIsLoading(false); // Ensure loading is false after all operations
  };

  const logout = () => {
    setUser(null);
    setToken(null);
    setIsAuthenticated(false);
    setIsDemoMode(false);
    localStorage.removeItem('access_token');
    localStorage.removeItem('demo_mode');
    // Clear session storage flags to allow fresh redirects
    sessionStorage.removeItem('hasRedirectedToDashboard');
    sessionStorage.removeItem('intentionalLandingNavigation');
  };

  const updateProfile = async (updatedUserData) => {
    try {
      if (isDemoMode) {
        // In demo mode, just update local state and localStorage
        const updatedUser = { ...user, ...updatedUserData };
        setUser(updatedUser);
        
        // Save specific profile data to localStorage for persistence
        if (updatedUserData.avatar) {
          localStorage.setItem('userAvatar', updatedUserData.avatar);
        }
        
        // Save other profile data for demo mode
        localStorage.setItem('demoUserProfile', JSON.stringify(updatedUser));
        
        return Promise.resolve(updatedUser);
      } else {
        // In real mode, make API call to update profile
        const response = await fetch('/api/auth/profile', {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(updatedUserData)
        });
        
        if (response.ok) {
          const updatedUser = await response.json();
          setUser(updatedUser);
          return updatedUser;
        } else {
          throw new Error('Failed to update profile');
        }
      }
    } catch (error) {
      console.error('Error updating profile:', error);
      throw error;
    }
  };

  const updateAvatar = (avatarUrl) => {
    setUser(prev => ({ ...prev, avatar: avatarUrl }));
  };

  const register = async (userData) => {
    try {
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(userData)
      });

      if (response.ok) {
        const result = await response.json();
        // Auto-login after successful registration
        if (result.access_token && result.user) {
          login(result.user, result.access_token);
        }
        return result;
      } else {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Registration failed');
      }
    } catch (error) {
      console.error('Registration error:', error);
      throw error;
    }
  };

  const value = {
    user,
    token,
    isLoading,
    isAuthenticated,
    isDemoMode,
    login,
    loginAsDemo,
    logout,
    register,
    updateProfile,
    updateAvatar
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

export { AuthProvider };