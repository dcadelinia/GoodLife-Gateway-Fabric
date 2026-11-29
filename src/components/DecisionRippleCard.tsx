"use client";

import React, { useState } from "react";

const MITIGATION_OPTIONS = [
  { id: "local_hiring_and_sourcing", label: "Local Hiring & Main St. Sourcing" },
  { id: "off_grid_power", label: "Off-Grid / Microgrid Power" },
  { id: "closed_loop_water", label: "Closed-Loop Water" },
  { id: "permeable_grading", label: "Permeable Drainage Grading" },
  { id: "circular_offtake", label: "Bio-Circular Offtake" },
];

export function DecisionRippleCard() {
  const [citizenPct, setCitizenPct] = useState<number>(35);
  const [selectedMitigations, setSelectedMitigations] = useState<string[]>([
    "local_hiring_and_sourcing",
  ]);

  const toggleMitigation = (id: string) => {
    setSelectedMitigations((prev) =>
      prev.includes(id) ? prev.filter((item) => item !== id) : [...prev, id]
    );
  };

  // Real-time client preview matching DecisionRippleSimulator math
  const citizenFactor = citizenPct / 100;
  const citizenBoost = Math.round(citizenFactor * 18);
  const utilityPressure = selectedMitigations.includes("off_grid_power") ? 2 : 10;
  const wealthGain =
    (selectedMitigations.includes("local_hiring_and_sourcing") ? 8 : 2) +
    Math.round(citizenFactor * 12);

  const rings = [
    {
      name: "1. Community Citizens & Households",
      score: Math.min(100, Math.max(0, 72 + wealthGain + citizenBoost - utilityPressure)),
      detail: `Neighborhood wealth retention +${wealthGain}% · Citizen alert boost +${citizenBoost} pts`,
    },
    {
      name: "2. Local Infrastructure & Main Street",
      score: Math.min(
        100,
        Math.max(0, 75 + 7 + Math.round(citizenFactor * 6) - (selectedMitigations.includes("off_grid_power") ? 1 : 14))
      ),
      detail: selectedMitigations.includes("off_grid_power")
        ? "Substation load neutralized via off-grid power"
        : "Adds +14% load to local utility grid",
    },
    {
      name: "3. National Freight & Supply Corridors",
      score: Math.min(100, 76 + Math.round(citizenFactor * 4)),
      detail: `Interstate corridor resilience +${(6 + citizenFactor * 4).toFixed(1)}%`,
    },
    {
      name: "4. International Trade & Circularity",
      score: selectedMitigations.includes("circular_offtake") ? 76 : 73,
      detail: selectedMitigations.includes("circular_offtake")
        ? "Circular domestic routing reduces import shock risk"
        : "Baseline cross-border supply continuity",
    },
    {
      name: "5. Environmental & Watershed Ecosystem",
      score: Math.min(
        100,
        Math.max(
          0,
          100 -
            (selectedMitigations.includes("closed_loop_water") ? 3 : 12) -
            (selectedMitigations.includes("permeable_grading") ? 5 : 15) +
            Math.round(citizenFactor * 8)
        )
      ),
      detail: "Models aquifer drawdown, stormwater runoff & citizen reporting",
    },
  ];

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950/90 p-5 text-slate-100 shadow-md">
      <div className="border-b border-slate-800 pb-3">
        <span className="text-xs font-mono uppercase tracking-wider text-sky-400">
          5-Ring Ripple Simulator
        </span>
        <h2 className="text-lg font-bold">
          Decision & Citizen Action Impact Explorer
        </h2>
        <p className="text-xs text-slate-400">
          Adjust citizen participation and design safeguards to see how choices ripple from your block to the globe.
        </p>
      </div>

      {/* Citizen Participation Slider */}
      <div className="mt-4 rounded-lg border border-slate-800 bg-slate-900/50 p-3">
        <div className="flex items-center justify-between text-xs font-semibold">
          <span className="text-emerald-300">
            Everyday Citizen Check-In & Local Participation
          </span>
          <span className="font-mono text-sm text-emerald-400">{citizenPct}%</span>
        </div>
        <input
          type="range"
          min={0}
          max={100}
          value={citizenPct}
          onChange={(e) => setCitizenPct(Number(e.target.value))}
          className="mt-2 w-full accent-emerald-400"
        />
      </div>

      {/* Mitigation Toggles */}
      <div className="mt-3 flex flex-wrap gap-2">
        {MITIGATION_OPTIONS.map((m) => {
          const active = selectedMitigations.includes(m.id);
          return (
            <button
              key={m.id}
              onClick={() => toggleMitigation(m.id)}
              className={`rounded-full border px-3 py-1 text-xs font-medium transition ${
                active
                  ? "border-sky-400 bg-sky-500/20 text-sky-200"
                  : "border-slate-700 bg-slate-900 text-slate-400 hover:border-slate-600"
              }`}
            >
              {active ? "✓ " : "+ "}
              {m.label}
            </button>
          );
        })}
      </div>

      {/* 5 Ripple Rings Output */}
      <div className="mt-4 space-y-2.5">
        {rings.map((ring) => (
          <div
            key={ring.name}
            className="rounded-lg border border-slate-800 bg-slate-900/60 p-3"
          >
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-slate-200">{ring.name}</span>
              <span className="font-mono text-sm font-bold text-emerald-400">
                {ring.score}/100
              </span>
            </div>
            <p className="mt-1 text-[11px] text-slate-400">{ring.detail}</p>
          </div>
        ))}
      </div>
    </div>
  );
      }
