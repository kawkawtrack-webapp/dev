"""
Malaysian Food Database Service
Comprehensive database of Malaysian foods with nutritional data, cultural context, and validation
"""

import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class SpiceLevel(Enum):
    MILD = "mild"
    MEDIUM = "medium"
    HOT = "hot"
    VERY_HOT = "very_hot"


class MealType(Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"
    DESSERT = "dessert"
    BEVERAGE = "beverage"


class CookingMethod(Enum):
    WOK_HEI = "wok_hei"
    SANTAN_BASED = "santan_based"
    GRILLED = "grilled"
    STEAMED = "steamed"
    FRIED = "fried"
    BRAISED = "braised"
    CURRY = "curry"
    SOUP = "soup"
    RAW = "raw"
    STIR_FRIED = "stir_fried"
    BOILED = "boiled"
    SLOW_COOKED = "slow_cooked"
    DUMPLING = "dumpling"
    ASSAM_BASED = "assam_based"
    CHILLED = "chilled"
    HERBAL_SOUP = "herbal_soup"


@dataclass
class NutritionalInfo:
    calories_per_100g: float
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sodium_mg: float
    sugar_g: float
    calcium_mg: float
    iron_mg: float
    vitamin_c_mg: float


@dataclass
class MalaysianFoodItem:
    name: str
    local_name: str
    alternative_names: List[str]
    description: str
    nutrition: NutritionalInfo
    typical_serving_size_g: float
    spice_level: SpiceLevel
    cooking_method: CookingMethod
    meal_types: List[MealType]
    region: str
    cultural_significance: str
    traditional_pairing: List[str]
    key_ingredients: List[str]
    health_benefits: List[str]
    dietary_considerations: List[str]
    street_food: bool
    festive_food: bool
    preparation_time_minutes: int


class MalaysianFoodDatabase:
    """Comprehensive Malaysian food database with nutritional and cultural data"""
    
    def __init__(self):
        self.foods = self._initialize_database()
        self.name_mapping = self._create_name_mapping()
    
    def _initialize_database(self) -> Dict[str, MalaysianFoodItem]:
        """Initialize the comprehensive Malaysian food database"""
        foods = {}
        
        # Nasi Lemak
        foods["nasi_lemak"] = MalaysianFoodItem(
            name="Nasi Lemak",
            local_name="Nasi Lemak",
            alternative_names=["Coconut Rice", "Malaysian National Dish"],
            description="Fragrant rice cooked in coconut milk, served with sambal, anchovies, peanuts, and boiled egg",
            nutrition=NutritionalInfo(
                calories_per_100g=180, protein_g=4.2, carbs_g=28.5, fat_g=6.8,
                fiber_g=1.2, sodium_mg=320, sugar_g=2.1, calcium_mg=45,
                iron_mg=1.8, vitamin_c_mg=5.2
            ),
            typical_serving_size_g=300,
            spice_level=SpiceLevel.MEDIUM,
            cooking_method=CookingMethod.SANTAN_BASED,
            meal_types=[MealType.BREAKFAST, MealType.LUNCH],
            region="Nationwide",
            cultural_significance="Malaysia's national dish, represents unity in diversity",
            traditional_pairing=["Teh Tarik", "Kopi O", "Rendang"],
            key_ingredients=["Coconut milk", "Pandan leaves", "Sambal", "Anchovies", "Peanuts"],
            health_benefits=["Good source of energy", "Contains healthy fats from coconut"],
            dietary_considerations=["Contains nuts", "High in sodium"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=45
        )
        
        # Char Kway Teow
        foods["char_kway_teow"] = MalaysianFoodItem(
            name="Char Kway Teow",
            local_name="Char Kway Teow",
            alternative_names=["Fried Flat Rice Noodles", "CKT"],
            description="Stir-fried flat rice noodles with prawns, Chinese sausage, eggs, and bean sprouts",
            nutrition=NutritionalInfo(
                calories_per_100g=165, protein_g=8.5, carbs_g=22.3, fat_g=5.8,
                fiber_g=2.1, sodium_mg=580, sugar_g=3.2, calcium_mg=35,
                iron_mg=2.1, vitamin_c_mg=8.5
            ),
            typical_serving_size_g=350,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.WOK_HEI,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Penang, Nationwide",
            cultural_significance="Iconic Penang street food, represents Chinese-Malaysian fusion",
            traditional_pairing=["Chrysanthemum tea", "Chinese tea"],
            key_ingredients=["Flat rice noodles", "Dark soy sauce", "Prawns", "Chinese sausage", "Bean sprouts"],
            health_benefits=["High in protein from seafood", "Contains antioxidants from dark soy sauce"],
            dietary_considerations=["Contains shellfish", "High in sodium", "Contains pork"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=15
        )
        
        # Rendang
        foods["rendang"] = MalaysianFoodItem(
            name="Rendang",
            local_name="Rendang",
            alternative_names=["Beef Rendang", "Dry Curry"],
            description="Slow-cooked spicy meat curry with coconut milk and aromatic spices",
            nutrition=NutritionalInfo(
                calories_per_100g=220, protein_g=18.5, carbs_g=8.2, fat_g=14.2,
                fiber_g=2.8, sodium_mg=420, sugar_g=5.1, calcium_mg=55,
                iron_mg=3.2, vitamin_c_mg=12.5
            ),
            typical_serving_size_g=150,
            spice_level=SpiceLevel.HOT,
            cooking_method=CookingMethod.CURRY,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Minangkabau origin, Nationwide",
            cultural_significance="Traditional Malay dish, symbol of patience and perseverance",
            traditional_pairing=["Nasi Putih", "Ketupat", "Lemang"],
            key_ingredients=["Coconut milk", "Lemongrass", "Galangal", "Chili", "Turmeric"],
            health_benefits=["Rich in protein", "Anti-inflammatory spices", "Good source of iron"],
            dietary_considerations=["Very spicy", "Contains coconut"],
            street_food=False,
            festive_food=True,
            preparation_time_minutes=180
        )
        
        # Laksa
        foods["laksa"] = MalaysianFoodItem(
            name="Laksa",
            local_name="Laksa",
            alternative_names=["Curry Laksa", "Spicy Noodle Soup"],
            description="Spicy noodle soup with coconut milk, prawns, and aromatic herbs",
            nutrition=NutritionalInfo(
                calories_per_100g=145, protein_g=7.8, carbs_g=18.5, fat_g=5.2,
                fiber_g=2.5, sodium_mg=650, sugar_g=4.1, calcium_mg=85,
                iron_mg=2.8, vitamin_c_mg=15.2
            ),
            typical_serving_size_g=400,
            spice_level=SpiceLevel.HOT,
            cooking_method=CookingMethod.SOUP,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Nationwide with regional variations",
            cultural_significance="Represents Peranakan culture and Chinese-Malay fusion",
            traditional_pairing=["Lime wedges", "Sambal", "Chinese tea"],
            key_ingredients=["Rice noodles", "Coconut milk", "Laksa leaves", "Prawns", "Chili paste"],
            health_benefits=["Rich in vitamins from herbs", "Good source of protein", "Hydrating"],
            dietary_considerations=["Contains shellfish", "Very spicy", "High in sodium"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=60
        )
        
        # Satay
        foods["satay"] = MalaysianFoodItem(
            name="Satay",
            local_name="Satay",
            alternative_names=["Sate", "Grilled Meat Skewers"],
            description="Grilled marinated meat skewers served with peanut sauce",
            nutrition=NutritionalInfo(
                calories_per_100g=195, protein_g=22.5, carbs_g=5.8, fat_g=9.5,
                fiber_g=1.2, sodium_mg=380, sugar_g=4.2, calcium_mg=25,
                iron_mg=2.5, vitamin_c_mg=3.8
            ),
            typical_serving_size_g=120,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.GRILLED,
            meal_types=[MealType.SNACK, MealType.DINNER],
            region="Nationwide",
            cultural_significance="Popular street food, represents Malaysian hospitality",
            traditional_pairing=["Peanut sauce", "Ketupat", "Cucumber"],
            key_ingredients=["Turmeric", "Lemongrass", "Galangal", "Coconut milk", "Peanuts"],
            health_benefits=["High in protein", "Contains antioxidants from spices"],
            dietary_considerations=["Contains nuts", "Grilled meat"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=30
        )
        
        # Roti Canai
        foods["roti_canai"] = MalaysianFoodItem(
            name="Roti Canai",
            local_name="Roti Canai",
            alternative_names=["Roti Prata", "Flying Bread", "Mamak Bread"],
            description="Flaky flatbread served with curry or dal",
            nutrition=NutritionalInfo(
                calories_per_100g=285, protein_g=8.2, carbs_g=45.5, fat_g=8.8,
                fiber_g=2.1, sodium_mg=420, sugar_g=2.5, calcium_mg=35,
                iron_mg=2.8, vitamin_c_mg=1.2
            ),
            typical_serving_size_g=80,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.FRIED,
            meal_types=[MealType.BREAKFAST, MealType.SNACK],
            region="Nationwide",
            cultural_significance="Indian-Malaysian fusion, mamak culture icon",
            traditional_pairing=["Curry dal", "Fish curry", "Teh Tarik"],
            key_ingredients=["Wheat flour", "Ghee", "Salt", "Water"],
            health_benefits=["Source of carbohydrates", "Provides energy"],
            dietary_considerations=["Contains gluten", "High in calories", "Contains dairy"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=20
        )
        
        # Teh Tarik
        foods["teh_tarik"] = MalaysianFoodItem(
            name="Teh Tarik",
            local_name="Teh Tarik",
            alternative_names=["Pulled Tea", "Malaysian Milk Tea"],
            description="Sweet milk tea prepared by 'pulling' between two containers",
            nutrition=NutritionalInfo(
                calories_per_100g=65, protein_g=2.8, carbs_g=12.5, fat_g=1.8,
                fiber_g=0, sodium_mg=45, sugar_g=12.2, calcium_mg=95,
                iron_mg=0.5, vitamin_c_mg=0
            ),
            typical_serving_size_g=200,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.RAW,
            meal_types=[MealType.BEVERAGE],
            region="Nationwide",
            cultural_significance="Symbol of Malaysian mamak culture and social gathering",
            traditional_pairing=["Roti Canai", "Nasi Lemak", "Any meal"],
            key_ingredients=["Black tea", "Condensed milk", "Evaporated milk", "Sugar"],
            health_benefits=["Contains antioxidants from tea", "Source of calcium"],
            dietary_considerations=["High in sugar", "Contains dairy", "Contains caffeine"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=5
        )
        
        # Add more foods...
        # Mee Goreng
        foods["mee_goreng"] = MalaysianFoodItem(
            name="Mee Goreng",
            local_name="Mee Goreng",
            alternative_names=["Fried Noodles", "Indian Fried Noodles"],
            description="Spicy fried yellow noodles with vegetables, tofu, and potatoes",
            nutrition=NutritionalInfo(
                calories_per_100g=155, protein_g=6.8, carbs_g=24.2, fat_g=4.5,
                fiber_g=3.2, sodium_mg=520, sugar_g=5.8, calcium_mg=45,
                iron_mg=2.2, vitamin_c_mg=12.5
            ),
            typical_serving_size_g=300,
            spice_level=SpiceLevel.MEDIUM,
            cooking_method=CookingMethod.WOK_HEI,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Nationwide",
            cultural_significance="Indian-Malaysian street food fusion",
            traditional_pairing=["Acar", "Keropok", "Teh O"],
            key_ingredients=["Yellow noodles", "Chili sauce", "Soy sauce", "Bean sprouts", "Tofu"],
            health_benefits=["Good source of plant protein", "Contains vegetables"],
            dietary_considerations=["Contains soy", "Spicy", "May contain nuts"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=15
        )
        
        # Nasi Goreng
        foods["nasi_goreng"] = MalaysianFoodItem(
            name="Nasi Goreng",
            local_name="Nasi Goreng",
            alternative_names=["Fried Rice", "Malaysian Fried Rice"],
            description="Fragrant fried rice with soy sauce, chili, and various toppings",
            nutrition=NutritionalInfo(
                calories_per_100g=165, protein_g=7.2, carbs_g=28.5, fat_g=3.8,
                fiber_g=1.8, sodium_mg=480, sugar_g=2.5, calcium_mg=25,
                iron_mg=1.8, vitamin_c_mg=8.2
            ),
            typical_serving_size_g=250,
            spice_level=SpiceLevel.MEDIUM,
            cooking_method=CookingMethod.WOK_HEI,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Nationwide",
            cultural_significance="Popular comfort food, represents home cooking",
            traditional_pairing=["Keropok", "Acar", "Fried egg"],
            key_ingredients=["Rice", "Dark soy sauce", "Chili", "Garlic", "Shallots"],
            health_benefits=["Good source of carbohydrates", "Contains vegetables"],
            dietary_considerations=["Contains soy", "May contain seafood", "Gluten-free rice base"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=20
        )
        
        # Curry Mee
        foods["curry_mee"] = MalaysianFoodItem(
            name="Curry Mee",
            local_name="Curry Mee",
            alternative_names=["Curry Noodles", "Curry Laksa"],
            description="Spicy coconut curry noodle soup with prawns, cockles, and tofu puffs",
            nutrition=NutritionalInfo(
                calories_per_100g=145, protein_g=8.5, carbs_g=18.2, fat_g=5.8,
                fiber_g=2.5, sodium_mg=620, sugar_g=4.2, calcium_mg=65,
                iron_mg=2.8, vitamin_c_mg=15.5
            ),
            typical_serving_size_g=400,
            spice_level=SpiceLevel.HOT,
            cooking_method=CookingMethod.SANTAN_BASED,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Penang, KL, Nationwide",
            cultural_significance="Fusion of Chinese noodles with Malay curry flavors",
            traditional_pairing=["Lime wedges", "Sambal", "Chinese tea"],
            key_ingredients=["Coconut milk", "Curry spices", "Prawns", "Bean sprouts", "Tofu puffs"],
            health_benefits=["High in protein from seafood", "Contains antioxidants from spices"],
            dietary_considerations=["Contains shellfish", "Spicy", "Contains coconut"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=45
        )
        
        # Hokkien Mee
        foods["hokkien_mee"] = MalaysianFoodItem(
            name="Hokkien Mee",
            local_name="Hokkien Mee",
            alternative_names=["Prawn Noodle Soup", "Har Mee"],
            description="Rich prawn and pork bone broth with yellow noodles and rice vermicelli",
            nutrition=NutritionalInfo(
                calories_per_100g=135, protein_g=9.2, carbs_g=16.8, fat_g=4.2,
                fiber_g=1.8, sodium_mg=580, sugar_g=3.5, calcium_mg=55,
                iron_mg=2.5, vitamin_c_mg=6.8
            ),
            typical_serving_size_g=350,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.BOILED,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="KL, Selangor",
            cultural_significance="Hokkien Chinese heritage dish, represents immigrant cuisine",
            traditional_pairing=["Sambal", "Lime", "Chinese tea"],
            key_ingredients=["Prawn stock", "Pork bones", "Yellow noodles", "Rice vermicelli", "Prawns"],
            health_benefits=["High in protein", "Rich in calcium from bones", "Contains omega-3"],
            dietary_considerations=["Contains shellfish", "Contains pork", "High sodium"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=60
        )
        
        # Assam Laksa
        foods["assam_laksa"] = MalaysianFoodItem(
            name="Assam Laksa",
            local_name="Assam Laksa",
            alternative_names=["Penang Laksa", "Sour Fish Laksa"],
            description="Sour and spicy fish-based noodle soup with tamarind and herbs",
            nutrition=NutritionalInfo(
                calories_per_100g=125, protein_g=8.8, carbs_g=18.5, fat_g=2.8,
                fiber_g=3.2, sodium_mg=650, sugar_g=6.5, calcium_mg=45,
                iron_mg=2.2, vitamin_c_mg=25.5
            ),
            typical_serving_size_g=380,
            spice_level=SpiceLevel.HOT,
            cooking_method=CookingMethod.ASSAM_BASED,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Penang",
            cultural_significance="UNESCO recognized Penang heritage dish",
            traditional_pairing=["Hae ko (prawn paste)", "Torch ginger flower", "Pineapple"],
            key_ingredients=["Tamarind", "Fish (mackerel)", "Lemongrass", "Galangal", "Chili"],
            health_benefits=["High in omega-3", "Rich in vitamin C", "Contains probiotics"],
            dietary_considerations=["Contains fish", "Very spicy", "Contains fermented shrimp paste"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=90
        )
        
        # Cendol
        foods["cendol"] = MalaysianFoodItem(
            name="Cendol",
            local_name="Cendol",
            alternative_names=["Chendol", "Malaysian Shaved Ice"],
            description="Traditional dessert with pandan jelly, coconut milk, and palm sugar",
            nutrition=NutritionalInfo(
                calories_per_100g=85, protein_g=1.2, carbs_g=20.5, fat_g=1.8,
                fiber_g=0.8, sodium_mg=25, sugar_g=18.5, calcium_mg=35,
                iron_mg=0.5, vitamin_c_mg=2.5
            ),
            typical_serving_size_g=200,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.CHILLED,
            meal_types=[MealType.SNACK, MealType.DESSERT],
            region="Nationwide",
            cultural_significance="Traditional Malay dessert, cooling treat for hot weather",
            traditional_pairing=["Red beans", "Sweet corn", "Durian"],
            key_ingredients=["Pandan leaves", "Coconut milk", "Palm sugar", "Shaved ice", "Mung bean flour"],
            health_benefits=["Cooling effect", "Natural pandan antioxidants", "Hydrating"],
            dietary_considerations=["High in sugar", "Contains coconut", "Vegan-friendly"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=30
        )
        
        # Bak Kut Teh
        foods["bak_kut_teh"] = MalaysianFoodItem(
            name="Bak Kut Teh",
            local_name="Bak Kut Teh",
            alternative_names=["Pork Rib Tea", "Herbal Pork Soup"],
            description="Herbal pork rib soup with Chinese medicinal herbs and spices",
            nutrition=NutritionalInfo(
                calories_per_100g=185, protein_g=15.5, carbs_g=3.2, fat_g=12.8,
                fiber_g=0.5, sodium_mg=720, sugar_g=2.8, calcium_mg=85,
                iron_mg=3.5, vitamin_c_mg=5.2
            ),
            typical_serving_size_g=300,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.HERBAL_SOUP,
            meal_types=[MealType.BREAKFAST, MealType.LUNCH],
            region="KL, Selangor, Johor",
            cultural_significance="Hokkien heritage dish, represents Chinese medicinal cuisine",
            traditional_pairing=["Chinese tea", "You tiao (fried dough)", "White rice"],
            key_ingredients=["Pork ribs", "Star anise", "Cinnamon", "Cloves", "Garlic"],
            health_benefits=["High in protein", "Contains medicinal herbs", "Rich in collagen"],
            dietary_considerations=["Contains pork", "High in sodium", "Not halal"],
            street_food=False,
            festive_food=False,
            preparation_time_minutes=120
        )
        
        # Wonton Mee
        foods["wonton_mee"] = MalaysianFoodItem(
            name="Wonton Mee",
            local_name="Wonton Mee",
            alternative_names=["Wanton Noodles", "Dumpling Noodles"],
            description="Egg noodles with pork and prawn dumplings in clear soup",
            nutrition=NutritionalInfo(
                calories_per_100g=145, protein_g=8.8, carbs_g=22.5, fat_g=3.5,
                fiber_g=1.5, sodium_mg=520, sugar_g=2.8, calcium_mg=35,
                iron_mg=2.2, vitamin_c_mg=4.5
            ),
            typical_serving_size_g=320,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.BOILED,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Nationwide",
            cultural_significance="Cantonese heritage dish, represents Chinese comfort food",
            traditional_pairing=["Chinese tea", "Soy sauce", "Chili oil"],
            key_ingredients=["Egg noodles", "Pork", "Prawns", "Wonton wrappers", "Bok choy"],
            health_benefits=["Good source of protein", "Contains vegetables", "Balanced nutrition"],
            dietary_considerations=["Contains pork", "Contains shellfish", "Contains gluten"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=40
        )
        
        # Nasi Kerabu
        foods["nasi_kerabu"] = MalaysianFoodItem(
            name="Nasi Kerabu",
            local_name="Nasi Kerabu",
            alternative_names=["Blue Rice", "Kelantan Blue Rice"],
            description="Traditional blue rice with herbs, vegetables, and fish curry",
            nutrition=NutritionalInfo(
                calories_per_100g=180, protein_g=6.5, carbs_g=32.8, fat_g=4.2,
                fiber_g=3.8, sodium_mg=380, sugar_g=3.2, calcium_mg=55,
                iron_mg=2.8, vitamin_c_mg=25.5
            ),
            typical_serving_size_g=350,
            spice_level=SpiceLevel.MEDIUM,
            cooking_method=CookingMethod.STEAMED,
            meal_types=[MealType.LUNCH, MealType.DINNER],
            region="Kelantan",
            cultural_significance="Traditional Kelantanese dish, represents East Coast heritage",
            traditional_pairing=["Solok lada", "Keropok keping", "Acar"],
            key_ingredients=["Blue pea flowers", "Rice", "Ulam", "Fish curry", "Coconut"],
            health_benefits=["Rich in antioxidants", "High fiber content", "Contains herbs"],
            dietary_considerations=["Contains fish", "Spicy", "Gluten-free"],
            street_food=False,
            festive_food=True,
            preparation_time_minutes=45
        )
        
        # Rojak
        foods["rojak"] = MalaysianFoodItem(
            name="Rojak",
            local_name="Rojak",
            alternative_names=["Fruit Salad", "Malaysian Fruit Rojak"],
            description="Mixed fruit and vegetable salad with sweet and spicy dressing",
            nutrition=NutritionalInfo(
                calories_per_100g=95, protein_g=2.8, carbs_g=18.5, fat_g=2.2,
                fiber_g=4.5, sodium_mg=320, sugar_g=14.8, calcium_mg=45,
                iron_mg=1.5, vitamin_c_mg=45.2
            ),
            typical_serving_size_g=200,
            spice_level=SpiceLevel.MEDIUM,
            cooking_method=CookingMethod.RAW,
            meal_types=[MealType.SNACK, MealType.DESSERT],
            region="Nationwide",
            cultural_significance="Represents Malaysian diversity and fusion",
            traditional_pairing=["Keropok", "Prawn crackers"],
            key_ingredients=["Pineapple", "Cucumber", "Bean sprouts", "Tamarind", "Palm sugar"],
            health_benefits=["High in vitamin C", "Good source of fiber", "Low calorie"],
            dietary_considerations=["Contains nuts", "Spicy", "Vegan-friendly"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=10
        )
        
        # Kuih Lapis
        foods["kuih_lapis"] = MalaysianFoodItem(
            name="Kuih Lapis",
            local_name="Kuih Lapis",
            alternative_names=["Layer Cake", "Steamed Layer Cake"],
            description="Traditional steamed layered cake with coconut and pandan",
            nutrition=NutritionalInfo(
                calories_per_100g=220, protein_g=3.5, carbs_g=42.8, fat_g=5.8,
                fiber_g=1.2, sodium_mg=85, sugar_g=18.5, calcium_mg=25,
                iron_mg=1.2, vitamin_c_mg=2.5
            ),
            typical_serving_size_g=80,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.STEAMED,
            meal_types=[MealType.SNACK, MealType.DESSERT],
            region="Nationwide",
            cultural_significance="Traditional Malay kuih, represents heritage baking",
            traditional_pairing=["Teh tarik", "Kopi O"],
            key_ingredients=["Rice flour", "Coconut milk", "Pandan", "Sugar", "Salt"],
            health_benefits=["Provides energy", "Contains coconut nutrients"],
            dietary_considerations=["Contains coconut", "High sugar", "Gluten-free"],
            street_food=False,
            festive_food=True,
            preparation_time_minutes=60
        )
        
        # Durian
        foods["durian"] = MalaysianFoodItem(
            name="Durian",
            local_name="Durian",
            alternative_names=["King of Fruits", "Durian Fruit"],
            description="Tropical fruit with strong aroma and creamy texture",
            nutrition=NutritionalInfo(
                calories_per_100g=147, protein_g=1.5, carbs_g=27.1, fat_g=5.3,
                fiber_g=3.8, sodium_mg=2, sugar_g=6.8, calcium_mg=6,
                iron_mg=0.4, vitamin_c_mg=19.7
            ),
            typical_serving_size_g=150,
            spice_level=SpiceLevel.MILD,
            cooking_method=CookingMethod.RAW,
            meal_types=[MealType.DESSERT, MealType.SNACK],
            region="Nationwide",
            cultural_significance="King of fruits, represents Malaysian tropical heritage",
            traditional_pairing=["Manggis", "Coffee", "Sticky rice"],
            key_ingredients=["Durian flesh"],
            health_benefits=["High in vitamin C", "Good source of potassium", "Contains antioxidants"],
            dietary_considerations=["Strong smell", "High calorie", "May cause heatiness"],
            street_food=True,
            festive_food=False,
            preparation_time_minutes=5
        )
        
        return foods
    
    def _create_name_mapping(self) -> Dict[str, str]:
        """Create a mapping of all possible names to food IDs"""
        mapping = {}
        for food_id, food in self.foods.items():
            # Add main name
            mapping[food.name.lower()] = food_id
            mapping[food.local_name.lower()] = food_id
            
            # Add alternative names
            for alt_name in food.alternative_names:
                mapping[alt_name.lower()] = food_id
        
        return mapping
    
    def find_food(self, name: str) -> Optional[MalaysianFoodItem]:
        """Find food by name (case-insensitive)"""
        food_id = self.name_mapping.get(name.lower())
        if food_id:
            return self.foods[food_id]
        return None
    
    def search_foods(self, query: str) -> List[MalaysianFoodItem]:
        """Search foods by partial name match"""
        query = query.lower()
        results = []
        
        for food in self.foods.values():
            if (query in food.name.lower() or 
                query in food.local_name.lower() or
                any(query in alt.lower() for alt in food.alternative_names) or
                any(query in ingredient.lower() for ingredient in food.key_ingredients)):
                results.append(food)
        
        return results
    
    def get_foods_by_spice_level(self, spice_level: SpiceLevel) -> List[MalaysianFoodItem]:
        """Get foods by spice level"""
        return [food for food in self.foods.values() if food.spice_level == spice_level]
    
    def get_foods_by_meal_type(self, meal_type: MealType) -> List[MalaysianFoodItem]:
        """Get foods by meal type"""
        return [food for food in self.foods.values() if meal_type in food.meal_types]
    
    def get_street_foods(self) -> List[MalaysianFoodItem]:
        """Get all street foods"""
        return [food for food in self.foods.values() if food.street_food]
    
    def get_festive_foods(self) -> List[MalaysianFoodItem]:
        """Get all festive foods"""
        return [food for food in self.foods.values() if food.festive_food]
    
    def validate_food_analysis(self, detected_food: str, confidence: float) -> Dict:
        """Validate detected food against database and enhance with local data"""
        food_item = self.find_food(detected_food)
        
        if food_item:
            return {
                "validated": True,
                "confidence_boost": min(confidence + 0.15, 1.0),  # Boost confidence for known Malaysian foods
                "local_name": food_item.local_name,
                "cultural_context": {
                    "region": food_item.region,
                    "cultural_significance": food_item.cultural_significance,
                    "traditional_pairing": food_item.traditional_pairing,
                    "street_food": food_item.street_food,
                    "festive_food": food_item.festive_food
                },
                "enhanced_nutrition": {
                    "typical_serving_g": food_item.typical_serving_size_g,
                    "nutrition_per_100g": {
                        "calories": food_item.nutrition.calories_per_100g,
                        "protein": food_item.nutrition.protein_g,
                        "carbs": food_item.nutrition.carbs_g,
                        "fat": food_item.nutrition.fat_g,
                        "fiber": food_item.nutrition.fiber_g,
                        "sodium": food_item.nutrition.sodium_mg,
                        "calcium": food_item.nutrition.calcium_mg,
                        "iron": food_item.nutrition.iron_mg,
                        "vitamin_c": food_item.nutrition.vitamin_c_mg
                    }
                },
                "spice_level": food_item.spice_level.value,
                "cooking_method": food_item.cooking_method.value,
                "health_benefits": food_item.health_benefits,
                "dietary_considerations": food_item.dietary_considerations,
                "preparation_time": food_item.preparation_time_minutes
            }
        else:
            # Try partial matching for similar foods
            similar_foods = self.search_foods(detected_food)
            if similar_foods:
                best_match = similar_foods[0]
                return {
                    "validated": False,
                    "suggested_match": best_match.name,
                    "confidence_adjustment": confidence * 0.9,  # Slight reduction for uncertain match
                    "similarity_note": f"Similar to {best_match.name}"
                }
            else:
                return {
                    "validated": False,
                    "confidence_adjustment": confidence * 0.8,  # Reduce confidence for unknown foods
                    "note": "Food not found in Malaysian database"
                }
    
    def get_all_foods(self) -> List[MalaysianFoodItem]:
        """Get all foods in the database"""
        return list(self.foods.values())
    
    def get_food_suggestions(self, meal_type: MealType, spice_preference: Optional[SpiceLevel] = None) -> List[str]:
        """Get food suggestions based on meal type and spice preference"""
        foods = self.get_foods_by_meal_type(meal_type)
        
        if spice_preference:
            foods = [f for f in foods if f.spice_level == spice_preference]
        
        return [f.name for f in foods[:5]]  # Return top 5 suggestions
    
    def find_similar_foods(self, food_name: str) -> List[str]:
        """Find similar Malaysian foods based on name"""
        food_name_lower = food_name.lower()
        similar_foods = []
        
        for food in self.foods.values():
            # Check if food name is contained in or contains the search term
            if (food_name_lower in food.name.lower() or
                food.name.lower() in food_name_lower or
                food_name_lower in food.local_name.lower() or
                food.local_name.lower() in food_name_lower):
                similar_foods.append(food.name)
            # Check alternative names
            elif any(food_name_lower in alt.lower() or alt.lower() in food_name_lower
                     for alt in food.alternative_names):
                similar_foods.append(food.name)
        
        return similar_foods[:5]  # Return top 5 similar foods
    
    def get_regional_variations(self, food_name: str) -> List[str]:
        """Get regional variations of a Malaysian food"""
        food_name_lower = food_name.lower()
        regional_variations = []
        
        # Find the food first
        food_item = self.find_food(food_name)
        if not food_item:
            return []
        
        # Look for foods with similar ingredients but different regional origins
        target_ingredients = set([ing.lower() for ing in food_item.key_ingredients])
        
        for food in self.foods.values():
            if food.name.lower() == food_name_lower:
                continue  # Skip the same food
            
            # Check if ingredients overlap significantly (at least 50%)
            food_ingredients = set([ing.lower() for ing in food.key_ingredients])
            overlap = len(target_ingredients.intersection(food_ingredients))
            
            if overlap > 0 and overlap / len(target_ingredients) >= 0.5:
                regional_variations.append({
                    "name": food.name,
                    "region": food.region,
                    "description": food.description,
                    "similarity": overlap / len(target_ingredients)
                })
        
        # Sort by similarity and return names
        regional_variations.sort(key=lambda x: x["similarity"], reverse=True)
        return [var["name"] for var in regional_variations[:3]]


# Global instance
malaysian_food_db = MalaysianFoodDatabase()