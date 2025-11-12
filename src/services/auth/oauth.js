// OAuth configuration for Google authentication
export const oauthConfig = {
  google: {
    clientId: import.meta.env.VITE_GOOGLE_CLIENT_ID,
    redirectUri: `${window.location.origin}/auth/google/callback`,
    scope: 'email profile',
  }
};

// OAuth utility functions
export const initializeGoogleAuth = () => {
  return new Promise((resolve, reject) => {
    if (!import.meta.env.VITE_GOOGLE_CLIENT_ID) {
      console.error('❌ Google Client ID not found in environment variables');
      reject(new Error('Google Client ID is not configured'));
      return;
    }

    console.log('🔄 Initializing Google Sign-In...');
    console.log('📝 Using Client ID:', import.meta.env.VITE_GOOGLE_CLIENT_ID.substring(0, 8) + '...');
    
    window.gapi.load('auth2', () => {
      window.gapi.auth2.init({
        client_id: oauthConfig.google.clientId,
        scope: oauthConfig.google.scope,
        ux_mode: 'popup',
        redirect_uri: oauthConfig.google.redirectUri,
        // Additional OAuth 2.0 parameters
        response_type: 'code',
        access_type: 'offline', // Enable refresh tokens
        prompt: 'select_account consent' // Force consent screen for better UX
      }).then(() => {
        console.log('✅ Google Sign-In initialized successfully');
        resolve();
      }).catch((error) => {
        console.error('❌ Google Sign-In initialization failed:', error);
        reject(error);
      });
    });
  });
};