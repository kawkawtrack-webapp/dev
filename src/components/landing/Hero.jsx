import React, { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { motion } from "framer-motion";
import ShuffleGrid from "./ShuffleGrid";

function Hero() {
    const navigate = useNavigate();
  
    return (
      <section className="w-full px-4 sm:px-6 lg:px-8 py-12 sm:py-16 lg:py-20">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 items-center gap-8 lg:gap-12">
            <div className="order-2 lg:order-1">
              <motion.span 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6 }}
                className="block mb-4 text-xs md:text-sm text-indigo-500 font-semibold tracking-wide uppercase"
              >
                KawKaw Track · Calories × Mood × Lifestyle
              </motion.span>
  
              <motion.h1 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.1 }}
                className="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-bold leading-tight"
              >
                Track your meals, boost your mood,
                <br />
                <span className="text-indigo-600">live healthier</span>
              </motion.h1>
  
              <motion.p 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.2 }}
                className="text-base md:text-lg text-slate-700 my-4 md:my-6 max-w-2xl"
              >
                KawKaw Track isn't just a calorie counter — it helps you understand how food and emotions are connected. Get insights, build better habits, and discover your personal path to a balanced lifestyle.
              </motion.p>
  
              <motion.div 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.3 }}
                className="flex flex-col sm:flex-row gap-4 mt-6"
              >
                <button 
                  onClick={() => navigate('/dashboard')}
                  className="btn btn-primary px-6 py-3 text-base font-semibold rounded-lg shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1"
                >
                  Try Demo
                </button>
                <button 
                  onClick={() => navigate('/signup')}
                  className="btn btn-outline px-6 py-3 text-base font-semibold rounded-lg border-2 hover:bg-slate-50 transition-all duration-300"
                >
                  Learn More
                </button>
              </motion.div>
  
              <motion.p 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.4 }}
                className="text-xs text-slate-500 mt-3"
              >
                🎉 Free 30 days · No credit card required
              </motion.p>
            </div>
  
            <motion.div 
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.8, delay: 0.2 }}
              className="order-1 lg:order-2"
            >
              <div className="h-[400px] rounded-xl overflow-hidden shadow-2xl bg-white p-4">
                <ShuffleGrid />
              </div>
            </motion.div>
          </div>
        </div>
      </section>
    );
  }

  export default Hero;