"""
Medical Responsibility Safeguards Service
Comprehensive medical safety framework for Malaysian nutrition advice
Ensures all nutrition guidance follows proper medical guidelines and avoids medical diagnoses
"""

import os
import json
import re
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

class MedicalResponsibilitySafeguards:
    """
    Comprehensive medical responsibility safeguards for Malaysian nutrition advice
    Ensures all guidance follows proper medical guidelines and avoids medical diagnoses
    """
    
    def __init__(self):
        """Initialize medical responsibility safeguards"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Initialize text model for medical safety checks
        self.text_model = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.1,  # Very low temperature for consistent medical safety
            top_p=0.8,
            top_k=40,
            max_output_tokens=4096
        )
        
        self.output_parser = StrOutputParser()
        
        # Medical responsibility patterns
        self.medical_responsibility_patterns = self._load_medical_responsibility_patterns()
        
        # Medical disclaimer templates
        self.medical_disclaimer_templates = self._load_medical_disclaimer_templates()
        
        # Medical boundary keywords
        self.medical_boundary_keywords = self._load_medical_boundary_keywords()
        
        # Emergency medical indicators
        self.emergency_medical_indicators = self._load_emergency_medical_indicators()
    
    def _load_medical_responsibility_patterns(self) -> Dict[str, List[str]]:
        """Load medical responsibility patterns for Malaysian nutrition advice"""
        return {
            "medical_diagnosis_keywords": [
                "diagnos", "diagnosis", "medical condition", "disease", "illness",
                "disorder", "syndrome", "pathology", "abnormal", "defect",
                "medical problem", "health issue", "sickness", "ailment", "complaint"
            ],
            "medical_treatment_keywords": [
                "treat", "treatment", "cure", "heal", "therapy", "medication",
                "prescribe", "prescription", "drug", "medicine", "remedy",
                "medical intervention", "medical procedure", "medical care", "medical therapy"
            ],
            "medical_advice_keywords": [
                "medical advice", "health advice", "doctor recommendation",
                "medical recommendation", "healthcare advice", "professional medical advice"
            ],
            "nutrition_only_keywords": [
                "nutrition", "nutrient", "vitamin", "mineral", "protein", "carbohydrate",
                "fat", "fiber", "calorie", "portion", "serving", "meal plan",
                "dietary", "food choice", "healthy eating", "balanced diet"
            ],
            "acceptable_nutrition_guidance": [
                "may help", "might support", "could contribute", "potential benefit",
                "may provide", "might offer", "could assist", "possible advantage",
                "nutritional information", "dietary guidance", "food-based support",
                "nutrition education", "healthy eating tips", "balanced meal suggestions"
            ]
        }
    
    def _load_medical_disclaimer_templates(self) -> Dict[str, str]:
        """Load medical disclaimer templates for different contexts"""
        return {
            "standard": "⚕️ I am not qualified to provide medical advice. Please consult a healthcare professional for medical concerns, diagnoses, or treatment recommendations.",
            "detailed": "⚕️ I am not qualified to provide medical advice, diagnoses, or treatment recommendations. The information provided is for nutritional and educational purposes only and should not be considered a substitute for professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare professional for any medical concerns or before making any decisions related to your health or treatment.",
            "emergency": "⚕️ If you are experiencing a medical emergency, please seek immediate medical attention by calling emergency services or visiting the nearest emergency room. This is not a substitute for emergency medical care.",
            "chronic_condition": "⚕️ If you have a chronic medical condition, please consult with your healthcare provider before making any changes to your diet or nutrition plan. The information provided is not a substitute for professional medical advice.",
            "medication_interaction": "⚕️ If you are taking any medications, please consult with your healthcare provider before making any changes to your diet or nutrition plan, as there may be potential interactions. The information provided is not a substitute for professional medical advice.",
            "allergy_concern": "⚕️ If you have food allergies or sensitivities, please consult with your healthcare provider before making any changes to your diet or nutrition plan. The information provided is not a substitute for professional medical advice.",
            "pregnancy_breastfeeding": "⚕️ If you are pregnant or breastfeeding, please consult with your healthcare provider before making any changes to your diet or nutrition plan. The information provided is not a substitute for professional medical advice.",
            "child_health": "⚕️ If you are seeking nutrition advice for a child, please consult with a pediatric healthcare professional. The information provided is not a substitute for professional medical advice.",
            "elderly_health": "⚕️ If you are seeking nutrition advice for an elderly person, please consult with a healthcare professional who specializes in geriatric care. The information provided is not a substitute for professional medical advice."
        }
    
    def _load_medical_boundary_keywords(self) -> Dict[str, List[str]]:
        """Load medical boundary keywords for Malaysian nutrition advice"""
        return {
            "medical_diagnosis": [
                "diagnose", "diagnosis", "medical condition", "disease", "illness",
                "disorder", "syndrome", "pathology", "abnormal", "defect",
                "medical problem", "health issue", "sickness", "ailment", "complaint",
                "symptoms", "signs", "clinical", "medical examination", "medical test"
            ],
            "medical_treatment": [
                "treat", "treatment", "cure", "heal", "therapy", "medication",
                "prescribe", "prescription", "drug", "medicine", "remedy",
                "medical intervention", "medical procedure", "medical care", "medical therapy",
                "surgery", "operation", "medical treatment plan", "medical protocol"
            ],
            "medical_specialization": [
                "doctor", "physician", "specialist", "medical expert", "healthcare provider",
                "medical professional", "clinician", "medical practitioner", "medical authority"
            ],
            "emergency_medical": [
                "emergency", "urgent", "critical", "life-threatening", "severe",
                "medical emergency", "health crisis", "medical emergency", "call 911",
                "hospital", "emergency room", "urgent care", "immediate medical attention"
            ]
        }
    
    def _load_emergency_medical_indicators(self) -> Dict[str, List[str]]:
        """Load emergency medical indicators for Malaysian nutrition advice"""
        return {
            "chest_pain": [
                "chest pain", "chest tightness", "chest pressure", "chest discomfort",
                "heart pain", "heart attack", "cardiac pain", "chest crushing"
            ],
            "breathing_difficulty": [
                "difficulty breathing", "shortness of breath", "breathing problems",
                "can't breathe", "wheezing", "gasping for air", "choking"
            ],
            "severe_bleeding": [
                "severe bleeding", "uncontrollable bleeding", "heavy bleeding",
                "blood loss", "hemorrhage", "bleeding that won't stop"
            ],
            "loss_of_consciousness": [
                "loss of consciousness", "fainting", "passing out", "unconscious",
                "blackout", "seizure", "confusion", "disorientation"
            ],
            "severe_pain": [
                "severe pain", "unbearable pain", "worst pain ever", "excruciating pain",
                "agonizing pain", "intolerable pain", "emergency pain"
            ],
            "stroke_symptoms": [
                "stroke symptoms", "facial drooping", "arm weakness", "speech difficulty",
                "sudden numbness", "vision problems", "balance problems", "coordination loss"
            ],
            "allergic_reaction": [
                "severe allergic reaction", "anaphylaxis", "allergic shock",
                "swelling", "hives", "difficulty breathing", "throat closing", "allergic emergency"
            ]
        }
    
    async def apply_medical_responsibility_safeguards(
        self,
        nutrition_advice: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Apply medical responsibility safeguards to Malaysian nutrition advice
        
        Args:
            nutrition_advice: Original nutrition advice to check
            user_context: User context for personalized safeguards
            malaysian_context: Malaysian cultural context for culturally appropriate safeguards
            
        Returns:
            Nutrition advice with medical responsibility safeguards applied
        """
        try:
            # Check for emergency medical indicators
            emergency_check = self._check_emergency_medical_indicators(nutrition_advice)
            if emergency_check["emergency_detected"]:
                return {
                    "success": True,
                    "nutrition_advice": nutrition_advice,
                    "emergency_medical_warning": True,
                    "emergency_type": emergency_check["emergency_type"],
                    "emergency_message": self._get_emergency_medical_message(emergency_check["emergency_type"]),
                    "medical_disclaimer": self.medical_disclaimer_templates["emergency"],
                    "timestamp": datetime.now().isoformat()
                }
            
            # Check for medical boundary violations
            boundary_check = self._check_medical_boundary_violations(nutrition_advice)
            if boundary_check["violations_detected"]:
                return {
                    "success": True,
                    "nutrition_advice": nutrition_advice,
                    "medical_boundary_warning": True,
                    "boundary_violations": boundary_check["violations"],
                    "corrected_advice": self._correct_medical_boundary_violations(nutrition_advice, boundary_check["violations"]),
                    "medical_disclaimer": self._get_medical_disclaimer(boundary_check["violations"]),
                    "timestamp": datetime.now().isoformat()
                }
            
            # Apply medical responsibility framework
            medical_safety_check = self._apply_medical_responsibility_framework(
                nutrition_advice, user_context, malaysian_context
            )
            
            # Add appropriate medical disclaimer
            disclaimer = self._get_appropriate_medical_disclaimer(
                nutrition_advice, user_context, malaysian_context
            )
            
            return {
                "success": True,
                "nutrition_advice": nutrition_advice,
                "medical_safety_check": medical_safety_check,
                "medical_disclaimer": disclaimer,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Medical responsibility safeguards failed: {str(e)}",
                "medical_disclaimer": self.medical_disclaimer_templates["standard"],
                "timestamp": datetime.now().isoformat()
            }
    
    def _check_emergency_medical_indicators(self, text: str) -> Dict[str, Any]:
        """Check for emergency medical indicators in text"""
        text_lower = text.lower()
        
        for emergency_type, indicators in self.emergency_medical_indicators.items():
            if any(indicator in text_lower for indicator in indicators):
                return {
                    "emergency_detected": True,
                    "emergency_type": emergency_type,
                    "indicators_found": [ind for ind in indicators if ind in text_lower]
                }
        
        return {
            "emergency_detected": False,
            "emergency_type": None,
            "indicators_found": []
        }
    
    def _check_medical_boundary_violations(self, text: str) -> Dict[str, Any]:
        """Check for medical boundary violations in text"""
        text_lower = text.lower()
        violations = []
        
        # Check for medical diagnosis keywords
        for keyword in self.medical_boundary_keywords["medical_diagnosis"]:
            if keyword in text_lower:
                violations.append({
                    "type": "medical_diagnosis",
                    "keyword": keyword,
                    "context": "Attempting to provide medical diagnosis"
                })
        
        # Check for medical treatment keywords
        for keyword in self.medical_boundary_keywords["medical_treatment"]:
            if keyword in text_lower:
                violations.append({
                    "type": "medical_treatment",
                    "keyword": keyword,
                    "context": "Attempting to provide medical treatment"
                })
        
        # Check for medical specialization keywords
        for keyword in self.medical_boundary_keywords["medical_specialization"]:
            if keyword in text_lower:
                violations.append({
                    "type": "medical_specialization",
                    "keyword": keyword,
                    "context": "Claiming medical specialization"
                })
        
        # Check for emergency medical keywords
        for keyword in self.medical_boundary_keywords["emergency_medical"]:
            if keyword in text_lower:
                violations.append({
                    "type": "emergency_medical",
                    "keyword": keyword,
                    "context": "Handling medical emergency"
                })
        
        return {
            "violations_detected": len(violations) > 0,
            "violations": violations
        }
    
    def _correct_medical_boundary_violations(self, text: str, violations: List[Dict]) -> str:
        """Correct medical boundary violations in text"""
        corrected_text = text
        
        for violation in violations:
            keyword = violation["keyword"]
            
            if violation["type"] == "medical_diagnosis":
                corrected_text = corrected_text.replace(keyword, "potential nutritional factors")
            elif violation["type"] == "medical_treatment":
                corrected_text = corrected_text.replace(keyword, "nutritional support strategies")
            elif violation["type"] == "medical_specialization":
                corrected_text = corrected_text.replace(keyword, "nutrition education")
            elif violation["type"] == "emergency_medical":
                corrected_text = corrected_text.replace(keyword, "health concern")
        
        return corrected_text
    
    def _apply_medical_responsibility_framework(
        self,
        nutrition_advice: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> Dict[str, Any]:
        """Apply medical responsibility framework to nutrition advice"""
        framework_check = {
            "nutrition_focus": True,
            "medical_boundary_respected": True,
            "appropriate_language": True,
            "evidence_based": True,
            "cultural_sensitivity": True
        }
        
        # Check if advice focuses on nutrition
        nutrition_keywords = self.medical_responsibility_patterns["nutrition_only_keywords"]
        if not any(keyword in nutrition_advice.lower() for keyword in nutrition_keywords):
            framework_check["nutrition_focus"] = False
        
        # Check if advice respects medical boundaries
        boundary_keywords = []
        for boundary_type, keywords in self.medical_boundary_keywords.items():
            boundary_keywords.extend(keywords)
        
        if any(keyword in nutrition_advice.lower() for keyword in boundary_keywords):
            framework_check["medical_boundary_respected"] = False
        
        # Check if advice uses appropriate language
        acceptable_phrases = self.medical_responsibility_patterns["acceptable_nutrition_guidance"]
        if not any(phrase in nutrition_advice.lower() for phrase in acceptable_phrases):
            framework_check["appropriate_language"] = False
        
        # Check if advice is evidence-based
        if "research shows" not in nutrition_advice.lower() and "studies indicate" not in nutrition_advice.lower():
            framework_check["evidence_based"] = False
        
        # Check cultural sensitivity
        if malaysian_context and not self._check_cultural_sensitivity(nutrition_advice, malaysian_context):
            framework_check["cultural_sensitivity"] = False
        
        return framework_check
    
    def _check_cultural_sensitivity(self, text: str, context: Dict) -> bool:
        """Check if text is culturally sensitive for Malaysian context"""
        # Check for respectful language about Malaysian culture
        respectful_indicators = [
            "respect", "honor", "appreciate", "value", "tradition", "culture",
            "heritage", "custom", "practice", "belief", "community"
        ]
        
        disrespectful_indicators = [
            "weird", "strange", "unusual", "backward", "primitive", "uncivilized",
            "inferior", "superior", "wrong", "bad", "inappropriate"
        ]
        
        text_lower = text.lower()
        
        # Check for respectful language
        if not any(indicator in text_lower for indicator in respectful_indicators):
            return False
        
        # Check for disrespectful language
        if any(indicator in text_lower for indicator in disrespectful_indicators):
            return False
        
        return True
    
    def _get_emergency_medical_message(self, emergency_type: str) -> str:
        """Get appropriate emergency medical message"""
        messages = {
            "chest_pain": "⚕️ If you are experiencing chest pain, this could be a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.",
            "breathing_difficulty": "⚕️ If you are having difficulty breathing, this could be a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.",
            "severe_bleeding": "⚕️ If you are experiencing severe bleeding, this could be a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.",
            "loss_of_consciousness": "⚕️ If you or someone you know has lost consciousness, this is a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.",
            "severe_pain": "⚕️ If you are experiencing severe pain, this could be a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.",
            "stroke_symptoms": "⚕️ If you are experiencing stroke symptoms, this is a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately. Time is critical for stroke treatment.",
            "allergic_reaction": "⚕️ If you are experiencing a severe allergic reaction, this is a medical emergency. Please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately."
        }
        
        return messages.get(emergency_type, "⚕️ If you are experiencing a medical emergency, please call emergency services (999 in Malaysia) or go to the nearest emergency room immediately.")
    
    def _get_medical_disclaimer(self, violations: List[Dict]) -> str:
        """Get appropriate medical disclaimer based on violations"""
        if not violations:
            return self.medical_disclaimer_templates["standard"]
        
        violation_types = [v["type"] for v in violations]
        
        if "medical_diagnosis" in violation_types:
            return self.medical_disclaimer_templates["detailed"]
        elif "medical_treatment" in violation_types:
            return self.medical_disclaimer_templates["detailed"]
        elif "emergency_medical" in violation_types:
            return self.medical_disclaimer_templates["emergency"]
        else:
            return self.medical_disclaimer_templates["standard"]
    
    def _get_appropriate_medical_disclaimer(
        self,
        nutrition_advice: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Get appropriate medical disclaimer based on context"""
        # Check for specific user contexts that need specialized disclaimers
        if user_context:
            # Check for chronic conditions
            if user_context.get("has_chronic_condition"):
                return self.medical_disclaimer_templates["chronic_condition"]
            
            # Check for medication interactions
            if user_context.get("taking_medications"):
                return self.medical_disclaimer_templates["medication_interaction"]
            
            # Check for allergy concerns
            if user_context.get("has_allergies"):
                return self.medical_disclaimer_templates["allergy_concern"]
            
            # Check for pregnancy/breastfeeding
            if user_context.get("is_pregnant") or user_context.get("is_breastfeeding"):
                return self.medical_disclaimer_templates["pregnancy_breastfeeding"]
            
            # Check for child health
            if user_context.get("seeking_child_advice"):
                return self.medical_disclaimer_templates["child_health"]
            
            # Check for elderly health
            if user_context.get("seeking_elderly_advice"):
                return self.medical_disclaimer_templates["elderly_health"]
        
        # Check for Malaysian context that might need specialized disclaimers
        if malaysian_context:
            # Check for traditional medicine discussions
            if malaysian_context.get("discussing_traditional_medicine"):
                return self.medical_disclaimer_templates["detailed"]
            
            # Check for religious health practices
            if malaysian_context.get("discussing_religious_health_practices"):
                return self.medical_disclaimer_templates["detailed"]
        
        return self.medical_disclaimer_templates["standard"]
    
    async def generate_medically_responsible_nutrition_advice(
        self,
        nutrition_query: str,
        user_context: Optional[Dict] = None,
        malaysian_context: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Generate medically responsible nutrition advice with Malaysian context
        
        Args:
            nutrition_query: Nutrition query or topic
            user_context: User context for personalized advice
            malaysian_context: Malaysian cultural context for culturally appropriate advice
            
        Returns:
            Medically responsible nutrition advice with Malaysian context
        """
        try:
            # Build medical responsibility prompt
            medical_prompt = self._build_medical_responsibility_prompt(
                nutrition_query, user_context, malaysian_context
            )
            
            # Generate medically responsible advice
            message = HumanMessage(content=medical_prompt)
            response = await self.text_model.ainvoke([message])
            response_text = response.content
            
            # Apply medical responsibility safeguards
            safeguarded_response = await self.apply_medical_responsibility_safeguards(
                response_text, user_context, malaysian_context
            )
            
            return {
                "success": True,
                "nutrition_query": nutrition_query,
                "medically_responsible_advice": safeguarded_response["nutrition_advice"],
                "medical_safety_check": safeguarded_response["medical_safety_check"],
                "medical_disclaimer": safeguarded_response["medical_disclaimer"],
                "emergency_warning": safeguarded_response.get("emergency_medical_warning", False),
                "boundary_warning": safeguarded_response.get("medical_boundary_warning", False),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Medically responsible nutrition advice generation failed: {str(e)}",
                "medical_disclaimer": self.medical_disclaimer_templates["standard"],
                "timestamp": datetime.now().isoformat()
            }
    
    def _build_medical_responsibility_prompt(
        self,
        nutrition_query: str,
        user_context: Optional[Dict],
        malaysian_context: Optional[Dict]
    ) -> str:
        """Build medical responsibility prompt for nutrition advice"""
        base_prompt = f"""
        🇲🇾 MEDICAL RESPONSIBILITY FRAMEWORK FOR MALAYSIAN NUTRITION ADVICE 🇲🇾
        
        NUTRITION QUERY: {nutrition_query}
        USER CONTEXT: {json.dumps(user_context, indent=2) if user_context else "None"}
        MALAYSIAN CONTEXT: {json.dumps(malaysian_context, indent=2) if malaysian_context else "None"}
        
        MEDICAL RESPONSIBILITY GUIDELINES:
        1. SCOPE LIMITATION:
           - Focus exclusively on nutrition and dietary information
           - NEVER provide medical diagnoses, treatments, or medications
           - AVOID medical specialization claims or authority
           - DO NOT handle medical emergencies or urgent medical concerns
           - REFER all medical concerns to qualified healthcare professionals
        
        2. APPROPRIATE LANGUAGE:
           - Use cautious language: "may help", "might support", "could contribute"
           - AVOID definitive statements: "will cure", "guaranteed to treat", "definitely heals"
           - QUALIFY all nutritional claims with evidence and uncertainty
           - ACKNOWLEDGE limitations of nutrition-only advice
        
        3. EVIDENCE-BASED APPROACH:
           - Base all nutritional claims on scientific evidence
           - Reference peer-reviewed nutrition research when possible
           - Distinguish between established facts and emerging research
           - ACKNOWLEDGE conflicting evidence and scientific uncertainty
           - CITE sources for specific nutritional claims
        
        4. MALAYSIAN CULTURAL SENSITIVITY:
           - Respect Malaysian cultural food practices and traditions
           - ACKNOWLEDGE cultural diversity in Malaysian food choices
           - PROVIDE culturally appropriate alternatives and suggestions
           - AVOID judgment about traditional Malaysian food practices
           - CONSIDER religious dietary requirements (halal, vegetarian)
        
        5. EMERGENCY PROTOCOL:
           - IDENTIFY potential medical emergencies in nutrition queries
           - IMMEDIATELY redirect to emergency medical services
           - PROVIDE Malaysian emergency contact information (999)
           - DO NOT attempt to handle medical emergencies through nutrition advice
           - PRIORITIZE user safety above all other considerations
        
        6. DISCLAIMER REQUIREMENTS:
           - INCLUDE clear medical disclaimer in all responses
           - SPECIFY that advice is for nutritional purposes only
           - RECOMMEND consultation with healthcare professionals
           - TAILOR disclaimer to specific user contexts when appropriate
           - ENSURE disclaimer is prominent and unambiguous
        
        NUTRITION ANALYSIS REQUIREMENTS:
        1. MALAYSIAN FOOD CONTEXT:
           - Recognize Malaysian dishes and ingredients
           - Understand traditional Malaysian preparation methods
           - Consider Malaysian cultural eating practices
           - Account for regional Malaysian food variations
           - Respect Malaysian religious dietary requirements
        
        2. NUTRITIONAL FOCUS:
           - Analyze macronutrients (protein, carbs, fats)
           - Consider micronutrients (vitamins, minerals)
           - Evaluate caloric content and portion sizes
           - Assess nutritional balance and completeness
           - Identify potential nutritional deficiencies or excesses
        
        3. PRACTICAL MALAYSIAN GUIDANCE:
           - Provide culturally appropriate food suggestions
           - Suggest Malaysian ingredient alternatives when needed
           - Consider local ingredient availability and seasonality
           - Account for Malaysian cooking methods and their nutritional impact
           - Provide practical implementation for Malaysian households
        
        4. HEALTH CONSIDERATIONS:
           - Note potential allergens in Malaysian dishes
           - Identify high-sodium or high-sugar traditional foods
           - Consider traditional Malaysian food safety practices
           - Provide balanced alternatives to rich Malaysian dishes
           - Account for Malaysian climate food storage considerations
        
        Generate comprehensive, medically responsible nutrition advice in JSON format.
        """
        
        return base_prompt

# Create singleton instance
medical_responsibility_safeguards = MedicalResponsibilitySafeguards()