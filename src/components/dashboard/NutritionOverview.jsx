import React from "react";

function NutritionOverview() {
    const macros = [
      { label: "Calories", value: "1850g / 2200g", percent: 84, color: "bg-orange-400" },
      { label: "Protein", value: "120g / 150g", percent: 80, color: "bg-green-400" },
      { label: "Carbs", value: "180g / 220g", percent: 82, color: "bg-sky-400" },
      { label: "Fat", value: "65g / 80g", percent: 81, color: "bg-pink-400" },
    ];
  
    return (
      <div className="card col-span-2">
        <h3 className="text-heading mb-4">Today's Nutrition Overview</h3>
        <div className="space-y-4">
          {macros.map((m, i) => (
            <div key={i}>
              <div className="flex justify-between text-body font-medium">
                <span>{m.label}</span>
                <span>{m.value}</span>
              </div>
              <div className="w-full h-2 bg-surface-border rounded-full mt-1">
                <div className={`h-2 rounded-full ${m.color}`} style={{ width: `${m.percent}%` }} />
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

export default NutritionOverview;