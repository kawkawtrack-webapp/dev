import os
import httpx
from dotenv import load_dotenv

load_dotenv()

class ApiNinjasNutritionService:
    def __init__(self):
        self.api_key = os.getenv("API_NINJAS_API_KEY")
        self.api_url = "https://api.api-ninjas.com/v1/nutrition"

    async def get_nutrition_data(self, query: str):
        if not self.api_key:
            raise ValueError("API_NINJAS_API_KEY is not set in the environment variables.")

        headers = {"X-Api-Key": self.api_key}
        params = {"query": query}

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(self.api_url, headers=headers, params=params)
                response.raise_for_status()  # Raise an exception for bad status codes
                return response.json()
            except httpx.HTTPStatusError as e:
                # Log or handle specific HTTP errors
                raise Exception(f"API request failed with status {e.response.status_code}: {e.response.text}")
            except httpx.RequestError as e:
                # Log or handle network-related errors
                raise Exception(f"An error occurred while requesting data from API Ninjas: {e}")
