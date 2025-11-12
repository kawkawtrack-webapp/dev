/**
 * Authentication test helpers
 */

// Test user credentials
export const TEST_USER = {
  email: 'test@example.com',
  password: 'password123',
  name: 'Test User'
};

// Google test user
export const GOOGLE_TEST_USER = {
  email: 'test@gmail.com',
  name: 'Google Test User'
};

/**
 * Helper to perform login
 */
export async function loginUser(page) {
  await page.goto('/auth/login');
  await page.getByLabel(/Email Address/i).fill(TEST_USER.email);
  await page.getByLabel(/Password/i).fill(TEST_USER.password);
  await page.getByRole('button', { name: /Sign in/i }).click();
  await page.waitForURL(/.*dashboard/);
}

/**
 * Helper to perform Google login
 */
export async function loginWithGoogle(page) {
  // Mock Google Sign-In success
  await page.route('**/auth/google', async (route) => {
    await route.fulfill({
      status: 200,
      contentType: 'application/json',
      body: JSON.stringify({
        success: true,
        access_token: 'mock-google-token',
        user: GOOGLE_TEST_USER
      })
    });
  });

  await page.goto('/auth/login');
  await page.getByRole('button', { name: /Sign in with Google/i }).click();
  await page.waitForURL(/.*dashboard/);
}

/**
 * Helper to check if user is logged in
 */
export async function isLoggedIn(page) {
  try {
    await page.waitForURL(/.*dashboard/, { timeout: 2000 });
    return true;
  } catch {
    return false;
  }
}

/**
 * Helper to logout user
 */
export async function logoutUser(page) {
  await page.goto('/auth/logout');
  await page.waitForURL(/.*login/);
}