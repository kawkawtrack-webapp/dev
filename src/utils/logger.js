/**
 * KawKaw Track - Frontend Logging System
 * Professional logging utility to replace console.log statements throughout the React application
 */

import React from 'react';

// Log levels
const LOG_LEVELS = {
  DEBUG: 0,
  INFO: 1,
  WARN: 2,
  ERROR: 3,
  NONE: 4
};

// Current log level (set based on environment)
const CURRENT_LOG_LEVEL = import.meta.env.MODE === 'production'
  ? LOG_LEVELS.ERROR
  : LOG_LEVELS.DEBUG;

// Color codes for console output
const COLORS = {
  DEBUG: '#36CDF0',    // Cyan
  INFO: '#4CAF50',     // Green
  WARN: '#FF9800',     // Orange
  ERROR: '#F44336',    // Red
  USER: '#9C27B0',     // Purple
  API: '#2196F3',      // Blue
  NAV: '#795548'       // Brown
};

class FrontendLogger {
  constructor() {
    this.sessionId = this.generateSessionId();
    this.startTime = Date.now();
    this.logs = [];
    this.maxLogs = 1000; // Keep last 1000 logs in memory

    // Initialize performance observer if available
    this.initPerformanceTracking();
  }

  generateSessionId() {
    return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
  }

  initPerformanceTracking() {
    if (typeof PerformanceObserver !== 'undefined') {
      try {
        const observer = new PerformanceObserver((list) => {
          for (const entry of list.getEntries()) {
            if (entry.entryType === 'navigation') {
              this.logPerformance('page_load', entry.loadEventEnd - entry.loadEventStart);
            } else if (entry.entryType === 'measure') {
              this.logPerformance(entry.name, entry.duration);
            }
          }
        });
        observer.observe({ entryTypes: ['navigation', 'measure'] });
      } catch (error) {
        // Performance Observer not supported or failed to initialize
      }
    }
  }

  shouldLog(level) {
    return LOG_LEVELS[level] >= CURRENT_LOG_LEVEL;
  }

  formatMessage(level, category, message, extra = {}) {
    const timestamp = new Date().toISOString();
    const relativeTime = Date.now() - this.startTime;

    return {
      timestamp,
      relativeTime,
      sessionId: this.sessionId,
      level,
      category,
      message,
      extra,
      url: window.location.href,
      userAgent: navigator.userAgent
    };
  }

  log(level, category, message, extra = {}) {
    if (!this.shouldLog(level)) return;

    const logEntry = this.formatMessage(level, category, message, extra);

    // Add to memory store
    this.logs.push(logEntry);
    if (this.logs.length > this.maxLogs) {
      this.logs.shift(); // Remove oldest log
    }

    // Console output with styling
    if (typeof window !== 'undefined' && window.console) {
      const color = COLORS[level] || COLORS.INFO;
      const timeStr = `+${Math.round(logEntry.relativeTime)}ms`;

      if (level === 'ERROR') {
        console.error(
          `%c[${level}]%c ${timeStr} %c${category}%c ${message}`,
          `color: ${color}; font-weight: bold;`,
          'color: #666;',
          `color: ${COLORS[category] || color}; font-weight: bold;`,
          'color: inherit;',
          extra
        );
      } else if (level === 'WARN') {
        console.warn(
          `%c[${level}]%c ${timeStr} %c${category}%c ${message}`,
          `color: ${color}; font-weight: bold;`,
          'color: #666;',
          `color: ${COLORS[category] || color}; font-weight: bold;`,
          'color: inherit;',
          extra
        );
      } else {
        console.log(
          `%c[${level}]%c ${timeStr} %c${category}%c ${message}`,
          `color: ${color}; font-weight: bold;`,
          'color: #666;',
          `color: ${COLORS[category] || color}; font-weight: bold;`,
          'color: inherit;',
          extra
        );
      }
    }

    // Send to backend in production (implement as needed)
    if (import.meta.env.MODE === 'production' && level === 'ERROR') {
      this.sendToBackend(logEntry);
    }
  }

