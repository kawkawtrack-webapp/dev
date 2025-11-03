"""
Backend Services Module
Centralized access to all backend services organized by category
"""

# AI & ML Services
from .ai_ml import EmotionDetectionService, GeminiService, GeminiMealRecognitionService

# Nutrition Services  
from .nutrition import (
    UnifiedNutritionService,
    MyNutriWebService,
    NutriWebService,
    OpenFoodFactsService,
    USDAFoodDataService,
    DietMateService,
    MalaysianFoodDatabase
)

# Core Services
from .core import create_access_token, get_current_user, ImageService

# Agent Services
from .agents import (
    AgentManager,
    FitnessGuruAgent,
    FoodNutritionistAgent,
    HealthGuruAgent
)

# Backward compatibility - keep the old emotion detection service import
# from .emotion_detection_service import EmotionDetectionService as LegacyEmotionDetectionService

__all__ = [
    # AI & ML
    'EmotionDetectionService',
    'GeminiService',
    'GeminiMealRecognitionService',
    
    # Nutrition
    'UnifiedNutritionService',
    'MyNutriWebService', 
    'NutriWebService',
    'OpenFoodFactsService',
    'USDAFoodDataService',
    'DietMateService',
    'MalaysianFoodDatabase',
    
    # Core Services
    'create_access_token',
    'get_current_user',
    'ImageService',
    
    # Agents
    'AgentManager',
    'FitnessGuruAgent',
    'FoodNutritionistAgent',
    'HealthGuruAgent',
    
    # Legacy
    'LegacyEmotionDetectionService'
]