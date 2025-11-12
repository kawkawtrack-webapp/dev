import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { FaLightbulb } from 'react-icons/fa6';

const triviaTips = [
    "The heart of a shrimp is located in its head.",
    "A snail can sleep for three years.",
    "The fingerprints of a koala are so indistinguishable from humans that they have on occasion been confused at a crime scene.",
    "Slugs have four noses.",
    "An ostrich's eye is bigger than its brain.",
    "Most lipstick contains fish scales.",
    "A crocodile cannot stick its tongue out.",
    "A shrimp's heart is in its head.",
    "It is physically impossible for pigs to look up into the sky.",
    "The \"sixth sick sheik's sixth sheep's sick\" is believed to be the toughest tongue twister in the English language."
];

const TriviaCard = () => {
    const [tip, setTip] = useState('');

    useEffect(() => {
        setTip(triviaTips[Math.floor(Math.random() * triviaTips.length)]);
    }, []);

    const getNewTip = () => {
        let newTip = triviaTips[Math.floor(Math.random() * triviaTips.length)];
        while (newTip === tip) {
            newTip = triviaTips[Math.floor(Math.random() * triviaTips.length)];
        }
        setTip(newTip);
    };

    return (
        <motion.div 
            className="bg-emerald-50 p-3 rounded-theme"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
        >
            <div className="flex items-center justify-between mb-2">
                <h2 className="font-semibold text-text-primary">Today's Trivia Tip</h2>
                <button 
                    onClick={getNewTip}
                    className="text-yellow-400 hover:text-yellow-500 transition-colors duration-300"
                >
                    <FaLightbulb className="w-5 h-5" />
                </button>
            </div>
            <div className="text-sm text-text-secondary">
                <p>{tip}</p>
            </div>
        </motion.div>
    );
};

export default TriviaCard;