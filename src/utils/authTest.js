/**
 * Authentication System Test
 * Simple test to verify the refactored authentication system works correctly
 */

import { checkAuthState, validateToken, tokenSecurity } from './authDebug';

// Test authentication system
export const testAuthenticationSystem = () => {
  console.log('🧪 Testing Authentication System...');
  
  const results = {
    tokenSecurity: null,
    authState: null,
    tokenValidation: null,
    overall: 'pending'
  };
  
  try {
    // Test 1: Token Security
    console.log('📋 Test 1: Token Security Utilities');
    const testToken = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNjA0NTY3ODkwLCJleHAiOjE2MDQ1Njc4ODkwfQ';
    
    // Test token storage
    tokenSecurity.storeToken(testToken);
    const retrievedToken = tokenSecurity.retrieveToken();
    
    results.tokenSecurity = {
      stored: Boolean(retrievedToken),
      retrieved: retrievedToken === testToken,
      cleared: false
    };
    
    // Clear test token
    tokenSecurity.clearTokenData();
    const clearedToken = tokenSecurity.retrieveToken();
    results.tokenSecurity.cleared = !clearedToken;
    
    console.log('✅ Token Security Test:', results.tokenSecurity);
    
    // Test 2: Auth State Check
    console.log('📋 Test 2: Authentication State Check');
    results.authState = checkAuthState();
    console.log('✅ Auth State Check:', results.authState);
    
    // Test 3: Token Validation
    console.log('📋 Test 3: Token Validation');
    results.tokenValidation = validateToken(testToken);
    console.log('✅ Token Validation:', results.tokenValidation);
    
    // Overall result
    results.overall = results.tokenSecurity.stored && 
                    results.tokenSecurity.retrieved && 
                    results.tokenSecurity.cleared &&
                    results.authState &&
                    results.tokenValidation.valid ? 'passed' : 'failed';
    
    console.log('🎯 Authentication System Test Results:', results);
    
    return results;
  } catch (error) {
    console.error('❌ Authentication System Test Error:', error);
    results.overall = 'error';
    results.error = error.message;
    return results;
  }
};

// Auto-run test in development
if (process.env.NODE_ENV === 'development') {
  // Wait a moment for auth system to initialize
  setTimeout(() => {
    console.log('🚀 Running Authentication System Test...');
    testAuthenticationSystem();
  }, 2000);
}

export default testAuthenticationSystem;