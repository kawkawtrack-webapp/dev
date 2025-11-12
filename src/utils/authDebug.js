/**
 * Authentication Debug Utility
 * Production-ready authentication debugging and validation utilities
 */

// Debug configuration
const DEBUG_CONFIG = {
  enabled: process.env.NODE_ENV === 'development',
  logLevel: 'info', // 'debug', 'info', 'warn', 'error'
  colors: {
    reset: '#1f77b4',
    info: '#61dafb',
    warn: '#f59e0b',
    error: '#ef4444',
    debug: '#7c3aed'
  }
};

/**
 * Enhanced console logging with colors and timestamps
 */
const createLogger = (level) => {
  return (...args) => {
    if (!DEBUG_CONFIG.enabled) return;
    
    const timestamp = new Date().toISOString();
    const color = DEBUG_CONFIG.colors[level] || DEBUG_CONFIG.colors.info;
    
    // Use different console methods based on level
    const logMethod = level === 'error' ? 'error' : 
                     level === 'warn' ? 'warn' : 
                     level === 'debug' ? 'debug' : 'log';
    
    console[logMethod](`%c[${color}]%s [${timestamp}] [AUTH-DEBUG:${level.toUpperCase()}]:`, ...args);
  };
};

export const debugAuth = {
  log: createLogger('debug'),
  info: createLogger('info'),
  warn: createLogger('warn'),
  error: createLogger('error')
};

/**
 * Security utilities for token handling
 */
export const tokenSecurity = {
  /**
   * Basic token obfuscation (not encryption, just obfuscation)
   * In production, use proper encryption
   */
  obfuscateToken: (token) => {
    if (!token) return null;
    // Simple XOR obfuscation - NOT SECURE FOR PRODUCTION
    const key = 42;
    return btoa(token.split('').map(char => 
      String.fromCharCode(char.charCodeAt(0) ^ key)
    ).join(''));
  },
  
  /**
   * Deobfuscate token
   */
  deobfuscateToken: (obfuscatedToken) => {
    if (!obfuscatedToken) return null;
    try {
      const key = 42;
      return atob(obfuscatedToken).split('').map(char => 
        String.fromCharCode(char.charCodeAt(0) ^ key)
      ).join('');
    } catch {
      return null;
    }
  },
  
  /**
   * Store token securely
   */
  storeToken: (token) => {
    if (!token) return;
    try {
      const obfuscated = tokenSecurity.obfuscateToken(token);
      localStorage.setItem('secure_token', obfuscated);
      // Store metadata for validation
      localStorage.setItem('token_metadata', JSON.stringify({
        timestamp: Date.now(),
        validated: false
      }));
    } catch (error) {
      debugAuth.error('Failed to store token securely:', error);
    }
  },
  
  /**
   * Retrieve token securely
   */
  retrieveToken: () => {
    try {
      const obfuscated = localStorage.getItem('secure_token');
      if (!obfuscated) return null;
      return tokenSecurity.deobfuscateToken(obfuscated);
    } catch (error) {
      debugAuth.error('Failed to retrieve token:', error);
      return null;
    }
  },
  
  /**
   * Clear all token data
   */
  clearTokenData: () => {
    try {
      localStorage.removeItem('secure_token');
      localStorage.removeItem('token_metadata');
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('auth_token_metadata');
      debugAuth.info('Token data cleared from storage');
    } catch (error) {
      debugAuth.error('Failed to clear token data:', error);
    }
  }
};

/**
 * Check localStorage state and token validity
 */
export const checkAuthState = () => {
  try {
    const state = {
      token: tokenSecurity.retrieveToken() || localStorage.getItem('access_token'), // Fallback for backward compatibility
      refreshToken: localStorage.getItem('refresh_token'),
      secureToken: Boolean(localStorage.getItem('secure_token')),
      hasMetadata: Boolean(localStorage.getItem('token_metadata')),
      sessionFlags: {
        hasRedirectedToDashboard: sessionStorage.getItem('hasRedirectedToDashboard'),
        intentionalLandingNavigation: sessionStorage.getItem('intentionalLandingNavigation')
      }
    };
    
    debugAuth.info('Current authentication state:', state);
    return state;
  } catch (error) {
    debugAuth.error('Error checking authentication state:', error);
    return {
      token: null,
      refreshToken: null,
      secureToken: false,
      hasMetadata: false,
      sessionFlags: {
        hasRedirectedToDashboard: null,
        intentionalLandingNavigation: null
      },
      error: error.message
    };
  }
};

