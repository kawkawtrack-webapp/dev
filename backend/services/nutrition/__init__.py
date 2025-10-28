"""
Nutrition Services Module
Contains all nutrition and food-related services
"""

# Import main nutrition services
from .unified_nutrition_service import UnifiedNutritionService
from .mynutriweb_service import MyNutriWebService
from .nutriweb_service import NutriWebService
from .openfoodfacts_service import OpenFoodFactsService
from .usda_fooddata_service import USDAFoodDataService
from .dietmate_service import DietMateService
from .malaysian_food_database import MalaysianFoodDatabase

__all__ = [
    'UnifiedNutritionService',
    'MyNutriWebService',
    'NutriWebService',
    'OpenFoodFactsService',
    'USDAFoodDataService',
    'DietMateService',
    'MalaysianFoodDatabase'
]