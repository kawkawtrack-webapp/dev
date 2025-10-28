/**
 * User Flow Automation Script using Playwright
 * Automates complete user journeys for testing and demonstration
 */

const { chromium } = require('playwright');

class UserFlowAutomation {
  constructor() {
    this.browser = null;
    this.context = null;
    this.page = null;
  }

  async initialize() {
    console.log('🚀 Initializing browser...');
    this.browser = await chromium.launch({ 
      headless: false, // Set to true for headless mode
      slowMo: 1000 // Slow down actions for better visibility
    });
    
    this.context = await this.browser.newContext({
      viewport: { width: 1280, height: 720 }
    });
    
    this.page = await this.context.newPage();
    
    // Enable request/response logging
    this.page.on('request', request => {
      console.log(`📤 ${request.method()} ${request.url()}`);
    });
    
    this.page.on('response', response => {
      if (!response.ok()) {
        console.log(`❌ ${response.status()} ${response.url()}`);
      }
    });
  }

  async cleanup() {
    if (this.browser) {
      await this.browser.close();
    }
  }

  async completeUserRegistrationFlow() {
    console.log('👤 Starting user registration flow...');
    
    try {
      // Navigate to app
      await this.page.goto('http://localhost:3000');
      await this.page.waitForLoadState('networkidle');
      
      // Click register/signup button
      const registerButton = this.page.locator('button:has-text("Register"), button:has-text("Sign Up"), a:has-text("Register")');
      if (await registerButton.isVisible()) {
        await registerButton.click();
      } else {
        // If no direct register button, try login modal first
        await this.page.click('button:has-text("Login")');
        await this.page.waitForSelector('input[name="email"]');
        const switchToRegister = this.page.locator('text=Register, text=Sign Up, text=Create Account');
        if (await switchToRegister.isVisible()) {
          await switchToRegister.click();
        }
      }
      
      // Fill registration form
      await this.page.fill('input[name="email"], input[type="email"]', 'newuser@example.com');
      await this.page.fill('input[name="password"], input[type="password"]', 'SecurePass123!');
      
      // Fill additional fields if they exist
      const nameField = this.page.locator('input[name="name"], input[name="fullName"]');
      if (await nameField.isVisible()) {
        await nameField.fill('John Doe');
      }
      
      const confirmPasswordField = this.page.locator('input[name="confirmPassword"], input[name="password_confirm"]');
      if (await confirmPasswordField.isVisible()) {
        await confirmPasswordField.fill('SecurePass123!');
      }
      
      // Submit registration
      await this.page.click('button[type="submit"], button:has-text("Register"), button:has-text("Sign Up")');
      
      // Wait for success or dashboard redirect
      await this.page.waitForTimeout(2000);
      console.log('✅ Registration flow completed');
      
    } catch (error) {
      console.error('❌ Registration flow failed:', error);
    }
  }

  async completeLoginFlow() {
    console.log('🔐 Starting login flow...');
    
    try {
      await this.page.goto('http://localhost:3000');
      await this.page.waitForLoadState('networkidle');
      
      // Click login button
      await this.page.click('button:has-text("Login")');
      await this.page.waitForSelector('input[name="email"]', { state: 'visible' });
      
      // Fill login form
      await this.page.fill('input[name="email"]', 'demo@kkt.com');
      await this.page.fill('input[name="password"]', 'demo123');
      
      // Submit login
      await this.page.click('button[type="submit"]');
      
      // Wait for dashboard
      await this.page.waitForURL('**/dashboard', { timeout: 10000 });
      console.log('✅ Login flow completed');
      
    } catch (error) {
      console.error('❌ Login flow failed:', error);
    }
  }

  async completeMealTrackingFlow() {
    console.log('🍽️ Starting meal tracking flow...');
    
    try {
      // Navigate to meal scanner
      await this.page.click('text=Meal Scanner, [data-testid="meal-scanner"]');
      await this.page.waitForURL('**/meal-scanner');
      
      // Simulate meal scanning (if camera/upload is available)
      const uploadButton = this.page.locator('input[type="file"], button:has-text("Upload")');
      if (await uploadButton.isVisible()) {
        // For demo purposes, we'll just click and simulate
        console.log('📷 Simulating meal photo upload...');
        await uploadButton.click();
        await this.page.waitForTimeout(2000);
      }
      
      // Fill meal details manually if form is available
      const mealNameField = this.page.locator('input[name="mealName"], input[placeholder*="meal"]');
      if (await mealNameField.isVisible()) {
        await mealNameField.fill('Grilled Chicken Salad');
      }
      
      const caloriesField = this.page.locator('input[name="calories"], input[placeholder*="calorie"]');
      if (await caloriesField.isVisible()) {
        await caloriesField.fill('350');
      }
      
      // Submit meal
      const submitButton = this.page.locator('button[type="submit"], button:has-text("Save"), button:has-text("Track")');
      if (await submitButton.isVisible()) {
        await submitButton.click();
        await this.page.waitForTimeout(2000);
      }
      
      console.log('✅ Meal tracking flow completed');
      
    } catch (error) {
      console.error('❌ Meal tracking flow failed:', error);
    }
  }

