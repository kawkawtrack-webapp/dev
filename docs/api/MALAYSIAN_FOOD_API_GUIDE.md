# 🇲🇾 Malaysian Food API Integration Guide

## Overview

Your meal scanner now supports **Malaysian food databases** with accurate nutrition data for local foods!

### Integrated APIs:
1. **MyNutriWeb 2.0** - Official Malaysian Food Composition Database
2. **DietMate Malaysia** - Malaysian diet planning and nutrition service

---

## 🎯 Features

### MyNutriWeb 2.0
- ✅ Official Malaysian Ministry of Health database
- ✅ Comprehensive Malaysian food data
- ✅ Supports Malay and English names
- ✅ Accurate nutrition information
- ✅ Works out of the box (fallback database included)

### DietMate Malaysia
- ✅ Malaysian-specific foods
- ✅ Halal status information
- ✅ Spice level indicators
- ✅ Meal recommendations
- ✅ Dietary preferences support
- ✅ Works out of the box (fallback database included)

---

## 📊 Supported Malaysian Foods

### Rice Dishes (Nasi)
- Nasi Lemak
- Nasi Goreng
- Nasi Kerabu
- Nasi Dagang
- Nasi Ulam

### Noodle Dishes (Mee)
- Char Kway Teow
- Laksa
- Mee Goreng
- Mee Rebus

### Meat Dishes
- Rendang Chicken (Rendang Ayam)
- Satay Chicken (Satay Ayam)
- Ayam Percik
- Asam Pedas Fish (Ikan Asam Pedas)
- Ikan Bakar

### Bread & Pastries
- Roti Canai
- Roti Tissue (Roti Tisu)

### Desserts & Beverages
- Cendol
- Kuih Lapis
- Teh Tarik
- Milo Dinosaur

---

## 🔧 API Endpoints

### 1. Search Malaysian Foods

**Endpoint:** `GET /api/food/malaysian/search/{query}`

**Example:**
```bash
curl "http://localhost:8000/api/food/malaysian/search/nasi%20lemak"
```

**Response:**
```json
{
  "success": true,
  "data": {
    "name": "Nasi Lemak",
    "name_malay": "Nasi Lemak",
    "category": "Rice Dishes",
    "nutrition": {
      "calories": 292,
      "protein": 6.5,
      "carbohydrates": 42.0,
      "fat": 11.0,
      "fiber": 1.5,
      "sodium": 0.4
    },
    "source": "MyNutriWeb 2.0 (Malaysia)",
    "confidence": 0.9,
    "country": "Malaysia"
  }
}
```

---

### 2. Get Meal Recommendations

**Endpoint:** `GET /api/food/malaysian/recommendations`

**Parameters:**
- `meal_type`: breakfast, lunch, dinner, snack
- `dietary_preference`: balanced, low-carb, high-protein, vegetarian

**Example:**
```bash
curl "http://localhost:8000/api/food/malaysian/recommendations?meal_type=breakfast&dietary_preference=balanced"
```

**Response:**
```json
{
  "success": true,
  "meal_type": "breakfast",
  "dietary_preference": "balanced",
  "recommendations": [
    {
      "name": "Nasi Lemak",
      "name_malay": "Nasi Lemak",
      "nutrition": {...},
      "halal": true,
      "spice_level": "mild"
    },
    {
      "name": "Roti Canai",
      "name_malay": "Roti Canai",
      "nutrition": {...},
      "halal": true,
      "spice_level": "none"
    }
  ]
}
```

---

### 3. Get Popular Malaysian Foods

**Endpoint:** `GET /api/food/malaysian/popular`

**Example:**
```bash
curl "http://localhost:8000/api/food/malaysian/popular"
```

**Response:**
```json
{
  "success": true,
  "count": 9,
  "popular_foods": [
    {
      "name": "Nasi Lemak",
      "nutrition": {...}
    },
    {
      "name": "Roti Canai",
      "nutrition": {...}
    },
    ...
  ]
}
```

---

