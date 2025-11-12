# Swagger UI Content Security Policy (CSP) Fix Guide

This guide explains the fixes implemented to resolve Swagger UI CSP issues in the KKT web application.

## Problem Description

The original issues were:
1. CSS from `cdn.jsdelivr.net` was blocked by `style-src` CSP directive
2. JavaScript from `cdn.jsdelivr.net` was blocked by `script-src` CSP directive  
3. `SwaggerUIBundle` was not defined because the script was blocked

## Solution Overview

The fix consists of multiple components working together:

### 1. Updated Security Middleware (`backend/middleware/security.py`)

- **Dynamic CSP Headers**: Different CSP policies for Swagger UI routes vs. regular routes
- **CDN Allowance**: Permits `https://cdn.jsdelivr.net` for Swagger UI routes
- **Fallback Support**: Graceful degradation if CDN resources fail

### 2. Swagger Configuration (`backend/config_swagger.py`)

- **Centralized CSP Management**: Single source of truth for CSP directives
- **Route Detection**: Automatic identification of Swagger UI routes
- **Enhanced Error Handling**: User-friendly error messages and retry mechanisms

### 3. Custom Swagger UI (`backend/main.py`)

- **Custom Docs Endpoint**: Replaces default FastAPI docs with CSP-compatible version
- **Error Recovery**: Built-in retry logic and diagnostic information
- **Fallback HTML**: Graceful degradation when CDN resources are blocked

### 4. Local Asset Support (`backend/scripts/setup_swagger_ui.py`)

- **Asset Downloading**: Script to download Swagger UI assets locally
- **Fallback Mechanism**: Local assets as backup when CDN is blocked
- **Docker Integration**: Automatic setup during container build

### 5. Updated Docker Configuration (`Dockerfile`)

- **Static Asset Directory**: Proper directory structure for local assets
- **Build-time Setup**: Automatic Swagger UI asset preparation
- **Permission Management**: Correct file permissions for static serving

## File Changes Summary

### Modified Files:
- `backend/middleware/security.py` - Updated CSP header logic
- `backend/main.py` - Added custom Swagger UI endpoint and CORS configuration
- `Dockerfile` - Added static asset setup
- `backend/requirements.txt` - Added necessary dependencies

### New Files:
- `backend/config_swagger.py` - Swagger UI configuration management
- `backend/scripts/setup_swagger_ui.py` - Local asset setup script
- `backend/test_swagger_csp_fix.py` - Comprehensive testing script

## CSP Configuration Details

### Standard Routes (non-Swagger):
```
default-src 'self'; 
script-src 'self' 'unsafe-inline' 'unsafe-eval'; 
style-src 'self' 'unsafe-inline'; 
img-src 'self' data: https:; 
font-src 'self'; 
connect-src 'self' https://api.google.com https://generativelanguage.googleapis.com
```

### Swagger UI Routes:
```
default-src 'self'; 
script-src 'self' 'unsafe-inline' 'unsafe-eval' https://cdn.jsdelivr.net; 
style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; 
img-src 'self' data: https:; 
font-src 'self' https://cdn.jsdelivr.net; 
connect-src 'self' https://api.google.com https://generativelanguage.googleapis.com https://cdn.jsdelivr.net
```

## CORS Configuration

Updated CORS middleware to support Swagger UI:
- **Origins**: Includes `"*"` for Swagger UI compatibility
- **Methods**: Added `"OPTIONS"` for preflight requests
- **Headers**: Allows all headers for Swagger UI functionality

## Usage Instructions

### Development Setup

1. **Install Dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Setup Swagger UI Assets** (optional, for local fallback):
   ```bash
   python scripts/setup_swagger_ui.py
   ```

3. **Start the Server**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Access Swagger UI**:
   - Main documentation: `http://localhost:8000/docs`
   - OpenAPI schema: `http://localhost:8000/openapi.json`
   - ReDoc: `http://localhost:8000/redoc`

### Production Deployment (Cloud Run)

1. **Build Docker Image**:
   ```bash
   docker build -t kkt-web-backend .
   ```

