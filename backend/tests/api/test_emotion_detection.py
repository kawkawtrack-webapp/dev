import pytest
from fastapi.testclient import TestClient
from backend.main import app
import base64
import os

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

def get_image_as_base64(file_path):
    if not os.path.exists(file_path):
        return None
    with open(file_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def test_emotion_analysis_with_custom_model(client):
    # Find an image to test with.
    # Ideally, this would be a dedicated test image in your assets.
    # For now, let's try to find an image in the dataset.
    image_path = "c:\\Users\\shaid\\Desktop\\New GAIA Env\\KKT-Test-1\\backend\\emotion-detection\\dataset\\FER2013Train\\surprise\\FER0000005.png"
    
    image_b64 = get_image_as_base64(image_path)
    
    if image_b64 is None:
        pytest.skip("Test image not found, skipping test.")

    response = client.post(
        "/emotion/analyze",
        json={"image_b64": image_b64}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "emotion" in data
    # Since the model is not perfect, we can't be 100% sure of the output.
    # For a robust test, you might want to check if the emotion is one of the top N predictions.
    # For now, let's just check that an emotion is returned.
    assert data["emotion"] is not None
    print(f"Detected emotion: {data['emotion']}")

