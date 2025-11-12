import { test, expect } from '@playwright/test';

test.describe('Google OAuth Authentication', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/auth/login');
  });

  test('should initialize Google Sign-In', async ({ page }) => {
    // Wait for Google Sign-In to initialize
    await page.waitForFunction(() => {
      return window.gapi && window.gapi.auth2;
    });

    // Check if the button is enabled
    const googleButton = page.getByRole('button', { name: /Sign in with Google/i });
    await expect(googleButton).toBeEnabled();
  });

  test('should handle Google Sign-In success', async ({ page }) => {
    // Mock successful Google Sign-In
    await page.route('**/auth/google', async (route) => {
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          access_token: 'mock-token',
          user: {
            email: 'test@gmail.com',
            name: 'Test User'
          }
        })
      });
    });

    // Click Google Sign-In button
    await page.getByRole('button', { name: /Sign in with Google/i }).click();

    // Check for success message
    await expect(page.getByText(/Successfully signed in with Google/i)).toBeVisible();
    
    // Should redirect to dashboard
    await expect(page).toHaveURL(/.*dashboard/);
  });

  test('should handle Google Sign-In error', async ({ page }) => {
    // Mock Google Sign-In error
    await page.route('**/auth/google', async (route) => {
      await route.fulfill({
        status: 400,
        contentType: 'application/json',
        body: JSON.stringify({
          success: false,
          error: 'Google authentication failed'
        })
      });
    });

    // Click Google Sign-In button
    await page.getByRole('button', { name: /Sign in with Google/i }).click();

    // Check for error message
    await expect(page.getByText(/Google authentication failed/i)).toBeVisible();
  });

  test('should handle network error during Google Sign-In', async ({ page }) => {
    // Mock network error
    await page.route('**/auth/google', async (route) => {
      await route.abort('failed');
    });

    // Click Google Sign-In button
    await page.getByRole('button', { name: /Sign in with Google/i }).click();

    // Check for error message
    await expect(page.getByText(/Unable to connect to the server/i)).toBeVisible();
  });

  test('should maintain session after Google Sign-In', async ({ page, context }) => {
    // Mock successful Google Sign-In
    await page.route('**/auth/google', async (route) => {
      await route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          access_token: 'mock-token',
          user: {
            email: 'test@gmail.com',
            name: 'Test User'
          }
        })
      });
    });

    // Sign in with Google
    await page.getByRole('button', { name: /Sign in with Google/i }).click();
    await expect(page).toHaveURL(/.*dashboard/);

    // Open new page
    const newPage = await context.newPage();
    await newPage.goto('/dashboard');

    // Should still be logged in
    await expect(newPage).not.toHaveURL(/.*login/);
  });
});