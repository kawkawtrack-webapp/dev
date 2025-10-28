"""
Full end-to-end tests using Playwright for browser automation
"""
import pytest
from playwright.async_api import expect
import re


@pytest.mark.e2e
class TestFullUserFlow:
    """Test complete user workflows"""

    async def test_complete_user_journey(self, page):
        """Test complete user journey from registration to meal tracking"""
        
        # Navigate to home page
        await page.goto("http://localhost:3000")
        title = await page.title()
        print(f"Page title is: {title}")
        await expect(page).to_have_title("KawkawTrack")
        
        # Register new user
        timestamp = await page.evaluate("Date.now()")
        test_email = f"e2etest{timestamp}@example.com"
        
        await page.click('button:has-text("Sign Up")')
        await page.fill('input[name="email"]', test_email)
        await page.fill('input[name="password"]', 'testpassword123')
        await page.fill('input[name="full_name"]', 'E2E Test User')
        await page.click('button[type="submit"]')
        
        # Should be redirected to dashboard
        await expect(page).to_have_url(re.compile(".*dashboard"))
        await expect(page.locator('text=Dashboard')).to_be_visible()
        
        # Navigate to meal scanner
        await page.click('text=Meal Scanner')
        await expect(page).to_have_url(re.compile(".*meal-scanner"))
        
        # Test meal scanner functionality (if available)
        meal_scanner_title = page.locator('text=Meal Scanner')
        await expect(meal_scanner_title).to_be_visible()
        
        # Navigate to mood tracker
        await page.click('text=Joy Mood')
        await expect(page).to_have_url(re.compile(".*joy-mood"))
        
        # Test mood tracking (if available)
        mood_tracker_title = page.locator('text=Mood Tracker')
        await expect(mood_tracker_title).to_be_visible()
        
        # Navigate back to dashboard
        await page.click('text=Dashboard')
        await expect(page).to_have_url(re.compile(".*dashboard"))
        
        # Logout
        await page.click('button:has-text("Logout")')
        await expect(page).to_have_url('http://localhost:3000/')

    async def test_meal_tracking_workflow(self, authenticated_page):
        """Test meal tracking workflow"""
        page = authenticated_page
        
        # Navigate to meal scanner
        await page.click('text=Meal Scanner')
        await expect(page).to_have_url(re.compile(".*meal-scanner"))
        
        # Test manual meal entry (if available)
        manual_entry_button = page.locator('button:has-text("Manual Entry"), button:has-text("Add Meal")')
        if await manual_entry_button.first().is_visible():
            await manual_entry_button.first().click()
            
            # Fill meal details
            await page.fill('input[name="meal_name"]', 'Test Meal')
            await page.fill('input[name="calories"]', '500')
            await page.click('button[type="submit"]')
            
            # Should show success message or redirect
            success_indicator = page.locator('text=added, text=success, text=saved')
            await expect(success_indicator.first()).to_be_visible(timeout=5000)

    async def test_ai_buddy_interaction(self, authenticated_page):
        """Test AI buddy chat functionality"""
        page = authenticated_page
        
        # Open AI buddy chat
        ai_buddy_button = page.locator('[data-testid="ai-buddy-button"], button:has-text("AI Buddy")')
        if await ai_buddy_button.is_visible():
            await ai_buddy_button.click()
            
            # Wait for chat interface
            await expect(page.locator('text=AI Buddy')).to_be_visible()
            
            # Send a test message
            chat_input = page.locator('input[placeholder*="message"], textarea[placeholder*="message"]')
            if await chat_input.is_visible():
                await chat_input.fill('Hello, can you help me with nutrition advice?')
                await page.click('button:has-text("Send")')
                
                # Wait for AI response
                ai_response = page.locator('.ai-message, .bot-message, [data-role="assistant"]')
                await expect(ai_response.first()).to_be_visible(timeout=10000)

    async def test_profile_management(self, authenticated_page):
        """Test profile management functionality"""
        page = authenticated_page
        
        # Navigate to profile
        await page.click('text=Profile')
        await expect(page).to_have_url(re.compile(".*profile"))
        
        # Check profile information is displayed
        await expect(page.locator('text=Profile')).to_be_visible()
        
        # Test profile editing (if available)
        edit_button = page.locator('button:has-text("Edit"), button:has-text("Update")')
        if await edit_button.is_visible():
            await edit_button.click()
            
            # Update profile information
            name_input = page.locator('input[name="full_name"]')
            if await name_input.is_visible():
                await name_input.fill('Updated Test User')
                await page.click('button:has-text("Save")')
                
                # Should show success message
                success_message = page.locator('text=updated, text=saved, text=success')
                await expect(success_message.first()).to_be_visible(timeout=5000)

    async def test_responsive_design(self, page):
        """Test responsive design on different screen sizes"""
        
        # Test desktop view
        await page.set_viewport_size({"width": 1920, "height": 1080})
        await page.goto("http://localhost:3000")
        await expect(page.locator('text=Login')).to_be_visible()
        
        # Test tablet view
        await page.set_viewport_size({"width": 768, "height": 1024})
        await expect(page.locator('text=Login')).to_be_visible()
        
        # Test mobile view
        await page.set_viewport_size({"width": 375, "height": 667})
        await expect(page.locator('text=Login')).to_be_visible()
        
        # Test mobile navigation (if hamburger menu exists)
        hamburger_menu = page.locator('[data-testid="mobile-menu"], button[aria-label="Menu"]')
        if await hamburger_menu.is_visible():
            await hamburger_menu.click()
            await expect(page.locator('nav, .navigation')).to_be_visible()

    async def test_error_handling(self, page):
        """Test error handling and edge cases"""
        
        # Test 404 page
        await page.goto("http://localhost:3000/nonexistent-page")
        # Should show 404 or redirect to home
        
        # Test network error handling
        await page.route("**/api/**", lambda route: route.abort())
        await page.goto("http://localhost:3000")
        
        # Try to login with network blocked
        await page.click('button:has-text("Login")')
        await page.fill('input[name="email"]', 'demo@kkt.com')
        await page.fill('input[name="password"]', 'demo123')
        await page.click('button[type="submit"]')
        
        # Should show error message
        error_message = page.locator('text=/error|failed|network/i')
        await expect(error_message.first()).to_be_visible(timeout=5000)