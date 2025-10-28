"""
Open Food Facts API Service
Free nutrition database with 2.8M+ products worldwide
No API key required!
"""

import requests
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)


class OpenFoodFactsService:
    """
    Service for Open Food Facts API integration
    Documentation: https://world.openfoodfacts.org/data
    """
    
    def __init__(self):
        self.base_url = "https://world.openfoodfacts.org"
        self.headers = {
            "User-Agent": "KawKawTrack/1.0 (Nutrition Tracking App)"
        }
    
    def get_product_by_barcode(self, barcode: str) -> Optional[Dict]:
        """
        Get product information by barcode
        
        Args:
            barcode: Product barcode (EAN-13, UPC, etc.)
        
        Returns:
            Parsed product data or None if not found
        """
        try:
            url = f"{self.base_url}/api/v0/product/{barcode}.json"
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get("status") == 1:
                return self._parse_product(data.get("product", {}))
            
            logger.info(f"Product not found for barcode: {barcode}")
            return None
            
        except requests.RequestException as e:
            logger.error(f"Open Food Facts API error: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
    
    def search_products(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search products by name or keywords
        
        Args:
            query: Search query
            limit: Maximum number of results
        
        Returns:
            List of parsed product data
        """
        try:
            url = f"{self.base_url}/cgi/search.pl"
            params = {
                "search_terms": query,
                "json": 1,
                "page_size": limit,
                "fields": "product_name,brands,nutriments,image_url,nutriscore_grade,nova_group,allergens_tags,labels_tags,categories"
            }
            
            response = requests.get(
                url, 
                params=params, 
                headers=self.headers, 
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            products = data.get("products", [])
            
            logger.info(f"Found {len(products)} products for query: {query}")
            
            return [self._parse_product(p) for p in products if p.get("product_name")]
            
        except requests.RequestException as e:
            logger.error(f"Open Food Facts search error: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return []
    
    def _parse_product(self, product: Dict) -> Dict:
        """
        Parse product data into standardized format
        
        Args:
            product: Raw product data from API
        
        Returns:
            Standardized product dictionary
        """
        nutriments = product.get("nutriments", {})
        
        # Extract nutrition data (per 100g)
        nutrition = {
            "calories": nutriments.get("energy-kcal_100g", 0) or nutriments.get("energy_100g", 0) / 4.184,
            "protein": nutriments.get("proteins_100g", 0),
            "carbohydrates": nutriments.get("carbohydrates_100g", 0),
            "sugars": nutriments.get("sugars_100g", 0),
            "fat": nutriments.get("fat_100g", 0),
            "saturated_fat": nutriments.get("saturated-fat_100g", 0),
            "fiber": nutriments.get("fiber_100g", 0),
            "sodium": nutriments.get("sodium_100g", 0),
            "salt": nutriments.get("salt_100g", 0),
        }
        
        # Parse allergens
        allergens_tags = product.get("allergens_tags", [])
        allergens = [tag.replace("en:", "").replace("-", " ").title() 
                    for tag in allergens_tags]
        
        # Parse dietary labels
        labels_tags = product.get("labels_tags", [])
        dietary_tags = []
        for label in labels_tags:
            label_clean = label.replace("en:", "").replace("-", " ").title()
            if any(keyword in label_clean.lower() for keyword in 
                   ["vegan", "vegetarian", "gluten", "organic", "kosher", "halal"]):
                dietary_tags.append(label_clean)
        
        return {
            "name": product.get("product_name", "Unknown Product"),
            "brand": product.get("brands", ""),
            "barcode": product.get("code", ""),
            "image_url": product.get("image_url", ""),
            "categories": product.get("categories", ""),
            "ingredients": product.get("ingredients_text", ""),
            
            # Nutrition per 100g
            "nutrition": nutrition,
            
            # Health scores
            "nutriscore_grade": product.get("nutriscore_grade", "").upper(),
            "nova_group": product.get("nova_group", ""),
            
            # Allergens & dietary
            "allergens": allergens,
            "dietary_tags": dietary_tags,
            
            # Source
            "source": "Open Food Facts",
            "confidence": 0.9 if product.get("product_name") else 0.5
        }
    
    def get_product_image(self, barcode: str) -> Optional[str]:
        """
        Get product image URL by barcode
        
        Args:
            barcode: Product barcode
        
        Returns:
            Image URL or None
        """
        product = self.get_product_by_barcode(barcode)
        return product.get("image_url") if product else None
