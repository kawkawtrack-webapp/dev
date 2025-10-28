/**
 * Playwright Setup Verification Script
 * Simple script to verify Playwright installation and basic functionality
 */

const { chromium } = require('playwright');

async function verifyPlaywrightSetup() {
  console.log('🔍 Verifying Playwright setup...');
  
  try {
    // Test 1: Browser launch
    console.log('✅ Test 1: Launching browser...');
    const browser = await chromium.launch({ headless: true });
    console.log('✅ Browser launched successfully');
    
    // Test 2: Create context and page
    console.log('✅ Test 2: Creating browser context...');
    const context = await browser.newContext();
    const page = await context.newPage();
    console.log('✅ Browser context and page created successfully');
    
    // Test 3: Navigate to a simple page
    console.log('✅ Test 3: Testing navigation...');
    await page.goto('data:text/html,<h1>Playwright Test Page</h1><p>This is a test page</p>');
    const title = await page.textContent('h1');
    console.log(`✅ Navigation successful. Page title: "${title}"`);
    
    // Test 4: Basic interaction
    console.log('✅ Test 4: Testing basic interactions...');
    await page.setContent(`
      <html>
        <body>
          <button id="test-btn">Click Me</button>
          <div id="result"></div>
          <script>
            document.getElementById('test-btn').onclick = function() {
              document.getElementById('result').textContent = 'Button clicked!';
            };
          </script>
        </body>
      </html>
    `);
    
    await page.click('#test-btn');
    const result = await page.textContent('#result');
    console.log(`✅ Interaction successful. Result: "${result}"`);
    
    // Test 5: Screenshot capability
    console.log('✅ Test 5: Testing screenshot capability...');
    await page.screenshot({ path: 'test-screenshot.png' });
    console.log('✅ Screenshot taken successfully');
    
    // Test 6: Multiple browser support
    console.log('✅ Test 6: Testing multiple browsers...');
    const { firefox, webkit } = require('playwright');
    
    const firefoxBrowser = await firefox.launch({ headless: true });
    const webkitBrowser = await webkit.launch({ headless: true });
    
    console.log('✅ Firefox browser launched');
    console.log('✅ WebKit browser launched');
    
    await firefoxBrowser.close();
    await webkitBrowser.close();
    console.log('✅ All browsers closed successfully');
    
    // Cleanup
    await browser.close();
    
    console.log('\n🎉 Playwright setup verification completed successfully!');
    console.log('\n📋 Summary:');
    console.log('✅ Browser launching: Working');
    console.log('✅ Page navigation: Working');
    console.log('✅ Element interaction: Working');
    console.log('✅ Screenshot capture: Working');
    console.log('✅ Multi-browser support: Working');
    console.log('\n🚀 Playwright is ready for use!');
    
    return true;
    
  } catch (error) {
    console.error('\n❌ Playwright setup verification failed:');
    console.error(error.message);
    console.error('\n🔧 Troubleshooting tips:');
    console.error('1. Run: npm run playwright:install');
    console.error('2. Check if all dependencies are installed');
    console.error('3. Ensure sufficient system resources');
    return false;
  }
}

// Run verification
if (require.main === module) {
  verifyPlaywrightSetup()
    .then(success => {
      process.exit(success ? 0 : 1);
    })
    .catch(error => {
      console.error('Verification script failed:', error);
      process.exit(1);
    });
}

module.exports = { verifyPlaywrightSetup };