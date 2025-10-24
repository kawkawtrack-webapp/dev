import React from "react";

function Achievements() {
    const items = [
      { label: "7-Day Streak", desc: "Logged meals for 7 consecutive days", done: true },
      { label: "Hydration Hero", desc: "Drank 8 glasses of water", done: true },
      { label: "Protein Power", desc: "Met protein goal 5 days this week", done: false },
    ];
  
    return (
      <div className="card col-span-2">
        <h3 className="text-heading mb-4">Achievements & Challenges</h3>
        <ul className="space-y-3">
          {items.map((it, i) => (
            <li key={i} className="flex items-start justify-between p-3 rounded-xl border bg-surface-hover">
              <div>
                <p className="font-medium text-text-primary">{it.label}</p>
                <p className="text-caption text-text-secondary">{it.desc}</p>
              </div>
              {it.done && <span className="text-caption font-semibold text-success">Completed</span>}
            </li>
          ))}
        </ul>
      </div>
    );
  }

export default Achievements;