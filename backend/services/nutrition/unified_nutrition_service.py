"""
Unified Nutrition Service
Intelligently routes nutrition queries to the best available API

MEAL SCANNER: Uses ONLY Malaysian APIs (MyNutriWeb + DietMate)
ANALYSIS: Uses ALL APIs (Malaysian prioritized, then international)
"""

from typing import Dict, List, Optional
import logging
from .openfoodfacts_service import OpenFoodFactsService
from .usda_fooddata_service import USDAFoodDataService
from .mynutriweb_service import MyNutriWebService
from .dietmate_service import DietMateService
from .nutriweb_service import NutriWebService

logger = logging.getLogger(__name__)


class UnifiedNutritionService:
    """
    Unified service that intelligently routes to best API
    based on food type and usage context

    MEAL SCANNER Priority (Malaysian ONLY):
    1. NutriWeb API (First Priority - Official Malaysian API with key)
    2. MyNutriWeb 2.0 (Second Priority - Official Malaysian DB)
    3. DietMate Malaysia (Third Priority - Local DB)
    4. STOP - No other APIs used for scanner

    ANALYSIS Priority (ALL APIs):
    1. NutriWeb API (Malaysian foods - with API key)
    2. MyNutriWeb 2.0 (Malaysian foods)
    3. DietMate Malaysia (Malaysian foods)
    4. Open Food Facts (Barcode/Packaged foods)
    5. USDA FoodData Central (International foods)
    6. FatSecret (Fallback)
    """

    def __init__(self):
        self.off_service = OpenFoodFactsService()
        self.usda_service = USDAFoodDataService()
        self.mynutriweb_service = MyNutriWebService()
        self.dietmate_service = DietMateService()
        self.nutriweb_service = NutriWebService()

        logger.info("Unified Nutrition Service initialized")
        logger.info(f"NutriWeb API configured: {self.nutriweb_service.is_configured()}")
        logger.info(f"USDA configured: {self.usda_service.is_configured()}")
        logger.info(f"MyNutriWeb configured: {self.mynutriweb_service.is_configured()}")
        logger.info(f"DietMate configured: {self.dietmate_service.is_configured()}")

    def get_nutrition_for_scanner(self, food_name: str) -> Optional[Dict]:
        """
        Get nutrition data for MEAL SCANNER ONLY
        Uses ONLY Malaysian APIs (NutriWeb + MyNutriWeb + DietMate)

        Args:
            food_name: Name of the food

        Returns:
            Standardized nutrition data from Malaysian sources only
        """
        logger.info(f"🔍 MEAL SCANNER: Searching Malaysian APIs for: {food_name}")

        # Priority 1: NutriWeb API (Official Malaysian API with key)
        if self.nutriweb_service.is_configured():
            results = self.nutriweb_service.search_foods(food_name, limit=1)
            if results:
                logger.info(f"✅ SCANNER: Found in NutriWeb API: {results[0]['name']}")
                results[0]["is_malaysian_food"] = True
                results[0]["source"] = "NutriWeb API"
                results[0]["scanner_approved"] = True
                return results[0]

        # Priority 2: MyNutriWeb 2.0 (Official Malaysian DB)
        results = self.mynutriweb_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"✅ SCANNER: Found in MyNutriWeb: {results[0]['name']}")
            results[0]["is_malaysian_food"] = True
            results[0]["source"] = "MyNutriWeb 2.0"
            results[0]["scanner_approved"] = True
            return results[0]

        # Priority 3: DietMate Malaysia
        results = self.dietmate_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"✅ SCANNER: Found in DietMate: {results[0]['name']}")
            results[0]["is_malaysian_food"] = True
            results[0]["source"] = "DietMate Malaysia"
            results[0]["scanner_approved"] = True
            return results[0]

        # STOP HERE - Meal scanner uses ONLY Malaysian APIs
        logger.warning(f"⚠️ SCANNER: No Malaysian food data found for: {food_name}")
        return None

    def get_nutrition_data(
        self,
        food_name: str,
        barcode: Optional[str] = None,
        food_type: str = "generic",
        prefer_malaysian: bool = False,
        for_scanner: bool = False,
    ) -> Optional[Dict]:
        """
        Get nutrition data for ANALYSIS (uses ALL APIs)

        Args:
            food_name: Name of the food
            barcode: Optional barcode for packaged foods
            food_type: "packaged", "fresh", "generic", "restaurant", "malaysian"
            prefer_malaysian: Prioritize Malaysian food databases
            for_scanner: If True, uses ONLY Malaysian APIs

        Returns:
            Standardized nutrition data with source information
        """

        # If called from meal scanner, use Malaysian APIs only
        if for_scanner:
            return self.get_nutrition_for_scanner(food_name)

        # Strategy 0: ALWAYS try Malaysian databases FIRST (TOP PRIORITY)
        logger.info(f"🇲🇾 ANALYSIS: Checking Malaysian databases first for: {food_name}")

        # Try NutriWeb API first (official Malaysian API with key)
        if self.nutriweb_service.is_configured():
            results = self.nutriweb_service.search_foods(food_name, limit=1)
            if results:
                logger.info(f"✅ Found Malaysian food in NutriWeb API: {results[0]['name']}")
                # Add Malaysian food indicator
                results[0]["is_malaysian_food"] = True
                results[0]["detected_as"] = f"Malaysian food: {results[0]['name']}"
                return results[0]

        # Try MyNutriWeb (official Malaysian database)
        results = self.mynutriweb_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"✅ Found Malaysian food in MyNutriWeb: {results[0]['name']}")
            # Add Malaysian food indicator
            results[0]["is_malaysian_food"] = True
            results[0]["detected_as"] = f"Malaysian food: {results[0]['name']}"
            return results[0]

        # Try DietMate Malaysia
        results = self.dietmate_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"✅ Found Malaysian food in DietMate: {results[0]['name']}")
            # Add Malaysian food indicator
            results[0]["is_malaysian_food"] = True
            results[0]["detected_as"] = f"Malaysian food: {results[0]['name']}"
            return results[0]

        # Strategy 1: If barcode provided, try Open Food Facts first
        if barcode:
            logger.info(f"Searching by barcode: {barcode}")
            result = self.off_service.get_product_by_barcode(barcode)
            if result:
                logger.info(f"Found product by barcode: {result['name']}")
                result["detected_as"] = f"Packaged product: {result['name']}"
                return result

        # Strategy 2: For packaged foods, try Open Food Facts (ANALYSIS ONLY)
        if food_type == "packaged":
            logger.info(f"ANALYSIS: Searching packaged food in OFF: {food_name}")
            results = self.off_service.search_products(food_name, limit=1)
            if results:
                logger.info(
                    f"✅ ANALYSIS: Found in Open Food Facts: {results[0]['name']}"
                )
                results[0]["detected_as"] = f"Packaged food: {results[0]['name']}"
                results[0]["analysis_only"] = True
                return results[0]

        # Strategy 3: For fresh/generic foods, try USDA
        if food_type in ["fresh", "generic"]:
            if self.usda_service.is_configured():
                logger.info(f"Searching USDA database: {food_name}")
                results = self.usda_service.search_foods(food_name, limit=1)
                if results:
                    logger.info(f"Found in USDA: {results[0]['name']}")
                    results[0]["detected_as"] = f"Fresh food: {results[0]['name']}"
                    return results[0]
            else:
                logger.warning("USDA API not configured, skipping")

        # Strategy 4: Try Malaysian databases as secondary option (fallback)
        logger.info(f"Trying Malaysian databases as fallback: {food_name}")
        results = self.mynutriweb_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"Found in MyNutriWeb (fallback): {results[0]['name']}")
            results[0]["is_malaysian_food"] = True
            results[0]["detected_as"] = f"Malaysian food: {results[0]['name']}"
            return results[0]

        results = self.dietmate_service.search_foods(food_name, limit=1)
        if results:
            logger.info(f"Found in DietMate (fallback): {results[0]['name']}")
            results[0]["is_malaysian_food"] = True
            results[0]["detected_as"] = f"Malaysian food: {results[0]['name']}"
            return results[0]

        # Strategy 5: Try Open Food Facts as tertiary option
        logger.info(f"Trying Open Food Facts as fallback: {food_name}")
        results = self.off_service.search_products(food_name, limit=1)
        if results:
            logger.info(f"Found in Open Food Facts: {results[0]['name']}")
            results[0]["detected_as"] = f"International food: {results[0]['name']}"
            return results[0]

        logger.warning(f"No nutrition data found for: {food_name}")
        return None

    def _is_malaysian_food(self, food_name: str) -> bool:
        """
        Detect if food name is Malaysian

        Args:
            food_name: Food name to check

        Returns:
            True if likely Malaysian food
        """
        malaysian_keywords = [
            "nasi",
            "mee",
            "laksa",
            "rendang",
            "satay",
            "roti",
            "kuih",
            "lemak",
            "goreng",
            "ayam",
            "ikan",
            "sambal",
            "kerabu",
            "ulam",
            "cendol",
            "teh tarik",
            "milo",
            "char kway",
            "asam pedas",
            "percik",
            "dagang",
            "rebus",
            "bakar",
            "canai",
            "tissue",
        ]

        food_lower = food_name.lower()
        return any(keyword in food_lower for keyword in malaysian_keywords)

    def search_all_sources(self, query: str, limit: int = 5) -> List[Dict]:
        """
        Search across all available sources and return combined results

        Args:
            query: Search query
            limit: Maximum results per source

        Returns:
            Combined list of results from all sources
        """
        results = []

        # Search Malaysian databases first
        logger.info(f"Searching MyNutriWeb for: {query}")
        mynutriweb_results = self.mynutriweb_service.search_foods(query, limit=limit)
        results.extend(mynutriweb_results)

        logger.info(f"Searching DietMate for: {query}")
        dietmate_results = self.dietmate_service.search_foods(query, limit=limit)
        results.extend(dietmate_results)

        # Search Open Food Facts
        logger.info(f"Searching Open Food Facts for: {query}")
        off_results = self.off_service.search_products(query, limit=limit)
        results.extend(off_results)

        # Search USDA if configured
        if self.usda_service.is_configured():
            logger.info(f"Searching USDA for: {query}")
            usda_results = self.usda_service.search_foods(query, limit=limit)
            results.extend(usda_results)

        # Sort by confidence and return top results
        results.sort(key=lambda x: x.get("confidence", 0), reverse=True)
        return results[
            : limit * 3
        ]  # Return more results since we're combining more sources

    def get_detailed_nutrition(
        self, food_name: str, portion_grams: float = 100.0
    ) -> Optional[Dict]:
        """
        Get detailed nutrition data adjusted for portion size

        Args:
            food_name: Name of the food
            portion_grams: Portion size in grams

        Returns:
            Nutrition data adjusted for portion size
        """
        base_data = self.get_nutrition_data(food_name)

        if not base_data:
            return None

        # Adjust nutrition values for portion size
        # Base data is per 100g, so multiply by (portion_grams / 100)
        multiplier = portion_grams / 100.0

        adjusted_nutrition = {}
        for key, value in base_data.get("nutrition", {}).items():
            if isinstance(value, (int, float)):
                adjusted_nutrition[key] = round(value * multiplier, 2)
            else:
                adjusted_nutrition[key] = value

        return {
            **base_data,
            "nutrition": adjusted_nutrition,
            "portion_grams": portion_grams,
            "note": f"Nutrition values adjusted for {portion_grams}g portion",
        }

    def compare_foods(self, food_names: List[str]) -> List[Dict]:
        """
        Compare nutrition data for multiple foods

        Args:
            food_names: List of food names to compare

        Returns:
            List of nutrition data for comparison
        """
        results = []

        for food_name in food_names:
            data = self.get_nutrition_data(food_name)
            if data:
                results.append(data)

        return results
