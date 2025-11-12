/**
 * Console Error Checker Utility
 * Monitors and reports console errors, warnings, and other issues
 */

// Store original console methods
const originalConsole = {
  log: console.log,
  error: console.error,
  warn: console.warn,
  info: console.info,
  debug: console.debug
};

// Error tracking
const errorStats = {
  errors: [],
  warnings: [],
  networkErrors: [],
  apiErrors: [],
  reactErrors: []
};

// Enhanced error logging
console.error = function(...args) {
  const errorMessage = args.map(arg => 
    typeof arg === 'object' ? JSON.stringify(arg, null, 2) : String(arg)
  ).join(' ');
  
  const errorInfo = {
    timestamp: new Date().toISOString(),
    message: errorMessage,
    stack: new Error().stack,
    url: window.location.href,
    userAgent: navigator.userAgent
  };
  
  errorStats.errors.push(errorInfo);
  
  // Call original error method
  originalConsole.error('🔴 CONSOLE ERROR:', ...args);
  
  // Check for common error patterns
  checkErrorPatterns(errorMessage);
};

// Enhanced warning logging
console.warn = function(...args) {
  const warningMessage = args.map(arg => 
    typeof arg === 'object' ? JSON.stringify(arg, null, 2) : String(arg)
  ).join(' ');
  
  const warningInfo = {
    timestamp: new Date().toISOString(),
    message: warningMessage,
    url: window.location.href
  };
  
  errorStats.warnings.push(warningInfo);
  originalConsole.warn('🟡 CONSOLE WARNING:', ...args);
};

// Network error monitoring
window.addEventListener('error', (event) => {
  const networkError = {
    timestamp: new Date().toISOString(),
    message: event.message,
    filename: event.filename,
    lineno: event.lineno,
    colno: event.colno,
    stack: event.error?.stack,
    url: window.location.href
  };
  
  errorStats.networkErrors.push(networkError);
  originalConsole.error('🌐 NETWORK ERROR:', networkError);
});

// Unhandled promise rejection monitoring
window.addEventListener('unhandledrejection', (event) => {
  const rejectionError = {
    timestamp: new Date().toISOString(),
    message: event.reason?.message || String(event.reason),
    stack: event.reason?.stack,
    url: window.location.href
  };
  
  errorStats.networkErrors.push(rejectionError);
  originalConsole.error('💥 UNHANDLED PROMISE REJECTION:', rejectionError);
});

// Check for common error patterns
const checkErrorPatterns = (errorMessage) => {
  // Network-related errors
  if (errorMessage.includes('NetworkError') || 
      errorMessage.includes('Failed to fetch') ||
      errorMessage.includes('ERR_NETWORK') ||
      errorMessage.includes('ERR_INTERNET_DISCONNECTED')) {
    originalConsole.warn('🌐 Network error detected - Check internet connection');
  }
  
  // API-related errors
  if (errorMessage.includes('API') || 
      errorMessage.includes('/api/') ||
      errorMessage.includes('401') ||
      errorMessage.includes('403') ||
      errorMessage.includes('404') ||
      errorMessage.includes('500')) {
    originalConsole.warn('🔌 API error detected - Check backend status');
  }
  
  // Authentication errors
  if (errorMessage.includes('token') || 
      errorMessage.includes('unauthorized') ||
      errorMessage.includes('authentication') ||
      errorMessage.includes('login')) {
    originalConsole.warn('🔐 Authentication error detected - Check login flow');
  }
  
  // React errors
  if (errorMessage.includes('React') || 
      errorMessage.includes('component') ||
      errorMessage.includes('props') ||
      errorMessage.includes('state')) {
    originalConsole.warn('⚛️ React error detected - Check component state/props');
  }
  
  // Image/media errors
  if (errorMessage.includes('image') || 
      errorMessage.includes('media') ||
      errorMessage.includes('video') ||
      errorMessage.includes('camera')) {
    originalConsole.warn('📸 Media error detected - Check camera/image permissions');
  }
};

// Get error summary
export const getErrorSummary = () => {
  const summary = {
    totalErrors: errorStats.errors.length,
    totalWarnings: errorStats.warnings.length,
    totalNetworkErrors: errorStats.networkErrors.length,
    recentErrors: errorStats.errors.slice(-5), // Last 5 errors
    recentWarnings: errorStats.warnings.slice(-5), // Last 5 warnings
    errorPatterns: analyzeErrorPatterns()
  };
  
  return summary;
};

