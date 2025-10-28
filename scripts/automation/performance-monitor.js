/**
 * Performance Monitor Script using Playwright
 * Monitors application performance metrics and generates reports
 */

const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

class PerformanceMonitor {
  constructor() {
    this.browser = null;
    this.context = null;
    this.page = null;
    this.metrics = {};
  }

  async initialize() {
    console.log('🚀 Initializing performance monitor...');
    
    this.browser = await chromium.launch({ 
      headless: true,
      args: ['--no-sandbox', '--disable-dev-shm-usage']
    });
    
    this.context = await this.browser.newContext({
      viewport: { width: 1920, height: 1080 }
    });
    
    this.page = await this.context.newPage();
    
    // Enable performance monitoring
    await this.page.coverage.startJSCoverage();
    await this.page.coverage.startCSSCoverage();
  }

  async cleanup() {
    if (this.browser) {
      await this.browser.close();
    }
  }

  async measurePageLoad(url, pageName) {
    console.log(`📊 Measuring page load performance for: ${pageName}`);
    
    const startTime = Date.now();
    
    // Navigate and measure
    await this.page.goto(url, { waitUntil: 'networkidle' });
    
    const endTime = Date.now();
    const loadTime = endTime - startTime;
    
    // Get performance metrics
    const performanceMetrics = await this.page.evaluate(() => {
      const navigation = performance.getEntriesByType('navigation')[0];
      const paint = performance.getEntriesByType('paint');
      
      return {
        domContentLoaded: navigation.domContentLoadedEventEnd - navigation.domContentLoadedEventStart,
        loadComplete: navigation.loadEventEnd - navigation.loadEventStart,
        firstPaint: paint.find(p => p.name === 'first-paint')?.startTime || 0,
        firstContentfulPaint: paint.find(p => p.name === 'first-contentful-paint')?.startTime || 0,
        transferSize: navigation.transferSize,
        encodedBodySize: navigation.encodedBodySize,
        decodedBodySize: navigation.decodedBodySize
      };
    });
    
    // Get Core Web Vitals
    const webVitals = await this.page.evaluate(() => {
      return new Promise((resolve) => {
        const vitals = {};
        
        // LCP (Largest Contentful Paint)
        new PerformanceObserver((list) => {
          const entries = list.getEntries();
          vitals.lcp = entries[entries.length - 1].startTime;
        }).observe({ entryTypes: ['largest-contentful-paint'] });
        
        // FID (First Input Delay) - simulated
        vitals.fid = 0; // Would need real user interaction
        
        // CLS (Cumulative Layout Shift)
        let clsValue = 0;
        new PerformanceObserver((list) => {
          for (const entry of list.getEntries()) {
            if (!entry.hadRecentInput) {
              clsValue += entry.value;
            }
          }
          vitals.cls = clsValue;
        }).observe({ entryTypes: ['layout-shift'] });
        
        setTimeout(() => resolve(vitals), 2000);
      });
    });
    
    // Memory usage
    const memoryInfo = await this.page.evaluate(() => {
      return performance.memory ? {
        usedJSHeapSize: performance.memory.usedJSHeapSize,
        totalJSHeapSize: performance.memory.totalJSHeapSize,
        jsHeapSizeLimit: performance.memory.jsHeapSizeLimit
      } : null;
    });
    
    this.metrics[pageName] = {
      url,
      timestamp: new Date().toISOString(),
      loadTime,
      ...performanceMetrics,
      webVitals,
      memoryInfo
    };
    
    console.log(`✅ ${pageName} load time: ${loadTime}ms`);
    return this.metrics[pageName];
  }

  async measureInteractionPerformance(interactions) {
    console.log('🖱️ Measuring interaction performance...');
    
    const interactionMetrics = [];
    
    for (const interaction of interactions) {
      const startTime = performance.now();
      
      try {
        switch (interaction.type) {
          case 'click':
            await this.page.click(interaction.selector);
            break;
          case 'fill':
            await this.page.fill(interaction.selector, interaction.value);
            break;
          case 'navigate':
            await this.page.goto(interaction.url);
            break;
        }
        
        // Wait for any loading to complete
        await this.page.waitForLoadState('networkidle', { timeout: 5000 });
        
        const endTime = performance.now();
        const duration = endTime - startTime;
        
        interactionMetrics.push({
          ...interaction,
          duration,
          timestamp: new Date().toISOString()
        });
        
        console.log(`⚡ ${interaction.name}: ${duration.toFixed(2)}ms`);
        
      } catch (error) {
        console.error(`❌ Interaction failed: ${interaction.name}`, error);
        interactionMetrics.push({
          ...interaction,
          duration: -1,
          error: error.message,
          timestamp: new Date().toISOString()
        });
      }
    }
    
    return interactionMetrics;
  }

