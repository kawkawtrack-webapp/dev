# Product Overview

KawKaw Track is a comprehensive full-stack wellness tracking application with AI-powered insights for nutrition, mood, and lifestyle management.

## Core Features

- **Smart Nutrition Tracking**: AI-powered meal recognition using Google Gemini with multi-source nutrition data
  - 🇲🇾 **Malaysian Food Support**: MyNutriWeb 2.0 (official Malaysian database) + DietMate Malaysia
  - 🌍 **International Foods**: Open Food Facts (2.8M+ products), USDA FoodData Central (1M+ foods)
  - 🔍 **Smart Routing**: Automatically selects best API based on food type
  - 📱 **Barcode Scanning**: Instant product lookup via barcode
  - 🍽️ **Meal Recommendations**: Malaysian meal suggestions by meal type and dietary preference
  
- **Meal Scanner**: Camera-based food recognition with automatic nutritional analysis
  - AI-powered food detection
  - Portion size estimation
  - Real-time nutrition calculation
  - Support for Malaysian and international cuisines
  
- **Malaysian Food Features** 🇲🇾:
  - Halal status information
  - Spice level indicators
  - Malay and English food names
  - Popular Malaysian dishes (Nasi Lemak, Rendang, Roti Canai, etc.)
  - Cultural relevance and local preferences
  
- **Wellness Journal**: Mood tracking and emotional wellness monitoring with emotion detection
- **AI Buddy**: Conversational AI health coaching using Gemini
- **Activity Management**: Track daily activities, exercises, and lifestyle habits
- **Rewards System**: Gamified experience with badges and achievements
- **Community Features**: Social aspects with forums and user interactions
- **Insights Dashboard**: Data visualization and progress tracking with charts

## User Experience

- Demo mode available for exploring features without registration
- Responsive design optimized for desktop, tablet, and mobile
- Real-time updates and live data synchronization
- Modern UI with smooth animations using Framer Motion

## Target Users

Health-conscious individuals seeking comprehensive wellness tracking with AI assistance for nutrition planning, mood monitoring, and lifestyle improvement.

### Primary Markets
- **Malaysian Users**: Local food database with cultural relevance, halal status, and familiar dishes
- **International Users**: Global food database with 3.8M+ products and fresh food data
- **Health Enthusiasts**: Detailed nutrition tracking with AI-powered insights
- **Diet Planners**: Meal recommendations and nutrition comparison tools

## Nutrition Data Sources

### 🇲🇾 Malaysian Databases
1. **MyNutriWeb 2.0** - Official Malaysian Ministry of Health food composition database
2. **DietMate Malaysia** - Malaysian meal planning with halal certification and spice levels

### 🌍 International Databases
3. **Open Food Facts** - 2.8M+ products worldwide with barcode support
4. **USDA FoodData Central** - 1M+ foods, best for fresh ingredients
5. **FatSecret** - Fallback nutrition database

### Smart Features
- **Auto-detection**: Recognizes Malaysian foods by keywords (nasi, mee, rendang, etc.)
- **Multi-source search**: Queries all databases simultaneously
- **Confidence scoring**: Ranks results by data quality
- **Fallback system**: Always returns data even if primary source fails