2. **Deploy to Cloud Run**:
   ```bash
   gcloud run deploy kkt-web-backend --image gcr.io/PROJECT-ID/kkt-web-backend --platform managed
   ```

3. **Access Documentation**:
   - Swagger UI: `https://YOUR-URL/docs`
   - OpenAPI JSON: `https://YOUR-URL/openapi.json`

## Testing

### Automated Testing

Run the comprehensive test suite:
```bash
cd backend
python test_swagger_csp_fix.py
```

This will test:
- CSP headers for different endpoints
- CORS configuration
- Swagger UI functionality
- OpenAPI schema accessibility

### Manual Testing

1. **Browser Console Check**:
   - Open `http://localhost:8000/docs`
   - Check browser console for CSP errors
   - Verify no blocked resources

2. **Network Tab Check**:
   - Open browser developer tools
   - Check Network tab for failed requests
   - Verify CDN resources load successfully

3. **Functionality Test**:
   - Try API endpoints through Swagger UI
   - Verify authentication works
   - Test different HTTP methods

## Troubleshooting

### Common Issues and Solutions

#### 1. CSP Errors in Browser Console
**Problem**: Still seeing CSP violations
**Solution**: 
- Check if security middleware is properly loaded
- Verify route detection is working
- Ensure `config_swagger.py` is importable

#### 2. Swagger UI Not Loading
**Problem**: Blank page or loading errors
**Solution**:
- Check if CDN is accessible from your network
- Run local asset setup script
- Verify CORS headers are present

#### 3. Docker Build Failures
**Problem**: Asset setup fails during build
**Solution**:
- Check network connectivity during build
- Verify `requests` dependency is installed
- Use fallback CDN configuration

#### 4. Cloud Run Deployment Issues
**Problem**: Documentation not accessible in production
**Solution**:
- Verify Cloud Run allows outbound connections to CDN
- Check if static files are properly mounted
- Ensure CSP headers are correctly configured

### Debug Mode

Enable debug logging by setting environment variable:
```bash
export DEBUG=True
```

This will provide additional logging for:
- CSP header generation
- Route detection
- Asset loading attempts

## Security Considerations

### CSP Best Practices
- **Principle of Least Privilege**: Only allow necessary domains
- **Route-Specific Policies**: Different CSP for different route types
- **Fallback Mechanisms**: Graceful degradation when resources fail

### CORS Security
- **Development vs Production**: Different origins for different environments
- **Method Restrictions**: Only allow necessary HTTP methods
- **Header Validation**: Proper header validation for security

## Performance Optimization

### CDN Benefits
- **Caching**: Browser caching of static assets
- **Geographic Distribution**: Faster load times globally
- **Reduced Server Load**: Offloading static asset serving

### Local Fallback
- **Offline Capability**: Works without internet connectivity
- **Faster Local Development**: No external dependencies
- **Reliability**: Reduces external dependency risks

## Future Enhancements

### Potential Improvements
1. **Asset Versioning**: Automatic version management for local assets
2. **Multiple CDN Support**: Fallback to alternative CDNs
3. **Asset Optimization**: Minification and compression of local assets
4. **Security Headers**: Additional security headers like HSTS
5. **Monitoring**: Automated monitoring of CSP violations

### Configuration Options
- Environment-based CSP configuration
- Custom CDN endpoints
- Asset caching strategies
- Security level adjustments

## Support and Maintenance

### Regular Maintenance Tasks
1. **Update Swagger UI Version**: Regular updates to latest version
2. **Review CSP Policies**: Periodic security review
3. **Monitor CDN Status**: Check CDN availability and performance
4. **Test Compatibility**: Ensure compatibility with new browser versions

### Monitoring and Alerting
- CSP violation reporting
- CDN availability monitoring
- Performance metrics tracking
- Error rate monitoring

## Conclusion

This comprehensive fix addresses the Swagger UI CSP issues while maintaining security best practices and providing robust fallback mechanisms. The solution is designed to work seamlessly in both development and production environments, with proper error handling and user feedback.

The modular approach allows for easy maintenance and future enhancements while ensuring the API documentation remains accessible and functional across different deployment scenarios.