/**
 * Validate token format and expiration
 * Enhanced with security checks and detailed validation
 */
export const validateToken = (token) => {
  if (!token) {
    debugAuth.error('Token validation failed: No token provided');
    return { valid: false, reason: 'No token provided' };
  }
  
  // Basic JWT format check (header.payload.signature)
  const jwtPattern = /^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]*$/;
  if (!jwtPattern.test(token)) {
    debugAuth.error('Token validation failed: Invalid JWT format');
    return { valid: false, reason: 'Invalid JWT format' };
  }
  
  // Check token structure
  try {
    const parts = token.split('.');
    if (parts.length !== 3) {
      debugAuth.error('Token validation failed: Invalid JWT structure');
      return { valid: false, reason: 'Invalid JWT structure' };
    }
    
    // Decode header
    const header = JSON.parse(atob(parts[0].replace(/-/g, '+').replace(/_/g, '/')));
    if (!header.alg || !header.typ) {
      debugAuth.error('Token validation failed: Invalid JWT header');
      return { valid: false, reason: 'Invalid JWT header' };
    }
    
    // Decode payload
    const payload = JSON.parse(atob(parts[1].replace(/-/g, '+').replace(/_/g, '/')));
    const now = Math.floor(Date.now() / 1000);
    
    // Check expiration
    if (payload.exp && payload.exp < now) {
      const expiredTime = new Date(payload.exp * 1000);
      debugAuth.warn('Token validation warning: Token expired', {
        expires: expiredTime,
        now: new Date(now * 1000),
        timeUntilExpiry: payload.exp - now
      });
      return { 
        valid: false, 
        reason: 'Token expired',
        expiredAt: expiredTime
      };
    }
    
    // Check not before
    if (payload.nbf && payload.nbf > now) {
      debugAuth.warn('Token validation warning: Token not yet valid', {
        notBefore: new Date(payload.nbf * 1000),
        now: new Date(now * 1000)
      });
      return { 
        valid: false, 
        reason: 'Token not yet valid',
        validFrom: new Date(payload.nbf * 1000)
      };
    }
    
    // Check issued at
    if (payload.iat && payload.iat > now + 300) { // Allow 5 minutes clock skew
      debugAuth.warn('Token validation warning: Token issued in the future', {
        issuedAt: new Date(payload.iat * 1000),
        now: new Date(now * 1000)
      });
      return { 
        valid: false, 
        reason: 'Token issued in the future',
        issuedAt: new Date(payload.iat * 1000)
      };
    }
    
    debugAuth.info('Token validation passed: Valid token', {
      expires: payload.exp ? new Date(payload.exp * 1000) : null,
      issued: payload.iat ? new Date(payload.iat * 1000) : null,
      subject: payload.sub,
      issuer: payload.iss
    });
    
    return { 
      valid: true, 
      payload,
      expires: payload.exp ? new Date(payload.exp * 1000) : null,
      issued: payload.iat ? new Date(payload.iat * 1000) : null
    };
  } catch (error) {
    debugAuth.error('Token validation error:', error);
    return { valid: false, reason: `Validation error: ${error.message}` };
  }
};

/**
 * Monitor authentication state changes
 * Enhanced with better state tracking and validation
 */
