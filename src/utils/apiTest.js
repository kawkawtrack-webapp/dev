/**
 * API Endpoint Testing Utility
 * Provides functions to test and verify all API endpoints are working correctly
 */

// API base URL
const API_BASE_URL = import.meta.env.VITE_API_URL || '';

/**
 * Test API endpoint connectivity
 * @param {string} endpoint - API endpoint to test
 * @param {Object} options - Test options (method, headers, body, etc.)
 * @returns {Promise<Object>} - Test results
 */
export const testApiEndpoint = async (endpoint, options = {}) => {
  const {
    method = 'GET',
    headers = {},
    body = null,
    timeout = 10000
  } = options;

  const url = `${API_BASE_URL}${endpoint}`;
  console.log(`🧪 Testing API endpoint: ${method} ${url}`);

  const controller = new AbortController();
  const timeoutId = setTimeout(() => {
    controller.abort();
  }, timeout);

  try {
    const response = await fetch(url, {
      method,
      headers: {
        'Content-Type': 'application/json',
        ...headers
      },
      body,
      signal: controller.signal
    });

    clearTimeout(timeoutId);

    const responseTime = Date.now() - startTime;
    const data = await response.json();

    return {
      endpoint,
      method,
      status: response.status,
      statusText: response.statusText,
      responseTime,
      success: response.ok,
      data,
      headers: Object.fromEntries(response.headers.entries())
    };
  } catch (error) {
    clearTimeout(timeoutId);
    
    return {
      endpoint,
      method,
      status: 'ERROR',
      statusText: error.message,
      responseTime: Date.now() - startTime,
      success: false,
      error: error.message,
      data: null
    };
  }
};

/**
 * Test authentication endpoints
 * @returns {Promise<Object>} - Authentication test results
 */
