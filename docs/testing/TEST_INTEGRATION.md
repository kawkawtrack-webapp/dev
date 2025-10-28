# 🧪 Testing the Complete Integration

## Step 1: Test Backend APIs

### Start Backend Server
```bash
cd backend
python main.py
```

Server should start on: `http://localhost:8000`

---

### Test Malaysian Food API

```bash
# Test 1: Search for Nasi Lemak
curl "http://localhost:8000/api/food/malaysian/search/nasi%20lemak"

# Expected Response:
{
  "success": true,
  "data": {
    "name": "Nasi Lemak",
    "name_malay": "Nasi Lemak",
    "nutrition": {
      "calories": 292,
      "protein": 6.5,
      ...
    },
    "halal": true,
    "source": "MyNutriWeb 2.0 (Malaysia)"
  }
}
```

```bash
# Test 2: Get Malaysian Recommendations
curl "http://localhost:8000/api/food/malaysian/recommendations?meal_type=breakfast"

# Expected Response:
{
  "success": true,
  "meal_type": "breakfast",
  "recommendations": [...]
}
```

```bash
# Test 3: Search International Food
curl -X POST "http://localhost:8000/api/food/search-nutrition?query=chicken%20breast&food_type=fresh"

# Expected Response:
{
  "success": true,
  "data": {
    "name": "Chicken breast",
    "nutrition": {...},
    "source": "USDA FoodData Central" or "Open Food Facts"
  }
}
```

---

## Step 2: Test Frontend Integration

### Start Frontend
```bash
# In project root
npm start
```

Frontend should start on: `http://localhost:3000`

---

### Test Meal Scanner

1. **Navigate to Meal Scanner**
   - Go to http://localhost:3000
   - Click "Meal Tracking" → "Meal Scanner"

2. **Upload a Food Image**
   - Click "Upload" button
   - Select an image of food (try Malaysian food like Nasi Lemak)
   - Click "Analyze Now"

3. **Check Results**
   - Wait 5-10 seconds for AI analysis
   - Results modal should appear
   - Check for:
     - ✅ Food names detected
     - ✅ Nutrition data displayed
     - ✅ Malaysian foods show Malay names
     - ✅ Halal badges for Malaysian foods
     - ✅ Spice level indicators
     - ✅ "Enhanced" badge on foods
     - ✅ Source attribution (MyNutriWeb, USDA, etc.)

---

## Step 3: Verify Enhanced Data

### Check Browser Console

Open browser DevTools (F12) and look for:

```
Enhancing foods with nutrition APIs...
Found in MyNutriWeb: Nasi Lemak
Found in USDA: Chicken breast
```

### Check Network Tab

1. Open DevTools → Network tab
2. Analyze a meal
3. Look for API calls to:
   - `/api/food/malaysian/search/...`
   - `/api/food/search-nutrition?...`

---

## Step 4: Test Different Foods

### Malaysian Foods
- Nasi Lemak
- Rendang
- Roti Canai
- Laksa
- Satay

### International Foods
- Chicken breast
- Salmon
- Broccoli
- Rice
- Apple

### Packaged Foods (if you have barcodes)
- Scan barcode or enter manually
- Should route to Open Food Facts

---

## Expected Behavior

### ✅ Success Indicators

1. **Backend Running**
   - Server starts without errors
   - API endpoints respond
   - Test suite passes

2. **Frontend Integration**
   - Meal scanner loads
   - Image upload works
   - AI analysis completes
   - Results modal appears

3. **Enhanced Data**
   - Foods show accurate nutrition
   - Malaysian foods have Malay names
   - Halal status displays
   - Spice levels show
   - Source attribution present

4. **Performance**
   - Analysis completes in 10-20 seconds
   - No errors in console
   - Smooth user experience

---

## Troubleshooting

### Issue: Backend won't start

**Solution:**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Issue: "Module not found" error

**Solution:**
```bash
cd backend
python -c "from services.unified_nutrition_service import UnifiedNutritionService; print('OK')"
```

### Issue: Frontend can't connect to backend

**Check:**
1. Backend is running on port 8000
2. No CORS errors in console
3. API_BASE_URL is correct in .env

**Fix:**
```bash
# In project root .env
REACT_APP_API_BASE_URL=http://localhost:8000
```

### Issue: No enhanced data

**Check:**
1. Backend APIs are responding
2. Network tab shows API calls
3. Console shows "Enhancing foods..." message

**Debug:**
```javascript
// In browser console
fetch('http://localhost:8000/api/food/malaysian/search/nasi%20lemak')
  .then(r => r.json())
  .then(console.log)
```

---

## Quick Test Commands

### Test Everything at Once

```bash
# Terminal 1: Backend
cd backend && python test_nutrition_apis.py

# Terminal 2: Backend Server
cd backend && python main.py

# Terminal 3: Frontend
npm start

# Browser: http://localhost:3000
# Test meal scanner with food images
```

---

## Success Checklist

- [ ] Backend server starts successfully
- [ ] Test suite passes (test_nutrition_apis.py)
- [ ] Malaysian food API responds
- [ ] International food API responds
- [ ] Frontend loads without errors
- [ ] Meal scanner accepts images
- [ ] AI analysis completes
- [ ] Results modal shows enhanced data
- [ ] Malaysian foods show Malay names
- [ ] Halal badges display
- [ ] Spice levels show
- [ ] Source attribution present
- [ ] No console errors
- [ ] Performance is acceptable

---

## Next Steps

Once everything works:

1. ✅ Test with real food images
2. ✅ Try different Malaysian foods
3. ✅ Test international foods
4. ✅ Verify accuracy of nutrition data
5. ✅ Check mobile responsiveness
6. ✅ Test camera capture feature
7. ✅ Verify barcode scanning (if implemented)

---

**Status**: Ready to test! 🚀

Run the commands above and verify each step works correctly.
