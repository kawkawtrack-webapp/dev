import requests
import base64
import json

# Test the emotion detection feature using the test endpoint (no authentication required)
API_URL = "http://localhost:8000/api/emotion/analyze-base64"

# Sample base64 encoded image (1x1 pixel red image)
# In a real scenario, you would use an actual meal image
base64_image = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z/C/HgAGgwJ/lK3Q6wAAAABJRU5ErkJggg=="

# Prepare the request payload with base64 image
payload = {
    'image': base64_image
}

# Send the request
try:
    response = requests.post(API_URL, json=payload)
except Exception as e:
    print(f"Request failed: {e}")
    # Try again
    response = requests.post(API_URL, json=payload)

# Print the response
if response.status_code == 200:
    result = response.json()
    print("Emotion Detection Test Results:")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(result, indent=2)}")
    
    # The test endpoint returns results for each analyzer
    if 'analyzers' in result:
        print("\nAnalyzer Results:")
        for analyzer_name, analyzer_result in result['analyzers'].items():
            print(f"\n{analyzer_name}:")
            print(f"  Status: {analyzer_result.get('status', 'N/A')}")
            print(f"  Test Time: {analyzer_result.get('test_time', 'N/A')}")
            
            if analyzer_result.get('status') == 'success' and 'result' in analyzer_result:
                emotion_result = analyzer_result['result']
                print(f"  Dominant Emotion: {emotion_result.get('dominant_emotion', 'N/A')}")
                print(f"  Confidence: {emotion_result.get('confidence', 'N/A')}")
                print(f"  Method: {emotion_result.get('method', 'N/A')}")
                
                if 'emotion_scores' in emotion_result:
                    print("  Emotion Scores:")
                    for emotion, score in emotion_result['emotion_scores'].items():
                        print(f"    {emotion}: {score}")
                
                if 'recommendations' in emotion_result:
                    print("  Recommendations:")
                    for recommendation in emotion_result['recommendations']:
                        print(f"    - {recommendation}")
            
            if 'error' in analyzer_result:
                print(f"  Error: {analyzer_result['error']}")
    
    if 'summary' in result:
        summary = result['summary']
        print("\nSummary:")
        print(f"  Total Analyzers: {summary.get('total_analyzers', 'N/A')}")
        print(f"  Successful: {summary.get('successful', 'N/A')}")
        print(f"  Failed: {summary.get('failed', 'N/A')}")
        print(f"  Errors: {summary.get('errors', 'N/A')}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)