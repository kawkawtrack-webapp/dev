/**
 * Authentication error handling utility
 */

// Error types
export const AUTH_ERROR_TYPES = {
  GOOGLE_INIT: 'GOOGLE_INIT_ERROR',
  GOOGLE_SIGN_IN: 'GOOGLE_SIGN_IN_ERROR',
  NETWORK: 'NETWORK_ERROR',
  TOKEN_EXPIRED: 'TOKEN_EXPIRED',
  UNAUTHORIZED: 'UNAUTHORIZED',
  SERVER: 'SERVER_ERROR',
  UNKNOWN: 'UNKNOWN_ERROR'
};

// User-friendly error messages
export const getErrorMessage = (errorType, details = null) => {
  const messages = {
    [AUTH_ERROR_TYPES.GOOGLE_INIT]: 
      'Unable to initialize Google Sign-In. Please refresh the page and try again.',
    
    [AUTH_ERROR_TYPES.GOOGLE_SIGN_IN]: 
      'Google Sign-In was unsuccessful. Please try again.',
    
    [AUTH_ERROR_TYPES.NETWORK]: 
      'Unable to connect to the server. Please check your internet connection.',
    
    [AUTH_ERROR_TYPES.TOKEN_EXPIRED]: 
      'Your session has expired. Please sign in again.',
    
    [AUTH_ERROR_TYPES.UNAUTHORIZED]: 
      'Invalid email or password. Please check your credentials and try again.',
    
    [AUTH_ERROR_TYPES.SERVER]: 
      'Server error occurred. Please try again later.',
    
    [AUTH_ERROR_TYPES.UNKNOWN]: 
      'An unexpected error occurred. Please try again.'
  };

  return messages[errorType] || messages[AUTH_ERROR_TYPES.UNKNOWN];
};

// Error handler
export const handleAuthError = (error) => {
  console.error('Auth Error:', error);

  // Network errors
  if (!navigator.onLine || error.name === 'NetworkError') {
    return {
      type: AUTH_ERROR_TYPES.NETWORK,
      message: getErrorMessage(AUTH_ERROR_TYPES.NETWORK)
    };
  }

  // Google OAuth errors
  if (error.error === 'popup_closed_by_user') {
    return {
      type: AUTH_ERROR_TYPES.GOOGLE_SIGN_IN,
      message: 'Sign-in window was closed. Please try again.'
    };
  }

  if (error.error === 'access_denied') {
    return {
      type: AUTH_ERROR_TYPES.GOOGLE_SIGN_IN,
      message: 'Access was denied. Please try again and grant the required permissions.'
    };
  }

  // HTTP errors
  if (error.status === 401) {
    return {
      type: AUTH_ERROR_TYPES.UNAUTHORIZED,
      message: getErrorMessage(AUTH_ERROR_TYPES.UNAUTHORIZED)
    };
  }

  if (error.status === 403) {
    return {
      type: AUTH_ERROR_TYPES.TOKEN_EXPIRED,
      message: getErrorMessage(AUTH_ERROR_TYPES.TOKEN_EXPIRED)
    };
  }

  if (error.status >= 500) {
    return {
      type: AUTH_ERROR_TYPES.SERVER,
      message: getErrorMessage(AUTH_ERROR_TYPES.SERVER)
    };
  }

  // Default unknown error
  return {
    type: AUTH_ERROR_TYPES.UNKNOWN,
    message: getErrorMessage(AUTH_ERROR_TYPES.UNKNOWN)
  };
};

// Session management
export const checkSession = () => {
  const token = localStorage.getItem('access_token');
  if (!token) return false;

  // Check token expiration
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const expiresIn = payload.exp * 1000 - Date.now();
    
    // Return false if token expires in less than 5 minutes
    return expiresIn > 5 * 60 * 1000;
  } catch (error) {
    console.error('Token parsing error:', error);
    return false;
  }
};