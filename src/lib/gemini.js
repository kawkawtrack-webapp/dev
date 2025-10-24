import { GoogleGenerativeAI } from "@google/generative-ai";

// Check if API key is available and valid
const apiKey = import.meta.env?.VITE_GEMINI_API_KEY;
const genAI = apiKey && apiKey !== 'your_gemini_api_key_here' 
  ? new GoogleGenerativeAI(apiKey) 
  : null;

export async function generateResponse(prompt) {
  // Check if Gemini AI is properly configured
  if (!genAI) {
    console.warn("Gemini API key not configured. Please add VITE_GEMINI_API_KEY to your .env file.");
    return "Hi there! I'm your AI buddy, but I need to be configured with an API key to provide intelligent responses. Please contact your administrator to set up the Gemini API key.";
  }

  const model = genAI.getGenerativeModel({ model: "gemini-pro"});

  try {
    const result = await model.generateContent(prompt);
    const response = await result.response;
    const text = response.text();
    return text;
  } catch (error) {
    console.error("Error generating response from Gemini:", error);
    return "I'm sorry, I'm having trouble connecting to my brain right now. Please try again later.";
  }
}