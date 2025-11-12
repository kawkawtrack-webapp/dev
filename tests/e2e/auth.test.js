import { test, expect } from '@playwright/test';

test.describe('Authentication Flow', () => {
  test.beforeEach(async ({ page }) => {
    // Navigate to login page
    await page.goto('/auth/login');
  });

  test('should display login form correctly', async ({ page }) => {
    // Check for main elements
    await expect(page.getByRole('heading', { name: 'Welcome back' })).toBeVisible();
    await expect(page.getByText('Sign in to your KawKaw Track account')).toBeVisible();
    
    // Check for Google Sign-In button
    await expect(page.getByRole('button', { name: /Sign in with Google/i })).toBeVisible();
    
    // Check for email/password form
    await expect(page.getByLabel(/Email Address/i)).toBeVisible();
    await expect(page.getByLabel(/Password/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /Sign in/i })).toBeVisible();
  });

  test('should show validation errors for empty form submission', async ({ page }) => {
    // Try to submit empty form
    await page.getByRole('button', { name: /Sign in/i }).click();
    
    // Check for validation messages
    await expect(page.getByText('Email is required')).toBeVisible();
    await expect(page.getByText('Password is required')).toBeVisible();
  });

  test('should show error for invalid email format', async ({ page }) => {
    // Enter invalid email
    await page.getByLabel(/Email Address/i).fill('invalid-email');
    await page.getByLabel(/Password/i).fill('password123');
    await page.getByRole('button', { name: /Sign in/i }).click();
    
    // Check for validation message
    await expect(page.getByText('Email is invalid')).toBeVisible();
  });

  test('should login with valid credentials', async ({ page }) => {
    // Enter valid credentials
    await page.getByLabel(/Email Address/i).fill('test@example.com');
    await page.getByLabel(/Password/i).fill('password123');
    await page.getByRole('button', { name: /Sign in/i }).click();
    
    // Check for successful login (adjust URL based on your routing)
    await expect(page).toHaveURL(/.*dashboard/);
  });

  test('should show error for invalid credentials', async ({ page }) => {
    // Enter invalid credentials
    await page.getByLabel(/Email Address/i).fill('wrong@example.com');
    await page.getByLabel(/Password/i).fill('wrongpassword');
    await page.getByRole('button', { name: /Sign in/i }).click();
    
    // Check for error message
    await expect(page.getByText(/Invalid email or password/i)).toBeVisible();
  });

  test('should toggle password visibility', async ({ page }) => {
    // Enter a password
    const passwordInput = page.getByLabel(/Password/i);
    await passwordInput.fill('password123');
    
    // Check initial type is password
    await expect(passwordInput).toHaveAttribute('type', 'password');
    
    // Click visibility toggle
    await page.getByRole('button', { name: /toggle password/i }).click();
    
    // Check type is now text
    await expect(passwordInput).toHaveAttribute('type', 'text');
  });

  test('should persist login state', async ({ page, context }) => {
    // Login with valid credentials
    await page.getByLabel(/Email Address/i).fill('test@example.com');
    await page.getByLabel(/Password/i).fill('password123');
    await page.getByRole('button', { name: /Sign in/i }).click();
    
    // Wait for login to complete
    await expect(page).toHaveURL(/.*dashboard/);
    
    // Open new page in same context
    const newPage = await context.newPage();
    await newPage.goto('/dashboard');
    
    // Should still be logged in
    await expect(newPage).not.toHaveURL(/.*login/);
  });
});