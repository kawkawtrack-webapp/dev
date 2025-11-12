import os
import io
import base64
import json
from typing import Dict, List, Optional
from PIL import Image

# LangChain imports
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

from ..nutrition.malaysian_food_database import malaysian_food_db, SpiceLevel, MealType
from ..edamam_client import EdamamClient


class GeminiMealRecognitionService:
    """
    Meal recognition service using LangChain Google Gemini AI for food analysis
    """

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")

        # Use model from environment variable or default to the configured one
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        
        # Timeout configuration
        self.request_timeout = int(os.getenv("GEMINI_REQUEST_TIMEOUT", "60"))  # 60 seconds default
        self.max_retries = int(os.getenv("GEMINI_MAX_RETRIES", "3"))  # 3 retries default

        # Initialize Edamam Client
        self.edamam_client = EdamamClient(
            app_id=os.getenv("EDAMAM_APP_ID"),
            app_key=os.getenv("EDAMAM_APP_KEY")
        )

        # Initialize LangChain ChatGoogleGenerativeAI for vision tasks with explicit timeout
        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=self.api_key,
            temperature=0.3,
            top_p=0.8,
            top_k=40,
            max_output_tokens=8192,
            convert_system_message_to_human=True,
            timeout=self.request_timeout,  # Explicit timeout configuration
            request_timeout=self.request_timeout,  # Additional timeout parameter
        )

        # Initialize output parser
        self.output_parser = StrOutputParser()

    async def analyze_meal_image(self, image_data: bytes) -> Dict:
        """
        Analyze meal image using Google Gemini AI and return food recognition results
        """
        try:
            # Process image
            image = Image.open(io.BytesIO(image_data))

            # Convert to RGB if necessary
            if image.mode != "RGB":
                image = image.convert("RGB")

            # Resize image if too large (OpenRouter has size limits)
            max_size = 1024
            if max(image.size) > max_size:
                ratio = max_size / max(image.size)
                new_size = tuple(int(dim * ratio) for dim in image.size)
                image = image.resize(new_size, Image.Resampling.LANCZOS)

            # Save image for Gemini upload
            buffered = io.BytesIO()
            image.save(buffered, format="JPEG")
            buffered.seek(0)

            # Create the enhanced prompt for comprehensive food analysis with Malaysian food prioritization
            prompt = """
            You are an expert nutritionist and food recognition AI specializing in Malaysian and Southeast Asian cuisine. Analyze this food image with extreme precision and provide detailed nutritional information with enhanced Malaysian food detection.

            🔍 CRITICAL ANALYSIS INSTRUCTIONS:
            1. EXAMINE THE IMAGE CAREFULLY - Look at every detail, color, texture, shape, and cooking method
            2. IDENTIFY ALL VISIBLE FOODS - Don't miss small items, garnishes, or condiments
            3. USE CONTEXT CLUES - Plate style, serving method, utensils, and presentation style
            4. PRIORITIZE ACCURACY - Be precise with food identification and portion estimation
            5. CONSIDER COOKING METHODS - Fried, grilled, steamed, boiled affects nutrition significantly

            🇲🇾 MALAYSIAN FOOD PRIORITY DETECTION:
            First, carefully examine if this image contains any of these popular Malaysian dishes:
            - Nasi Lemak (coconut rice with sambal, anchovies, peanuts, egg)
            - Char Kway Teow (stir-fried flat rice noodles)
            - Rendang (spicy meat curry)
            - Laksa (spicy noodle soup)
            - Satay (grilled meat skewers)
            - Roti Canai (flatbread with curry)
            - Mee Goreng (fried noodles)
            - Nasi Goreng (fried rice)
            - Curry Mee (curry noodle soup)
            - Assam Laksa (sour fish-based noodle soup)
            - Hokkien Mee (prawn noodle soup)
            - Wanton Mee (wonton noodles)
            - Bak Kut Teh (pork rib soup)
            - Cendol (dessert with coconut milk)
            - Teh Tarik (pulled tea)
            - Roti Bakar (toast)
            - Kuih (traditional cakes/snacks)
            - Ayam Penyet (smashed fried chicken)
            - Nasi Kerabu (blue rice salad)
            - Lemang (glutinous rice in bamboo)

            🔍 ENHANCED ANALYSIS REQUIREMENTS:
            1. FOOD IDENTIFICATION: Use Malaysian/local names when possible
            2. COOKING METHOD: Identify wok hei, santan-based, grilled, steamed, etc.
            3. INGREDIENTS: List visible spices, herbs, and traditional ingredients
            4. PORTION ACCURACY: Use visual cues like plate size, utensils for realistic portions
            5. NUTRITIONAL PRECISION: Account for Malaysian cooking methods (coconut milk, palm oil, etc.)
            6. CULTURAL CONTEXT: Include traditional meal timing and cultural significance
            7. HEALTH INSIGHTS: Provide culturally relevant health recommendations

            Return your analysis in this exact JSON format:

            {
                "title": "Health Analysis of [Meal Name]",
                "meta_description": "A brief, SEO-friendly summary of the meal analysis.",
                "executive_summary": {
                    "health_score": 85,
                    "highlights": [
                        "Excellent source of lean protein.",
                        "Rich in fiber and essential vitamins."
                    ],
                    "recommendations": [
                        "Consider a smaller portion of rice to reduce carbohydrates.",
                        "Opt for grilled instead of fried chicken to lower fat content."
                    ]
                },
                "detected_foods": [
                    {
                        "name": "specific food name",
                        "category": "food category (e.g., protein, vegetable, grain, dairy, fruit)",
                        "confidence": 0.95,
                        "estimated_portion_grams": 150,
                        "cooking_method": "preparation method if visible",
                        "ingredients": ["list", "of", "visible", "ingredients"],
                        "nutrition": {
                            "calories": 250,
                            "protein": 25.0,
                            "carbohydrates": 15.0,
                            "fat": 8.0,
                            "saturated_fat": 2.5,
                            "fiber": 3.0,
                            "sugar": 5.0,
                            "sodium": 400,
                            "potassium": 300,
                            "calcium": 50,
                            "iron": 2.0,
                            "vitamin_c": 10,
                            "vitamin_a": 100
                        },
                        "health_benefits": ["list of health benefits"],
                        "allergens": ["potential allergens"],
                        "dietary_tags": ["vegetarian", "gluten-free", "high-protein", etc.]
                    }
                ],
                "total_nutrition": {
                    "calories": 250,
                    "protein": 25.0,
                    "carbohydrates": 15.0,
                    "fat": 8.0,
                    "saturated_fat": 2.5,
                    "fiber": 3.0,
                    "sugar": 5.0,
                    "sodium": 400,
                    "potassium": 300,
                    "calcium": 50,
                    "iron": 2.0,
                    "vitamin_c": 10,
                    "vitamin_a": 100
                },
                "health_analysis": {
                    "health_score": 85,
                    "nutritional_balance": "well-balanced/high-protein/high-carb/high-fat",
                    "calorie_density": "low/moderate/high",
                    "processing_level": "whole/minimally processed/processed/ultra-processed",
                    "meal_timing_suitability": {
                        "breakfast": true,
                        "lunch": true,
                        "dinner": true,
                        "snack": false
                    }
                },
                "health_insights": {
                    "positive_aspects": ["list of healthy aspects"],
                    "areas_for_improvement": ["suggestions for healthier choices"],
                    "recommendations": ["specific dietary recommendations"],
                    "portion_assessment": "appropriate/too large/too small",
                    "malaysian_health_tips": ["culturally relevant health advice"],
                    "traditional_benefits": ["traditional medicinal/health benefits if applicable"],
                    "nutritional_highlights": {
                        "high_in": ["nutrients this meal is particularly rich in"],
                        "good_source_of": ["nutrients this meal provides adequately"],
                        "low_in": ["nutrients this meal lacks"],
                        "calorie_breakdown": {
                            "from_carbs_percent": 45,
                            "from_protein_percent": 25,
                            "from_fat_percent": 30
                        },
                        "micronutrient_analysis": ["key vitamins and minerals present"],
                        "fiber_content_assessment": "high/moderate/low fiber content",
                        "sodium_assessment": "high/moderate/low sodium content",
                        "sugar_content_assessment": "high/moderate/low sugar content"
                    },
                    "cultural_nutrition_wisdom": ["traditional Malaysian beliefs about this food's health benefits"],
                    "modern_nutrition_science": ["what modern nutrition science says about this meal"]
                },
                "meal_context": {
                    "meal_type": "breakfast/lunch/dinner/snack",
                    "cuisine_style": "cuisine type if identifiable",
                    "estimated_prep_time": "cooking time estimate",
                    "complexity": "simple/moderate/complex",
                    "cultural_significance": "cultural or traditional importance if applicable",
                    "regional_origin": "specific Malaysian state/region if identifiable",
                    "traditional_pairing": ["foods traditionally eaten together"]
                },
                "malaysian_context": {
                    "is_malaysian_dish": true,
                    "local_name": "local/Malaysian name if different",
                    "common_variations": ["different regional variations"],
                    "typical_meal_time": "when this is typically consumed in Malaysia",
                    "street_food_indicator": true,
                    "festive_food_indicator": false,
                    "spice_level": "mild/medium/spicy/very spicy",
                    "cultural_details": {
                        "ethnic_origin": "Malay/Chinese/Indian/Peranakan/Indigenous",
                        "historical_significance": "brief history or cultural importance",
                        "traditional_occasions": ["when this food is traditionally served"],
                        "regional_specialties": ["which Malaysian states are famous for this dish"],
                        "cooking_traditions": ["traditional cooking methods or family practices"],
                        "social_context": ["how this food fits into Malaysian social dining"],
                        "ingredient_heritage": ["traditional ingredients and their cultural significance"],
                        "modern_adaptations": ["how the dish has evolved in modern Malaysia"]
                    },
                    "nutritional_traditions": {
                        "traditional_health_beliefs": ["what Malaysians traditionally believe about this food's health effects"],
                        "ayurvedic_properties": ["if applicable, traditional medicine properties"],
                        "tcm_properties": ["if applicable, Traditional Chinese Medicine properties"],
                        "seasonal_consumption": ["when this food is traditionally consumed seasonally"],
                        "life_stage_recommendations": ["traditional recommendations for different age groups"]
                    }
                },
                "confidence": 0.85,
                "analysis_notes": "Detailed description of what you observe in the image"
            }

            CRITICAL ANALYSIS GUIDELINES:
            1. MALAYSIAN FOOD PRIORITIZATION & DETECTION:
               🔍 VISUAL CLUES FOR MALAYSIAN DISHES:
               - Coconut rice (white rice with slight yellow tint) = Nasi Lemak
               - Dark flat noodles with dark soy sauce = Char Kway Teow
               - Thick white noodles in spicy coconut broth = Laksa
               - Skewered grilled meat with peanut sauce = Satay
               - Flaky flatbread with curry dip = Roti Canai
               - Yellow/orange noodles stir-fried = Mee Goreng
               - Banana leaves as plates/wrapping = Traditional Malaysian
               - Sambal (red chili paste) presence = Malaysian indicator
               - Santan (coconut milk) in curries = Malaysian cooking
               - Pandan leaves (green aromatic leaves) = Malaysian desserts

               🥘 COOKING METHOD IDENTIFICATION:
               - Wok hei (breath of wok) - charred edges on noodles/rice
               - Santan-based - creamy coconut milk curries
               - Rendang style - dry curry with thick sauce
               - Gulai style - wet curry with lots of gravy
               - Assam-based - sour tamarind flavoring

               🌶️ SPICE LEVEL INDICATORS:
               - Red oil/chili oil visible = Medium to Spicy
               - Fresh chilies as garnish = Spicy
               - Sambal presence = Medium to Very Spicy
               - Mild appearance with coconut = Usually Mild

            2. ENHANCED FOOD IDENTIFICATION:
               - Identify ALL visible food items, including small garnishes, herbs, and condiments
               - Use Malaysian/local names when possible (e.g., "ayam rendang" not "chicken curry")
               - Identify traditional Malaysian ingredients (lemongrass, galangal, kaffir lime leaves)
               - Note traditional serving methods (banana leaf, clay pot, etc.)
               - Recognize Malaysian condiments (sambal, acar, keropok)

            2. PORTION ESTIMATION:
               - Use visual cues like plate size, utensils, hands for scale
               - Consider typical serving sizes for each food type
               - Be realistic with portion weights in grams

            3. NUTRITIONAL ACCURACY:
               - Provide precise nutritional values based on actual food composition
               - Account for cooking methods (fried foods have more calories/fat)
               - Include micronutrients when significant amounts are present

            4. HEALTH SCORING (1-100):
               - 90-100: Exceptionally healthy (whole foods, balanced macros, nutrient-dense)
               - 80-89: Very healthy (mostly whole foods, good balance)
               - 70-79: Healthy (some processed foods, decent balance)
               - 60-69: Moderately healthy (mixed processed/whole foods)
               - 50-59: Average (typical Western diet)
               - 40-49: Below average (high processed foods, poor balance)
               - 30-39: Unhealthy (mostly processed, high calories/sodium/sugar)
               - 20-29: Very unhealthy (fast food, fried, high sugar)
               - 10-19: Extremely unhealthy (junk food, very high calories/sugar/fat)

            5. COMPREHENSIVE NUTRITIONAL ANALYSIS:
               - Calculate precise calorie breakdown by macronutrient
               - Identify key micronutrients (vitamins A, C, iron, calcium, etc.)
               - Assess fiber content and its health implications
               - Evaluate sodium levels and cardiovascular impact
               - Analyze sugar content and glycemic considerations
               - Provide culturally relevant nutritional wisdom
               - Compare with modern nutrition science findings

            6. MALAYSIAN CULTURAL CONTEXT:
               - Identify ethnic origin and cultural significance
               - Explain traditional health beliefs about the food
               - Mention regional variations and specialties
               - Describe traditional cooking methods and social context
               - Include historical significance and modern adaptations
               - Reference traditional medicine properties if applicable

            7. HEALTH INSIGHTS (BE COMPREHENSIVE YET CONCISE):
                - Provide 3-5 key actionable recommendations
                - Focus on nutritional balance, portion appropriateness, and cultural context
                - Include both traditional wisdom and modern nutrition science
                - Suggest culturally appropriate modifications if needed
                - Keep suggestions practical and respectful of cultural practices

             8. CONFIDENCE SCORING:
               - Be conservative with confidence scores
               - Consider image quality, lighting, and visibility
               - Lower confidence for partially obscured or unclear items
            """

            # Generate response using Google Gemini with vision
            # Add unique identifier to prevent caching and ensure fresh analysis
            import uuid

            unique_id = str(uuid.uuid4())[:8]
            prompt_with_unique = f"{prompt}\n\n[Analysis ID: {unique_id}] - Please analyze this specific image fresh."

            print(f"🤖 Gemini AI Analysis Request - ID: {unique_id}")

            # Prepare image for LangChain vision
            import base64
            image_base64 = base64.b64encode(buffered.getvalue()).decode()
            
            # Create vision message for LangChain
            message = HumanMessage(
                content=[
                    {"type": "text", "text": prompt_with_unique},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            )

            # Generate content with image and prompt using LangChain with enhanced retry logic
            import asyncio
            import time
            
            for attempt in range(self.max_retries + 1):
                try:
                    print(f"🔄 Attempt {attempt + 1}/{self.max_retries + 1} for LangChain Gemini AI request")
                    
                    # Use asyncio.wait_for to enforce timeout
                    response = await asyncio.wait_for(
                        self.llm.ainvoke([message]),
                        timeout=self.request_timeout
                    )
                    break  # Success, exit retry loop
                    
                except asyncio.TimeoutError:
                    error_message = f"Request timed out after {self.request_timeout} seconds"
                    print(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
                    
                    if attempt < self.max_retries:
                        retry_delay = 5 * (2 ** attempt)  # Exponential backoff
                        print(f"🔄 Retrying in {retry_delay} seconds due to timeout...")
                        time.sleep(retry_delay)
                        continue
                    else:
                        # Max retries reached, raise timeout error
                        raise Exception(f"AI analysis timed out after {self.max_retries + 1} attempts")
                        
                except Exception as e:
                    error_message = str(e)
                    print(f"⚠️ Attempt {attempt + 1} failed: {error_message}")
                    
                    # Don't retry on certain errors
                    if any(err in error_message.lower() for err in [
                        "403", "401", "permission", "authentication",
                        "invalid", "malformed", "not found"
                    ]):
                        print(f"❌ Non-retryable error: {error_message}")
                        raise e
                    
                    if attempt < self.max_retries:
                        if any(timeout_err in error_message.lower() for timeout_err in [
                            "504", "timeout", "deadline", "timed out"
                        ]):
                            retry_delay = 5 * (2 ** attempt)  # Exponential backoff
                            print(f"🔄 Retrying in {retry_delay} seconds due to timeout...")
                            time.sleep(retry_delay)
                            continue
                        else:
                            # Other retryable error
                            retry_delay = 3 * (2 ** attempt)
                            print(f"🔄 Retrying in {retry_delay} seconds due to error...")
                            time.sleep(retry_delay)
                            continue
                    else:
                        # Max retries reached
                        raise Exception(f"AI analysis failed after {self.max_retries + 1} attempts: {error_message}")

            # Parse the JSON response from LangChain
            response_text = response.content.strip()

            print(f"🤖 LangChain Gemini AI Response - ID: {unique_id}")
            print(f"📄 Response length: {len(response_text)} characters")
            print(f"📝 First 200 chars: {response_text[:200]}...")

            # Clean up the response text (remove markdown formatting if present)
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]

            try:
                analysis_result = json.loads(response_text)
            except json.JSONDecodeError:
                # If JSON parsing fails, create a comprehensive fallback response
                analysis_result = {
                    "detected_foods": [
                        {
                            "name": "Unknown Food Item",
                            "category": "mixed",
                            "confidence": 0.5,
                            "estimated_portion_grams": 100,
                            "cooking_method": "unknown",
                            "ingredients": ["unidentified ingredients"],
                            "nutrition": {
                                "calories": 150,
                                "protein": 10.0,
                                "carbohydrates": 20.0,
                                "fat": 5.0,
                                "saturated_fat": 2.0,
                                "fiber": 2.0,
                                "sugar": 3.0,
                                "sodium": 200,
                                "potassium": 150,
                                "calcium": 30,
                                "iron": 1.0,
                                "vitamin_c": 5,
                                "vitamin_a": 50,
                            },
                            "health_benefits": ["unable to determine"],
                            "allergens": ["unknown"],
                            "dietary_tags": ["unknown"],
                        }
                    ],
                    "total_nutrition": {
                        "calories": 150,
                        "protein": 10.0,
                        "carbohydrates": 20.0,
                        "fat": 5.0,
                        "saturated_fat": 2.0,
                        "fiber": 2.0,
                        "sugar": 3.0,
                        "sodium": 200,
                        "potassium": 150,
                        "calcium": 30,
                        "iron": 1.0,
                        "vitamin_c": 5,
                        "vitamin_a": 50,
                    },
                    "health_analysis": {
                        "health_score": 50,
                        "nutritional_balance": "unknown",
                        "calorie_density": "moderate",
                        "processing_level": "unknown",
                        "meal_timing_suitability": {
                            "breakfast": True,
                            "lunch": True,
                            "dinner": True,
                            "snack": True,
                        },
                    },
                    "health_insights": {
                        "positive_aspects": ["Unable to analyze due to parsing error"],
                        "areas_for_improvement": [
                            "Please try uploading a clearer image"
                        ],
                        "recommendations": ["Retake photo with better lighting"],
                        "portion_assessment": "unknown",
                    },
                    "meal_context": {
                        "meal_type": "unknown",
                        "cuisine_style": "unknown",
                        "estimated_prep_time": "unknown",
                        "complexity": "unknown",
                    },
                    "confidence": 0.5,
                    "analysis_notes": f"AI response parsing failed. Please try uploading a clearer image. Raw response: {response_text[:200]}...",
                }

            # Validate and enhance analysis with Malaysian food database
            enhanced_analysis = self.validate_and_enhance_analysis(analysis_result)
            
            return {
                "success": True,
                "analysis": enhanced_analysis,
                "raw_response": response_text,
            }

        except Exception as e:
            error_message = str(e)
            print(f"❌ Gemini AI analysis failed: {error_message}")
            
            # Determine user-friendly error message based on error type
            if "404" in error_message or "not found" in error_message.lower():
                user_error = f"AI analysis failed: The configured model '{self.model_name}' was not found. Please contact support."
            elif "quota" in error_message.lower() or "limit" in error_message.lower():
                user_error = "AI analysis temporarily unavailable due to high demand. Please try again in a few minutes."
            elif "timeout" in error_message.lower():
                user_error = "Analysis took too long to complete. Please try with a smaller or clearer image."
            elif "invalid" in error_message.lower() or "format" in error_message.lower():
                user_error = "Unable to process this image format. Please try with a JPEG or PNG image."
            else:
                user_error = f"AI analysis failed due to a technical error. Please try uploading a clearer image or contact support if the issue persists."
            
            # Provide a more detailed fallback response
            fallback_analysis = {
                "detected_foods": [
                    {
                        "name": "Unknown Food Item",
                        "category": "unknown",
                        "confidence": 0.3,
                        "estimated_portion_grams": 100.0,
                        "cooking_method": "unknown",
                        "ingredients": ["Unable to identify"],
                        "nutrition": {
                            "calories": 150,
                            "protein": 5.0,
                            "carbohydrates": 20.0,
                            "fat": 5.0,
                            "saturated_fat": 1.0,
                            "fiber": 2.0,
                            "sugar": 3.0,
                            "sodium": 200,
                            "potassium": 150,
                            "calcium": 30,
                            "iron": 1.0,
                            "vitamin_c": 5,
                            "vitamin_a": 50,
                        },
                        "health_benefits": ["Unable to determine"],
                        "allergens": ["Unknown"],
                        "dietary_tags": ["unknown"],
                    }
                ],
                "total_nutrition": {
                    "calories": 150,
                    "protein": 5.0,
                    "carbohydrates": 20.0,
                    "fat": 5.0,
                    "saturated_fat": 1.0,
                    "fiber": 2.0,
                    "sugar": 3.0,
                    "sodium": 200,
                    "potassium": 150,
                    "calcium": 30,
                    "iron": 1.0,
                    "vitamin_c": 5,
                    "vitamin_a": 50,
                },
                "health_analysis": {
                    "health_score": 50,
                    "nutritional_balance": "unknown",
                    "calorie_density": "moderate",
                    "processing_level": "unknown",
                    "meal_timing_suitability": {
                        "breakfast": True,
                        "lunch": True,
                        "dinner": True,
                        "snack": True,
                    },
                },
                "health_insights": {
                    "positive_aspects": ["Image uploaded successfully"],
                    "areas_for_improvement": [
                        "Please try uploading a clearer image",
                        "Ensure good lighting when taking the photo"
                    ],
                    "recommendations": [
                        "Retake photo with better lighting",
                        "Try a different angle or closer shot"
                    ],
                    "portion_assessment": "unable to determine",
                },
                "meal_context": {
                    "meal_type": "unknown",
                    "cuisine_style": "unknown",
                    "estimated_prep_time": "unknown",
                    "complexity": "unknown",
                },
                "confidence": 0.3,
                "analysis_notes": user_error,
            }
            
            return {
                "success": True,  # Return success with fallback data instead of failing completely
                "analysis": fallback_analysis,
                "fallback": True,
                "error_details": str(e),
            }

    def get_food_suggestions(self, query: str) -> List[Dict]:
        """
        Get food suggestions based on text query using Google Gemini AI
        """
        try:
            prompt = f"""
            Provide nutritional information for "{query}". Respond with a JSON array of possible food matches:

            [
                {{
                    "name": "food name",
                    "description": "brief description",
                    "nutrition_per_100g": {{
                        "calories": 250,
                        "protein": 25.0,
                        "carbohydrates": 15.0,
                        "fat": 8.0,
                        "fiber": 3.0,
                        "sugar": 5.0,
                        "sodium": 400
                    }},
                    "common_serving_size": "1 cup (150g)"
                }}
            ]

            Provide up to 5 most relevant matches.
            """

            # Make API call using LangChain
            message = HumanMessage(content=prompt)
            response = self.llm.invoke([message])

            # Parse the response from LangChain
            response_text = response.content

            # Clean up the response text
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]

            try:
                suggestions = json.loads(response_text)
                return suggestions if isinstance(suggestions, list) else []
            except json.JSONDecodeError:
                return []

        except Exception as e:
            print(f"Error getting food suggestions: {e}")
            return []

    def estimate_portion_size(self, image_data: bytes, food_name: str) -> float:
        """
        Estimate portion size from image using Google Gemini AI
        """
        try:
            image = Image.open(io.BytesIO(image_data))

            # Convert to RGB if necessary
            if image.mode != "RGB":
                image = image.convert("RGB")

            # Save image for Gemini
            buffered = io.BytesIO()
            image.save(buffered, format="JPEG")
            buffered.seek(0)

            prompt = f"""
            Look at this image of "{food_name}" and estimate the portion size in grams.
            Consider typical serving sizes and visual cues like plate size, utensils, or other reference objects.

            Respond with just a number (the estimated weight in grams).
            For example: 150
            """

            # Make API call using LangChain
            try:
                # Prepare image for LangChain vision
                import base64
                image_base64 = base64.b64encode(buffered.getvalue()).decode()
                
                # Create vision message for LangChain
                message = HumanMessage(
                    content=[
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            }
                        }
                    ]
                )

                # Generate content with image and prompt using LangChain
                response = self.llm.invoke([message])

                # Extract the response content from LangChain
                response_text = response.content.strip()

                # Extract number from response
                weight = float("".join(filter(str.isdigit, response_text)))

                # Ensure reasonable bounds
                return max(10.0, min(1000.0, weight))

            except (ValueError, TypeError, AttributeError):
                return 100.0  # Default portion size

        except Exception as e:
            print(f"Error estimating portion size: {e}")
            return 100.0  # Default portion size

    def _clean_json_string(self, response_text: str) -> str:
        """
        Cleans a JSON string by removing markdown and leading/trailing whitespace.
        """
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        return response_text.strip()

    def validate_and_enhance_analysis(self, analysis_result: Dict) -> Dict:
        """
        Validate and enhance analysis results using Malaysian food database and Edamam data.
        """
        try:
            if not analysis_result or "detected_foods" not in analysis_result:
                return analysis_result

            enhanced_foods = []
            total_confidence_boost = 0
            malaysian_foods_detected = 0

            # Process each detected food
            for food in analysis_result.get("detected_foods", []):
                food_name = food.get("name", "")
                confidence = food.get("confidence", 0.5)

                # Validate against Malaysian food database
                validation_result = malaysian_food_db.validate_food_analysis(food_name, confidence)

                if validation_result.get("validated"):
                    # Enhance with database information
                    enhanced_food = food.copy()
                    enhanced_food["confidence"] = validation_result["confidence_boost"]
                    enhanced_food["local_name"] = validation_result["local_name"]
                    enhanced_food["database_validated"] = True
                    
                    # Add enhanced nutritional data if available
                    if "enhanced_nutrition" in validation_result:
                        nutrition_data = validation_result["enhanced_nutrition"]
                        enhanced_food["nutrition_source"] = "malaysian_database"
                        enhanced_food["typical_serving_size"] = nutrition_data["typical_serving_g"]
                        
                        # Update nutrition with more accurate Malaysian data
                        if "nutrition" in enhanced_food:
                            db_nutrition = nutrition_data["nutrition_per_100g"]
                            enhanced_food["nutrition"].update({
                                "calories_per_100g": db_nutrition["calories"],
                                "protein_per_100g": db_nutrition["protein"],
                                "carbs_per_100g": db_nutrition["carbs"],
                                "fat_per_100g": db_nutrition["fat"],
                                "fiber_per_100g": db_nutrition["fiber"],
                                "sodium_mg": db_nutrition["sodium"],
                                "calcium_mg": db_nutrition["calcium"],
                                "iron_mg": db_nutrition["iron"],
                                "vitamin_c_mg": db_nutrition["vitamin_c"]
                            })

                    # Add cultural context
                    enhanced_food["cultural_context"] = validation_result["cultural_context"]
                    enhanced_food["spice_level"] = validation_result["spice_level"]
                    enhanced_food["cooking_method"] = validation_result["cooking_method"]
                    enhanced_food["health_benefits"] = validation_result["health_benefits"]
                    enhanced_food["dietary_considerations"] = validation_result["dietary_considerations"]
                    enhanced_food["preparation_time_minutes"] = validation_result["preparation_time"]

                    malaysian_foods_detected += 1
                    total_confidence_boost += validation_result["confidence_boost"] - confidence

                elif validation_result.get("suggested_match"):
                    # Handle similar foods
                    enhanced_food = food.copy()
                    enhanced_food["confidence"] = validation_result["confidence_adjustment"]
                    enhanced_food["suggested_alternative"] = validation_result["suggested_match"]
                    enhanced_food["similarity_note"] = validation_result["similarity_note"]
                    enhanced_food["database_validated"] = False
                else:
                    # Unknown food
                    enhanced_food = food.copy()
                    enhanced_food["confidence"] = validation_result["confidence_adjustment"]
                    enhanced_food["database_validated"] = False
                    enhanced_food["validation_note"] = validation_result.get("note", "")

                enhanced_foods.append(enhanced_food)

            # Update the analysis result
            enhanced_result = analysis_result.copy()
            enhanced_result["detected_foods"] = enhanced_foods

            # Add Malaysian context summary
            enhanced_result["malaysian_analysis"] = {
                "malaysian_foods_detected": malaysian_foods_detected,
                "total_foods": len(enhanced_foods),
                "malaysian_percentage": (malaysian_foods_detected / len(enhanced_foods) * 100) if enhanced_foods else 0,
                "confidence_improvement": total_confidence_boost,
                "database_enhanced": True
            }

            # Enhance health insights with Malaysian context
            if "health_insights" in enhanced_result:
                enhanced_result["health_insights"]["malaysian_dietary_advice"] = self._get_malaysian_dietary_advice(enhanced_foods)

            # Generate and add the executive summary
            enhanced_result["executive_summary"] = self._generate_executive_summary(enhanced_result)

            # Add title and meta description
            if enhanced_result.get("detected_foods"):
                main_food = enhanced_result["detected_foods"][0]["name"]
                enhanced_result["title"] = f"Health Analysis of {main_food}"
                enhanced_result["meta_description"] = f"Detailed nutritional analysis and health score for {main_food}. Discover its health benefits, allergens, and get personalized recommendations."
            else:
                enhanced_result["title"] = "Meal Health Analysis"
                enhanced_result["meta_description"] = "A detailed nutritional analysis of your meal."


            return enhanced_result

        except Exception as e:
            print(f"Error in validation and enhancement: {e}")
            return analysis_result

    def _generate_executive_summary(self, analysis: Dict) -> Dict:
        """
        Generates a concise executive summary from the detailed analysis.
        """
        summary = {
            "health_score": analysis.get("health_analysis", {}).get("health_score", 75),
            "highlights": analysis.get("health_insights", {}).get("positive_aspects", []),
            "recommendations": analysis.get("health_insights", {}).get("areas_for_improvement", [])
        }
        return summary

    def _get_malaysian_dietary_advice(self, foods: List[Dict]) -> List[str]:
        """
        Generate Malaysian-specific dietary advice based on detected foods
        """
        advice = []
        
        try:
            spice_levels = [food.get("spice_level", "mild") for food in foods if food.get("spice_level")]
            cooking_methods = [food.get("cooking_method", "") for food in foods if food.get("cooking_method")]
            
            # Spice level advice
            if any(level in ["hot", "very_hot"] for level in spice_levels):
                advice.append("🌶️ High spice content detected - ensure adequate hydration and consider yogurt or milk to balance heat")
            
            # Cooking method advice
            if "santan_based" in cooking_methods:
                advice.append("🥥 Coconut milk dishes detected - rich in healthy fats but high in calories, balance with vegetables")
            
            if "wok_hei" in cooking_methods:
                advice.append("🔥 Wok hei cooking detected - high heat cooking preserves nutrients but watch oil content")
            
            # General Malaysian dietary advice
            malaysian_foods = [food for food in foods if food.get("database_validated")]
            if malaysian_foods:
                advice.append("🇲🇾 Traditional Malaysian foods detected - rich in spices with anti-inflammatory properties")
                advice.append("💡 Balance with fresh fruits like papaya or watermelon to aid digestion")
            
            return advice[:3]  # Limit to top 3 pieces of advice
            
        except Exception as e:
            print(f"Error generating Malaysian dietary advice: {e}")
            return ["🍽️ Enjoy your meal mindfully and stay hydrated"]

    def get_food_recommendations(self, meal_type: str = "lunch", spice_preference: str = "medium") -> List[str]:
        """
        Get Malaysian food recommendations based on preferences
        """
        try:
            # Convert string inputs to enums
            meal_type_enum = MealType(meal_type.lower()) if meal_type.lower() in [e.value for e in MealType] else MealType.LUNCH
            spice_enum = SpiceLevel(spice_preference.lower()) if spice_preference.lower() in [e.value for e in SpiceLevel] else SpiceLevel.MEDIUM
            
            recommendations = malaysian_food_db.get_food_suggestions(meal_type_enum, spice_enum)
            return recommendations
            
        except Exception as e:
            print(f"Error getting food recommendations: {e}")
            return ["Nasi Lemak", "Char Kway Teow", "Laksa", "Satay", "Roti Canai"]

    def get_cultural_food_info(self, food_name: str) -> Dict:
        """
        Get detailed cultural information about a Malaysian food
        """
        try:
            food_item = malaysian_food_db.find_food(food_name)
            if food_item:
                return {
                    "name": food_item.name,
                    "local_name": food_item.local_name,
                    "description": food_item.description,
                    "cultural_significance": food_item.cultural_significance,
                    "region": food_item.region,
                    "traditional_pairing": food_item.traditional_pairing,
                    "key_ingredients": food_item.key_ingredients,
                    "health_benefits": food_item.health_benefits,
                    "street_food": food_item.street_food,
                    "festive_food": food_item.festive_food,
                    "spice_level": food_item.spice_level.value,
                    "cooking_method": food_item.cooking_method.value
                }
            return {}
        except Exception as e:
            print(f"Error getting cultural food info: {e}")
            return {}


    def _extract_edamam_nutrients(self, nutrients: Dict) -> Dict:
        """
        Extracts and formats nutrient data from the Edamam API response.
        """
        return {
            "calories": nutrients.get("ENERC_KCAL", {}).get("quantity", 0),
            "protein": nutrients.get("PROCNT", {}).get("quantity", 0),
            "carbohydrates": nutrients.get("CHOCDF", {}).get("quantity", 0),
            "fat": nutrients.get("FAT", {}).get("quantity", 0),
            "saturated_fat": nutrients.get("FASAT", {}).get("quantity", 0),
            "fiber": nutrients.get("FIBTG", {}).get("quantity", 0),
            "sugar": nutrients.get("SUGAR", {}).get("quantity", 0),
            "sodium": nutrients.get("NA", {}).get("quantity", 0),
            "potassium": nutrients.get("K", {}).get("quantity", 0),
            "calcium": nutrients.get("CA", {}).get("quantity", 0),
            "iron": nutrients.get("FE", {}).get("quantity", 0),
            "vitamin_c": nutrients.get("VITC", {}).get("quantity", 0),
            "vitamin_a": nutrients.get("VITA_RAE", {}).get("quantity", 0),
        }