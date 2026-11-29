"use client";

import React, { useState } from "react";

interface ChecklistStep {
  id: string;
  phase: "Assess" | "Align" | "Architect" | "Coordinate" | "Preserve";
  title: string;
  advisorNode: string;
  description: string;
  completed: boolean;
}

const INITIAL_STEPS: ChecklistStep[] = [
  {
    id: "step-1",
    phase: "Assess",
    title: "Run EarthTwin™ Botanical & Ecosystem Baseline",
    advisorNode: "Land Professional",
    description: "Scan parcel for native herb yields, timber, hydrology, and carbon credit eligibility.",
    completed: true,
  },
  {
    id: "step-2",
    phase: "Align",
    title: "Audit Fractional Deeds & Family Governance",
    advisorNode: "Owner / Family & Attorney",
    description: "Verify title chain, resolve heirs' property clouds, and ratify family voting rules.",
    completed: false,
  },
  {
    id: "step-3",
    phase: "Architect",
    title: "Form Holding Entity & Unbundle Surface Rights",
    advisorNode: "Attorney",
    description: "Transfer deed into Family Land Trust / LLC and separate agro-botanical or corridor leases.",
    completed: false,
  },
  {
    id: "step-4",
    phase: "Coordinate",
    title: "Model Conservation Easements & Grant Liquidity",
    advisorNode: "CPA & Financial Advisor",
    description: "Offset estate tax exposure using conservation deductions and USDA/NRCS grant routing.",
    completed: false,
  },
  {
    id: "step-5",
    phase: "Preserve",
    title: "Activate VBE Equity Lock & 50-Year Succession Ledger",
    advisorNode: "Fiduciary",
    description: "Enable automated buyout floor protections and commit prior-art records to the ledger.",
    completed: false,
  },
];

export default function SuccessionChecklist() {
  const [steps, setSteps] = useState<ChecklistStep[]>(INITIAL_STEPS);

  const toggleStep = (id: string) => {
    setSteps((prev) =>
      prev.map((step) => (step.id === id ? { ...step, completed: !step.completed } : step))
    );
  };

  const completedCount = steps.filter((s) => s.completed).length;
  const progressPercent = Math.round((completedCount / steps.length) * 100);

  return (
    <div className="p-6 bg-slate-900 text-slate-100 rounded-xl border border-slate-700 shadow-lg max-w-3xl">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h2 className="text-xl font-bold tracking-tight text-teal-400">
            Strategic Asset Transition Readiness
          </h2>
          <p className="text-sm text-slate-400">
            Pre-Fiduciary Multi-Advisor Coordination Checklist (OSAS-1™)
          </p>
        </div>
        <div className="text-right">
          <span className="text-2xl font-bold text-teal-300">{progressPercent}%</span>
          <p className="text-xs text-slate-400">
            {completedCount} of {steps.length} Gates Cleared
          </p>
        </div>
      </div>

      <div className="w-full bg-slate-800 h-2 rounded-full mb-6 overflow-hidden">
        <div
          className="bg-teal-400 h-2 transition-all duration-300"
          style={{ width: `${progressPercent}%` }}
        />
      </div>

      <div className="space-y-3">
        {steps.map((step) => (
          <div
            key={step.id}
            onClick={() => toggleStep(step.id)}
            className={`p-4 rounded-lg border cursor-pointer transition-colors flex items-start gap-4 ${
              step.completed
                ? "bg-slate-800/60 border-teal-500/40"
                : "bg-slate-800 border-slate-700 hover:border-slate-500"
            }`}
          >
            <input
              type="checkbox"
              checked={step.completed}
              onChange={() => {}}
              className="mt-1 h-4 w-4 accent-teal-400 rounded cursor-pointer"
            />
            <div className="flex-1">
              <div className="flex items-center justify-between">
                <span className="text-xs font-semibold uppercase tracking-wider text-teal-400">
                  Phase: {step.phase}
                </span>
                <span className="text-xs px-2 py-0.5 rounded bg-slate-700 text-slate-300">
                  Node: {step.advisorNode}
                </span>
              </div>
              <h3 className={`font-semibold mt-1 ${step.completed ? "line-through text-slate-400" : "text-white"}`}>
                {step.title}
              </h3>
              <p className="text-sm text-slate-400 mt-1">{step.description}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
