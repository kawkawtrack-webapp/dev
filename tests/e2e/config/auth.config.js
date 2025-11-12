/**
 * Test configuration for authentication
 */
export const AUTH_CONFIG = {
  // Test Users
  users: {
    standard: {
      email: 'test@example.com',
      password: 'password123',
      name: 'Test User',
      role: 'user'
    },
    premium: {
      email: 'premium@example.com',
      password: 'premium123',
      name: 'Premium User',
      role: 'premium'
    },
    admin: {
      email: 'admin@example.com',
      password: 'admin123',
      name: 'Admin User',
      role: 'admin'
    }
  },

  // OAuth Users
  oauth: {
    google: {
      email: 'test@gmail.com',
      name: 'Google Test User',
      picture: 'https://example.com/photo.jpg',
      provider: 'google'
    }
  },

  // API Endpoints
  endpoints: {
    login: '/auth/token',
    google: '/auth/google',
    profile: '/auth/profile',
    logout: '/auth/logout'
  },

  // Test Timeouts
  timeouts: {
    login: 10000,
    oauth: 15000,
    animation: 1000
  },

  // Error Messages
  errors: {
    invalidEmail: 'Email is invalid',
    requiredEmail: 'Email is required',
    requiredPassword: 'Password is required',
    invalidCredentials: 'Invalid email or password',
    networkError: 'Unable to connect to the server',
    googleError: 'Google authentication failed'
  }
};