  async generatePerformanceReport() {
    console.log('📋 Generating performance report...');
    
    // Get code coverage
    const jsCoverage = await this.page.coverage.stopJSCoverage();
    const cssCoverage = await this.page.coverage.stopCSSCoverage();
    
    // Calculate coverage percentages
    const jsCoveragePercent = this.calculateCoverage(jsCoverage);
    const cssCoveragePercent = this.calculateCoverage(cssCoverage);
    
    const report = {
      timestamp: new Date().toISOString(),
      summary: {
        totalPages: Object.keys(this.metrics).length,
        averageLoadTime: this.calculateAverageLoadTime(),
        coverage: {
          javascript: jsCoveragePercent,
          css: cssCoveragePercent
        }
      },
      pages: this.metrics,
      recommendations: this.generateRecommendations()
    };
    
    // Save report
    const reportsDir = path.join(__dirname, '../../reports');
    if (!fs.existsSync(reportsDir)) {
      fs.mkdirSync(reportsDir, { recursive: true });
    }
    
    const reportPath = path.join(reportsDir, `performance-report-${Date.now()}.json`);
    fs.writeFileSync(reportPath, JSON.stringify(report, null, 2));
    
    console.log(`📊 Performance report saved: ${reportPath}`);
    return report;
  }

  calculateCoverage(coverage) {
    let totalBytes = 0;
    let usedBytes = 0;
    
    for (const entry of coverage) {
      totalBytes += entry.text.length;
      for (const range of entry.ranges) {
        usedBytes += range.end - range.start - 1;
      }
    }
    
    return totalBytes > 0 ? (usedBytes / totalBytes) * 100 : 0;
  }

  calculateAverageLoadTime() {
    const loadTimes = Object.values(this.metrics).map(m => m.loadTime);
    return loadTimes.length > 0 ? loadTimes.reduce((a, b) => a + b, 0) / loadTimes.length : 0;
  }

  generateRecommendations() {
    const recommendations = [];
    
    Object.entries(this.metrics).forEach(([pageName, metrics]) => {
      if (metrics.loadTime > 3000) {
        recommendations.push({
          page: pageName,
          type: 'performance',
          severity: 'high',
          message: `Page load time (${metrics.loadTime}ms) exceeds 3 seconds`
        });
      }
      
      if (metrics.webVitals.lcp > 2500) {
        recommendations.push({
          page: pageName,
          type: 'core-web-vitals',
          severity: 'medium',
          message: `LCP (${metrics.webVitals.lcp}ms) exceeds recommended 2.5 seconds`
        });
      }
      
      if (metrics.webVitals.cls > 0.1) {
        recommendations.push({
          page: pageName,
          type: 'core-web-vitals',
          severity: 'medium',
          message: `CLS (${metrics.webVitals.cls}) exceeds recommended 0.1`
        });
      }
      
      if (metrics.transferSize > 1000000) { // 1MB
        recommendations.push({
          page: pageName,
          type: 'bundle-size',
          severity: 'medium',
          message: `Transfer size (${(metrics.transferSize / 1024 / 1024).toFixed(2)}MB) is large`
        });
      }
    });
    
    return recommendations;
  }

  async runFullPerformanceAudit() {
    console.log('🔍 Starting full performance audit...');
    
    await this.initialize();
    
    try {
      // Test pages
      const pages = [
        { url: 'http://localhost:3000', name: 'Landing Page' },
        { url: 'http://localhost:3000/dashboard', name: 'Dashboard' },
        { url: 'http://localhost:3000/meal-scanner', name: 'Meal Scanner' },
        { url: 'http://localhost:3000/joy-mood', name: 'Mood Tracker' },
        { url: 'http://localhost:3000/profile', name: 'Profile' }
      ];
      
      // Login first for authenticated pages
      await this.page.goto('http://localhost:3000');
      
      try {
        await this.page.click('button:has-text("Login")');
        await this.page.waitForSelector('input[name="email"]', { timeout: 5000 });
        await this.page.fill('input[name="email"]', 'demo@kkt.com');
        await this.page.fill('input[name="password"]', 'demo123');
        await this.page.click('button[type="submit"]');
        await this.page.waitForURL('**/dashboard', { timeout: 10000 });
      } catch (error) {
        console.log('⚠️ Login failed, testing public pages only');
      }
      
      // Measure each page
      for (const pageInfo of pages) {
        try {
          await this.measurePageLoad(pageInfo.url, pageInfo.name);
          await this.page.waitForTimeout(1000); // Brief pause between tests
        } catch (error) {
          console.error(`❌ Failed to measure ${pageInfo.name}:`, error);
        }
      }
      
      // Test common interactions
      const interactions = [
        { type: 'click', selector: 'button:has-text("Meal Scanner")', name: 'Navigate to Meal Scanner' },
        { type: 'click', selector: 'button:has-text("Joy Mood")', name: 'Navigate to Mood Tracker' },
        { type: 'click', selector: 'button:has-text("Profile")', name: 'Navigate to Profile' }
      ];
      
      const interactionMetrics = await this.measureInteractionPerformance(interactions);
      
      // Generate report
      const report = await this.generatePerformanceReport();
      
      console.log('🎉 Performance audit completed!');
      console.log(`📊 Average load time: ${report.summary.averageLoadTime.toFixed(2)}ms`);
      console.log(`📈 JS Coverage: ${report.summary.coverage.javascript.toFixed(2)}%`);
      console.log(`🎨 CSS Coverage: ${report.summary.coverage.css.toFixed(2)}%`);
      console.log(`⚠️ Recommendations: ${report.recommendations.length}`);
      
      return report;
      
    } catch (error) {
      console.error('❌ Performance audit failed:', error);
    } finally {
      await this.cleanup();
    }
  }
}

// CLI execution
async function main() {
  const monitor = new PerformanceMonitor();
  await monitor.runFullPerformanceAudit();
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = { PerformanceMonitor };