// Analyze error patterns
const analyzeErrorPatterns = () => {
  const allErrors = [...errorStats.errors, ...errorStats.networkErrors];
  
  const patterns = {
    networkErrors: allErrors.filter(e => 
      e.message.includes('NetworkError') || 
      e.message.includes('Failed to fetch')
    ).length,
    
    apiErrors: allErrors.filter(e => 
      e.message.includes('/api/') ||
      e.message.includes('401') ||
      e.message.includes('403') ||
      e.message.includes('404') ||
      e.message.includes('500')
    ).length,
    
    authErrors: allErrors.filter(e => 
      e.message.includes('token') || 
      e.message.includes('unauthorized') ||
      e.message.includes('authentication')
    ).length,
    
    reactErrors: allErrors.filter(e => 
      e.message.includes('React') || 
      e.message.includes('component') ||
      e.message.includes('props') ||
      e.message.includes('state')
    ).length,
    
    mediaErrors: allErrors.filter(e => 
      e.message.includes('image') || 
      e.message.includes('media') ||
      e.message.includes('video') ||
      e.message.includes('camera')
    ).length
  };
  
  return patterns;
};

// Clear error history
export const clearErrorHistory = () => {
  errorStats.errors = [];
  errorStats.warnings = [];
  errorStats.networkErrors = [];
  errorStats.apiErrors = [];
  errorStats.reactErrors = [];
  
  originalConsole.log('🧹 Error history cleared');
};

// Generate error report
export const generateErrorReport = () => {
  const summary = getErrorSummary();
  
  const report = {
    timestamp: new Date().toISOString(),
    url: window.location.href,
    userAgent: navigator.userAgent,
    summary,
    errors: errorStats.errors,
    warnings: errorStats.warnings,
    networkErrors: errorStats.networkErrors,
    patterns: analyzeErrorPatterns()
  };
  
  return report;
};

// Log error report to console
export const logErrorReport = () => {
  const report = generateErrorReport();
  
  originalConsole.log('📊 ERROR REPORT GENERATOR');
  originalConsole.log('====================================');
  originalConsole.log('📊 CONSOLE ERROR SUMMARY REPORT');
  originalConsole.log('====================================');
  originalConsole.log(`Generated: ${report.timestamp}`);
  originalConsole.log(`URL: ${report.url}`);
  originalConsole.log(`User Agent: ${report.userAgent}`);
  originalConsole.log('');
  originalConsole.log('SUMMARY:');
  originalConsole.log(`  Total Errors: ${report.summary.totalErrors}`);
  originalConsole.log(`  Total Warnings: ${report.summary.totalWarnings}`);
  originalConsole.log(`  Network Errors: ${report.summary.totalNetworkErrors}`);
  originalConsole.log('');
  originalConsole.log('ERROR PATTERNS:');
  originalConsole.log(`  Network Errors: ${report.patterns.networkErrors}`);
  originalConsole.log(`  API Errors: ${report.patterns.apiErrors}`);
  originalConsole.log(`  Auth Errors: ${report.patterns.authErrors}`);
  originalConsole.log(`  React Errors: ${report.patterns.reactErrors}`);
  originalConsole.log(`  Media Errors: ${report.patterns.mediaErrors}`);
  originalConsole.log('');
  
  if (report.recentErrors.length > 0) {
    originalConsole.log('RECENT ERRORS:');
    report.recentErrors.forEach((error, index) => {
      originalConsole.log(`  ${index + 1}. ${error.timestamp}`);
      originalConsole.log(`     Message: ${error.message}`);
      originalConsole.log(`     URL: ${error.url}`);
      originalConsole.log('');
    });
  }
  
  if (report.recentWarnings.length > 0) {
    originalConsole.log('RECENT WARNINGS:');
    report.recentWarnings.forEach((warning, index) => {
      originalConsole.log(`  ${index + 1}. ${warning.timestamp}`);
      originalConsole.log(`     Message: ${warning.message}`);
      originalConsole.log(`     URL: ${warning.url}`);
      originalConsole.log('');
    });
  }
  
  originalConsole.log('====================================');
  originalConsole.log('END OF ERROR REPORT');
  originalConsole.log('====================================');
};

// Auto-generate report every 30 seconds in development
if (import.meta.env.DEV) {
  setInterval(() => {
    const summary = getErrorSummary();
    if (summary.totalErrors > 0 || summary.totalWarnings > 0) {
      logErrorReport();
    }
  }, 30000); // 30 seconds
}

export default {
  getErrorSummary,
  clearErrorHistory,
  generateErrorReport,
  logErrorReport
};