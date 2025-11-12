/**
 * Comprehensive Meal Scanner Modal Test Script
 * Tests all aspects of the meal scanner functionality
 */

// Test configuration
const TEST_CONFIG = {
    baseUrl: 'http://localhost:5173',
    backendUrl: 'http://localhost:8000',
    testImage: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhwDkwAChwGA60e6kgAAAABJRU5ErkJggg=='
};

// Test results storage
const testResults = {
    pastelButtons: [],
    modalFunctionality: [],
    apiIntegration: [],
    uiUxImprovements: [],
    accessibility: [],
    responsiveDesign: []
};

// Utility functions
function logResult(category, testName, passed, details = '') {
    const result = {
        test: testName,
        passed: passed,
        details: details,
        timestamp: new Date().toISOString()
    };
    testResults[category].push(result);
    
    const status = passed ? '✅ PASS' : '❌ FAIL';
    console.log(`${category}: ${testName} - ${status}`);
    if (details) console.log(`  Details: ${details}`);
}

function checkElementExists(selector) {
    return document.querySelector(selector) !== null;
}

function checkElementVisible(selector) {
    const element = document.querySelector(selector);
    return element && element.offsetParent !== null;
}

function checkButtonStyles(button) {
    const styles = window.getComputedStyle(button);
    return {
        hasTransition: styles.transition !== 'none',
        hasTransform: styles.transform !== 'none',
        hasMinHeight: parseInt(styles.minHeight) >= 44,
        hasMinWidth: parseInt(styles.minWidth) >= 44,
        hasCursor: styles.cursor === 'pointer',
        hasHoverEffect: styles.transition.includes('transform')
    };
}

// Test 1: Pastel Color Button Implementation
function testPastelButtons() {
    console.log('\n=== Testing Pastel Color Button Implementation ===');
    
    // Wait for page to load
    setTimeout(() => {
        // Test button classes exist
        const pastelButtons = document.querySelectorAll('[class*="btn-pastel-enhanced"], [class*="btn-health-"]');
        logResult('pastelButtons', 'Pastel buttons found', pastelButtons.length > 0, 
            `Found ${pastelButtons.length} pastel buttons`);
        
        // Test specific button variants
        const buttonVariants = ['health-mint', 'health-sky', 'health-peach', 'health-lavender'];
        buttonVariants.forEach(variant => {
            const buttons = document.querySelectorAll(`[class*="btn-${variant}"]`);
            logResult('pastelButtons', `${variant} buttons exist`, buttons.length > 0,
                `Found ${buttons.length} ${variant} buttons`);
        });
        
        // Test button styles
        pastelButtons.forEach((button, index) => {
            const styles = checkButtonStyles(button);
            const allStylesCorrect = Object.values(styles).every(Boolean);
            logResult('pastelButtons', `Button ${index + 1} styles`, allStylesCorrect,
                `Transition: ${styles.hasTransition}, Transform: ${styles.hasTransform}, MinSize: ${styles.hasMinHeight}x${styles.hasMinWidth}`);
        });
        
        // Test hover effects
        if (pastelButtons.length > 0) {
            const firstButton = pastelButtons[0];
            const originalBg = window.getComputedStyle(firstButton).backgroundColor;
            
            // Simulate hover
            firstButton.dispatchEvent(new MouseEvent('mouseenter', { bubbles: true }));
            
            setTimeout(() => {
                const hoverBg = window.getComputedStyle(firstButton).backgroundColor;
                const hasHoverEffect = originalBg !== hoverBg;
                logResult('pastelButtons', 'Hover effects work', hasHoverEffect,
                    `Background changes from ${originalBg} to ${hoverBg}`);
                
                // Remove hover
                firstButton.dispatchEvent(new MouseEvent('mouseleave', { bubbles: true }));
            }, 100);
        }
    }, 2000);
}

