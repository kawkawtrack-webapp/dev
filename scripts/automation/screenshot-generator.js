/**
 * Screenshot Generator Script using Playwright
 * Generates screenshots of different pages and components for documentation
 */

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

async function generateScreenshots() {
  console.log('🚀 Starting screenshot generation...');
  
  // Create screenshots directory
  const screenshotsDir = path.join(__dirname, '../../screenshots');
  if (!fs.existsSync(screenshotsDir)) {
    fs.mkdirSync(screenshotsDir, { recursive: true });
  }

  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 }
  });
  const page = await context.newPage();

  try {
    // Screenshot 1: Landing Page
    console.log('📸 Capturing landing page...');
    await page.goto('http://localhost:3000');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'landing-page.png'),
      fullPage: true
    });

    // Screenshot 2: Login Modal
    console.log('📸 Capturing login modal...');
    await page.click('button:has-text("Login")');
    await page.waitForSelector('input[name="email"]', { state: 'visible' });
    await page.screenshot({
      path: path.join(screenshotsDir, 'login-modal.png')
    });

    // Login for authenticated screenshots
    await page.fill('input[name="email"]', 'demo@kkt.com');
    await page.fill('input[name="password"]', 'demo123');
    await page.click('button[type="submit"]');
    await page.waitForURL('**/dashboard');

    // Screenshot 3: Dashboard
    console.log('📸 Capturing dashboard...');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'dashboard.png'),
      fullPage: true
    });

    // Screenshot 4: Meal Scanner
    console.log('📸 Capturing meal scanner...');
    await page.click('text=Meal Scanner');
    await page.waitForURL('**/meal-scanner');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'meal-scanner.png'),
      fullPage: true
    });

    // Screenshot 5: Joy Mood Tracker
    console.log('📸 Capturing mood tracker...');
    await page.click('text=Joy Mood');
    await page.waitForURL('**/joy-mood');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'mood-tracker.png'),
      fullPage: true
    });

    // Screenshot 6: Profile Page
    console.log('📸 Capturing profile page...');
    await page.click('text=Profile');
    await page.waitForURL('**/profile');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'profile-page.png'),
      fullPage: true
    });

    // Screenshot 7: Mobile View
    console.log('📸 Capturing mobile view...');
    await page.setViewportSize({ width: 375, height: 667 });
    await page.goto('http://localhost:3000/dashboard');
    await page.waitForLoadState('networkidle');
    await page.screenshot({
      path: path.join(screenshotsDir, 'mobile-dashboard.png'),
      fullPage: true
    });

    // Screenshot 8: AI Buddy Chat (if available)
    console.log('📸 Capturing AI buddy chat...');
    const aiBuddyButton = page.locator('[data-testid="ai-buddy-button"], button:has-text("AI Buddy")');
    if (await aiBuddyButton.isVisible()) {
      await aiBuddyButton.click();
      await page.waitForSelector('text=AI Buddy', { state: 'visible' });
      await page.screenshot({
        path: path.join(screenshotsDir, 'ai-buddy-chat.png')
      });
    }

    console.log('✅ Screenshot generation completed!');
    console.log(`📁 Screenshots saved to: ${screenshotsDir}`);

  } catch (error) {
    console.error('❌ Error generating screenshots:', error);
  } finally {
    await browser.close();
  }
}

// Run the script
if (require.main === module) {
  generateScreenshots().catch(console.error);
}

module.exports = { generateScreenshots };