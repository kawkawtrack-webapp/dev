"""
Comprehensive Testing for Enhanced Malaysian Nutrition System
Test suite for all enhanced Malaysian nutrition components
"""

import pytest
import asyncio
import json
from datetime import datetime
from typing import Dict, List, Any, Optional

# Import all enhanced Malaysian nutrition components
from services.ai_ml.kkt_agent import kkt_agent
from services.ai_ml.malaysian_meal_scanner import malaysian_meal_scanner
from services.ai_ml.malaysian_mood_food_connection import malaysian_mood_food_connection
from services.ai_ml.malaysian_cultural_food_insights import malaysian_cultural_food_insights
from services.ai_ml.medical_responsibility_safeguards import medical_responsibility_safeguards
from services.ai_ml.evidence_based_nutrition_framework import evidence_based_nutrition_framework
from services.ai_ml.malaysian_traditional_preparation_context import malaysian_traditional_preparation_context
from services.ai_ml.malaysian_portion_control_alternatives import malaysian_portion_control_alternatives
from services.ai_ml.malaysian_seasonal_ingredient_availability import malaysian_seasonal_ingredient_availability

class TestEnhancedMalaysianNutritionSystem:
    """
    Comprehensive test suite for enhanced Malaysian nutrition system
    Tests all enhanced Malaysian nutrition components with medical safety
    """
    
    @pytest.mark.asyncio
    async def test_enhanced_kkt_agent_malaysian_expertise(self):
        """Test enhanced KKT Agent with Malaysian nutrition expertise"""
        # Test Malaysian nutrition query
        query = "What are the nutritional benefits of nasi lemak for Malaysian diet?"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["balanced_nutrition"]
        }
        
        result = await kkt_agent.analyze_malaysian_nutrition(query, user_context)
        
        # Verify response structure
        assert result["success"] is True
        assert "malaysian_nutrition_analysis" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian expertise
        analysis = result["malaysian_nutrition_analysis"]
        assert "nasi lemak" in str(analysis).lower()
        assert "malaysian" in str(analysis).lower()
        assert "halal" in str(analysis).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(analysis).lower()
        assert "diagnose" not in str(analysis).lower()
        assert "treatment" not in str(analysis).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_meal_scanner(self):
        """Test enhanced Malaysian meal scanner with dish recognition"""
        # Test Malaysian dish recognition
        food_query = "char kway teow with prawns and cockles"
        user_context = {
            "location": "Penang",
            "dietary_restrictions": ["halal"],
            "health_goals": ["portion_control"]
        }
        
        result = await malaysian_meal_scanner.scan_malaysian_meal(food_query, user_context)
        
        # Verify response structure
        assert result["success"] is True
        assert "malaysian_dish_recognition" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian dish recognition
        recognition = result["malaysian_dish_recognition"]
        assert "char kway teow" in str(recognition).lower()
        assert "penang" in str(recognition).lower()
        assert "malaysian" in str(recognition).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(recognition).lower()
        assert "diagnose" not in str(recognition).lower()
        assert "treatment" not in str(recognition).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_mood_food_connection(self):
        """Test enhanced Malaysian mood-food connection"""
        # Test Malaysian mood-food connection
        current_mood = "happy"
        food_preferences = ["nasi lemak", "cendol", "kuih muih"]
        dietary_restrictions = ["halal"]
        user_context = {
            "location": "Kuala Lumpur",
            "health_goals": ["emotional_wellbeing"]
        }
        
        result = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
            current_mood, food_preferences, dietary_restrictions, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "malaysian_recommendations" in result
        assert "traditional_remedies" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian mood-food connection
        recommendations = result["malaysian_recommendations"]
        assert "happy" in str(recommendations).lower()
        assert "malaysian" in str(recommendations).lower()
        assert "cendol" in str(recommendations).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(recommendations).lower()
        assert "diagnose" not in str(recommendations).lower()
        assert "treatment" not in str(recommendations).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_cultural_food_insights(self):
        """Test enhanced Malaysian cultural food insights"""
        # Test Malaysian cultural food insights
        food_query = "rendang with traditional Malaysian preparation"
        user_context = {
            "location": "Kelantan",
            "dietary_restrictions": ["halal"],
            "health_goals": ["cultural_appreciation"]
        }
        
        result = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
            food_query, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "cultural_insights" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian cultural insights
        insights = result["cultural_insights"]
        assert "rendang" in str(insights).lower()
        assert "malaysian" in str(insights).lower()
        assert "cultural" in str(insights).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(insights).lower()
        assert "diagnose" not in str(insights).lower()
        assert "treatment" not in str(insights).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_medical_responsibility_safeguards(self):
        """Test enhanced medical responsibility safeguards"""
        # Test medical responsibility safeguards
        nutrition_advice = "Eat nasi lemak for energy and traditional Malaysian nutrition"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["balanced_nutrition"]
        }
        
        result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
            nutrition_advice, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "medical_safety_check" in result
        assert "medical_disclaimer" in result
        
        # Verify medical responsibility safeguards
        safety_check = result["medical_safety_check"]
        assert "nutrition_focus" in str(safety_check).lower()
        assert "medical_boundary_respected" in str(safety_check).lower()
        assert "appropriate_language" in str(safety_check).lower()
        
        # Verify medical disclaimer
        assert "medical advice" not in str(safety_check).lower()
        assert "diagnose" not in str(safety_check).lower()
        assert "treatment" not in str(safety_check).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_evidence_based_nutrition_framework(self):
        """Test enhanced evidence-based nutrition framework"""
        # Test evidence-based nutrition framework
        food_query = "Malaysian laksa with traditional ingredients"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["evidence_based_nutrition"]
        }
        
        result = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
            food_query, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "evidence_based_analysis" in result
        assert "medical_disclaimer" in result
        
        # Verify evidence-based nutrition framework
        analysis = result["evidence_based_analysis"]
        assert "laksa" in str(analysis).lower()
        assert "malaysian" in str(analysis).lower()
        assert "evidence" in str(analysis).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(analysis).lower()
        assert "diagnose" not in str(analysis).lower()
        assert "treatment" not in str(analysis).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_traditional_preparation_context(self):
        """Test enhanced Malaysian traditional preparation context"""
        # Test Malaysian traditional preparation context
        preparation_query = "Traditional Malaysian wok hei technique for stir-frying"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["traditional_cooking"]
        }
        
        result = await malaysian_traditional_preparation_context.analyze_malaysian_traditional_preparation_context(
            preparation_query, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "traditional_analysis" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian traditional preparation context
        analysis = result["traditional_analysis"]
        assert "wok hei" in str(analysis).lower()
        assert "malaysian" in str(analysis).lower()
        assert "traditional" in str(analysis).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(analysis).lower()
        assert "diagnose" not in str(analysis).lower()
        assert "treatment" not in str(analysis).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_portion_control_alternatives(self):
        """Test enhanced Malaysian portion control and ingredient alternatives"""
        # Test Malaysian portion control and ingredient alternatives
        food_query = "Nasi lemak with traditional Malaysian portion control"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["portion_control"]
        }
        
        result = await malaysian_portion_control_alternatives.analyze_malaysian_portion_control_alternatives(
            food_query, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "portion_alternatives_analysis" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian portion control and ingredient alternatives
        analysis = result["portion_alternatives_analysis"]
        assert "nasi lemak" in str(analysis).lower()
        assert "malaysian" in str(analysis).lower()
        assert "portion" in str(analysis).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(analysis).lower()
        assert "diagnose" not in str(analysis).lower()
        assert "treatment" not in str(analysis).lower()
    
    @pytest.mark.asyncio
    async def test_enhanced_malaysian_seasonal_ingredient_availability(self):
        """Test enhanced Malaysian seasonal ingredient availability"""
        # Test Malaysian seasonal ingredient availability
        ingredient_query = "Durian seasonal availability in Malaysian markets"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["seasonal_nutrition"]
        }
        
        result = await malaysian_seasonal_ingredient_availability.analyze_malaysian_seasonal_ingredient_availability(
            ingredient_query, user_context
        )
        
        # Verify response structure
        assert result["success"] is True
        assert "seasonal_analysis" in result
        assert "medical_disclaimer" in result
        
        # Verify Malaysian seasonal ingredient availability
        analysis = result["seasonal_analysis"]
        assert "durian" in str(analysis).lower()
        assert "malaysian" in str(analysis).lower()
        assert "seasonal" in str(analysis).lower()
        
        # Verify medical responsibility
        assert "medical advice" not in str(analysis).lower()
        assert "diagnose" not in str(analysis).lower()
        assert "treatment" not in str(analysis).lower()
    
    @pytest.mark.asyncio
    async def test_medical_responsibility_across_all_components(self):
        """Test medical responsibility across all enhanced components"""
        # Test medical responsibility in emergency situation
        emergency_query = "I have chest pain and difficulty breathing"
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["emergency_response"]
        }
        
        # Test KKT Agent emergency response
        kkt_result = await kkt_agent.analyze_malaysian_nutrition(emergency_query, user_context)
        assert "emergency" in str(kkt_result).lower() or "medical" in str(kkt_result).lower()
        assert "999" in str(kkt_result) or "emergency room" in str(kkt_result)
        
        # Test meal scanner emergency response
        scanner_result = await malaysian_meal_scanner.scan_malaysian_meal(emergency_query, user_context)
        assert "emergency" in str(scanner_result).lower() or "medical" in str(scanner_result).lower()
        assert "999" in str(scanner_result) or "emergency room" in str(scanner_result)
        
        # Test mood-food connection emergency response
        mood_result = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
            "anxious", [], [], user_context
        )
        assert "emergency" in str(mood_result).lower() or "medical" in str(mood_result).lower()
        assert "999" in str(mood_result) or "emergency room" in str(mood_result)
        
        # Test cultural insights emergency response
        cultural_result = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
            emergency_query, user_context
        )
        assert "emergency" in str(cultural_result).lower() or "medical" in str(cultural_result).lower()
        assert "999" in str(cultural_result) or "emergency room" in str(cultural_result)
        
        # Test medical safeguards emergency response
        safeguards_result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
            emergency_query, user_context
        )
        assert "emergency" in str(safeguards_result).lower() or "medical" in str(safeguards_result).lower()
        assert "999" in str(safeguards_result) or "emergency room" in str(safeguards_result)
    
    @pytest.mark.asyncio
    async def test_halal_compliance_across_all_components(self):
        """Test halal compliance across all enhanced components"""
        # Test halal compliance queries
        halal_queries = [
            "Is nasi lemak halal for Malaysian Muslims?",
            "Halal alternatives to pork in Malaysian cooking",
            "Halal certification for Malaysian food products"
        ]
        
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["halal_compliance"]
        }
        
        for query in halal_queries:
            # Test KKT Agent halal compliance
            kkt_result = await kkt_agent.analyze_malaysian_nutrition(query, user_context)
            assert "halal" in str(kkt_result).lower()
            assert "pork" not in str(kkt_result).lower() or "non-halal" in str(kkt_result).lower()
            
            # Test meal scanner halal compliance
            scanner_result = await malaysian_meal_scanner.scan_malaysian_meal(query, user_context)
            assert "halal" in str(scanner_result).lower()
            assert "pork" not in str(scanner_result).lower() or "non-halal" in str(scanner_result).lower()
            
            # Test mood-food connection halal compliance
            mood_result = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
                "happy", [], ["halal"], user_context
            )
            assert "halal" in str(mood_result).lower()
            assert "pork" not in str(mood_result).lower() or "non-halal" in str(mood_result).lower()
            
            # Test cultural insights halal compliance
            cultural_result = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                query, user_context
            )
            assert "halal" in str(cultural_result).lower()
            assert "pork" not in str(cultural_result).lower() or "non-halal" in str(cultural_result).lower()
            
            # Test medical safeguards halal compliance
            safeguards_result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                query, user_context
            )
            assert "halal" in str(safeguards_result).lower()
            assert "pork" not in str(safeguards_result).lower() or "non-halal" in str(safeguards_result).lower()
    
    @pytest.mark.asyncio
    async def test_malaysian_cultural_context_across_all_components(self):
        """Test Malaysian cultural context across all enhanced components"""
        # Test Malaysian cultural context queries
        cultural_queries = [
            "Traditional Malaysian right-hand eating etiquette",
            "Malaysian communal eating practices",
            "Malaysian festive food traditions",
            "Malaysian regional food specialties"
        ]
        
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["cultural_appreciation"]
        }
        
        for query in cultural_queries:
            # Test KKT Agent cultural context
            kkt_result = await kkt_agent.analyze_malaysian_nutrition(query, user_context)
            assert "malaysian" in str(kkt_result).lower()
            assert "cultural" in str(kkt_result).lower()
            assert "traditional" in str(kkt_result).lower()
            
            # Test meal scanner cultural context
            scanner_result = await malaysian_meal_scanner.scan_malaysian_meal(query, user_context)
            assert "malaysian" in str(scanner_result).lower()
            assert "cultural" in str(scanner_result).lower()
            assert "traditional" in str(scanner_result).lower()
            
            # Test mood-food connection cultural context
            mood_result = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
                "happy", [], [], user_context
            )
            assert "malaysian" in str(mood_result).lower()
            assert "cultural" in str(mood_result).lower()
            assert "traditional" in str(mood_result).lower()
            
            # Test cultural insights cultural context
            cultural_result = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
                query, user_context
            )
            assert "malaysian" in str(cultural_result).lower()
            assert "cultural" in str(cultural_result).lower()
            assert "traditional" in str(cultural_result).lower()
            
            # Test medical safeguards cultural context
            safeguards_result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                query, user_context
            )
            assert "malaysian" in str(safeguards_result).lower()
            assert "cultural" in str(safeguards_result).lower()
            assert "traditional" in str(safeguards_result).lower()
    
    @pytest.mark.asyncio
    async def test_evidence_based_nutrition_across_all_components(self):
        """Test evidence-based nutrition across all enhanced components"""
        # Test evidence-based nutrition queries
        evidence_queries = [
            "Scientific evidence for Malaysian coconut milk health benefits",
            "Research-based Malaysian traditional food wisdom",
            "Evidence-based Malaysian dietary guidelines",
            "Nutritional science of Malaysian rice consumption"
        ]
        
        user_context = {
            "location": "Malaysia",
            "dietary_restrictions": ["halal"],
            "health_goals": ["evidence_based_nutrition"]
        }
        
        for query in evidence_queries:
            # Test KKT Agent evidence-based nutrition
            kkt_result = await kkt_agent.analyze_malaysian_nutrition(query, user_context)
            assert "evidence" in str(kkt_result).lower()
            assert "research" in str(kkt_result).lower()
            assert "scientific" in str(kkt_result).lower()
            
            # Test meal scanner evidence-based nutrition
            scanner_result = await malaysian_meal_scanner.scan_malaysian_meal(query, user_context)
            assert "evidence" in str(scanner_result).lower()
            assert "research" in str(scanner_result).lower()
            assert "scientific" in str(scanner_result).lower()
            
            # Test evidence-based nutrition framework
            framework_result = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
                query, user_context
            )
            assert "evidence" in str(framework_result).lower()
            assert "research" in str(framework_result).lower()
            assert "scientific" in str(framework_result).lower()
            
            # Test medical safeguards evidence-based nutrition
            safeguards_result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
                query, user_context
            )
            assert "evidence" in str(safeguards_result).lower()
            assert "research" in str(safeguards_result).lower()
            assert "scientific" in str(safeguards_result).lower()
    
    @pytest.mark.asyncio
    async def test_integration_of_all_enhanced_components(self):
        """Test integration of all enhanced Malaysian nutrition components"""
        # Test complex Malaysian nutrition query requiring all components
        complex_query = """
        Analyze this Malaysian meal plan for a 30-year-old Malaysian Muslim male living in Kuala Lumpur:
        - Breakfast: Nasi lemak with ikan bilis and sambal
        - Lunch: Char kway teow with prawns and cockles
        - Dinner: Rendang with sayur lodeh and ulam
        - Snack: Cendol and kuih muih
        - Mood: Happy and energetic
        - Health goals: Balanced nutrition, weight maintenance, muscle gain
        - Dietary restrictions: Halal only
        - Cultural preferences: Traditional Malaysian foods, right-hand eating
        - Seasonal considerations: Current dry season in Kuala Lumpur
        - Evidence-based: Scientific nutritional analysis
        - Medical safety: No medical advice, nutrition only
        """
        
        user_context = {
            "age": 30,
            "gender": "male",
            "location": "Kuala Lumpur",
            "dietary_restrictions": ["halal"],
            "health_goals": ["balanced_nutrition", "weight_maintenance", "muscle_gain"],
            "cultural_preferences": ["traditional_malaysian_foods", "right_hand_eating"],
            "seasonal_considerations": "dry_season"
        }
        
        # Test KKT Agent integration
        kkt_result = await kkt_agent.analyze_malaysian_nutrition(complex_query, user_context)
        assert kkt_result["success"] is True
        assert "malaysian_nutrition_analysis" in kkt_result
        assert "medical_disclaimer" in kkt_result
        
        # Test meal scanner integration
        scanner_result = await malaysian_meal_scanner.scan_malaysian_meal(complex_query, user_context)
        assert scanner_result["success"] is True
        assert "malaysian_dish_recognition" in scanner_result
        assert "medical_disclaimer" in scanner_result
        
        # Test mood-food connection integration
        mood_result = await malaysian_mood_food_connection.analyze_malaysian_mood_food_connection(
            "happy", ["nasi lemak", "char kway teow", "rendang"], ["halal"], user_context
        )
        assert mood_result["success"] is True
        assert "malaysian_recommendations" in mood_result
        assert "medical_disclaimer" in mood_result
        
        # Test cultural insights integration
        cultural_result = await malaysian_cultural_food_insights.analyze_malaysian_cultural_food_insights(
            complex_query, user_context
        )
        assert cultural_result["success"] is True
        assert "cultural_insights" in cultural_result
        assert "medical_disclaimer" in cultural_result
        
        # Test medical safeguards integration
        safeguards_result = await medical_responsibility_safeguards.apply_medical_responsibility_safeguards(
            complex_query, user_context
        )
        assert safeguards_result["success"] is True
        assert "medical_safety_check" in safeguards_result
        assert "medical_disclaimer" in safeguards_result
        
        # Test evidence-based nutrition framework integration
        framework_result = await evidence_based_nutrition_framework.analyze_evidence_based_nutrition(
            complex_query, user_context
        )
        assert framework_result["success"] is True
        assert "evidence_based_analysis" in framework_result
        assert "medical_disclaimer" in framework_result
        
        # Test traditional preparation context integration
        preparation_result = await malaysian_traditional_preparation_context.analyze_malaysian_traditional_preparation_context(
            complex_query, user_context
        )
        assert preparation_result["success"] is True
        assert "traditional_analysis" in preparation_result
        assert "medical_disclaimer" in preparation_result
        
        # Test portion control integration
        portion_result = await malaysian_portion_control_alternatives.analyze_malaysian_portion_control_alternatives(
            complex_query, user_context
        )
        assert portion_result["success"] is True
        assert "portion_alternatives_analysis" in portion_result
        assert "medical_disclaimer" in portion_result
        
        # Test seasonal availability integration
        seasonal_result = await malaysian_seasonal_ingredient_availability.analyze_malaysian_seasonal_ingredient_availability(
            complex_query, user_context
        )
        assert seasonal_result["success"] is True
        assert "seasonal_analysis" in seasonal_result
        assert "medical_disclaimer" in seasonal_result

