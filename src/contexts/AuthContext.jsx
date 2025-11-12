import React, { createContext, useContext, useState, useEffect } from 'react';
import { checkLocalStorageState, validateToken, tokenSecurity } from '../utils/authDebug';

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

  // Check for existing token on app load - only run once on mount
  useEffect(() => {
    const checkAuthStatus = async () => {
      console.log('🛡️ AuthContext: Starting authentication check...');
      setIsLoading(true);
      try {
        // Check secure token storage first, then fallback to regular storage
        const storedToken = tokenSecurity.retrieveToken() || localStorage.getItem('access_token');
        
        console.log('🔍 AuthContext: Retrieved token from storage', {
          hasToken: !!storedToken,
          hasSecureToken: !!tokenSecurity.retrieveToken()
        });

        if (storedToken) {
          console.log('🔑 AuthContext: Token found. Verifying token with server...');
          
          // Validate token locally first
          const validation = validateToken(storedToken);
          if (!validation.valid) {
            console.warn('⚠️ AuthContext: Local token validation failed:', validation.reason);
            // Clear invalid token
            localStorage.removeItem('access_token');
            localStorage.removeItem('secure_token');
            localStorage.removeItem('token_metadata');
            setIsAuthenticated(false);
            return;
          }
          
          try {
            const response = await fetch('/api/auth/profile', {
              headers: {
                'Authorization': `Bearer ${storedToken}`,
                'X-Requested-With': 'XMLHttpRequest' // CSRF protection
              }
            });
            
            console.log('📡 AuthContext: Server response status:', response.status);

            if (response.ok) {
              const userData = await response.json();
              console.log('👤 AuthContext: User data received from server:', userData);
              
              setUser(userData);
              setToken(storedToken);
              setIsAuthenticated(true);
              console.log('✅ AuthContext: User authenticated successfully.');
            } else {
              console.warn('⚠️ AuthContext: Token verification failed. Status:', response.status);
              // Token is invalid, remove it
              localStorage.removeItem('access_token');
              localStorage.removeItem('secure_token');
              localStorage.removeItem('token_metadata');
              setIsAuthenticated(false);
            }
          } catch (error) {
            console.error('❌ AuthContext: Auth check failed with error:', error);
            // Clear invalid token on error
            localStorage.removeItem('access_token');
            localStorage.removeItem('secure_token');
            localStorage.removeItem('token_metadata');
            setIsAuthenticated(false);
          }
        } else {
          console.log('🤷 AuthContext: No token found.');
        }
      } finally {
        setIsLoading(false);
        console.log('🏁 AuthContext: Authentication check finished.');
      }
    };

    checkAuthStatus();
  }, []); // Empty dependency array means this runs only once on mount

  const login = (userData, accessToken) => {
    console.log('🔑 AuthContext login called with:', { userData, accessToken: accessToken ? 'Present' : 'Missing' });
    
    // Validate token before storing
    const validation = validateToken(accessToken);
    if (!validation.valid) {
      console.error('❌ AuthContext: Invalid token provided to login:', validation.reason);
      return false;
    }
    
    setUser(userData);
    setToken(accessToken);
    setIsAuthenticated(true);
    
    // Store token securely
    tokenSecurity.storeToken(accessToken);
    
    console.log('✅ AuthContext state updated - isAuthenticated: true');
    return true;
  };


  const logout = () => {
    console.log('🚪 AuthContext: Logging out user...');
    
    setUser(null);
    setToken(null);
    setIsAuthenticated(false);
    
    // Clear all auth-related storage
    const authKeys = [
      'access_token',
      'refresh_token',
      'secure_token',
      'token_metadata',
      'auth_token_metadata',
      'userAvatar'
    ];
    
    authKeys.forEach(key => {
      localStorage.removeItem(key);
    });
    
    // Clear session storage flags to allow fresh redirects
    sessionStorage.removeItem('hasRedirectedToDashboard');
    sessionStorage.removeItem('intentionalLandingNavigation');
    
    console.log('✅ AuthContext: Logout complete');
  };

  const updateProfile = async (updatedUserData) => {
    try {
      // Make API call to update profile
      const response = await fetch('/api/auth/profile', {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
          'X-Requested-With': 'XMLHttpRequest' // CSRF protection
        },
        body: JSON.stringify(updatedUserData)
      });
      
      if (response.ok) {
        const updatedUser = await response.json();
        setUser(updatedUser);
        
        // Save avatar URL to localStorage for persistence
        if (updatedUserData.avatar_url) {
          localStorage.setItem('userAvatar', updatedUserData.avatar_url);
        }
        
        return updatedUser;
      } else {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to update profile');
      }
    } catch (error) {
      console.error('Error updating profile:', error);
      throw error;
    }
  };

  const updateAvatar = (avatarUrl) => {
    setUser(prev => ({ ...prev, avatar_url: avatarUrl }));
  };

  const register = async (userData) => {
    try {
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-Requested-With': 'XMLHttpRequest' // CSRF protection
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
      } 
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Registration failed');
      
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
    login,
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