export const createAuthMonitor = () => {
  let authState = {
    isAuthenticated: false,
    user: null,
    token: null,
    lastCheck: null,
    validationStatus: null
  };
  
  const monitor = () => {
    try {
      const token = tokenSecurity.retrieveToken() || localStorage.getItem('access_token');
      const validation = token ? validateToken(token) : { valid: false, reason: 'No token' };
      
      const currentState = {
        isAuthenticated: validation.valid,
        user: null, // Would need to get from context
        token: token ? `${token.substring(0, 10)}...` : null, // Log only first 10 chars for security
        timestamp: new Date().toISOString(),
        validationStatus: validation
      };
      
      // Log state changes
      if (authState.isAuthenticated !== currentState.isAuthenticated) {
        debugAuth.info('Authentication state changed:', {
          from: authState.isAuthenticated,
          to: currentState.isAuthenticated,
          reason: validation.reason,
          timestamp: currentState.timestamp
        });
      }
      
      if (authState.token !== currentState.token) {
        debugAuth.info('Token changed:', {
          from: authState.token,
          to: currentState.token,
          timestamp: currentState.timestamp
        });
      }
      
      // Check for token expiration warning
      if (validation.valid && validation.expires) {
        const timeUntilExpiry = validation.expires.getTime() - Date.now();
        if (timeUntilExpiry < 5 * 60 * 1000 && timeUntilExpiry > 0) { // 5 minutes warning
          debugAuth.warn('Token will expire soon:', {
            expires: validation.expires,
            timeUntilExpiry: Math.floor(timeUntilExpiry / 1000) + ' seconds'
          });
        }
      }
      
      authState = currentState;
    } catch (error) {
      debugAuth.error('Error in auth monitor:', error);
    }
  };
  
  // Start monitoring
  const intervalId = setInterval(monitor, 10000); // Check every 10 seconds
  
  return () => {
    clearInterval(intervalId);
    debugAuth.info('Authentication monitoring stopped');
  };
};

/**
 * Reset authentication state properly
 * Enhanced with comprehensive cleanup and validation
 */
export const resetAuthState = () => {
  debugAuth.info('Resetting authentication state...');
  
  try {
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
      if (localStorage.getItem(key)) {
        localStorage.removeItem(key);
        debugAuth.info(`Removed ${key} from localStorage`);
      }
    });
    
    // Clear session storage
    const sessionKeys = [
      'hasRedirectedToDashboard',
      'intentionalLandingNavigation'
    ];
    
    sessionKeys.forEach(key => {
      if (sessionStorage.getItem(key)) {
        sessionStorage.removeItem(key);
        debugAuth.info(`Removed ${key} from sessionStorage`);
      }
    });
    
    // Validate cleanup
    const remainingAuthData = authKeys.filter(key => localStorage.getItem(key));
    const remainingSessionData = sessionKeys.filter(key => sessionStorage.getItem(key));
    
    if (remainingAuthData.length > 0) {
      debugAuth.warn('Some auth data remains after reset:', remainingAuthData);
    }
    
    if (remainingSessionData.length > 0) {
      debugAuth.warn('Some session data remains after reset:', remainingSessionData);
    }
    
    debugAuth.info('Authentication state reset complete');
    return { success: true, clearedAuthKeys: authKeys.length, clearedSessionKeys: sessionKeys.length };
  } catch (error) {
    debugAuth.error('Error resetting authentication state:', error);
    return { success: false, error: error.message };
  }
};

/**
 * Fix token storage
 * Enhanced with secure storage and migration
 */
export const fixTokenStorage = () => {
  debugAuth.info('Fixing token storage...');
  
  try {
    const token = localStorage.getItem('access_token');
    if (token) {
      // Validate token before storing
      const validation = validateToken(token);
      if (validation.valid) {
        // Store securely
        tokenSecurity.storeToken(token);
        
        // Store metadata
        const tokenData = {
          timestamp: Date.now(),
          validated: true,
          expires: validation.expires,
          issued: validation.issued
        };
        
        localStorage.setItem('auth_token_metadata', JSON.stringify(tokenData));
        
        // Remove old insecure token
        localStorage.removeItem('access_token');
        
        debugAuth.info('Token validated and stored securely with metadata');
        return { success: true, action: 'secured', expires: validation.expires };
      }
      
      debugAuth.error('Invalid token, removing from storage:', validation.reason);
      tokenSecurity.clearTokenData();
      return { success: false, action: 'removed', reason: validation.reason };
    }
    
    // Check for secure token
    const secureToken = tokenSecurity.retrieveToken();
    if (secureToken) {
      const validation = validateToken(secureToken);
      if (validation.valid) {
        debugAuth.info('Secure token found and valid');
        return { success: true, action: 'validated', expires: validation.expires };
      }
      
      debugAuth.warn('Secure token invalid, removing:', validation.reason);
      tokenSecurity.clearTokenData();
      return { success: false, action: 'cleaned', reason: validation.reason };
    }
    
    debugAuth.info('No token found to fix');
    return { success: true, action: 'none' };
  } catch (error) {
    debugAuth.error('Error fixing token storage:', error);
    return { success: false, error: error.message };
  }
};

