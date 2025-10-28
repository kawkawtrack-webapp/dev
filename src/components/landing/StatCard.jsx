import React from "react";
import { motion } from "framer-motion";

const StatCard = ({ stat }) => {
    return (
      <motion.div
        variants={{
          initial: { scale: 0.5, y: 50, opacity: 0 },
          animate: { scale: 1, y: 0, opacity: 1 },
        }}
        transition={{ type: "spring", mass: 3, stiffness: 400, damping: 50 }}
        className="w-full p-6 bg-white rounded-lg shadow-lg flex flex-col items-center text-center"
      >
        <div className="text-4xl font-bold text-indigo-600">{stat.num}</div>
        <p className="text-sm text-slate-500 mt-2">{stat.text}</p>
      </motion.div>
    );
  };

  export default StatCard;