import OpenAI from 'openai';

// Check if API key is available and valid
const apiKey = process.env.REACT_APP_OPENROUTER_API_KEY;
console.log('OpenRouter API Key loaded:', apiKey ? 'Yes (length: ' + apiKey.length + ')' : 'No');
const openai = apiKey && apiKey !== 'YOUR_OPENROUTER_API_KEY_HERE' 
  ? new OpenAI({
      apiKey: apiKey,
      baseURL: "https://openrouter.ai/api/v1",
      dangerouslyAllowBrowser: true
    })
  : null;
console.log('OpenAI client initialized:', openai ? 'Yes' : 'No');

export async function generateResponse(prompt) {
  // Check if OpenRouter AI is properly configured
  if (!openai) {
    console.warn("OpenRouter API key not configured. Please add REACT_APP_OPENROUTER_API_KEY to your .env file.");
    return "Hi there! I'm your AI buddy, but I need to be configured with an API key to provide intelligent responses. Please contact your administrator to set up the OpenRouter API key.";
  }

  try {
    const completion = await openai.chat.completions.create({
      model: "meta-llama/llama-3.2-3b-instruct:free", // Using Llama 3.2 3B Instruct via OpenRouter
      messages: [
        {
          role: "system",
          content: "You are a helpful AI health and wellness assistant. Provide accurate, supportive, and personalized advice about nutrition, fitness, mental wellness, and general health topics. Keep responses concise but informative (2-3 paragraphs max). Always mention when professional medical advice is needed for serious health concerns."
        },
        {
          role: "user",
          content: prompt
        }
      ],
      max_tokens: 500,
      temperature: 0.7
    });

    return completion.choices[0].message.content;
  } catch (error) {
    console.error("Error generating response from OpenRouter:", error);
    
    // Check for specific error types
    if (error.message && error.message.includes('403')) {
      return "I'm currently experiencing high demand and have reached my usage limit. Please try again later or contact support to increase the API quota.";
    } else if (error.message && error.message.includes('400')) {
      return "There's a configuration issue with my AI model. Please contact support to resolve this technical issue.";
    } else if (error.message && error.message.includes('401')) {
      return "My API credentials need to be updated. Please contact support to resolve this authentication issue.";
    } else if (error.message && error.message.includes('429')) {
      return "I'm receiving too many requests right now. Please wait a moment and try again.";
    } else {
      return "I'm sorry, I'm having trouble connecting to my brain right now. Please try again later.";
    }
  }
}