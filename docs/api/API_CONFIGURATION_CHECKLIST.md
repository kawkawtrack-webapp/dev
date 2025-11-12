# KawKaw Track - API Configuration Checklist

## 🚀 Quick Setup Checklist

### Required API Keys
- [ ] **Google Gemini API Key**
  - [ ] Get key from [Google AI Studio](https://aistudio.google.com/app/apikey)
  - [ ] Add to `.env`: `GEMINI_API_KEY=your-key-here`
  - [ ] Set model: `GEMINI_MODEL=gemini-2.0-flash`
  - [ ] Verify frontend can access: `import.meta.env.GEMINI_API_KEY`
  - [ ] Verify backend can access: `os.getenv("GEMINI_API_KEY")`

### Optional API Keys
- [ ] **USDA FoodData API Key** (for international foods only)
  - [ ] Get key from [USDA](https://fdc.nal.usda.gov/api-key-signup.html)
  - [ ] Add to `.env`: `USDA_API_KEY=your-key-here`

### Malaysian Food APIs (No Keys Required)
- [ ] **MyNutriWeb 2.0** - Automatically available
- [ ] **DietMate Malaysia** - Automatically available

---

## 🔧 Configuration Steps

### 1. Environment Setup
- [ ] Copy `env.example` to `.env`
- [ ] Edit `.env` with actual API keys
- [ ] Add `.env` to `.gitignore`
- [ ] Restart development servers

### 2. Frontend Configuration
- [ ] Update `src/services/geminiService.js` to use `GEMINI_API_KEY`
- [ ] Verify Vite can access environment variables
- [ ] Test frontend API connection

### 3. Backend Configuration
- [ ] Verify all services use `GEMINI_API_KEY`
- [ ] Check model consistency (`gemini-2.0-flash`)
- [ ] Test backend API connection

### 4. Verification Tests
- [ ] Run: `python backend/test_langchain_integration.py`
- [ ] Test meal scanner with Malaysian food
- [ ] Verify AI chat functionality
- [ ] Check error handling for missing keys

---

## 🔒 Security Checklist

### API Key Management
- [ ] No API keys committed to version control
- [ ] Different keys for dev/staging/prod
- [ ] Keys have appropriate permissions
- [ ] Rate limits configured

### Environment Security
- [ ] `.env` in `.gitignore`
- [ ] Production secrets managed securely
- [ ] Access logs monitored
- [ ] Key rotation schedule established

---

## 🧪 Testing Checklist

### Basic Functionality
- [ ] Frontend can load API key
- [ ] Backend can load API key
- [ ] Gemini API responds to requests
- [ ] Meal scanner uses Malaysian APIs

### Error Handling
- [ ] Graceful handling of missing API key
- [ ] Rate limit error handling
- [ ] Network error handling
- [ ] Invalid API key handling

### Integration Tests
- [ ] End-to-end meal scanning flow
- [ ] AI chat functionality
- [ ] Nutrition analysis
- [ ] Emotion detection

---

## 🆘 Common Issues & Solutions

### Issue: API Key Not Found
- [ ] Check `.env` file exists
- [ ] Verify variable name spelling
- [ ] Restart servers after changes
- [ ] Check file permissions

### Issue: Frontend/Backend Mismatch
- [ ] Ensure same variable names
- [ ] Check Vite configuration
- [ ] Verify backend loads `.env`
- [ ] Test both independently

### Issue: Rate Limiting
- [ ] Check current usage
- [ ] Implement caching
- [ ] Adjust rate limits
- [ ] Consider paid tier

---

## 📋 Final Verification

Before deploying to production:
- [ ] All tests passing
- [ ] API keys working in both frontend and backend
- [ ] Error handling implemented
- [ ] Security measures in place
- [ ] Documentation updated
- [ ] Team trained on new configuration

---

## 📞 Support Resources

### Quick Commands
```bash
# Test backend API key
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Key:', bool(os.getenv('GEMINI_API_KEY')))"

# Test Gemini connection
python backend/test_langchain_integration.py

# Check frontend key (browser console)
console.log('Key:', import.meta.env.GEMINI_API_KEY ? 'Found' : 'Missing');
```

### Documentation
- [Full Configuration Guide](./API_KEY_CONFIGURATION_GUIDE.md)
- [API Setup Documentation](../setup/API_SETUP.md)
- [Troubleshooting Guide](../troubleshooting/TROUBLESHOOTING.md)

### Emergency Contacts
- Development Team: [team-contact]
- API Support: [api-provider-support]
- Security Team: [security-contact]

---

**Status**: ✅ Ready for Implementation  
**Last Updated**: January 2025  
**Next Review**: Quarterly