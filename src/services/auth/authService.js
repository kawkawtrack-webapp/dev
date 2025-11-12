import { oauthConfig, initializeGoogleAuth } from './oauth';
import { AUTH_ERROR_TYPES, handleAuthError, checkSession } from '../../utils/authErrors';

class AuthService {
  constructor() {
    this.googleAuth = null;
    this.isGoogleInitialized = false;
    this.lastLoginMethod = localStorage.getItem('lastLoginMethod') || null;
    this.sessionCheckInterval = null;
    this.onSessionExpired = null;
  }

  async initializeOAuth() {
    try {
      if (!window.gapi) {
        throw new Error('Google API not loaded');
      }

      // Initialize Google Sign-In
      if (!this.isGoogleInitialized) {
        this.googleAuth = await initializeGoogleAuth();
        this.isGoogleInitialized = true;
        console.log('✅ Google Sign-In initialized successfully');
      }

      return true;
    } catch (error) {
      console.error('❌ OAuth initialization failed:', error);
      throw {
        type: AUTH_ERROR_TYPES.GOOGLE_INIT,
        originalError: error
      };
    }
  }

  // Start session monitoring
  startSessionMonitor(onExpired) {
    this.onSessionExpired = onExpired;
    this.stopSessionMonitor(); // Clear any existing interval

    // Check session every minute
    this.sessionCheckInterval = setInterval(() => {
      if (!checkSession() && this.onSessionExpired) {
        this.onSessionExpired();
      }
    }, 60 * 1000);
  }

  // Stop session monitoring
  stopSessionMonitor() {
    if (this.sessionCheckInterval) {
      clearInterval(this.sessionCheckInterval);
      this.sessionCheckInterval = null;
    }
  }

  async loginWithGoogle() {
    try {
      // Ensure Google Sign-In is initialized
      if (!this.isGoogleInitialized) {
        await this.initializeOAuth();
      }

      // Attempt Google Sign-In
      console.log('📲 Initiating Google Sign-In...');
      const googleUser = await this.googleAuth.signIn();
      const authResponse = googleUser.getAuthResponse();
      
      if (!authResponse) {
        throw new Error('No auth response from Google');
      }

      console.log('✅ Google Sign-In successful, exchanging token...');
      const response = await fetch('/api/auth/google', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          token: authResponse.id_token,
          email: googleUser.getBasicProfile().getEmail()
        }),
      });

      if (!response.ok) {
        let errorData;
        try {
          errorData = await response.json();
        } catch (e) {
          errorData = { message: response.statusText };
        }
        throw {
          status: response.status,
          message: errorData.message || 'Authentication failed'
        };
      }

      const data = await response.json();
      
      // Store authentication data
      localStorage.setItem('access_token', data.access_token);
      localStorage.setItem('lastLoginMethod', 'google');
      
      // Start session monitoring
      this.startSessionMonitor();
      
      console.log('✅ Authentication complete');
      return {
        success: true,
        data: data
      };

    } catch (error) {
      console.error('❌ Google login failed:', error);
      const handledError = handleAuthError(error);
      throw handledError;
    }
  }

  async loginWithFacebook() {
    try {
      if (!this.isFacebookInitialized) {
        await this.initializeOAuth();
      }

      const { authResponse } = await new Promise((resolve, reject) => {
        window.FB.login(
          (response) => {
            if (response.authResponse) {
              resolve(response);
            } else {
              reject(new Error('Facebook login cancelled'));
            }
          },
          { scope: oauthConfig.facebook.scope }
        );
      });

      const response = await fetch('/api/auth/facebook', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          accessToken: authResponse.accessToken
        }),
      });

      if (!response.ok) {
        let errorData;
        try {
          errorData = await response.json();
        } catch (e) {
          errorData = { message: response.statusText };
        }
        throw {
          status: response.status,
          message: errorData.message || 'Facebook authentication failed'
        };
      }

      const data = await response.json();
      localStorage.setItem('access_token', data.access_token);
      localStorage.setItem('lastLoginMethod', 'facebook');
      
      return data;
    } catch (error) {
      console.error('Facebook login failed:', error);
      throw error;
    }
  }

  async logout() {
    try {
      if (this.googleAuth) {
        await this.googleAuth.signOut();
      }

      localStorage.removeItem('access_token');
      localStorage.removeItem('lastLoginMethod');
    } catch (error) {
      console.error('Logout failed:', error);
      throw error;
    }
  }

  getLastLoginMethod() {
    return localStorage.getItem('lastLoginMethod');
  }
}

export const authService = new AuthService();