
import requests
import os

import time

# Add a delay to allow the server to start
time.sleep(10)

# Define the API endpoint
url = "http://localhost:8000/api/food/scan-meal"

# Define the path to the test image
# Note: Adjust the path if your script is not in the project root
image_path = os.path.join("assets", "test_meal_image.svg")

# Prepare the request
files = {
    "image": (os.path.basename(image_path), open(image_path, "rb"), "image/svg+xml")
}
data = {
    "user_id": 1,
    "meal_type": "lunch",
    "notes": "Testing the improved meal analysis report."
}

try:
    # Send the request
    response = requests.post(url, files=files, data=data)
    response.raise_for_status()  # Raise an exception for bad status codes

    # Print the response
    print("Status Code:", response.status_code)
    print("Response JSON:")
    print(response.json())

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
    if e.response:
        print("Error Response:")
        try:
            print(e.response.json())
        except ValueError:
            print(e.response.text)

