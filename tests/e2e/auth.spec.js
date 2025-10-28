const { test, expect } = require('@playwright/test');

test.describe('Authentication Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('should display login page', async ({ page }) => {
    await expect(page).toHaveTitle(/KawKaw Track/);
    await expect(page.locator('text=Login')).toBeVisible();
  });

  test('should login with valid credentials', async ({ page }) => {
    // Click login button to open modal
    await page.click('button:has-text("Login")');
    
    // Wait for modal to appear
    await expect(page.locator('input[name="email"]')).toBeVisible();
    
    // Fill login form
    await page.fill('input[name="email"]', 'demo@kkt.com');
    await page.fill('input[name="password"]', 'demo123');
    
    // Submit form
    await page.click('button[type="submit"]');
    
    // Wait for redirect to dashboard
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.locator('text=Dashboard')).toBeVisible();
  });

  test('should show error with invalid credentials', async ({ page }) => {
    // Click login button to open modal
    await page.click('button:has-text("Login")');
    
    // Wait for modal to appear
    await expect(page.locator('input[name="email"]')).toBeVisible();
    
    // Fill login form with invalid credentials
    await page.fill('input[name="email"]', 'invalid@example.com');
    await page.fill('input[name="password"]', 'wrongpassword');
    
    // Submit form
    await page.click('button[type="submit"]');
    
    // Should show error message
    await expect(page.locator('text=Invalid credentials')).toBeVisible();
  });

  test('should logout successfully', async ({ page }) => {
    // Login first
    await page.click('button:has-text("Login")');
    await page.fill('input[name="email"]', 'demo@kkt.com');
    await page.fill('input[name="password"]', 'demo123');
    await page.click('button[type="submit"]');
    
    // Wait for dashboard
    await expect(page).toHaveURL(/.*dashboard/);
    
    // Logout
    await page.click('button:has-text("Logout")');
    
    // Should redirect to home page
    await expect(page).toHaveURL('/');
    await expect(page.locator('text=Login')).toBeVisible();
  });

  test('should register new user', async ({ page }) => {
    // Click register/signup button
    await page.click('button:has-text("Sign Up")');
    
    // Wait for register modal
    await expect(page.locator('input[name="email"]')).toBeVisible();
    
    // Fill registration form
    const timestamp = Date.now();
    await page.fill('input[name="email"]', `test${timestamp}@example.com`);
    await page.fill('input[name="password"]', 'testpassword123');
    await page.fill('input[name="full_name"]', 'Test User');
    
    // Submit form
    await page.click('button[type="submit"]');
    
    // Should redirect to dashboard after successful registration
    await expect(page).toHaveURL(/.*dashboard/);
  });
});