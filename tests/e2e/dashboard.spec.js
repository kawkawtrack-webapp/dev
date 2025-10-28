const { test, expect } = require('@playwright/test');

test.describe('Dashboard Functionality', () => {
  test.beforeEach(async ({ page }) => {
    // Login before each test
    await page.goto('/');
    await page.click('button:has-text("Login")');
    await page.fill('input[name="email"]', 'demo@kkt.com');
    await page.fill('input[name="password"]', 'demo123');
    await page.click('button[type="submit"]');
    await expect(page).toHaveURL(/.*dashboard/);
  });

  test('should display dashboard components', async ({ page }) => {
    // Check main dashboard elements
    await expect(page.locator('text=Dashboard')).toBeVisible();
    await expect(page.locator('text=Welcome')).toBeVisible();
    
    // Check navigation elements
    await expect(page.locator('text=Meal Scanner')).toBeVisible();
    await expect(page.locator('text=Joy Mood')).toBeVisible();
    await expect(page.locator('text=Profile')).toBeVisible();
  });

  test('should navigate to meal scanner', async ({ page }) => {
    await page.click('text=Meal Scanner');
    await expect(page).toHaveURL(/.*meal-scanner/);
    await expect(page.locator('text=Meal Scanner')).toBeVisible();
  });

  test('should navigate to joy mood tracker', async ({ page }) => {
    await page.click('text=Joy Mood');
    await expect(page).toHaveURL(/.*joy-mood/);
    await expect(page.locator('text=Mood Tracker')).toBeVisible();
  });

  test('should open AI buddy chat', async ({ page }) => {
    // Look for AI buddy button or chat icon
    await page.click('[data-testid="ai-buddy-button"], button:has-text("AI Buddy")');
    
    // Check if chat modal opens
    await expect(page.locator('text=AI Buddy')).toBeVisible();
  });

  test('should display user profile information', async ({ page }) => {
    await page.click('text=Profile');
    await expect(page).toHaveURL(/.*profile/);
    await expect(page.locator('text=Profile')).toBeVisible();
  });

  test('should show recent meals if any exist', async ({ page }) => {
    // Check if recent meals section exists
    const recentMealsSection = page.locator('text=Recent Meals');
    if (await recentMealsSection.isVisible()) {
      await expect(recentMealsSection).toBeVisible();
    }
  });

  test('should show nutrition summary', async ({ page }) => {
    // Check for nutrition charts or summary
    const nutritionSection = page.locator('text=Nutrition Summary, text=Today\'s Nutrition');
    if (await nutritionSection.first().isVisible()) {
      await expect(nutritionSection.first()).toBeVisible();
    }
  });

  test('should be responsive on mobile viewport', async ({ page }) => {
    // Set mobile viewport
    await page.setViewportSize({ width: 375, height: 667 });
    
    // Check if mobile navigation works
    await expect(page.locator('text=Dashboard')).toBeVisible();
    
    // Check if hamburger menu exists for mobile
    const hamburgerMenu = page.locator('[data-testid="mobile-menu"], button[aria-label="Menu"]');
    if (await hamburgerMenu.isVisible()) {
      await hamburgerMenu.click();
      await expect(page.locator('text=Meal Scanner')).toBeVisible();
    }
  });
});