### 4. Smart Search (Auto-detects Malaysian foods)

**Endpoint:** `POST /api/food/search-nutrition`

The unified search automatically detects Malaysian foods and routes to the appropriate database!

**Example:**
```bash
curl -X POST "http://localhost:8000/api/food/search-nutrition?query=rendang&food_type=malaysian"
```

**Malaysian Keywords Auto-Detection:**
The system automatically detects these keywords:
- nasi, mee, laksa, rendang, satay, roti, kuih
- lemak, goreng, ayam, ikan, sambal, kerabu, ulam
- cendol, teh tarik, milo, char kway, asam pedas
- percik, dagang, rebus, bakar, canai, tissue

---

## 🧪 Testing

### Test Python Services

```bash
cd backend
python test_nutrition_apis.py
```

This will test:
- ✅ MyNutriWeb 2.0
- ✅ DietMate Malaysia
- ✅ Meal recommendations
- ✅ Auto-detection of Malaysian foods

---

### Test with cURL

**Search for Nasi Lemak:**
```bash
curl "http://localhost:8000/api/food/malaysian/search/nasi%20lemak"
```

**Search for Rendang:**
```bash
curl "http://localhost:8000/api/food/malaysian/search/rendang"
```

**Get breakfast recommendations:**
```bash
curl "http://localhost:8000/api/food/malaysian/recommendations?meal_type=breakfast"
```

**Get popular foods:**
```bash
curl "http://localhost:8000/api/food/malaysian/popular"
```

---

## 📱 Frontend Integration

### Example: Search Malaysian Food

```javascript
// In your React component
const searchMalaysianFood = async (foodName) => {
  try {
    const response = await fetch(
      `http://localhost:8000/api/food/malaysian/search/${encodeURIComponent(foodName)}`
    );
    
    const data = await response.json();
    
    if (data.success) {
      console.log('Found:', data.data.name);
      console.log('Malay name:', data.data.name_malay);
      console.log('Calories:', data.data.nutrition.calories);
      console.log('Halal:', data.data.halal);
      
      return data.data;
    }
  } catch (error) {
    console.error('Search failed:', error);
  }
};

// Usage
searchMalaysianFood('nasi lemak');
```

---

### Example: Get Meal Recommendations

```javascript
const getMalaysianRecommendations = async (mealType = 'lunch') => {
  try {
    const response = await fetch(
      `http://localhost:8000/api/food/malaysian/recommendations?meal_type=${mealType}`
    );
    
    const data = await response.json();
    
    if (data.success) {
      return data.recommendations;
    }
  } catch (error) {
    console.error('Failed to get recommendations:', error);
  }
};

// Usage
const breakfastIdeas = await getMalaysianRecommendations('breakfast');
```

---

### Example: Enhanced Meal Scanner

```javascript
// In MealScannerPage.jsx
const analyzeWithMalaysianSupport = async (detectedFoods) => {
  const enhanced = await Promise.all(
    detectedFoods.map(async (food) => {
      try {
        // Check if it's a Malaysian food
        const isMalaysian = checkIfMalaysian(food.name);
        
        const endpoint = isMalaysian 
          ? `/api/food/malaysian/search/${encodeURIComponent(food.name)}`
          : `/api/food/search-nutrition?query=${encodeURIComponent(food.name)}`;
        
        const response = await fetch(`http://localhost:8000${endpoint}`);
        const data = await response.json();
        
        if (data.success) {
          return {
            ...food,
            nutrition: data.data.nutrition,
            source: data.data.source,
            halal: data.data.halal,
            spice_level: data.data.spice_level,
            enhanced: true
          };
        }
        
        return food;
      } catch (error) {
        console.error('Nutrition lookup failed:', error);
        return food;
      }
    })
  );
  
  return enhanced;
};

