import React, { useMemo, useState } from "react";
import { Save, Search, PlusCircle, ScanLine, Download, Info } from "lucide-react";
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from "recharts";
import { formatTimestamp } from '../../utils/dateUtils';

/**
 * MealTracking.jsx — Two-card layout
 * Card 1: Full Meal Information (all meals + search + actions)
 * Card 2: Insights (Pie chart + fun casual info + suggestions)
 *
 * Also includes: Mood tracking (before/after), CSV export, goals progress.
 * Buttons & dropdowns sized up by ~25% for better focus.
 */

// -------------------- Configs & Mock Data -------------------- //
const MOODS = [
  { id: "ecstatic", label: "Ecstatic", emoji: "🤩", color: "#8b5cf6" },
  { id: "happy", label: "Happy", emoji: "😊", color: "#22c55e" },
  { id: "calm", label: "Calm", emoji: "😌", color: "#6b7280" },
  { id: "focused", label: "Focused", emoji: "🧠", color: "#3b82f6" },
  { id: "neutral", label: "Neutral", emoji: "🙂", color: "#f59e0b" },
  { id: "stressed", label: "Stressed", emoji: "😣", color: "#ef4444" },
  { id: "tired", label: "Tired", emoji: "🥱", color: "#a855f7" },
];

const MEAL_TYPES = [
  { key: "breakfast", label: "Breakfast", icon: "🍳" },
  { key: "lunch", label: "Lunch", icon: "🥗" },
  { key: "snack", label: "Snack", icon: "🍪" },
  { key: "dinner", label: "Dinner", icon: "🍛" },
];

const GOALS_DEFAULT = {
  calories: 2000,
  carbs: 250, // g
  protein: 120, // g
  fat: 70, // g
};

const SEED_MEALS_TODAY = {
  breakfast: {
    beforeMood: "calm",
    afterMood: "focused",
    items: [
      { id: "1", name: "Oatmeal", calories: 180, carbs: 32, protein: 6, fat: 3, time: "08:10" },
      { id: "2", name: "Black Coffee", calories: 5, carbs: 0, protein: 0, fat: 0, time: "08:15" },
    ],
  },
  lunch: {
    beforeMood: "focused",
    afterMood: "happy",
    items: [
      { id: "3", name: "Chicken Rice (breast)", calories: 520, carbs: 64, protein: 36, fat: 12, time: "13:05" },
      { id: "4", name: "Iced Tea (less sugar)", calories: 80, carbs: 20, protein: 0, fat: 0, time: "13:10" },
    ],
  },
  snack: {
    beforeMood: "neutral",
    afterMood: "calm",
    items: [
      { id: "5", name: "Greek Yogurt", calories: 120, carbs: 9, protein: 15, fat: 3, time: "16:20" },
    ],
  },
  dinner: {
    beforeMood: "tired",
    afterMood: "calm",
    items: [
      { id: "6", name: "Grilled Salmon", calories: 430, carbs: 0, protein: 38, fat: 28, time: "19:30" },
      { id: "7", name: "Mixed Greens", calories: 70, carbs: 10, protein: 3, fat: 2, time: "19:35" },
    ],
  },
};

const COLORS = [
  "var(--chart-1, #6366f1)",
  "var(--chart-2, #22c55e)",
  "var(--chart-3, #f59e0b)",
  "var(--chart-4, #ef4444)",
];

// -------------------- Utilities -------------------- //
function classNames(...arr) {
  return arr.filter(Boolean).join(" ");
}

function toCSV(rows) {
  const header = Object.keys(rows[0] || {}).join(",");
  const body = rows.map((r) => Object.values(r).join(",")).join("\n");
  return `${header}\n${body}`;
}

