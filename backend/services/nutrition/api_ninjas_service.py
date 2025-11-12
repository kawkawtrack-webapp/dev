import os
import httpx
import time
from dotenv import load_dotenv

load_dotenv()

class ApiNinjasNutritionService:
    def __init__(self):
        self.api_key = os.getenv("API_NINJAS_API_KEY")
        self.api_url = "https://api.api-ninjas.com/v1/nutrition"
        # Timeout configuration
        self.timeout = int(os.getenv("API_NINJAS_REQUEST_TIMEOUT", "30"))  # 30 seconds default
        self.max_retries = int(os.getenv("API_NINJAS_MAX_RETRIES", "3"))  # 3 retries default

    async def get_nutrition_data(self, query: str):
        if not self.api_key:
            raise ValueError("API_NINJAS_API_KEY is not set in the environment variables.")

        headers = {"X-Api-Key": self.api_key}
        params = {"query": query}
        
        last_error = None
        
        # Retry logic with exponential backoff
        for attempt in range(self.max_retries + 1):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    response = await client.get(self.api_url, headers=headers, params=params)
                    response.raise_for_status()  # Raise an exception for bad status codes
                    return response.json()
                    
            except httpx.HTTPStatusError as e:
                last_error = e
                # Don't retry on client errors (4xx)
                if 400 <= e.response.status_code < 500:
                    raise Exception(f"API request failed with status {e.response.status_code}: {e.response.text}")
                
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"API Ninjas HTTP error (attempt {attempt + 1}), retrying in {retry_delay} seconds: {e.response.status_code}")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise Exception(f"API Ninjas request failed after {self.max_retries} attempts: {e.response.text}")
                    
            except httpx.TimeoutException as e:
                last_error = e
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"API Ninjas timeout (attempt {attempt + 1}), retrying in {retry_delay} seconds")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise Exception(f"API Ninjas request timed out after {self.max_retries} attempts")
                    
            except httpx.RequestError as e:
                last_error = e
                if attempt < self.max_retries:
                    retry_delay = 2 ** attempt  # Exponential backoff
                    print(f"API Ninjas request error (attempt {attempt + 1}), retrying in {retry_delay} seconds: {str(e)}")
                    time.sleep(retry_delay)
                    continue
                else:
                    raise Exception(f"API Ninjas request failed after {self.max_retries} attempts: {str(e)}")
