import { test as base } from '@playwright/test';
import { AUTH_CONFIG } from '../config/auth.config';

// Extend base test with auth fixtures
export const test = base.extend({
  // Authenticated user fixture
  authenticatedUser: async ({ page }, use) => {
    // Login before tests
    await page.goto('/login');
    await page.fill('[data-testid="email"]', AUTH_CONFIG.users.standard.email);
    await page.fill('[data-testid="password"]', AUTH_CONFIG.users.standard.password);
    await page.click('[data-testid="login-button"]');
    await page.waitForURL('/dashboard');

    // Make the authenticated page available to the test
    await use(page);

    // Cleanup - logout after tests
    await page.goto('/logout');
  },

  // Premium user fixture
  premiumUser: async ({ page }, use) => {
    await page.goto('/login');
    await page.fill('[data-testid="email"]', AUTH_CONFIG.users.premium.email);
    await page.fill('[data-testid="password"]', AUTH_CONFIG.users.premium.password);
    await page.click('[data-testid="login-button"]');
    await page.waitForURL('/dashboard');
    await use(page);
    await page.goto('/logout');
  },

  // Admin user fixture
  adminUser: async ({ page }, use) => {
    await page.goto('/login');
    await page.fill('[data-testid="email"]', AUTH_CONFIG.users.admin.email);
    await page.fill('[data-testid="password"]', AUTH_CONFIG.users.admin.password);
    await page.click('[data-testid="login-button"]');
    await page.waitForURL('/admin/dashboard');
    await use(page);
    await page.goto('/logout');
  },

  // Mock Google OAuth fixture
  mockGoogleAuth: async ({ page }, use) => {
    // Mock Google OAuth responses
    await page.route('**/oauth2/v2/auth**', async route => {
      await route.fulfill({
        status: 200,
        body: JSON.stringify({
          access_token: 'mock_access_token',
          id_token: 'mock_id_token',
          expires_in: 3600,
          token_type: 'Bearer',
          scope: 'openid profile email'
        })
      });
    });

    await use(page);
  }
});