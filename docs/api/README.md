# KawKaw Track - API Documentation Index

## 📚 API Configuration Documentation

This directory contains comprehensive documentation for configuring and managing API keys in the KawKaw Track application.

---

## 🚀 Quick Start

### New Users
Start here for complete API setup:
1. [**API Key Configuration Guide**](./API_KEY_CONFIGURATION_GUIDE.md) - Comprehensive setup instructions
2. [**API Configuration Checklist**](./API_CONFIGURATION_CHECKLIST.md) - Quick verification checklist

### Existing Users
If you're experiencing issues:
1. [**API Key Troubleshooting**](./API_KEY_TROUBLESHOOTING.md) - Common issues and solutions
2. [**Environment Configuration Update**](./ENVIRONMENT_CONFIGURATION_UPDATE.md) - Latest configuration standards

---

## 📋 Documentation Structure

### Primary Documentation
| Document | Purpose | Audience |
|----------|---------|----------|
| [API Key Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md) | Complete setup and configuration guide | All users |
| [API Configuration Checklist](./API_CONFIGURATION_CHECKLIST.md) | Quick setup verification | All users |
| [API Key Troubleshooting](./API_KEY_TROUBLESHOOTING.md) | Issue diagnosis and resolution | All users |

### Configuration Updates
| Document | Purpose | Audience |
|----------|---------|----------|
| [Environment Configuration Update](./ENVIRONMENT_CONFIGURATION_UPDATE.md) | Latest configuration standards | Developers |
| [API Configuration](./API_CONFIGURATION.md) | Legacy API documentation | Reference |

### API-Specific Guides
| Document | Purpose | Audience |
|----------|---------|----------|
| [Malaysian Food API Guide](./MALAYSIAN_FOOD_API_GUIDE.md) | Malaysian food database details | Developers |
| [Nutrition API Index](./NUTRITION_API_INDEX.md) | All nutrition APIs overview | Developers |

---

## 🔑 Key Configuration Standards

### Standardized Environment Variables
```env
# Required - Google Gemini AI
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.0-flash

# Optional - USDA FoodData (international foods only)
USDA_API_KEY=your-usda-api-key-here

# Malaysian APIs - No keys required
# MyNutriWeb 2.0 - Automatic
# DietMate Malaysia - Automatic
```

### Frontend/Backend Consistency
- **Frontend**: Uses `import.meta.env.GEMINI_API_KEY`
- **Backend**: Uses `os.getenv("GEMINI_API_KEY")`
- **Model**: Consistent `gemini-2.0-flash` across both

---

## 🎯 Common Configuration Tasks

### Initial Setup
1. Get Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Copy `env.example` to `.env`
3. Configure API keys in `.env`
4. Follow [Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md)

### Troubleshooting Issues
1. Check [Troubleshooting Guide](./API_KEY_TROUBLESHOOTING.md)
2. Run diagnostic scripts
3. Verify environment variables
4. Test API connections

### Updating Configuration
1. Review [Environment Configuration Update](./ENVIRONMENT_CONFIGURATION_UPDATE.md)
2. Update `.env` file
3. Verify with [Checklist](./API_CONFIGURATION_CHECKLIST.md)

---

## 🧪 Testing and Verification

### Quick Tests
```bash
# Test backend API key
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Key:', bool(os.getenv('GEMINI_API_KEY')))"

# Test Gemini connection
python backend/test_langchain_integration.py

# Test frontend (browser console)
console.log('Key:', import.meta.env.GEMINI_API_KEY ? 'Found' : 'Missing');
```

### Comprehensive Testing
- Run all verification scripts from [Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md)
- Test meal scanner functionality
- Verify AI chat features
- Check error handling

---

## 🔒 Security Best Practices

### Required Practices
- ✅ Never commit `.env` files to version control
- ✅ Use different keys for development/production
- ✅ Rotate keys regularly
- ✅ Monitor API usage

### Environment Security
```gitignore
# Add to .gitignore
.env
.env.local
.env.production
```

### Production Deployment
- Use environment-specific keys
- Implement proper secret management
- Set up usage monitoring
- Configure appropriate rate limits

---

## 📞 Getting Help

### Self-Service Resources
1. **Start with**: [Troubleshooting Guide](./API_KEY_TROUBLESHOOTING.md)
2. **Check**: [Configuration Checklist](./API_CONFIGURATION_CHECKLIST.md)
3. **Review**: [Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md)

### When to Contact Support
- Issues not covered in documentation
- Security concerns about exposed keys
- Multiple services failing simultaneously
- Unclear error messages

### Information to Provide
1. Exact error messages
2. Steps already tried
3. Current configuration (sanitized)
4. Environment details
5. Debug output from test scripts

---

## 📈 Maintenance Schedule

### Monthly
- [ ] Review API usage statistics
- [ ] Check for API deprecations
- [ ] Verify rate limits are appropriate

### Quarterly
- [ ] Rotate API keys
- [ ] Update documentation
- [ ] Review security practices

### As Needed
- [ ] Update model versions
- [ ] Add new API integrations
- [ ] Address reported issues

---

## 🔄 Recent Updates

### Version 3.0 (January 2025)
- ✅ Standardized API key naming across frontend/backend
- ✅ Updated model to `gemini-2.0-flash`
- ✅ Comprehensive troubleshooting guide
- ✅ Security best practices documentation

### Previous Versions
- Version 2.0: Added Malaysian food APIs
- Version 1.0: Initial API configuration

---

## 📚 Additional Resources

### External Documentation
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [USDA FoodData API Documentation](https://fdc.nal.usda.gov/api-guide.html)
- [MyNutriWeb 2.0](https://myhealthdata.moh.gov.my/)

### Internal Resources
- [Project Architecture](../architecture/)
- [Setup Guides](../setup/)
- [Troubleshooting](../troubleshooting/)

---

**Last Updated**: January 2025  
**Documentation Version**: 3.0  
**Next Review**: Monthly or as needed