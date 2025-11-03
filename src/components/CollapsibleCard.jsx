import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronDown } from 'lucide-react';

const CollapsibleCard = ({ title, icon, children, defaultOpen = true }) => {
    const [isOpen, setIsOpen] = useState(defaultOpen);

    return (
        <div className="bg-gray-50 dark:bg-gray-800 rounded-xl shadow-lg border border-gray-200 dark:border-gray-700 hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1">
            <div className="flex justify-between items-center cursor-pointer p-6" onClick={() => setIsOpen(!isOpen)}>
                <h2 className="font-semibold text-lg flex items-center gap-3 text-gray-800 dark:text-gray-100">
                    {icon && <span className="flex-shrink-0">{icon}</span>}
                    {title}
                </h2>
                <motion.div 
                    animate={{ rotate: isOpen ? 0 : -180 }}
                    className="text-gray-500 dark:text-gray-400"
                >
                    <ChevronDown />
                </motion.div>
            </div>
            <AnimatePresence>
            {isOpen && (
                <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: 'auto', opacity: 1 }}
                    exit={{ height: 0, opacity: 0 }}
                    className="overflow-hidden border-t border-gray-100 dark:border-gray-700"
                >
                    <div className="p-6">
                     {children}
                    </div>
                </motion.div>
            )}
            </AnimatePresence>
        </div>
    );
}

export default CollapsibleCard;