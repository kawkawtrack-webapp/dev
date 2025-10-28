# Playwright Testing & Automation Setup

This project now includes comprehensive Playwright testing and automation capabilities, replacing any previous Puppeteer usage.

## 🚀 Quick Start

### Prerequisites
- Node.js 14+ and npm 6+
- Python 3.8+ (for backend tests)
- Both frontend and backend servers running

### Installation
Playwright is already installed, but if you need to reinstall browsers:
```bash
npm run playwright:install
```

## 📋 Available Scripts

### E2E Testing
```bash
# Run all E2E tests
npm run test:e2e

# Run tests with browser UI visible
npm run test:e2e:headed

# Debug tests step by step
npm run test:e2e:debug

# Open Playwright UI for interactive testing
npm run test:e2e:ui

# View test reports
npm run test:e2e:report

# Run specific test suites
npm run test:e2e:auth
npm run test:e2e:dashboard

# Run tests on specific browsers
npm run test:e2e:mobile
npm run test:e2e:firefox
npm run test:e2e:webkit

# Run all tests (unit + e2e)
npm run test:all
```

### Browser Automation Scripts
```bash
# Generate screenshots of all pages
npm run automation:screenshots

# Run complete user flow automation
npm run automation:complete

# Run specific user flows
npm run automation:login
npm run automation:meal
npm run automation:mood

# Performance monitoring and metrics
npm run automation:performance
```

### Development Tools
```bash
# Generate test code by recording interactions
npm run playwright:codegen

# Run tests with tracing enabled
npm run playwright:trace
```

## 📁 Project Structure

```
├── playwright.config.js          # Main Playwright configuration
├── tests/
│   ├── e2e/                      # End-to-end tests
│   │   ├── auth.spec.js          # Authentication tests
│   │   └── dashboard.spec.js     # Dashboard functionality tests
│   └── unit/                     # Unit tests directory
├── scripts/
│   └── automation/               # Automation scripts
│       ├── screenshot-generator.js    # Screenshot automation
│       ├── user-flow-automation.js    # User journey automation
│       └── performance-monitor.js     # Performance testing
├── backend/
│   ├── pytest.ini               # Python test configuration
│   ├── conftest.py              # Test fixtures and setup
│   └── tests/
│       ├── api/                 # API tests
│       │   └── test_auth_api.py # Authentication API tests
│       ├── e2e/                 # Backend E2E tests
│       │   └── test_full_flow.py # Complete user flow tests
│       └── unit/                # Backend unit tests
└── reports/                     # Generated test reports
```

## 🧪 Test Categories

### Frontend E2E Tests
- **Authentication**: Login, logout, registration flows
- **Dashboard**: Component rendering, navigation, responsiveness
- **User Interactions**: Meal tracking, mood tracking, AI buddy
- **Cross-browser**: Chrome, Firefox, Safari, Mobile

### Backend Tests
- **API Tests**: Authentication endpoints, data validation
- **Integration Tests**: Database operations, external services
- **E2E Tests**: Complete user workflows from backend perspective

### Automation Scripts
- **Screenshot Generator**: Captures all pages for documentation
- **User Flow Automation**: Simulates complete user journeys
- **Performance Monitor**: Measures load times, Core Web Vitals

## 🔧 Configuration

### Playwright Config (`playwright.config.js`)
- **Base URL**: http://localhost:3000
- **Browsers**: Chromium, Firefox, WebKit, Mobile Chrome, Mobile Safari
- **Reporters**: HTML, JSON, JUnit
- **Parallel Execution**: Enabled for faster test runs
- **Auto-start Servers**: Frontend (npm start) and Backend (uvicorn)

### Python Config (`backend/pytest.ini`)
- **Test Discovery**: Automatic test file detection
- **Browser Support**: Chromium, Firefox, WebKit
- **Markers**: slow, integration, e2e, api, auth, ui

## 📊 Test Reports

### HTML Reports
After running tests, view detailed reports:
```bash
npm run test:e2e:report
```

### Performance Reports
Performance monitoring generates JSON reports in `reports/` directory with:
- Page load times
- Core Web Vitals (LCP, FID, CLS)
- Memory usage
- Code coverage
- Optimization recommendations

## 🎯 Best Practices

### Writing Tests
1. Use descriptive test names
2. Follow the AAA pattern (Arrange, Act, Assert)
3. Use page object models for complex interactions
4. Add proper wait conditions
5. Include accessibility checks

### Automation Scripts
1. Add proper error handling
2. Use meaningful console output
3. Include performance measurements
4. Make scripts configurable
5. Document script parameters

### CI/CD Integration
Tests are configured for:
- GitHub Actions
- GitLab CI
- Local development
- Docker environments

## 🚨 Troubleshooting

### Common Issues
1. **Tests timing out**: Increase timeout in config or add explicit waits
2. **Element not found**: Check selectors and wait for element visibility
3. **Browser not launching**: Run `npm run playwright:install`
4. **Port conflicts**: Ensure frontend (3000) and backend (8000) ports are available

### Debug Mode
Use debug mode for step-by-step test execution:
```bash
npm run test:e2e:debug
```

### Trace Viewer
Enable tracing to record test execution:
```bash
npm run playwright:trace
```

## 📈 Performance Monitoring

The performance monitor script provides:
- **Load Time Analysis**: Page load performance metrics
- **Core Web Vitals**: LCP, FID, CLS measurements
- **Memory Usage**: JavaScript heap size monitoring
- **Code Coverage**: JS/CSS coverage analysis
- **Recommendations**: Automated performance suggestions

## 🔄 Migration from Puppeteer

This setup completely replaces Puppeteer with Playwright, providing:
- ✅ Better cross-browser support
- ✅ More reliable element interactions
- ✅ Built-in waiting strategies
- ✅ Better debugging tools
- ✅ Integrated test runner
- ✅ Auto-generated test reports

## 📚 Resources

- [Playwright Documentation](https://playwright.dev/)
- [Best Practices Guide](https://playwright.dev/docs/best-practices)
- [API Reference](https://playwright.dev/docs/api/class-playwright)
- [Test Generator](https://playwright.dev/docs/codegen)

## 🤝 Contributing

When adding new tests:
1. Follow existing naming conventions
2. Add appropriate test markers
3. Include both positive and negative test cases
4. Update this README if adding new scripts
5. Ensure tests are cross-browser compatible