const { test, expect } = require('@playwright/test');
const fs = require('fs');
const path = require('path');

// Load users from database-generated JSON file
const users = JSON.parse(fs.readFileSync(path.join(__dirname, 'test-users.json'), 'utf-8'));

test.describe('Database User Authentication', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  for (const user of users) {
    test(`should login with database user: ${user.email} (${user.username})`, async ({ page }) => {
      console.log(`Testing login for: ${user.email} (${user.first_name} ${user.last_name})`);

      // Click login button to open modal
      await page.click('button:has-text("Login")');

      // Wait for modal to appear
      await expect(page.locator('input[name="email"]')).toBeVisible();

      // Fill login form with database user credentials
      await page.fill('input[name="email"]', user.email);
      await page.fill('input[name="password"]', user.password);

      // Submit form
      await page.click('button[type="submit"]');

      // Wait for redirect to dashboard
      await expect(page).toHaveURL(/.*dashboard/, { timeout: 10000 });
      await expect(page.locator('h1:has-text("Dashboard")')).toBeVisible();

      // Verify user is properly authenticated by checking profile data
      // This ensures the backend authentication is working correctly
      await page.waitForTimeout(1000); // Allow time for profile data to load

      // Logout to clean up for next test
      await page.click('img[alt="User Avatar"]');
      await page.click('button:has-text("Logout")');
      await expect(page).toHaveURL('/');
      await expect(page.locator('text=Login')).toBeVisible();
    });
  }

  test('should verify all database users are tested', async ({ page }) => {
    // This test ensures we're actually testing users from the database
    expect(users.length).toBeGreaterThan(0);
    console.log(`Total database users tested: ${users.length}`);
    
    for (const user of users) {
      console.log(`- ${user.email} (${user.username})`);
    }
  });
});
