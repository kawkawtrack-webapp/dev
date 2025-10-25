import { Send, X, MessageSquare } from 'lucide-react';
import { useState, useEffect } from 'react';
import { generateResponse } from '../../lib/openrouter';

function Chatbot() {
  const [messages, setMessages] = useState([
    { from: 'bot', text: 'Hello! How can I help you today?' },
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isMinimized, setIsMinimized] = useState(true);
  const [isHovering, setIsHovering] = useState(false);

  useEffect(() => {
    let timer;
    if (!isMinimized && !isHovering) {
      timer = setTimeout(() => {
        setIsMinimized(true);
      }, 15000); // 15 seconds
    }
    return () => clearTimeout(timer);
  }, [isMinimized, isHovering]);

  const handleSend = async () => {
    if (inputValue.trim() === '') return;

    const userMessage = { from: 'user', text: inputValue };
    setMessages((prev) => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    const botResponse = await generateResponse(inputValue);
    const botMessage = { from: 'bot', text: botResponse };
    setMessages((prev) => [...prev, botMessage]);
    setIsLoading(false);
  };

  if (isMinimized) {
    return (
      <button
        onClick={() => setIsMinimized(false)}
        className="fixed bottom-4 right-4 w-16 h-16 bg-indigo-600 text-white rounded-full shadow-2xl flex items-center justify-center hover:bg-indigo-700 transition-transform transform hover:scale-110"
      >
        <MessageSquare size={32} />
      </button>
    );
  }

  return (
    <div 
      className="fixed bottom-4 right-4 w-80 h-96 bg-white rounded-lg shadow-2xl flex flex-col transition-all duration-300 ease-in-out transform origin-bottom-right" 
      onMouseEnter={() => setIsHovering(true)}
      onMouseLeave={() => setIsHovering(false)}
    >
      <div className="flex items-center justify-between p-4 bg-indigo-600 text-white rounded-t-lg">
        <h3 className="font-semibold">KawKaw-Bot</h3>
        <button 
          onClick={() => setIsMinimized(true)}
          className="hover:bg-indigo-700 p-1 rounded-full"
        >
          <X size={20} />
        </button>
      </div>
      <div className="flex-grow p-4 overflow-y-auto">
        {messages.map((msg, index) => (
          <div
            key={index}
            className={`flex ${msg.from === 'user' ? 'justify-end' : 'justify-start'} mb-4`}
          >
            <div
              className={`${msg.from === 'user' ? 'bg-indigo-500 text-white' : 'bg-slate-200 text-slate-800'} p-3 rounded-lg max-w-xs`}
            >
              {msg.text}
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="flex justify-start mb-4">
            <div className="bg-slate-200 text-slate-800 p-3 rounded-lg max-w-xs">
              Typing...
            </div>
          </div>
        )}
      </div>
      <div className="p-4 border-t">
        <div className="flex items-center">
          <input
            type="text"
            placeholder="Ask me anything..."
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
            className="w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
          <button
            onClick={handleSend}
            className="ml-3 bg-indigo-600 text-white p-2 rounded-lg hover:bg-indigo-700 disabled:opacity-50"
            disabled={isLoading}
          >
            <Send size={20} />
          </button>
        </div>
      </div>
    </div>
  );
}

export default Chatbot;