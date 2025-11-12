"""
Unit Tests for Malaysian Nutrition System
Comprehensive tests for Malaysian cuisine analysis, API integration, and LangChain tools
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock
from datetime import datetime

from services.nutrition.dual_api_service import dual_api_service, RateLimiter, CacheManager
from services.ai_ml.gemini_malaysian_integration import gemini_malaysian_integration
from services.ai_ml.langchain_tools.nutrition_tools import (
    NutritionAnalysisTool, 
    RecipeSearchTool, 
    IngredientAnalysisTool,
    MalaysianFoodLookupTool,
    MealPlanningTool
)

class TestDualAPIService:
    """Test cases for Dual API Service"""
    
    @pytest.mark.asyncio
    async def test_analyze_nutrition_nasi_lemak(self):
        """Test nutrition analysis for Nasi Lemak"""
        result = await dual_api_service.analyze_nutrition("nasi lemak")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        assert "data" in result
        assert result["data"]["food_name"] == "nasi lemak"
        assert "coconut milk" in result["data"]["ingredients"]
        assert result["data"]["cultural_context"] == "national_dish"
    
    @pytest.mark.asyncio
    async def test_analyze_nutrition_char_kway_teow(self):
        """Test nutrition analysis for Char Kway Teow"""
        result = await dual_api_service.analyze_nutrition("char kway teow")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        assert "flat_rice_noodles" in result["data"]["ingredients"]
        assert result["data"]["cultural_context"] == "street_food"
    
    @pytest.mark.asyncio
    async def test_analyze_nutrition_unknown_food(self):
        """Test nutrition analysis for unknown food"""
        with patch('services.nutrition.dual_api_service.dual_api_service._call_edamam_api') as mock_edamam:
            mock_edamam.return_value = {
                "success": True,
                "source": "edamam",
                "data": {
                    "food_name": "unknown food",
                    "nutrition_per_100g": {"calories": 100}
                }
            }
            
            result = await dual_api_service.analyze_nutrition("unknown food")
            
            assert result["success"] is True
            assert result["source"] == "edamam"
    
    @pytest.mark.asyncio
    async def test_normalize_malaysian_query(self):
        """Test Malaysian query normalization"""
        # Test dish variations
        assert dual_api_service._normalize_malaysian_query("char koay teow") == "char kway teow"
        assert dual_api_service._normalize_malaysian_query("mee goreng") == "mee goreng"
        assert dual_api_service._normalize_malaysian_query("nasi goreng") == "nasi goreng"
        
        # Test ingredient mapping
        assert "chili_sauce" in dual_api_service._normalize_malaysian_query("sambal")
        assert "shrimp_paste" in dual_api_service._normalize_malaysian_query("belacan")
        assert "fermented_soybean_cake" in dual_api_service._normalize_malaysian_query("tempeh")
    
    @pytest.mark.asyncio
    async def test_search_recipes_malaysian_cuisine(self):
        """Test recipe search with Malaysian cuisine"""
        with patch('services.nutrition.dual_api_service.dual_api_service._search_spoonacular_recipes') as mock_search:
            mock_search.return_value = {
                "success": True,
                "source": "spoonacular",
                "recipes": [
                    {
                        "title": "Malaysian Chicken Curry",
                        "cuisines": ["malaysian", "asian"]
                    }
                ]
            }
            
            result = await dual_api_service.search_recipes("chicken curry", "malaysian")
            
            assert result["success"] is True
            assert len(result["recipes"]) > 0
            assert any("malaysian" in recipe.get("cuisines", []) for recipe in result["recipes"])
    
    @pytest.mark.asyncio
    async def test_search_recipes_halal_filter(self):
        """Test recipe search with halal dietary restriction"""
        with patch('services.nutrition.dual_api_service.dual_api_service._search_spoonacular_recipes') as mock_search:
            mock_search.return_value = {
                "success": True,
                "source": "spoonacular",
                "recipes": [
                    {
                        "title": "Halal Chicken Dish",
                        "vegetarian": False,
                        "vegan": False
                    }
                ]
            }
            
            result = await dual_api_service.search_recipes("chicken", "malaysian", ["halal"])
            
            assert result["success"] is True
            # Verify halal filter was applied (mock should reflect this)
            mock_search.assert_called_once()
    
    def test_get_api_status(self):
        """Test API status retrieval"""
        status = dual_api_service.get_api_status()
        
        assert "edamam" in status
        assert "spoonacular" in status
        assert "cache" in status
        
        # Check structure
        assert "available" in status["edamam"]
        assert "rate_limit_remaining" in status["edamam"]
        assert "status" in status["edamam"]

class TestRateLimiter:
    """Test cases for Rate Limiter"""
    
    def test_rate_limiter_initialization(self):
        """Test rate limiter initialization"""
        limiter = RateLimiter(100, 60)  # 100 requests per minute
        
        assert limiter.max_requests == 100
        assert limiter.time_window == 60
        assert len(limiter.requests) == 0
    
    def test_rate_limiter_allowance(self):
        """Test rate limiter allowance logic"""
        limiter = RateLimiter(2, 3600)  # 2 requests per hour
        
        # First request should be allowed
        assert limiter.is_allowed() is True
        assert len(limiter.requests) == 1
        
        # Second request should be allowed
        assert limiter.is_allowed() is True
        assert len(limiter.requests) == 2
        
        # Third request should be denied
        assert limiter.is_allowed() is False
        assert len(limiter.requests) == 2
    
    def test_time_until_reset(self):
        """Test time until reset calculation"""
        import time
        from datetime import datetime, timedelta
        
        limiter = RateLimiter(1, 60)  # 1 request per minute
        
        # Make a request
        limiter.is_allowed()
        
        # Time until reset should be less than 60 seconds
        reset_time = limiter.time_until_reset()
        assert 0 < reset_time <= 60

class TestCacheManager:
    """Test cases for Cache Manager"""
    
    def test_cache_initialization(self):
        """Test cache manager initialization"""
        cache = CacheManager(1800)  # 30 minutes TTL
        
        assert cache.ttl == 1800
        assert len(cache.cache) == 0
    
    def test_cache_set_and_get(self):
        """Test cache set and get operations"""
        cache = CacheManager(60)
        
        # Set value
        test_data = {"test": "data"}
        cache.set("test_key", "test_api", test_data)
        
        # Get value immediately
        result = cache.get("test_key", "test_api")
        assert result == test_data
    
    def test_cache_expiration(self):
        """Test cache expiration"""
        import time
        from datetime import datetime, timedelta
        
        cache = CacheManager(1)  # 1 second TTL
        
        # Set value
        test_data = {"test": "data"}
        cache.set("expire_key", "test_api", test_data)
        
        # Get immediately should work
        result = cache.get("expire_key", "test_api")
        assert result == test_data
        
        # Wait for expiration
        time.sleep(2)
        
        # Get after expiration should return None
        result = cache.get("expire_key", "test_api")
        assert result is None

class TestGeminiMalaysianIntegration:
    """Test cases for Gemini Malaysian Integration"""
    
    @pytest.mark.asyncio
    async def test_analyze_meal_with_malaysian_context_image(self):
        """Test meal analysis with image and Malaysian context"""
        # Mock image data
        image_data = b"fake_image_data"
        
        with patch('services.ai_ml.gemini_malaysian_integration.gemini_malaysian_integration._analyze_image_with_malaysian_context') as mock_analyze:
            mock_analyze.return_value = {
                "success": True,
                "method": "gemini_vision",
                "analysis": {
                    "identified_foods": ["nasi lemak"],
                    "ingredients": ["rice", "coconut milk", "anchovies"],
                    "cultural_context": {
                        "meal_type": "breakfast",
                        "regional_origin": "nationwide"
                    }
                }
            }
            
            result = await gemini_malaysian_integration.analyze_meal_with_malaysian_context(
                image_data=image_data
            )
            
            assert result["success"] is True
            assert "analysis" in result
            assert "nasi lemak" in result["analysis"]["identified_foods"]
    
    @pytest.mark.asyncio
    async def test_analyze_meal_with_malaysian_context_text(self):
        """Test meal analysis with text query and Malaysian context"""
        with patch('services.ai_ml.gemini_malaysian_integration.gemini_malaysian_integration._analyze_text_with_malaysian_context') as mock_analyze:
            mock_analyze.return_value = {
                "success": True,
                "method": "gemini_text",
                "analysis": {
                    "identified_foods": ["laksa"],
                    "ingredients": ["rice noodles", "coconut milk", "fish"],
                    "cultural_context": {
                        "meal_type": "lunch",
                        "regional_origin": "penang"
                    }
                }
            }
            
            result = await gemini_malaysian_integration.analyze_meal_with_malaysian_context(
                text_query="spicy noodle soup"
            )
            
            assert result["success"] is True
            assert "laksa" in result["analysis"]["identified_foods"]
    
    @pytest.mark.asyncio
    async def test_analyze_food_mood_connection_happy(self):
        """Test mood-food connection analysis for happy mood"""
        with patch('services.ai_ml.gemini_malaysian_integration.gemini_malaysian_integration._get_mood_appropriate_dishes') as mock_dishes:
            mock_dishes.return_value = [
                {
                    "name": "cendol",
                    "mood_suitability": "happy",
                    "cultural_context": {
                        "meal_timing": "dessert",
                        "cultural_significance": "street_food_culture"
                    }
                }
            ]
            
            result = await gemini_malaysian_integration.analyze_food_mood_connection(
                current_mood="happy"
            )
            
            assert result["success"] is True
            assert result["current_mood"] == "happy"
            assert len(result["malaysian_recommendations"]) > 0
    
    @pytest.mark.asyncio
    async def test_analyze_food_mood_connection_stressed(self):
        """Test mood-food connection analysis for stressed mood"""
        with patch('services.ai_ml.gemini_malaysian_integration.gemini_malaysian_integration._get_mood_appropriate_dishes') as mock_dishes:
            mock_dishes.return_value = [
                {
                    "name": "barley drink",
                    "mood_suitability": "stressed",
                    "cultural_context": {
                        "meal_timing": "beverage",
                        "cultural_significance": "traditional_remedy"
                    }
                }
            ]
            
            result = await gemini_malaysian_integration.analyze_food_mood_connection(
                current_mood="stressed"
            )
            
            assert result["success"] is True
            assert result["current_mood"] == "stressed"
    
    def test_map_malaysian_ingredient(self):
        """Test Malaysian ingredient mapping"""
        integration = gemini_malaysian_integration
        
        # Test Malay to English mapping
        assert integration._map_malaysian_ingredient("sambal") == "sambal"
        assert integration._map_malaysian_ingredient("belacan") == "belacan"
        assert integration._map_malaysian_ingredient("tempeh") == "tempeh"
        
        # Test English to Malay mapping (reverse)
        assert "chili_sauce" in integration._map_malaysian_ingredient("chili sauce")
        assert "fermented_shrimp_paste" in integration._map_malaysian_ingredient("shrimp paste")
    
    def test_get_regional_context(self):
        """Test regional context retrieval"""
        integration = gemini_malaysian_integration
        
        # Test Penang dishes
        context = integration._get_regional_context("char kway teow")
        assert context is not None
        assert context["region"] == "penang"
        assert "char kway teow" in context["specialty_dishes"]
        
        # Test Kelantan dishes
        context = integration._get_regional_context("nasi kerabu")
        assert context is not None
        assert context["region"] == "kelantan"
        
        # Test unknown dish
        context = integration._get_regional_context("unknown dish")
        assert context is None

class TestNutritionTools:
    """Test cases for LangChain Nutrition Tools"""
    
    @pytest.mark.asyncio
    async def test_nutrition_analysis_tool(self):
        """Test Nutrition Analysis Tool"""
        tool = NutritionAnalysisTool()
        
        with patch('services.ai_ml.langchain_tools.nutrition_tools.dual_api_service.analyze_nutrition') as mock_analyze:
            mock_analyze.return_value = {
                "success": True,
                "data": {
                    "food_name": "test food",
                    "nutrition_per_100g": {"calories": 150}
                }
            }
            
            result = await tool._arun("test food", portion_size=150.0)
            
            assert result["success"] is True
            assert result["food_query"] == "test food"
            assert "nutrition_data" in result
            assert result["nutrition_data"]["portion_size"] == 150.0
    
    @pytest.mark.asyncio
    async def test_recipe_search_tool(self):
        """Test Recipe Search Tool"""
        tool = RecipeSearchTool()
        
        with patch('services.ai_ml.langchain_tools.nutrition_tools.dual_api_service.search_recipes') as mock_search:
            mock_search.return_value = {
                "success": True,
                "recipes": [
                    {
                        "title": "Test Recipe",
                        "cuisines": ["malaysian"]
                    }
                ]
            }
            
            result = await tool._arun(
                query="test recipe",
                cuisine="malaysian",
                dietary_restrictions=["halal"]
            )
            
            assert result["success"] is True
            assert result["query"] == "test recipe"
            assert result["cuisine"] == "malaysian"
            assert "halal" in result["dietary_restrictions"]
    
    @pytest.mark.asyncio
    async def test_ingredient_analysis_tool(self):
        """Test Ingredient Analysis Tool"""
        tool = IngredientAnalysisTool()
        
        with patch('services.ai_ml.langchain_tools.nutrition_tools.dual_api_service.analyze_nutrition') as mock_analyze:
            mock_analyze.return_value = {
                "success": True,
                "data": {
                    "food_name": "test ingredient",
                    "nutrition_per_100g": {"protein": 20}
                }
            }
            
            result = await tool._arun(
                ingredients=["ingredient1", "ingredient2"],
                combine_nutrition=True
            )
            
            assert result["success"] is True
            assert result["total_ingredients"] == 2
            assert result["successful_analyses"] == 2
            assert "combined_nutrition" in result
    
    @pytest.mark.asyncio
    async def test_malaysian_food_lookup_tool(self):
        """Test Malaysian Food Lookup Tool"""
        tool = MalaysianFoodLookupTool()
        
        with patch('services.ai_ml.langchain_tools.nutrition_tools.malaysian_food_db') as mock_db:
            mock_food = MagicMock()
            mock_food.name = "nasi lemak"
            mock_food.local_name = "nasi lemak"
            mock_food.cultural_significance = "national dish"
            mock_db.find_food.return_value = mock_food
            
            result = await tool._arun("nasi lemak", include_variations=True)
            
            assert result["success"] is True
            assert result["food_info"]["name"] == "nasi lemak"
            assert result["food_info"]["cultural_significance"] == "national dish"
    
    @pytest.mark.asyncio
    async def test_meal_planning_tool(self):
        """Test Meal Planning Tool"""
        tool = MealPlanningTool()
        
        with patch('services.ai_ml.langchain_tools.nutrition_tools.dual_api_service.analyze_nutrition') as mock_analyze:
            mock_analyze.return_value = {
                "success": True,
                "data": {
                    "food_name": "test meal",
                    "nutrition_per_100g": {"calories": 200}
                }
            }
            
            result = await tool._arun("create 7 day meal plan")
            
            assert result["success"] is True
            assert result["query"] == "create 7 day meal plan"
            assert "meal_plan" in result
            assert result["meal_plan"]["duration_days"] == 7

class TestMalaysianDishes:
    """Test cases for specific Malaysian dishes"""
    
    @pytest.mark.asyncio
    async def test_nasi_lemak_analysis(self):
        """Test comprehensive Nasi Lemak analysis"""
        # Test from cache
        result = await dual_api_service.analyze_nutrition("nasi lemak")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        
        data = result["data"]
        assert data["food_name"] == "nasi lemak"
        assert "rice" in data["ingredients"]
        assert "coconut milk" in data["ingredients"]
        assert "anchovies" in data["ingredients"]
        assert "peanuts" in data["ingredients"]
        assert "egg" in data["ingredients"]
        assert "sambal" in data["ingredients"]
        
        # Check nutritional values
        nutrition = data["nutrition_per_100g"]
        assert nutrition["calories"] == 163
        assert nutrition["protein"] == 4.5
        assert nutrition["carbs"] == 23
        assert nutrition["fat"] == 6.5
        
        # Check cultural context
        assert data["cultural_context"] == "national_dish"
        assert data["meal_type"] == "breakfast"
    
    @pytest.mark.asyncio
    async def test_rendang_analysis(self):
        """Test comprehensive Rendang analysis"""
        result = await dual_api_service.analyze_nutrition("rendang")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        
        data = result["data"]
        assert data["food_name"] == "rendang"
        assert "beef" in data["ingredients"]
        assert "coconut milk" in data["ingredients"]
        assert "chili" in data["ingredients"]
        assert "lemongrass" in data["ingredients"]
        assert "galangal" in data["ingredients"]
        
        # Check cultural context
        assert data["cultural_context"] == "festive_food"
        assert data["meal_type"] == "lunch_dinner"
    
    @pytest.mark.asyncio
    async def test_satay_analysis(self):
        """Test comprehensive Satay analysis"""
        result = await dual_api_service.analyze_nutrition("satay")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        
        data = result["data"]
        assert data["food_name"] == "satay"
        assert "chicken" in data["ingredients"] or "beef" in data["ingredients"]
        assert "peanut_sauce" in data["ingredients"]
        assert "turmeric" in data["ingredients"]
        assert "lemongrass" in data["ingredients"]
        
        # Check cultural context
        assert data["cultural_context"] == "street_food"
        assert data["meal_type"] == "snack_dinner"

class TestErrorHandling:
    """Test error handling and edge cases"""
    
    @pytest.mark.asyncio
    async def test_api_failure_fallback(self):
        """Test fallback when primary API fails"""
        with patch('services.nutrition.dual_api_service.dual_api_service._call_edamam_api') as mock_edamam:
            mock_edamam.side_effect = Exception("Edamam API error")
            
            with patch('services.nutrition.dual_api_service.dual_api_service._call_spoonacular_api') as mock_spoonacular:
                mock_spoonacular.return_value = {
                    "success": True,
                    "source": "spoonacular",
                    "data": {"food_name": "fallback result"}
                }
                
                result = await dual_api_service.analyze_nutrition("test food")
                
                assert result["success"] is True
                assert result["source"] == "spoonacular"
    
    @pytest.mark.asyncio
    async def test_rate_limit_handling(self):
        """Test rate limit exceeded handling"""
        # Create rate limiter with low limit
        limiter = RateLimiter(1, 60)  # 1 request per minute
        
        # First request should work
        assert limiter.is_allowed() is True
        
        # Second request should be denied
        assert limiter.is_allowed() is False
        
        # Time until reset should be positive
        reset_time = limiter.time_until_reset()
        assert reset_time > 0
    
    @pytest.mark.asyncio
    async def test_invalid_food_query(self):
        """Test handling of invalid food queries"""
        with patch('services.nutrition.dual_api_service.dual_api_service._call_edamam_api') as mock_edamam:
            mock_edamam.return_value = {
                "success": False,
                "error": "No food found"
            }
            
            result = await dual_api_service.analyze_nutrition("invalid_food_name_12345")
            
            assert result["success"] is False
            assert "error" in result
            assert "suggestions" in result

# Integration tests
class TestEndToEndMalaysianNutrition:
    """End-to-end tests for Malaysian nutrition system"""
    
    @pytest.mark.asyncio
    async def test_full_nutrition_analysis_workflow(self):
        """Test complete nutrition analysis workflow"""
        # Test Malaysian dish
        result = await dual_api_service.analyze_nutrition("nasi lemak")
        
        assert result["success"] is True
        assert result["source"] == "malaysian_cache"
        
        # Verify structure
        assert "data" in result
        assert "timestamp" in result
        
        data = result["data"]
        required_fields = ["food_name", "ingredients", "nutrition_per_100g", "cultural_context"]
        for field in required_fields:
            assert field in data
    
    @pytest.mark.asyncio
    async def test_full_recipe_search_workflow(self):
        """Test complete recipe search workflow"""
        result = await dual_api_service.search_recipes(
            "chicken curry",
            "malaysian",
            ["halal"]
        )
        
        assert result["success"] is True
        assert "recipes" in result
        assert len(result["recipes"]) > 0
        
        # Verify Malaysian context in recipes
        for recipe in result["recipes"]:
            assert "malaysian_context" in recipe

if __name__ == "__main__":
    # Run tests
    pytest.main([__file__])