  async completeMoodTrackingFlow() {
    console.log('😊 Starting mood tracking flow...');
    
    try {
      // Navigate to mood tracker
      await this.page.click('text=Joy Mood, text=Mood, [data-testid="mood-tracker"]');
      await this.page.waitForURL('**/joy-mood');
      
      // Select mood (look for emoji buttons or rating)
      const moodButtons = this.page.locator('button[data-mood], .mood-button, button:has-text("😊"), button:has-text("😃")');
      if (await moodButtons.first().isVisible()) {
        await moodButtons.first().click();
      }
      
      // Add mood note if available
      const noteField = this.page.locator('textarea[name="note"], textarea[placeholder*="note"]');
      if (await noteField.isVisible()) {
        await noteField.fill('Feeling great after a healthy meal!');
      }
      
      // Submit mood
      const submitButton = this.page.locator('button[type="submit"], button:has-text("Save"), button:has-text("Track")');
      if (await submitButton.isVisible()) {
        await submitButton.click();
        await this.page.waitForTimeout(2000);
      }
      
      console.log('✅ Mood tracking flow completed');
      
    } catch (error) {
      console.error('❌ Mood tracking flow failed:', error);
    }
  }

  async completeAIBuddyInteraction() {
    console.log('🤖 Starting AI buddy interaction...');
    
    try {
      // Look for AI buddy button/chat
      const aiBuddyButton = this.page.locator('[data-testid="ai-buddy"], button:has-text("AI Buddy"), button:has-text("Chat")');
      
      if (await aiBuddyButton.isVisible()) {
        await aiBuddyButton.click();
        
        // Wait for chat interface
        await this.page.waitForSelector('input[placeholder*="message"], textarea[placeholder*="message"]', { timeout: 5000 });
        
        // Send a message
        const messageInput = this.page.locator('input[placeholder*="message"], textarea[placeholder*="message"]');
        await messageInput.fill('Hello! Can you help me with my nutrition goals?');
        
        // Send message
        const sendButton = this.page.locator('button[type="submit"], button:has-text("Send")');
        if (await sendButton.isVisible()) {
          await sendButton.click();
          await this.page.waitForTimeout(3000); // Wait for AI response
        }
        
        console.log('✅ AI buddy interaction completed');
      } else {
        console.log('ℹ️ AI buddy not found, skipping...');
      }
      
    } catch (error) {
      console.error('❌ AI buddy interaction failed:', error);
    }
  }

  async runCompleteUserJourney() {
    console.log('🎯 Starting complete user journey automation...');
    
    await this.initialize();
    
    try {
      // 1. Login
      await this.completeLoginFlow();
      await this.page.waitForTimeout(2000);
      
      // 2. Track a meal
      await this.completeMealTrackingFlow();
      await this.page.waitForTimeout(2000);
      
      // 3. Track mood
      await this.completeMoodTrackingFlow();
      await this.page.waitForTimeout(2000);
      
      // 4. Interact with AI buddy
      await this.completeAIBuddyInteraction();
      await this.page.waitForTimeout(2000);
      
      // 5. Check profile
      const profileButton = this.page.locator('text=Profile, [data-testid="profile"]');
      if (await profileButton.isVisible()) {
        await profileButton.click();
        await this.page.waitForTimeout(2000);
      }
      
      console.log('🎉 Complete user journey automation finished!');
      
    } catch (error) {
      console.error('❌ User journey automation failed:', error);
    } finally {
      await this.cleanup();
    }
  }
}

// CLI execution
async function main() {
  const automation = new UserFlowAutomation();
  
  const args = process.argv.slice(2);
  const command = args[0] || 'complete';
  
  switch (command) {
    case 'register':
      await automation.initialize();
      await automation.completeUserRegistrationFlow();
      await automation.cleanup();
      break;
    case 'login':
      await automation.initialize();
      await automation.completeLoginFlow();
      await automation.cleanup();
      break;
    case 'meal':
      await automation.initialize();
      await automation.completeLoginFlow();
      await automation.completeMealTrackingFlow();
      await automation.cleanup();
      break;
    case 'mood':
      await automation.initialize();
      await automation.completeLoginFlow();
      await automation.completeMoodTrackingFlow();
      await automation.cleanup();
      break;
    case 'ai':
      await automation.initialize();
      await automation.completeLoginFlow();
      await automation.completeAIBuddyInteraction();
      await automation.cleanup();
      break;
    case 'complete':
    default:
      await automation.runCompleteUserJourney();
      break;
  }
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = { UserFlowAutomation };