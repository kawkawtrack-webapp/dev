import React, { useState } from "react";
import Sidebar from "./sidebar";
import Header from "./Header";
import Chatbot from "./Chatbot";

const PageTemplate = ({ title, subtitle, children }) => {
  const [sidebarOpen, setSidebarOpen] = useState(true);

  return (
    <div className="min-h-screen bg-gradient-to-br from-white to-slate-50 text-slate-900">
      <Sidebar open={sidebarOpen} setOpen={setSidebarOpen} />
      <div 
        className={`flex flex-col min-h-screen transition-all duration-300 ${
          sidebarOpen ? 'ml-64' : 'ml-20'
        }`}
      >
        <Header sidebarOpen={sidebarOpen} />
        <main className="flex-1 px-6 pt-24 pb-10 max-w-7xl mx-auto w-full">
          {title && (
            <h1 className="text-3xl md:text-4xl lg:text-5xl font-bold mb-6 text-slate-800">
              {title}
            </h1>
          )}
          {subtitle && (
            <p className="text-lg md:text-xl text-slate-600 mb-8">
              {subtitle}
            </p>
          )}
          {children}
        </main>
      </div>
      <Chatbot />
    </div>
  );
};

export default PageTemplate;