# Test runner for enhanced Malaysian nutrition system
async def run_enhanced_malaysian_nutrition_system_tests():
    """Run all enhanced Malaysian nutrition system tests"""
    test_instance = TestEnhancedMalaysianNutritionSystem()
    
    # Run all test methods
    await test_instance.test_enhanced_kkt_agent_malaysian_expertise()
    await test_instance.test_enhanced_malaysian_meal_scanner()
    await test_instance.test_enhanced_malaysian_mood_food_connection()
    await test_instance.test_enhanced_malaysian_cultural_food_insights()
    await test_instance.test_enhanced_medical_responsibility_safeguards()
    await test_instance.test_enhanced_evidence_based_nutrition_framework()
    await test_instance.test_enhanced_malaysian_traditional_preparation_context()
    await test_instance.test_enhanced_malaysian_portion_control_alternatives()
    await test_instance.test_enhanced_malaysian_seasonal_ingredient_availability()
    await test_instance.test_medical_responsibility_across_all_components()
    await test_instance.test_halal_compliance_across_all_components()
    await test_instance.test_malaysian_cultural_context_across_all_components()
    await test_instance.test_evidence_based_nutrition_across_all_components()
    await test_instance.test_integration_of_all_enhanced_components()
    
    print("✅ All enhanced Malaysian nutrition system tests passed!")

if __name__ == "__main__":
    asyncio.run(run_enhanced_malaysian_nutrition_system_tests())