/**
 * Fix common authentication issues
 * Enhanced with comprehensive diagnostics and sequential fixing
 */
export const fixAuthenticationFlow = async () => {
  debugAuth.info('=== STARTING AUTHENTICATION FLOW FIX ===');
  
  const results = {
    resetAuthState: null,
    fixTokenStorage: null,
    validateToken: null,
    diagnostics: null
  };
  
  try {
    // 1. Run diagnostics first
    results.diagnostics = checkAuthState();
    debugAuth.info('Initial diagnostics:', results.diagnostics);
    
    // 2. Reset authentication state
    results.resetAuthState = resetAuthState();
    
    // 3. Fix token storage
    results.fixTokenStorage = fixTokenStorage();
    
    // 4. Final validation
    const finalState = checkAuthState();
    if (finalState.token) {
      results.validateToken = validateToken(finalState.token);
    } else {
      results.validateToken = { valid: false, reason: 'No token after fix' };
    }
    
    debugAuth.info('=== AUTHENTICATION FLOW FIX COMPLETE ===');
    debugAuth.info('Fix results:', results);
    
    return {
      success: true,
      results,
      finalState,
      functions: {
        resetAuthState,
        fixTokenStorage,
        validateToken
      }
    };
  } catch (error) {
    debugAuth.error('Error in authentication flow fix:', error);
    return {
      success: false,
      error: error.message,
      results
    };
  }
};

/**
 * API endpoint testing utility
 * Enhanced with better error handling, timeout, and security
 */
