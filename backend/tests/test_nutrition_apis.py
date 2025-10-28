"""
Test script for nutrition API services
Run this to verify your API integrations are working
"""

import asyncio
from backend.services.nutrition.openfoodfacts_service import OpenFoodFactsService
from backend.services.nutrition.usda_fooddata_service import USDAFoodDataService
from backend.services.nutrition.unified_nutrition_service import UnifiedNutritionService
from backend.services.nutrition.mynutriweb_service import MyNutriWebService
from backend.services.nutrition.dietmate_service import DietMateService


def test_open_food_facts():
    """Test Open Food Facts API (no key required)"""
    print("\n" + "="*60)
    print("Testing Open Food Facts API")
    print("="*60)
    
    service = OpenFoodFactsService()
    
    # Test 1: Search by name
    print("\n1. Searching for 'Nutella'...")
    results = service.search_products("Nutella", limit=3)
    if results:
        print(f"✅ Found {len(results)} products")
        for i, product in enumerate(results, 1):
            print(f"\n   Product {i}:")
            print(f"   Name: {product['name']}")
            print(f"   Brand: {product['brand']}")
            print(f"   Calories: {product['nutrition']['calories']} kcal/100g")
            print(f"   Nutri-Score: {product['nutriscore_grade']}")
    else:
        print("❌ No results found")
    
    # Test 2: Search by barcode
    print("\n2. Searching by barcode '3017620422003' (Nutella)...")
    product = service.get_product_by_barcode("3017620422003")
    if product:
        print(f"✅ Found product: {product['name']}")
        print(f"   Calories: {product['nutrition']['calories']} kcal/100g")
        print(f"   Protein: {product['nutrition']['protein']}g")
        print(f"   Carbs: {product['nutrition']['carbohydrates']}g")
        print(f"   Fat: {product['nutrition']['fat']}g")
    else:
        print("❌ Product not found")


def test_usda_fooddata():
    """Test USDA FoodData Central API (requires free API key)"""
    print("\n" + "="*60)
    print("Testing USDA FoodData Central API")
    print("="*60)
    
    service = USDAFoodDataService()
    
    if not service.is_configured():
        print("⚠️  USDA API key not configured")
        print("   Get a free key at: https://fdc.nal.usda.gov/api-key-signup.html")
        print("   Add to .env: USDA_API_KEY=your_key_here")
        return
    
    # Test: Search for chicken
    print("\n1. Searching for 'chicken breast'...")
    results = service.search_foods("chicken breast", limit=3)
    if results:
        print(f"✅ Found {len(results)} foods")
        for i, food in enumerate(results, 1):
            print(f"\n   Food {i}:")
            print(f"   Name: {food['name']}")
            print(f"   Category: {food['category']}")
            print(f"   Calories: {food['nutrition'].get('calories', 'N/A')} kcal/100g")
            print(f"   Protein: {food['nutrition'].get('protein', 'N/A')}g")
    else:
        print("❌ No results found")


def test_unified_service():
    """Test Unified Nutrition Service (uses all APIs)"""
    print("\n" + "="*60)
    print("Testing Unified Nutrition Service")
    print("="*60)
    
    service = UnifiedNutritionService()
    
    test_foods = [
        ("Grilled Chicken Breast", "fresh"),
        ("Coca Cola", "packaged"),
        ("Brown Rice", "generic"),
        ("Apple", "fresh")
    ]
    
    for food_name, food_type in test_foods:
        print(f"\n🔍 Searching for: {food_name} (type: {food_type})")
        result = service.get_nutrition_data(food_name, food_type=food_type)
        
        if result:
            print(f"✅ Found in: {result['source']}")
            print(f"   Name: {result['name']}")
            nutrition = result.get('nutrition', {})
            print(f"   Calories: {nutrition.get('calories', 'N/A')} kcal")
            print(f"   Protein: {nutrition.get('protein', 'N/A')}g")
            print(f"   Carbs: {nutrition.get('carbohydrates', 'N/A')}g")
            print(f"   Fat: {nutrition.get('fat', 'N/A')}g")
        else:
            print(f"❌ Not found")


def test_search_all():
    """Test searching across all sources"""
    print("\n" + "="*60)
    print("Testing Multi-Source Search")
    print("="*60)
    
    service = UnifiedNutritionService()
    
    query = "banana"
    print(f"\n🔍 Searching all sources for: {query}")
    results = service.search_all_sources(query, limit=5)
    
    if results:
        print(f"✅ Found {len(results)} results across all sources")
        
        # Group by source
        by_source = {}
        for result in results:
            source = result.get('source', 'Unknown')
            if source not in by_source:
                by_source[source] = []
            by_source[source].append(result)
        
        for source, items in by_source.items():
            print(f"\n   {source}: {len(items)} results")
            for item in items[:2]:  # Show first 2 from each source
                print(f"      - {item['name']}")
    else:
        print("❌ No results found")


def test_malaysian_databases():
    """Test Malaysian food databases"""
    print("\n" + "="*60)
    print("Testing Malaysian Food Databases")
    print("="*60)
    
    # Test MyNutriWeb
    print("\n1. Testing MyNutriWeb 2.0...")
    mynutriweb = MyNutriWebService()
    
    malaysian_foods = ["Nasi Lemak", "Roti Canai", "Rendang"]
    for food in malaysian_foods:
        print(f"\n   Searching for: {food}")
        results = mynutriweb.search_foods(food, limit=1)
        if results:
            result = results[0]
            print(f"   ✅ Found: {result['name']}")
            print(f"      Name (Malay): {result.get('name_malay', 'N/A')}")
            print(f"      Calories: {result['nutrition']['calories']} kcal/100g")
            print(f"      Source: {result['source']}")
        else:
            print(f"   ❌ Not found")
    
    # Test DietMate
    print("\n2. Testing DietMate Malaysia...")
    dietmate = DietMateService()
    
    print("\n   Searching for: Nasi Kerabu")
    results = dietmate.search_foods("Nasi Kerabu", limit=1)
    if results:
        result = results[0]
        print(f"   ✅ Found: {result['name']}")
        print(f"      Halal: {result.get('halal', 'N/A')}")
        print(f"      Spice Level: {result.get('spice_level', 'N/A')}")
        print(f"      Calories: {result['nutrition']['calories']} kcal/100g")
    
    # Test meal recommendations
    print("\n3. Testing Meal Recommendations...")
    recommendations = dietmate.get_meal_recommendations("breakfast", "balanced")
    if recommendations:
        print(f"   ✅ Found {len(recommendations)} breakfast recommendations")
        for rec in recommendations[:3]:
            print(f"      - {rec['name']}")


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("🧪 NUTRITION API TESTING SUITE")
    print("="*60)
    
    try:
        # Test individual services
        test_open_food_facts()
        test_usda_fooddata()
        test_malaysian_databases()
        
        # Test unified service
        test_unified_service()
        test_search_all()
        
        print("\n" + "="*60)
        print("✅ Testing Complete!")
        print("="*60)
        print("\nNext steps:")
        print("1. If USDA tests failed, get a free API key")
        print("2. Add USDA_API_KEY to your .env file")
        print("3. Malaysian databases work out of the box!")
        print("4. Restart your backend server")
        print("5. Test the API endpoints with curl or Postman")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
