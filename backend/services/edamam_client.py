import requests
import os
import time

class EdamamClient:
    def __init__(self, app_id, app_key):
        self.app_id = app_id
        self.app_key = app_key
        self.base_url = "https://api.edamam.com"
        # Timeout configuration
        self.timeout = int(os.getenv("EDAMAM_REQUEST_TIMEOUT", "30"))  # 30 seconds default
        self.max_retries = int(os.getenv("EDAMAM_MAX_RETRIES", "3"))  # 3 retries default

    def get_nutrition_data(self, ingredient):
        endpoint = "/api/nutrition-data"
        params = {
            "app_id": self.app_id,
            "app_key": self.app_key,
            "ingr": ingredient
        }
        
        last_error = None
        
        # Retry logic with exponential backoff
        for attempt in range(self.max_retries + 1):
            try:
                response = requests.get(
                    f"{self.base_url}{endpoint}",
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.Timeout as e:
                last_error = e
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"Edamam API timeout (attempt {attempt + 1}), retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise Exception(f"Edamam API request timed out after {self.max_retries} attempts")
                    
            except requests.exceptions.HTTPError as e:
                last_error = e
                # Don't retry on client errors (4xx)
                if 400 <= e.response.status_code < 500:
                    raise e
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"Edamam API HTTP error (attempt {attempt + 1}), retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise e
                    
            except requests.exceptions.RequestException as e:
                last_error = e
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"Edamam API request error (attempt {attempt + 1}), retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise Exception(f"Edamam API request failed after {self.max_retries} attempts: {str(e)}")