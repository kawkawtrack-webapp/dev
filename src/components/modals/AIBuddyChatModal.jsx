import React, { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Icons } from "../../assets";
import { chat as generateResponse } from "../../services/geminiService"; // Uses Gemini AI

const AIBuddyChatModal = ({ isOpen, onClose }) => {
  // Static timestamp function to prevent re-render loops
  const getTimestamp = () => "12:00:00";

  // Generate unique ID function to prevent re-render loops
  const generateId = () => Math.random().toString(36).substr(2, 9);

  const [chatMessages, setChatMessages] = useState([
    {
      id: 1,
      type: "ai",
      message:
        "Hello! I'm your AI Health Buddy. I'm here to provide personalized insights about your wellness journey. How can I assist you today?",
      timestamp: "12:00:00",
    },
  ]);
  const [inputMessage, setInputMessage] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const [retryCount, setRetryCount] = useState(0);
  const [lastFailedMessage, setLastFailedMessage] = useState(null);
  const chatEndRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatMessages, isTyping]);

  useEffect(() => {
    if (isOpen && inputRef.current) {
      inputRef.current.focus();
    }
  }, [isOpen]);

  const handleSendMessage = async () => {
    if (!inputMessage.trim() || isLoading) return;

    const userMessage = {
      id: generateId(),
      type: "user",
      message: inputMessage.trim(),
      timestamp: getTimestamp(),
    };

    setChatMessages((prev) => [...prev, userMessage]);
    const currentMessage = inputMessage.trim();
    setInputMessage("");
    setIsLoading(true);
    setIsTyping(true);

    try {
      const healthPrompt = `As an AI Health Buddy, please provide helpful, accurate, and personalized health advice.

      Guidelines for your response:
      - Provide evidence-based health information
      - Be supportive and encouraging
      - Include actionable tips when relevant
      - Mention when professional medical advice is needed
      - Keep responses concise but informative (2-3 paragraphs max)
      - Focus on nutrition, fitness, mental wellness, or general health topics

      Please respond in a friendly, professional tone as a knowledgeable health companion.`;

      const aiResponse = await generateResponse(currentMessage, healthPrompt);

      await new Promise((resolve) =>
        setTimeout(resolve, 1000 + Math.random() * 2000),
      );

      const aiMessage = {
        id: generateId(),
        type: "ai",
        message: aiResponse,
        timestamp: getTimestamp(),
      };
      setChatMessages((prev) => [...prev, aiMessage]);
    } catch (error) {
      console.error("Error generating AI response:", error);

      setLastFailedMessage(currentMessage);

      let errorMessage;
      if (error.message?.includes("API key")) {
        errorMessage = {
          id: generateId(),
          type: "ai",
          message:
            "🔑 I'm having trouble accessing my AI capabilities right now due to an API configuration issue. Please contact support or try again later. In the meantime, I recommend consulting with healthcare professionals for personalized advice!",
          timestamp: getTimestamp(),
          isRetryable: false,
        };
      } else if (
        error.message?.includes("quota") ||
        error.message?.includes("limit")
      ) {
        errorMessage = {
          id: generateId(),
          type: "ai",
          message:
            "⏳ I've reached my response limit for now, but I'll be back soon! While you wait, remember that small daily habits like drinking water, taking short walks, and practicing deep breathing can make a big difference in your health journey.",
          timestamp: getTimestamp(),
          isRetryable: false,
        };
      } else if (
        error.message?.includes("network") ||
        error.message?.includes("fetch")
      ) {
        errorMessage = {
          id: generateId(),
          type: "ai",
          message:
            "🌐 I'm having trouble connecting to my knowledge base right now. Please check your internet connection and try again.",
          timestamp: getTimestamp(),
          isRetryable: true,
        };
      } else {
        errorMessage = {
          id: generateId(),
          type: "ai",
          message:
            "🤖 I apologize, but I'm experiencing some technical difficulties. Would you like me to try again?",
          timestamp: getTimestamp(),
          isRetryable: true,
        };
      }

      setChatMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
      setIsTyping(false);
    }
  };

  const retryLastMessage = async () => {
    if (!lastFailedMessage) return;

    setIsLoading(true);
    setIsTyping(true);
    setRetryCount((prev) => prev + 1);

    try {
      const healthPrompt = `As an AI Health Buddy, please provide helpful, accurate, and personalized health advice.
      User's question: "${lastFailedMessage}"

      Guidelines for your response:
      - Provide evidence-based health information
      - Be supportive and encouraging
      - Include actionable tips when relevant
      - Mention when professional medical advice is needed
      - Keep responses concise but informative (2-3 paragraphs max)
      - Focus on nutrition, fitness, mental wellness, or general health topics

      Please respond in a friendly, professional tone as a knowledgeable health companion.`;

      const aiResponse = await generateResponse(lastFailedMessage, healthPrompt);

      await new Promise((resolve) =>
        setTimeout(resolve, 1000 + Math.random() * 2000),
      );

      const aiMessage = {
        id: generateId(),
        type: "ai",
        message: aiResponse,
        timestamp: getTimestamp(),
      };

      setChatMessages((prev) => [...prev, aiMessage]);
      setLastFailedMessage(null);
      setRetryCount(0);
    } catch (error) {
      console.error("Retry failed:", error);
      const retryErrorMessage = {
        id: generateId(),
        type: "ai",
        message: `🔄 Retry attempt ${retryCount + 1} failed. ${retryCount >= 2 ? "Please try again later or contact support if the issue persists." : "Would you like to try again?"}`,
        timestamp: getTimestamp(),
        isRetryable: retryCount < 2,
      };
      setChatMessages((prev) => [...prev, retryErrorMessage]);
    } finally {
      setIsLoading(false);
      setIsTyping(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const quickActions = [
    "What's a healthy breakfast?",
    "How can I improve my sleep?",
    "Best exercises for beginners",
    "Stress management tips",
  ];

  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm overflow-y-auto"
          onClick={onClose}
        >
          <motion.div
            initial={{ scale: 0.9, opacity: 0, y: 20 }}
            animate={{ scale: 1, opacity: 1, y: 0 }}
            exit={{ scale: 0.9, opacity: 0, y: 20 }}
            transition={{ type: "spring", damping: 25, stiffness: 300 }}
            onClick={(e) => e.stopPropagation()}
            className="relative w-full max-w-4xl my-8"
          >
            <div className="bg-surface rounded-theme-xl shadow-theme-xl max-h-[85vh] flex flex-col overflow-hidden">
              {/* Modal Header */}
              <div className="flex items-center justify-between p-6 border-b border-surface-border flex-shrink-0 bg-gradient-to-r from-indigo-500 to-purple-600">
                <div className="flex items-center space-x-4">
                  <div className="w-12 h-12 bg-white/20 backdrop-blur-sm rounded-xl flex items-center justify-center">
                    <Icons.AIBuddy className="w-6 h-6 text-white" />
                  </div>
                  <div>
                    <h2 className="text-xl font-semibold text-white">
                      AI Buddy Assistant
                    </h2>
                    <p className="text-white/80 text-sm">
                      Powered by AI • Always learning, always helping
                    </p>
                  </div>
                </div>
                <div className="flex items-center space-x-4">
                  <div className="flex items-center space-x-2">
                    <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                    <span className="text-white/80 text-xs">Online</span>
                  </div>
                  <button
                    onClick={onClose}
                    className="p-2 rounded-theme text-white/70 hover:text-white hover:bg-white/10 transition-theme"
                    title="Close"
                  >
                    <svg
                      className="w-5 h-5"
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M6 18L18 6M6 6l12 12"
                      />
                    </svg>
                  </button>
                </div>
              </div>

              {/* Chat Messages */}
              <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gradient-to-b from-white/50 to-white/30">
                {chatMessages.length === 1 ? (
                  <div className="text-center mt-12">
                    <motion.div
                      initial={{ scale: 0.8, opacity: 0 }}
                      animate={{ scale: 1, opacity: 1 }}
                      transition={{ duration: 0.5 }}
                      className="w-20 h-20 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl flex items-center justify-center mx-auto mb-6 shadow-lg"
                    >
                      <Icons.AIBuddy className="w-10 h-10 text-white" />
                    </motion.div>
                    <h4 className="text-xl font-bold text-text-primary mb-3">
                      Welcome to AI Health Buddy
                    </h4>
                    <p className="text-text-secondary mb-6 max-w-md mx-auto leading-relaxed">
                      I'm here to help you with personalized health insights,
                      nutrition advice, fitness guidance, and wellness
                      recommendations. What would you like to know?
                    </p>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 max-w-lg mx-auto">
                      {quickActions.map((suggestion, index) => (
                        <button
                          key={index}
                          onClick={() => setInputMessage(suggestion)}
                          className="p-3 bg-white/60 hover:bg-white/80 rounded-xl text-sm text-text-secondary hover:text-text-primary transition-all border border-white/50 hover:shadow-md"
                        >
                          {suggestion}
                        </button>
                      ))}
                    </div>
                  </div>
                ) : (
                  chatMessages.map((message, index) => (
                    <motion.div
                      key={message.id}
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: index * 0.1 }}
                      className={`flex ${message.type === "user" ? "justify-end" : "justify-start"}`}
                    >
                      <div
                        className={`max-w-[85%] ${message.type === "user" ? "order-2" : "order-1"}`}
                      >
                        <div
                          className={`p-4 rounded-2xl shadow-sm ${
                            message.type === "user"
                              ? "bg-gradient-to-r from-indigo-500 to-purple-600 text-white ml-4"
                              : "bg-white/80 backdrop-blur-sm text-text-primary mr-4 border border-white/50"
                          }`}
                        >
                          <p className="text-sm leading-relaxed whitespace-pre-wrap">
                            {message.message}
                          </p>
                          <div className="flex items-center justify-between mt-2">
                            <p
                              className={`text-xs ${
                                message.type === "user"
                                  ? "text-white/70"
                                  : "text-text-secondary"
                              }`}
                            >
                              {message.timestamp}
                            </p>
                            {message.isRetryable && message.type === "ai" && (
                              <button
                                onClick={retryLastMessage}
                                disabled={isLoading}
                                className="text-xs bg-indigo-500 hover:bg-indigo-600 disabled:bg-gray-400 text-white px-3 py-1 rounded-lg transition-colors flex items-center space-x-1"
                              >
                                <span>🔄</span>
                                <span>Retry</span>
                              </button>
                            )}
                          </div>
                        </div>
                      </div>
                      <div
                        className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
                          message.type === "user"
                            ? "bg-gradient-to-br from-blue-500 to-indigo-600 order-1"
                            : "bg-gradient-to-br from-indigo-500 to-purple-600 order-2"
                        }`}
                      >
                        {message.type === "user" ? (
                          <Icons.User className="w-4 h-4 text-white" />
                        ) : (
                          <Icons.AIBuddy className="w-4 h-4 text-white" />
                        )}
                      </div>
                    </motion.div>
                  ))
                )}
                {isTyping && (
                  <motion.div
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                    className="flex justify-start"
                  >
                    <div className="w-8 h-8 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-full flex items-center justify-center flex-shrink-0 mr-3">
                      <Icons.AIBuddy className="w-4 h-4 text-white" />
                    </div>
                    <div className="bg-white/80 backdrop-blur-sm p-4 rounded-2xl border border-white/50 shadow-sm">
                      <div className="flex space-x-1">
                        <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce"></div>
                        <div
                          className="w-2 h-2 bg-purple-400 rounded-full animate-bounce"
                          style={{ animationDelay: "0.1s" }}
                        ></div>
                        <div
                          className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce"
                          style={{ animationDelay: "0.2s" }}
                        ></div>
                      </div>
                    </div>
                  </motion.div>
                )}
                <div ref={chatEndRef} />
              </div>

              {/* Chat Input */}
              <div className="p-6 border-t border-surface-border bg-white/40 backdrop-blur-sm flex-shrink-0">
                <div className="flex space-x-4">
                  <div className="flex-1 relative">
                    <input
                      ref={inputRef}
                      type="text"
                      value={inputMessage}
                      onChange={(e) => setInputMessage(e.target.value)}
                      onKeyPress={handleKeyPress}
                      placeholder="Ask me anything about your health and wellness..."
                      className="w-full p-4 pr-12 bg-white/80 backdrop-blur-sm border border-white/50 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent placeholder-text-secondary text-text-primary shadow-sm"
                      disabled={isLoading}
                    />
                    <div className="absolute right-3 top-1/2 transform -translate-y-1/2">
                      <Icons.MessageCircle className="w-5 h-5 text-text-secondary" />
                    </div>
                  </div>
                  <button
                    onClick={handleSendMessage}
                    disabled={isLoading || !inputMessage.trim()}
                    className="px-6 py-4 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-xl hover:from-indigo-600 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 shadow-lg hover:shadow-xl transform hover:scale-105 disabled:transform-none"
                  >
                    {isLoading ? (
                      <Icons.Loading className="w-5 h-5 animate-spin" />
                    ) : (
                      <Icons.Send className="w-5 h-5" />
                    )}
                  </button>
                </div>
              </div>
            </div>
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
};

export default AIBuddyChatModal;