  async sendToBackend(logEntry) {
    try {
      // Only send errors and important logs to backend
      await fetch('/api/logs/frontend', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(logEntry)
      });
    } catch (error) {
      // Silently fail to avoid infinite loops
    }
  }

  // Main logging methods
  debug(message, extra = {}) {
    this.log('DEBUG', 'DEBUG', message, extra);
  }

  info(message, extra = {}) {
    this.log('INFO', 'INFO', message, extra);
  }

  warn(message, extra = {}) {
    this.log('WARN', 'WARN', message, extra);
  }

  error(message, error = null, extra = {}) {
    const errorExtra = { ...extra };

    if (error) {
      errorExtra.error = {
        name: error.name,
        message: error.message,
        stack: error.stack
      };
    }

    this.log('ERROR', 'ERROR', message, errorExtra);
  }

  // Specialized logging methods
  logAuth(action, details = {}) {
    this.log('INFO', 'AUTH', `Authentication: ${action}`, details);
  }

  logNavigation(from, to, method = 'navigate') {
    this.log('INFO', 'NAV', `Navigation: ${from} → ${to}`, { method });
  }

  logUserAction(action, element = null, details = {}) {
    const actionDetails = { ...details };

    if (element) {
      actionDetails.element = {
        tagName: element.tagName,
        id: element.id,
        className: element.className,
        textContent: element.textContent?.substring(0, 100)
      };
    }

    this.log('INFO', 'USER', `User Action: ${action}`, actionDetails);
  }

  logApiCall(method, url, status = null, duration = null, error = null) {
    const details = {
      method,
      url,
      status,
      duration,
      timestamp: Date.now()
    };

    if (error) {
      details.error = {
        name: error.name,
        message: error.message
      };
      this.log('ERROR', 'API', `API Error: ${method} ${url}`, details);
    } else if (status >= 400) {
      this.log('WARN', 'API', `API Warning: ${method} ${url} (${status})`, details);
    } else {
      this.log('DEBUG', 'API', `API Call: ${method} ${url} (${status})`, details);
    }
  }

  logPerformance(metric, value, unit = 'ms') {
    this.log('INFO', 'PERF', `Performance: ${metric} = ${value}${unit}`, {
      metric,
      value,
      unit
    });
  }

  logComponentMount(componentName, props = {}) {
    this.log('DEBUG', 'REACT', `Component Mounted: ${componentName}`, { props });
  }

  logComponentUnmount(componentName) {
    this.log('DEBUG', 'REACT', `Component Unmounted: ${componentName}`);
  }

  logStateChange(component, oldState, newState) {
    this.log('DEBUG', 'STATE', `State Change: ${component}`, {
      oldState,
      newState
    });
  }

  // Utility methods
  group(label) {
    if (this.shouldLog('DEBUG') && console.group) {
      console.group(`%c${label}`, 'color: #2196F3; font-weight: bold;');
    }
  }

  groupEnd() {
    if (this.shouldLog('DEBUG') && console.groupEnd) {
      console.groupEnd();
    }
  }

  time(label) {
    if (this.shouldLog('DEBUG') && console.time) {
      console.time(label);
    }
  }

  timeEnd(label) {
    if (this.shouldLog('DEBUG') && console.timeEnd) {
      console.timeEnd(label);
    }
  }

  // Get logs for debugging
  getLogs(level = null, category = null, limit = 100) {
    let filteredLogs = this.logs;

    if (level) {
      filteredLogs = filteredLogs.filter(log => log.level === level);
    }

    if (category) {
      filteredLogs = filteredLogs.filter(log => log.category === category);
    }

    return filteredLogs.slice(-limit);
  }

  // Export logs for debugging
  exportLogs() {
    const data = {
      sessionId: this.sessionId,
      startTime: this.startTime,
      exportTime: Date.now(),
      userAgent: navigator.userAgent,
      url: window.location.href,
      logs: this.logs
    };

    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `kkt-logs-${this.sessionId}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  // Clear logs
  clearLogs() {
    this.logs = [];
    if (console.clear && this.shouldLog('DEBUG')) {
      console.clear();
    }
  }
}

// Create global logger instance
const logger = new FrontendLogger();

// Global error handler
window.addEventListener('error', (event) => {
  logger.error('Global Error', event.error, {
    filename: event.filename,
    lineno: event.lineno,
    colno: event.colno,
    message: event.message
  });
});

// Unhandled promise rejection handler
window.addEventListener('unhandledrejection', (event) => {
  logger.error('Unhandled Promise Rejection', event.reason, {
    promise: event.promise
  });
});

// React Error Boundary logger helper
export const logReactError = (error, errorInfo) => {
  logger.error('React Error Boundary', error, {
    componentStack: errorInfo.componentStack,
    errorBoundary: true
  });
};

// HOC for automatic component logging
export const withLogging = (WrappedComponent, componentName) => {
  return (props) => {
    React.useEffect(() => {
      logger.logComponentMount(componentName, props);
      return () => {
        logger.logComponentUnmount(componentName);
      };
    }, []);

    return React.createElement(WrappedComponent, props);
  };
};

// Export logger instance and utilities
export default logger;
export { LOG_LEVELS, COLORS };

// Make logger available globally in development
if (import.meta.env.MODE === 'development') {
  window.logger = logger;
  window.exportLogs = () => logger.exportLogs();
  window.clearLogs = () => logger.clearLogs();
}