export const testAuthEndpoints = async () => {
  console.log('🔐 Testing authentication endpoints...');
  
  const results = {
    login: null,
    profile: null,
    register: null,
    logout: null
  };

  // Test login endpoint
  try {
    results.login = await testApiEndpoint('/api/auth/token', {
      method: 'POST',
      body: new URLSearchParams({
        username: 'test@example.com',
        password: 'testpassword'
      }).toString(),
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    });
  } catch (error) {
    console.error('Login endpoint test failed:', error);
    results.login = { success: false, error: error.message };
  }

  // Test profile endpoint (requires auth)
  const token = localStorage.getItem('access_token');
  if (token) {
    try {
      results.profile = await testApiEndpoint('/api/auth/profile', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
    } catch (error) {
      console.error('Profile endpoint test failed:', error);
      results.profile = { success: false, error: error.message };
    }
  } else {
    results.profile = { success: false, error: 'No auth token available' };
  }

  return results;
};

/**
 * Test food/meal scanner endpoints
 * @returns {Promise<Object>} - Food scanner test results
 */
export const testFoodEndpoints = async () => {
  console.log('🍽 Testing food scanner endpoints...');
  
  const results = {
    scanMeal: null,
    mealTimes: null,
    saveMeal: null
  };

  const token = localStorage.getItem('access_token');
  if (!token) {
    return {
      ...results,
      scanMeal: { success: false, error: 'No auth token available' },
      mealTimes: { success: false, error: 'No auth token available' },
      saveMeal: { success: false, error: 'No auth token available' }
    };
  }

  // Test meal scanner endpoint
  try {
    // Create a test image blob
    const testImage = new Blob(['test'], { type: 'image/jpeg' });
    const formData = new FormData();
    formData.append('image', testImage);
    formData.append('timestamp', new Date().toISOString());
    formData.append('user_id', '123');
    formData.append('notes', 'API test');

    results.scanMeal = await testApiEndpoint('/api/food/scan-meal', {
      method: 'POST',
      body: formData,
      headers: {
        'Authorization': `Bearer ${token}`
      },
      timeout: 30000 // Longer timeout for image processing
    });
  } catch (error) {
    console.error('Meal scanner endpoint test failed:', error);
    results.scanMeal = { success: false, error: error.message };
  }

  // Test meal times endpoint
  try {
    results.mealTimes = await testApiEndpoint('/api/food/meal-times', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
  } catch (error) {
    console.error('Meal times endpoint test failed:', error);
    results.mealTimes = { success: false, error: error.message };
  }

  return results;
};

/**
 * Test hydration endpoints
 * @returns {Promise<Object>} - Hydration test results
 */
export const testHydrationEndpoints = async () => {
  console.log('💧 Testing hydration endpoints...');
  
  const results = {
    waterIntake: null,
    hydrationStats: null
  };

  const token = localStorage.getItem('access_token');
  if (!token) {
    return {
      ...results,
      waterIntake: { success: false, error: 'No auth token available' },
      hydrationStats: { success: false, error: 'No auth token available' }
    };
  }

  // Test water intake endpoints
  try {
    results.waterIntake = await testApiEndpoint('/api/hydration/water-intake', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
  } catch (error) {
    console.error('Water intake endpoint test failed:', error);
    results.waterIntake = { success: false, error: error.message };
  }

  // Test hydration stats endpoint
  try {
    results.hydrationStats = await testApiEndpoint('/api/hydration/stats', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
  } catch (error) {
    console.error('Hydration stats endpoint test failed:', error);
    results.hydrationStats = { success: false, error: error.message };
  }

  return results;
};

/**
 * Test emotion/mood endpoints
 * @returns {Promise<Object>} - Emotion test results
 */
export const testEmotionEndpoints = async () => {
  console.log('😊 Testing emotion/mood endpoints...');
  
  const results = {
    moodTracking: null,
    emotionDetection: null
  };

  const token = localStorage.getItem('access_token');
  if (!token) {
    return {
      ...results,
      moodTracking: { success: false, error: 'No auth token available' },
      emotionDetection: { success: false, error: 'No auth token available' }
    };
  }

  // Test mood tracking endpoint
  try {
    results.moodTracking = await testApiEndpoint('/api/emotion/mood', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        mood: 'happy',
        notes: 'API test',
        timestamp: new Date().toISOString()
      })
    });
  } catch (error) {
    console.error('Mood tracking endpoint test failed:', error);
    results.moodTracking = { success: false, error: error.message };
  }

  // Test emotion detection endpoint
  try {
    // Create test image for emotion detection
    const testImage = new Blob(['test'], { type: 'image/jpeg' });
    const formData = new FormData();
    formData.append('image', testImage);
    formData.append('timestamp', new Date().toISOString());

    results.emotionDetection = await testApiEndpoint('/api/emotion/detect-emotion', {
      method: 'POST',
      body: formData,
      headers: {
        'Authorization': `Bearer ${token}`
      },
      timeout: 30000
    });
  } catch (error) {
    console.error('Emotion detection endpoint test failed:', error);
    results.emotionDetection = { success: false, error: error.message };
  }

  return results;
};

/**
 * Run comprehensive API tests
 * @returns {Promise<Object>} - All test results
 */
export const runComprehensiveTests = async () => {
  console.log('🧪 Starting comprehensive API endpoint tests...');
  
  const startTime = Date.now();
  
  const results = {
    timestamp: new Date().toISOString(),
    environment: {
      apiUrl: API_BASE_URL,
      hasToken: Boolean(localStorage.getItem('access_token'))
    },
    auth: await testAuthEndpoints(),
    food: await testFoodEndpoints(),
    hydration: await testHydrationEndpoints(),
    emotion: await testEmotionEndpoints()
  };

  const endTime = Date.now();
  const totalTestTime = endTime - startTime;

  // Calculate overall success rate
  const allTests = [
    results.auth.login,
    results.auth.profile,
    results.food.scanMeal,
    results.food.mealTimes,
    results.hydration.waterIntake,
    results.hydration.hydrationStats,
    results.emotion.moodTracking,
    results.emotion.emotionDetection
  ];

  const successfulTests = allTests.filter(test => test && test.success);
  const totalTests = allTests.filter(test => test);

  results.summary = {
    totalTests: totalTests.length,
    successfulTests: successfulTests.length,
    failedTests: totalTests.length - successfulTests.length,
    successRate: totalTests.length > 0 ? Math.round((successfulTests.length / totalTests.length) * 100) : 0,
    totalTestTime,
    overallStatus: successfulTests.length === totalTests.length ? 'PASS' : 'FAIL'
  };

  console.log(`📊 API Tests Complete: ${results.summary.successfulTests}/${results.summary.totalTests} passed (${results.summary.successRate}%)`);
  
  return results;
};

/**
 * Test CORS configuration
 * @returns {Promise<Object>} - CORS test results
 */
export const testCorsConfiguration = async () => {
  console.log('🌐 Testing CORS configuration...');
  
  try {
    // Test preflight request
    const preflightResponse = await fetch(`${API_BASE_URL}/api/auth/token`, {
      method: 'OPTIONS',
      headers: {
        'Origin': window.location.origin,
        'Access-Control-Request-Method': 'POST',
        'Access-Control-Request-Headers': 'Content-Type'
      }
    });

    // Test actual request
    const testResponse = await fetch(`${API_BASE_URL}/api/auth/token`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Origin': window.location.origin
      },
      body: JSON.stringify({ test: 'cors' })
    });

    return {
      preflight: {
        status: preflightResponse.status,
        statusText: preflightResponse.statusText,
        headers: {
          'access-control-allow-origin': preflightResponse.headers.get('access-control-allow-origin'),
          'access-control-allow-methods': preflightResponse.headers.get('access-control-allow-methods'),
          'access-control-allow-headers': preflightResponse.headers.get('access-control-allow-headers')
        }
      },
      actual: {
        status: testResponse.status,
        statusText: testResponse.statusText,
        headers: {
          'access-control-allow-origin': testResponse.headers.get('access-control-allow-origin'),
          'access-control-allow-credentials': testResponse.headers.get('access-control-allow-credentials')
        }
      }
    };
  } catch (error) {
    return {
      preflight: { success: false, error: error.message },
      actual: { success: false, error: error.message }
    };
  }
};

// Export all test functions
export default {
  testApiEndpoint,
  testAuthEndpoints,
  testFoodEndpoints,
  testHydrationEndpoints,
  testEmotionEndpoints,
  runComprehensiveTests,
  testCorsConfiguration
};