const checkIfMalaysian = (foodName) => {
  const malaysianKeywords = [
    'nasi', 'mee', 'laksa', 'rendang', 'satay', 'roti',
    'lemak', 'goreng', 'ayam', 'ikan'
  ];
  
  const nameLower = foodName.toLowerCase();
  return malaysianKeywords.some(keyword => nameLower.includes(keyword));
};
```

---

## 🎨 UI Components

### Display Malaysian Food Info

```jsx
const MalaysianFoodCard = ({ food }) => {
  return (
    <div className="malaysian-food-card">
      <h3>{food.name}</h3>
      {food.name_malay && (
        <p className="malay-name">{food.name_malay}</p>
      )}
      
      <div className="badges">
        {food.halal && (
          <span className="badge halal">✓ Halal</span>
        )}
        {food.spice_level && (
          <span className={`badge spice-${food.spice_level}`}>
            🌶️ {food.spice_level}
          </span>
        )}
      </div>
      
      <div className="nutrition">
        <div className="nutrition-item">
          <span className="label">Calories</span>
          <span className="value">{food.nutrition.calories} kcal</span>
        </div>
        <div className="nutrition-item">
          <span className="label">Protein</span>
          <span className="value">{food.nutrition.protein}g</span>
        </div>
        <div className="nutrition-item">
          <span className="label">Carbs</span>
          <span className="value">{food.nutrition.carbohydrates}g</span>
        </div>
        <div className="nutrition-item">
          <span className="label">Fat</span>
          <span className="value">{food.nutrition.fat}g</span>
        </div>
      </div>
      
      <p className="source">Source: {food.source}</p>
    </div>
  );
};
```

---

## 📊 Data Structure

### Malaysian Food Object

```javascript
{
  "food_id": "my_001",
  "name": "Nasi Lemak",
  "name_malay": "Nasi Lemak",
  "category": "Rice Dishes",
  "nutrition": {
    "calories": 292,
    "protein": 6.5,
    "carbohydrates": 42.0,
    "sugars": 2.0,
    "fat": 11.0,
    "saturated_fat": 5.5,
    "fiber": 1.5,
    "sodium": 0.4
  },
  "halal": true,
  "spice_level": "mild",  // none, mild, medium, hot
  "source": "MyNutriWeb 2.0 (Malaysia)",
  "confidence": 0.9,
  "country": "Malaysia"
}
```

---

## 🔍 Search Priority

When searching for Malaysian foods, the system uses this priority:

1. **Malaysian Keywords Detected** → MyNutriWeb + DietMate
2. **Barcode Provided** → Open Food Facts
3. **Packaged Food** → Open Food Facts
4. **Fresh Food** → USDA
5. **Fallback** → All databases

---

## ✅ Benefits

### For Malaysian Users:
- ✅ Accurate local food data
- ✅ Familiar food names (Malay + English)
- ✅ Halal status information
- ✅ Spice level indicators
- ✅ Cultural relevance

### For Developers:
- ✅ Works out of the box (no API keys needed)
- ✅ Automatic Malaysian food detection
- ✅ Fallback databases included
- ✅ Easy integration
- ✅ Comprehensive data

---

## 🚀 Next Steps

1. ✅ Test Malaysian endpoints
2. ✅ Integrate with meal scanner
3. ✅ Add Malaysian food UI components
4. ✅ Test with real Malaysian food images
5. ✅ Add more Malaysian foods to database
6. ✅ Implement meal recommendations UI

---

## 📝 Example Foods to Test

Try searching for these:

**Breakfast:**
- Nasi Lemak
- Roti Canai
- Nasi Dagang

**Lunch/Dinner:**
- Char Kway Teow
- Rendang
- Laksa
- Nasi Goreng

**Snacks:**
- Satay
- Kuih Lapis
- Cendol

**Beverages:**
- Teh Tarik
- Milo Dinosaur

---

## 🎯 Success Indicators

You know it's working when:
- ✅ Malaysian foods return accurate data
- ✅ Malay names display correctly
- ✅ Halal status shows
- ✅ Spice levels indicate correctly
- ✅ Meal recommendations work
- ✅ Auto-detection recognizes Malaysian foods

---

**Selamat mencuba! (Happy trying!)** 🇲🇾