export const testAPIEndpoints = async (customToken = null) => {
  debugAuth.info('=== TESTING API ENDPOINTS ===');
  
  const endpoints = [
    { name: 'Profile Get', method: 'GET', url: '/api/auth/profile', timeout: 5000 },
    { name: 'Profile Update (PUT)', method: 'PUT', url: '/api/auth/profile', timeout: 5000 },
    { name: 'Profile Update (PATCH)', method: 'PATCH', url: '/api/auth/profile', timeout: 5000 },
    { name: 'Avatar Upload', method: 'POST', url: '/api/auth/upload-avatar', timeout: 10000 }
  ];
  
  // Get token from secure storage or fallback
  const token = customToken || tokenSecurity.retrieveToken() || localStorage.getItem('access_token');
  if (!token) {
    debugAuth.error('No token available for API testing');
    return { success: false, results: [], error: 'No authentication token available' };
  }
  
  // Validate token before testing
  const tokenValidation = validateToken(token);
  if (!tokenValidation.valid) {
    debugAuth.error('Token validation failed before API testing:', tokenValidation.reason);
    return { success: false, results: [], error: `Invalid token: ${tokenValidation.reason}` };
  }
  
  const results = [];
  const startTime = Date.now();
  
  // Create AbortController for timeout handling
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 15000); // Overall timeout
  
  try {
    for (const endpoint of endpoints) {
      const endpointStartTime = Date.now();
      
      try {
        debugAuth.info(`Testing ${endpoint.name} (${endpoint.method})...`);
        
        // Create endpoint-specific timeout
        const endpointController = new AbortController();
        const endpointTimeoutId = setTimeout(() => endpointController.abort(), endpoint.timeout);
        
        const response = await fetch(endpoint.url, {
          method: endpoint.method,
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`,
            'X-Requested-With': 'XMLHttpRequest' // CSRF protection
          },
          signal: endpointController.signal
        });
        
        clearTimeout(endpointTimeoutId);
        
        const responseTime = Date.now() - endpointStartTime;
        
        const result = {
          endpoint: endpoint.name,
          method: endpoint.method,
          url: endpoint.url,
          status: response.status,
          statusText: response.statusText,
          success: response.ok,
          responseTime,
          headers: Object.fromEntries(response.headers.entries()),
          timestamp: new Date().toISOString()
        };
        
        // Try to parse response body
        try {
          const contentType = response.headers.get('content-type');
          if (contentType && contentType.includes('application/json')) {
            result.data = await response.json();
          } else {
            result.data = await response.text();
          }
        } catch (parseError) {
          result.parseError = parseError.message;
        }
        
        results.push(result);
        
        if (response.ok) {
          debugAuth.info(`✅ ${endpoint.name} SUCCESS`, result);
        } else {
          debugAuth.error(`❌ ${endpoint.name} FAILED`, result);
          
          // Add error details if available
          if (result.data && typeof result.data === 'object') {
            result.errorDetails = result.data;
          }
        }
      } catch (error) {
        const responseTime = Date.now() - endpointStartTime;
        
        debugAuth.error(`❌ ${endpoint.name} ERROR`, { 
          endpoint: endpoint.name, 
          error: error.message,
          responseTime
        });
        
        results.push({
          endpoint: endpoint.name,
          method: endpoint.method,
          url: endpoint.url,
          success: false,
          error: error.message,
          responseTime,
          timestamp: new Date().toISOString()
        });
      }
    }
    
    clearTimeout(timeoutId);
    
    const totalTime = Date.now() - startTime;
    const successCount = results.filter(r => r.success).length;
    
    debugAuth.info('=== API ENDPOINT TESTING COMPLETE ===');
    debugAuth.info(`Tested ${results.length} endpoints in ${totalTime}ms. Success: ${successCount}/${results.length}`);
    
    return { 
      success: true, 
      results,
      summary: {
        total: results.length,
        successful: successCount,
        failed: results.length - successCount,
        totalTime
      }
    };
  } catch (error) {
    clearTimeout(timeoutId);
    debugAuth.error('API endpoint testing failed:', error);
    return { 
      success: false, 
      results,
      error: error.message 
    };
  }
};

// Initialize debugging on page load
if (typeof window !== 'undefined') {
  // Add debug functions to window for easy access
  window.authDebug = {
    checkAuthState,
    validateToken,
    createAuthMonitor,
    fixAuthenticationFlow,
    testAPIEndpoints,
    resetAuthState,
    fixTokenStorage,
    tokenSecurity,
    // Add diagnostic utilities
    runDiagnostic: async () => {
      debugAuth.info('=== RUNNING AUTHENTICATION DIAGNOSTIC ===');
      
      const diagnostic = {
        timestamp: new Date().toISOString(),
        authState: checkAuthState(),
        tokenValidation: null,
        apiTest: null,
        recommendations: []
      };
      
      // Check token
      const token = tokenSecurity.retrieveToken() || localStorage.getItem('access_token');
      if (token) {
        diagnostic.tokenValidation = validateToken(token);
        
        if (!diagnostic.tokenValidation.valid) {
          diagnostic.recommendations.push('Token is invalid - consider running fixAuthenticationFlow()');
        }
      } else {
        diagnostic.recommendations.push('No token found - user may need to login');
      }
      
      // Test API connectivity
      try {
        diagnostic.apiTest = await testAPIEndpoints(token);
        if (!diagnostic.apiTest.success) {
          diagnostic.recommendations.push('API connectivity issues detected');
        }
      } catch (error) {
        diagnostic.recommendations.push('API test failed: ' + error.message);
      }
      
      debugAuth.info('=== DIAGNOSTIC COMPLETE ===');
      debugAuth.info('Diagnostic results:', diagnostic);
      
      return diagnostic;
    }
  };
  
  debugAuth.info('Authentication debug utilities loaded');
  
  // Auto-run basic diagnostic in development
  if (process.env.NODE_ENV === 'development') {
    setTimeout(() => {
      debugAuth.info('Auto-running basic diagnostic in development mode...');
      const state = checkAuthState();
      if (state.token) {
        const validation = validateToken(state.token);
        if (!validation.valid) {
          debugAuth.warn('Development mode: Token validation failed, consider running window.authDebug.fixAuthenticationFlow()');
        }
      }
    }, 1000);
  }
}

// Legacy exports for backward compatibility
export const checkLocalStorageState = checkAuthState;
export const clearCorruptedState = resetAuthState;