function download(filename, text) {
  const blob = new Blob([text], { type: "text/csv;charset=utf-8;" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.setAttribute("download", filename);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
}

// -------------------- Subcomponents -------------------- //
const TabButton = ({ active, children, onClick }) => (
  <button
    onClick={onClick}
    className={classNames(
      "px-5 py-3 rounded-full text-base font-medium transition-all", // 25% larger
      active
        ? "bg-black text-white dark:bg-white dark:text-black shadow"
        : "bg-zinc-100 text-zinc-700 hover:bg-zinc-200 dark:bg-zinc-900 dark:text-zinc-300 dark:hover:bg-zinc-800"
    )}
  >
    {children}
  </button>
);

const MoodBadge = ({ moodId }) => {
  const mood = MOODS.find((m) => m.id === moodId);
  if (!mood) return null;
  return (
    <span
      className="inline-flex items-center gap-1 px-3 py-2 rounded-full text-sm" // 25% larger
      style={{ background: mood.color + "22", color: mood.color }}
    >
      <span>{mood.emoji}</span>
      <span>{mood.label}</span>
    </span>
  );
};

const MoodSelector = ({ label, value, onChange }) => {
  return (
    <div className="flex items-center gap-3">
      <span className="text-sm text-zinc-500">{label}</span>
      <div className="relative">
        <select
          className="appearance-none pr-10 pl-3 py-2 text-base rounded-md border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950" // 25% larger
          value={value || ""}
          onChange={(e) => onChange(e.target.value)}
        >
          <option value="">— Select —</option>
          {MOODS.map((m) => (
            <option key={m.id} value={m.id}>
              {m.emoji} {m.label}
            </option>
          ))}
        </select>
        <span className="pointer-events-none absolute right-3 top-1/2 -translate-y-1/2 text-zinc-400">▾</span>
      </div>
      {value && <MoodBadge moodId={value} />}
    </div>
  );
};

const Stat = ({ label, value, unit, sub }) => (
  <div className="p-4 rounded-2xl bg-zinc-50 dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800">
    <div className="text-xs text-zinc-500 mb-1">{label}</div>
    <div className="text-2xl font-semibold">
      {value}
      {unit ? <span className="text-sm text-zinc-500 ml-1">{unit}</span> : null}
    </div>
    {sub ? <div className="text-xs text-zinc-500 mt-1">{sub}</div> : null}
  </div>
);

const Progress = ({ value }) => (
  <div className="h-2.5 w-full rounded-full bg-zinc-100 dark:bg-zinc-800 overflow-hidden">{/* 25% taller */}
    <div
      className="h-full rounded-full bg-black dark:bg-white transition-all"
      style={{ width: `${Math.min(100, Math.max(0, value))}%` }}
    />
  </div>
);

const MealItemRow = ({ item }) => (
  <div className="grid grid-cols-12 gap-3 text-sm items-center py-2 border-b border-zinc-100 dark:border-zinc-800">
    <div className="col-span-5 truncate">{item.name}</div>
    <div className="col-span-2 tabular-nums">{item.time}</div>
    <div className="col-span-1 tabular-nums text-right">{item.calories}</div>
    <div className="col-span-1 tabular-nums text-right">{item.carbs}</div>
    <div className="col-span-1 tabular-nums text-right">{item.protein}</div>
    <div className="col-span-1 tabular-nums text-right">{item.fat}</div>
    <div className="col-span-1 text-right">
      <button className="text-xs px-3 py-1.5 rounded-md bg-zinc-100 hover:bg-zinc-200 dark:bg-zinc-900 dark:hover:bg-zinc-800">{/* 25% larger */}
        Edit
      </button>
    </div>
  </div>
);

const EmptyState = ({ icon = "🍽️", title = "Nothing here yet", hint }) => (
  <div className="flex flex-col items-center justify-center text-center p-8 rounded-2xl border border-dashed border-zinc-300 dark:border-zinc-700 bg-white/40 dark:bg-zinc-950/40">
    <div className="text-4xl mb-2">{icon}</div>
    <div className="font-medium">{title}</div>
    {hint && <div className="text-sm text-zinc-500 mt-1">{hint}</div>}
  </div>
);

const MealCard = ({ type, data, onUpdateMood, itemsFiltered }) => {
  const mealMeta = MEAL_TYPES.find((m) => m.key === type);
  const { beforeMood, afterMood } = data || {};
  const items = itemsFiltered || data?.items || [];
  const hasItems = items.length > 0;

  return (
    <div className="rounded-2xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950">
      <div className="p-5 flex items-start justify-between">
        <div className="flex items-center gap-3">
          <div className="text-2xl" aria-hidden>{mealMeta?.icon}</div>
          <div>
            <div className="text-lg font-semibold">{mealMeta?.label}</div>
            <div className="text-xs text-zinc-500">Log foods, track macros & mood</div>
          </div>
        </div>
        <div className="flex items-center gap-4">
          <MoodSelector
            label="Before"
            value={beforeMood || ""}
            onChange={(v) => onUpdateMood(type, "beforeMood", v)}
          />
          <MoodSelector
            label="After"
            value={afterMood || ""}
            onChange={(v) => onUpdateMood(type, "afterMood", v)}
          />
        </div>
      </div>

      <div className="px-5">
        <div className="grid grid-cols-12 gap-3 text-xs text-zinc-500 pb-2 border-b border-zinc-100 dark:border-zinc-800">
          <div className="col-span-5">Food</div>
          <div className="col-span-2">Time</div>
          <div className="col-span-1 text-right">Cal</div>
          <div className="col-span-1 text-right">Carb</div>
          <div className="col-span-1 text-right">Prot</div>
          <div className="col-span-1 text-right">Fat</div>
          <div className="col-span-1 text-right"> </div>
        </div>

        {hasItems ? (
          <div className="divide-y divide-zinc-100 dark:divide-zinc-800">
            {items.map((item) => (
              <MealItemRow key={item.id} item={item} />
            ))}
          </div>
        ) : (
          <div className="p-5">
            <EmptyState
              icon="📖"
              title="No foods logged"
              hint="Scan or add foods to start tracking this meal."
            />
          </div>
        )}
      </div>
    </div>
  );
};

// -------------------- Helpers -------------------- //
const getFunCopy = ({ totals, goals, topSlice }) => {
  const calPct = Math.round((totals.calories / goals.calories) * 100);
  const emoji = calPct < 50 ? "🧊" : calPct < 90 ? "🔥" : "🚀";
  const macroNote = totals.protein < goals.protein * 0.6
    ? "Protein party belum start — maybe add eggs, tofu, or grilled chicken."
    : totals.carbs > goals.carbs * 0.9
      ? "Carbs dah meriah. Consider a lighter carb for dinner."
      : "Macros looking balanced. Nice pacing!";
  const sliceNote = topSlice ? `Most calories came from **${topSlice.name}** — sedap, but keep it mindful.` : "";
  return `${emoji} You’re at ${calPct}% of your daily calories. ${macroNote} ${sliceNote}`;
};

// -------------------- Main Component -------------------- //
export default function MealTracking() {
  const [query, setQuery] = useState("");
  const [goals] = useState(GOALS_DEFAULT);
  const [dayData, setDayData] = useState(SEED_MEALS_TODAY);

  // Filter items by search
  const filteredMeals = useMemo(() => {
    if (!query.trim()) return dayData;
    const q = query.toLowerCase();
    const out = {};
    for (const t of MEAL_TYPES) {
      const items = (dayData?.[t.key]?.items || []).filter((i) => i.name.toLowerCase().includes(q));
      if (dayData?.[t.key]) out[t.key] = { ...dayData[t.key], items };
    }
    return out;
  }, [dayData, query]);

  // Totals
  const totals = useMemo(() => {
    const all = MEAL_TYPES.flatMap((t) => filteredMeals?.[t.key]?.items || []);
    const sum = (k) => all.reduce((s, x) => s + (x[k] || 0), 0);
    return {
      calories: sum("calories"),
      carbs: sum("carbs"),
      protein: sum("protein"),
      fat: sum("fat"),
      count: all.length,
    };
  }, [filteredMeals]);

  const remaining = {
    calories: Math.max(0, goals.calories - totals.calories),
    carbs: Math.max(0, goals.carbs - totals.carbs),
    protein: Math.max(0, goals.protein - totals.protein),
    fat: Math.max(0, goals.fat - totals.fat),
  };

  // Pie data
  const byMealTotals = useMemo(() => {
    return MEAL_TYPES.map((m, idx) => {
      const items = filteredMeals[m.key]?.items || [];
      const calories = items.reduce((s, x) => s + x.calories, 0);
      return { name: m.label, calories, fill: COLORS[idx % COLORS.length] };
    });
  }, [filteredMeals]);

  const topSlice = useMemo(() => {
    const sorted = [...byMealTotals].sort((a, b) => b.calories - a.calories);
    return sorted[0];
  }, [byMealTotals]);

  const funCopy = getFunCopy({ totals, goals, topSlice });

  const exportCSV = () => {
    const rows = MEAL_TYPES.flatMap((t) => (filteredMeals[t.key]?.items || []).map((it) => ({
      meal: t.key,
      name: it.name,
      time: it.time,
      calories: it.calories,
      carbs: it.carbs,
      protein: it.protein,
      fat: it.fat,
    })));
    if (!rows.length) return;
    const csv = toCSV(rows);
    download(`meals-${formatTimestamp(new Date())}.csv`, csv);
  };

  const onUpdateMood = (mealKey, which, value) => {
    setDayData((prev) => ({
      ...prev,
      [mealKey]: {
        ...prev[mealKey],
        [which]: value,
      },
    }));
  };

  return (
    <div className="max-w-7xl mx-auto px-4 md:px-6 lg:px-8 py-8">
      {/* Header */}
      <header className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h1 className="text-2xl md:text-3xl font-semibold tracking-tight">Meal Tracking</h1>
          <p className="text-sm text-zinc-500">Two-card layout: full meal log + insightful pie breakdown.</p>
        </div>
        <div className="flex items-center gap-2">
          <button className="inline-flex items-center gap-2 px-4 py-3 rounded-xl bg-zinc-100 hover:bg-zinc-200 dark:bg-zinc-900 dark:hover:bg-zinc-800 text-sm">{/* 25% larger */}
            <Save className="w-5 h-5" /> Save Day
          </button>
        </div>
      </header>

      {/* Cards Grid (2 cards) */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Card 1: Full Meal Information (spans 2 cols) */}
        <section className="lg:col-span-2 rounded-3xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950 p-5">
          {/* Toolbar */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-3 mb-6">
            <div className="relative flex-1 max-w-md">
              <Search className="w-5 h-5 absolute left-3 top-1/2 -translate-y-1/2 text-zinc-400" />
              <input
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Search foods…"
                className="w-full pl-11 pr-3 py-3 rounded-xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950 text-sm" // 25% larger
              />
            </div>
            <div className="flex items-center gap-2">
              <button className="inline-flex items-center gap-2 px-4 py-3 rounded-xl bg-zinc-100 hover:bg-zinc-200 dark:bg-zinc-900 dark:hover:bg-zinc-800 text-sm">{/* 25% larger */}
                <ScanLine className="w-5 h-5" /> Scan Food
              </button>
              <button className="inline-flex items-center gap-2 px-4 py-3 rounded-xl bg-black text-white dark:bg-white dark:text-black text-sm">{/* 25% larger */}
                <PlusCircle className="w-5 h-5" /> Add Food
              </button>
              <button onClick={exportCSV} className="inline-flex items-center gap-2 px-4 py-3 rounded-xl bg-zinc-100 hover:bg-zinc-200 dark:bg-zinc-900 dark:hover:bg-zinc-800 text-sm">
                <Download className="w-5 h-5" /> CSV
              </button>
            </div>
          </div>

          {/* Summary mini-stats */}
          <section className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4 mb-5">
            <div className="p-5 rounded-2xl border border-zinc-200 dark:border-zinc-800">
              <div className="flex items-center justify-between mb-3">
                <div className="text-sm font-medium">Calories</div>
                <div className="text-xs text-zinc-500">Goal {goals.calories}</div>
              </div>
              <div className="text-3xl font-semibold tabular-nums">{totals.calories}</div>
              <div className="text-xs text-zinc-500">Remaining {remaining.calories}</div>
              <div className="mt-3"><Progress value={(totals.calories / goals.calories) * 100} /></div>
            </div>
            <Stat label="Carbs" value={totals.carbs} unit="g" sub={`Remaining ${remaining.carbs} g`} />
            <Stat label="Protein" value={totals.protein} unit="g" sub={`Remaining ${remaining.protein} g`} />
            <Stat label="Fat" value={totals.fat} unit="g" sub={`Remaining ${remaining.fat} g`} />
          </section>

          {/* All meal sections stacked */}
          <div className="space-y-5">
            {MEAL_TYPES.map((mt) => (
              <MealCard
                key={mt.key}
                type={mt.key}
                data={dayData?.[mt.key]}
                onUpdateMood={onUpdateMood}
                itemsFiltered={filteredMeals?.[mt.key]?.items}
              />
            ))}
          </div>
        </section>

        {/* Card 2: Insights (Pie + fun copy + quick suggestions) */}
        <section className="rounded-3xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950 p-5 flex flex-col">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold">Today’s Insights</h3>
            <span className="inline-flex items-center gap-1 text-xs text-zinc-500"><Info className="w-4 h-4" /> auto‑generated</span>
          </div>

          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={byMealTotals} dataKey="calories" nameKey="name" outerRadius={110}>
                  {byMealTotals.map((e, i) => (
                    <Cell key={i} fill={e.fill} />
                  ))}
                </Pie>
                <Tooltip />
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div className="mt-4 p-4 rounded-2xl bg-zinc-50 dark:bg-zinc-900 border border-zinc-200 dark:border-zinc-800">
            <p className="text-sm leading-relaxed">
              {funCopy}
            </p>
            <ul className="mt-3 text-sm list-disc pl-5 space-y-1">
              {totals.protein < goals.protein && (
                <li>Boost protein: add {""}
                  <span className="font-medium">eggs / tofu / chicken breast / edamame</span> to the next meal.</li>
              )}
              {totals.calories > goals.calories * 0.9 && (
                <li>Calories almost capped — consider {""}
                  <span className="font-medium">veggie-heavy</span> dinner and {""}
                  <span className="font-medium">low-sugar drinks</span>.</li>
              )}
              {remaining.carbs < 40 && (
                <li>Carbs are sufficient — swap to {""}
                  <span className="font-medium">greens</span> or {""}
                  <span className="font-medium">lean protein</span> for balance.</li>
              )}
              {topSlice?.name === "Dinner" && (
                <li>Dinner took the spotlight — keep portions mindful to sleep better. 😴</li>
              )}
              {!topSlice || topSlice?.name !== "Dinner" ? (
                <li>Nice distribution so far — keep sipping water and stay kaw‑kaw hydrated. 💧</li>
              ) : null}
            </ul>
          </div>
        </section>
      </div>

      {/* Footer Note */}
      <p className="text-xs text-zinc-500 mt-6">Tip: Scan or add foods as you go. Suggestions adapt instantly.</p>
    </div>
  );
}
