import requests

class EdamamClient:
    def __init__(self, app_id, app_key):
        self.app_id = app_id
        self.app_key = app_key
        self.base_url = "https://api.edamam.com"

    def get_nutrition_data(self, ingredient):
        endpoint = "/api/nutrition-data"
        params = {
            "app_id": self.app_id,
            "app_key": self.app_key,
            "ingr": ingredient
        }
        response = requests.get(f"{self.base_url}{endpoint}", params=params)
        response.raise_for_status()
        return response.json()