// Test 2: Modal Functionality
function testModalFunctionality() {
    console.log('\n=== Testing Modal Functionality ===');
    
    // Check if modal can be opened
    const modalTriggers = document.querySelectorAll('[onclick*="MealScanner"], [class*="meal-scanner"]');
    logResult('modalFunctionality', 'Modal triggers found', modalTriggers.length > 0,
        `Found ${modalTriggers.length} modal triggers`);
    
    // Test modal overlay
    const modalOverlay = document.querySelector('[class*="modal"], [class*="overlay"]');
    if (modalOverlay) {
        logResult('modalFunctionality', 'Modal overlay exists', true);
        
        // Test backdrop click to close
        const hasBackdropClick = modalOverlay.onclick !== null;
        logResult('modalFunctionality', 'Backdrop click to close', hasBackdropClick);
    }
    
    // Test camera functionality
    const cameraButtons = document.querySelectorAll('[class*="camera"], [onclick*="camera"]');
    logResult('modalFunctionality', 'Camera buttons found', cameraButtons.length > 0,
        `Found ${cameraButtons.length} camera buttons`);
    
    // Test file upload
    const fileInputs = document.querySelectorAll('input[type="file"]');
    logResult('modalFunctionality', 'File inputs found', fileInputs.length > 0,
        `Found ${fileInputs.length} file inputs`);
    
    // Test analyze button
    const analyzeButtons = document.querySelectorAll('[class*="analyze"], [onclick*="analyze"]');
    logResult('modalFunctionality', 'Analyze buttons found', analyzeButtons.length > 0,
        `Found ${analyzeButtons.length} analyze buttons`);
}

// Test 3: API Integration
function testAPIIntegration() {
    console.log('\n=== Testing API Integration ===');
    
    // Test Gemini API configuration
    fetch('/api/test-gemini', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: 'test' })
    })
    .then(response => {
        logResult('apiIntegration', 'Frontend API test endpoint', response.ok,
            `Status: ${response.status}`);
    })
    .catch(error => {
        logResult('apiIntegration', 'Frontend API test endpoint', false,
            `Error: ${error.message}`);
    });
    
    // Test backend connectivity
    fetch(TEST_CONFIG.backendUrl)
    .then(response => {
        logResult('apiIntegration', 'Backend API connection', response.ok,
            `Status: ${response.status}`);
    })
    .catch(error => {
        logResult('apiIntegration', 'Backend API connection', false,
            `Error: ${error.message}`);
    });
    
    // Test meal scanner endpoint
    fetch(`${TEST_CONFIG.backendUrl}/api/food/scan-meal`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
    })
    .then(response => {
        logResult('apiIntegration', 'Meal scanner endpoint accessible', response.status < 500,
            `Status: ${response.status}`);
    })
    .catch(error => {
        logResult('apiIntegration', 'Meal scanner endpoint accessible', false,
            `Error: ${error.message}`);
    });
}

// Test 4: UI/UX Improvements
function testUIUxImprovements() {
    console.log('\n=== Testing UI/UX Improvements ===');
    
    // Test smooth transitions
    const animatedElements = document.querySelectorAll('[class*="transition"], [class*="animate"]');
    logResult('uiUxImprovements', 'Animated elements found', animatedElements.length > 0,
        `Found ${animatedElements.length} animated elements`);
    
    // Test loading states
    const loadingElements = document.querySelectorAll('[class*="loading"], [class*="spinner"]');
    logResult('uiUxImprovements', 'Loading states implemented', loadingElements.length > 0,
        `Found ${loadingElements.length} loading elements`);
    
    // Test error handling
    const errorElements = document.querySelectorAll('[class*="error"], [class*="alert"]');
    logResult('uiUxImprovements', 'Error handling elements', errorElements.length > 0,
        `Found ${errorElements.length} error elements`);
    
    // Test consistent styling
    const buttons = document.querySelectorAll('button');
    const consistentButtons = Array.from(buttons).every(button => {
        const styles = window.getComputedStyle(button);
        return styles.borderRadius !== '0px' && styles.padding !== '0px';
    });
    logResult('uiUxImprovements', 'Consistent button styling', consistentButtons,
        'All buttons have consistent styling');
}

