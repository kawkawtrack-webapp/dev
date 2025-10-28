
const AGENTIX_API_URL = 'https://api.agentix.ai/v1/vision/analyze';
const AGENTIX_API_KEY = process.env.REACT_APP_AGENTIX_API_KEY || 'your_fallback_api_key';

export const analyzeMoodWithAgentix = async (imageData) => {
  try {
    const response = await fetch(AGENTIX_API_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${AGENTIX_API_KEY}`
      },
      body: JSON.stringify({
        image_data: imageData,
        analysis_type: 'mood',
        parameters: {
          emotion_focus: ['happiness', 'sadness', 'neutral'],
          sensitivity: 0.8,
          enhancements: ['facial_landmarks']
        }
      })
    });

    if (!response.ok) {
      throw new Error(`Agentix API request failed with status ${response.status}`);
    }

    const data = await response.json();
    return { success: true, analysis: data };
  } catch (error) {
    console.error('Error calling Agentix API:', error);
    return { success: false, error: 'Failed to analyze mood with Agentix.' };
  }
};