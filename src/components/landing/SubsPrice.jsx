import React, { useState } from 'react';
import { CheckCircle } from 'lucide-react';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';

const plans = [
  {
    name: 'Free',
    price: 'RM0',
    features: [
      'Basic Meal Logging',
      'Mood Tracking (3 entries/day)',
      'Calorie & Macro Goals',
      'Community Access',
    ],
    cta: 'Start for Free',
    primary: false,
  },
  {
    name: 'Basic',
    price: 'RM15',
    features: [
      'Unlimited Meal Logging',
      'Unlimited Mood Tracking',
      'Advanced Nutrient Tracking',
      'AI-Powered Meal Suggestions',
      'Personalized Health Insights',
      'Export Data',
    ],
    cta: 'Get Started',
    primary: true,
  },
  {
    name: 'Premium',
    price: 'RM30',
    features: [
      'All Basic Features',
      'Advanced AI Chatbot (Gemini)',
      'Mood Scanner with Selfie',
      'Customizable Meal Plans',
      'Priority Support',
      'Exclusive Content & Recipes',
    ],
    cta: 'Go Premium',
    primary: false,
  },
];

function SubsPrice() {
  const navigate = useNavigate();

  return (
    <section className="w-full px-4 sm:px-6 lg:px-8 py-16 sm:py-20">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12">
          <h2 className="text-3xl sm:text-4xl font-bold">Find the perfect plan</h2>
          <p className="text-slate-600 mt-3 text-lg">Start for free, or unlock powerful AI features with a subscription.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {plans.map((plan) => (
            <motion.div
              key={plan.name}
              whileHover="hover"
              transition={{
                duration: 1,
                ease: "backInOut",
              }}
              variants={{
                hover: {
                  scale: 1.05,
                },
              }}
              className={`rounded-2xl border p-6 flex flex-col ${plan.primary ? 'border-indigo-500' : 'border-slate-200'}`}
            >
              <div className="flex-grow">
                <h3 className="text-lg font-semibold">{plan.name}</h3>
                <p className="text-3xl font-bold my-4">
                  {plan.price} <span className="text-base font-normal text-slate-500">/ month</span>
                </p>
                <ul className="space-y-3">
                  {plan.features.map((feature) => (
                    <li key={feature} className="flex items-center gap-3">
                      <CheckCircle className="h-5 w-5 text-green-500" />
                      <span className="text-slate-700">{feature}</span>
                    </li>
                  ))}
                </ul>
              </div>
              <button
                onClick={() => navigate('/signup')}
                className={`w-full mt-8 py-3 rounded-lg font-semibold ${plan.primary ? 'bg-indigo-600 text-white hover:bg-indigo-700' : 'bg-slate-100 text-slate-800 hover:bg-slate-200'}`}>
                {plan.cta}
              </button>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default SubsPrice;