// Test 5: Accessibility
function testAccessibility() {
    console.log('\n=== Testing Accessibility ===');
    
    // Test ARIA labels
    const buttons = document.querySelectorAll('button');
    const buttonsWithAria = Array.from(buttons).filter(button => 
        button.hasAttribute('aria-label') || button.textContent.trim()
    );
    logResult('accessibility', 'ARIA labels on buttons', 
        buttonsWithAria.length === buttons.length,
        `${buttonsWithAria.length}/${buttons.length} buttons have ARIA labels`);
    
    // Test keyboard navigation
    const focusableElements = document.querySelectorAll('button, input, [tabindex]');
    logResult('accessibility', 'Keyboard navigation elements', focusableElements.length > 0,
        `Found ${focusableElements.length} focusable elements`);
    
    // Test color contrast (basic check)
    const textElements = document.querySelectorAll('p, h1, h2, h3, span');
    logResult('accessibility', 'Text elements for contrast', textElements.length > 0,
        `Found ${textElements.length} text elements`);
    
    // Test focus management
    const modalElement = document.querySelector('[class*="modal"]');
    if (modalElement) {
        const hasFocusManagement = modalElement.hasAttribute('role') || 
            modalElement.hasAttribute('aria-modal');
        logResult('accessibility', 'Modal focus management', hasFocusManagement,
            'Modal has proper focus management attributes');
    }
}

// Test 6: Responsive Design
function testResponsiveDesign() {
    console.log('\n=== Testing Responsive Design ===');
    
    // Test viewport meta tag
    const viewportMeta = document.querySelector('meta[name="viewport"]');
    logResult('responsiveDesign', 'Viewport meta tag', viewportMeta !== null,
        viewportMeta ? viewportMeta.content : 'No viewport meta tag found');
    
    // Test media queries in CSS
    const stylesheets = Array.from(document.styleSheets);
    const hasMediaQueries = stylesheets.some(sheet => 
        Array.from(sheet.cssRules || []).some(rule => rule.media && rule.media.length > 0)
    );
    logResult('responsiveDesign', 'Media queries in CSS', hasMediaQueries,
        'CSS includes media queries for responsive design');
    
    // Test flexible layouts
    const flexContainers = document.querySelectorAll('[class*="flex"], [style*="flex"]');
    const gridContainers = document.querySelectorAll('[class*="grid"], [style*="grid"]');
    logResult('responsiveDesign', 'Flexible layout containers', 
        flexContainers.length > 0 || gridContainers.length > 0,
        `Found ${flexContainers.length} flex and ${gridContainers.length} grid containers`);
    
    // Test button sizes for mobile
    const buttons = document.querySelectorAll('button');
    const minButtonSize = Math.min(...Array.from(buttons).map(btn => 
        Math.min(btn.offsetWidth, btn.offsetHeight)
    ));
    const mobileFriendly = minButtonSize >= 44; // iOS recommendation
    logResult('responsiveDesign', 'Mobile-friendly button sizes', mobileFriendly,
        `Minimum button size: ${minButtonSize}px (recommended: 44px+)`);
}

// Main test runner
function runAllTests() {
    console.log('Starting Comprehensive Meal Scanner Modal Tests...');
    console.log('Test Configuration:', TEST_CONFIG);
    
    // Run all test suites
    testPastelButtons();
    testModalFunctionality();
    testAPIIntegration();
    testUIUxImprovements();
    testAccessibility();
    testResponsiveDesign();
    
    // Generate summary report
    setTimeout(() => {
        generateTestReport();
    }, 5000);
}

// Generate comprehensive test report
function generateTestReport() {
    console.log('\n=== COMPREHENSIVE TEST REPORT ===');
    
    const categories = Object.keys(testResults);
    categories.forEach(category => {
        console.log(`\n--- ${category.toUpperCase()} ---`);
        const tests = testResults[category];
        const passedTests = tests.filter(test => test.passed).length;
        const totalTests = tests.length;
        const passRate = ((passedTests / totalTests) * 100).toFixed(1);
        
        console.log(`Overall: ${passedTests}/${totalTests} tests passed (${passRate}%)`);
        
        tests.forEach(test => {
            const status = test.passed ? '✅' : '❌';
            console.log(`  ${status} ${test.test}`);
            if (test.details) {
                console.log(`     ${test.details}`);
            }
        });
    });
    
    // Export results for further analysis
    window.mealScannerTestResults = testResults;
    console.log('\nTest results saved to window.mealScannerTestResults');
}

// Auto-run tests when script is loaded
if (typeof window !== 'undefined') {
    // Browser environment
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', runAllTests);
    } else {
        runAllTests();
    }
} else {
    // Node.js environment
    console.log('This test script must be run in a browser environment');
}

// Export for manual testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        testPastelButtons,
        testModalFunctionality,
        testAPIIntegration,
        testUIUxImprovements,
        testAccessibility,
        testResponsiveDesign,
        runAllTests,
        testResults
    };
}