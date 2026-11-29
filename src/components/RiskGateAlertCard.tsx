"use client";

import React from "react";

export interface TriggeredImpact {
  code: string;
  issue: string;
  severity_weight: number;
  recommended_action: string;
}

export interface RiskEvaluationData {
  entity_id: string;
  profile_id: string;
  sub_sector: string;
  timestamp_utc: string;
  base_hazard_score: number;
  composite_risk_score: number;
  gate_status: "CLEAR" | "HOLD_REVIEW";
  triggered_impacts: TriggeredImpact[];
  compliance_note: string;
}

interface RiskGateAlertCardProps {
  data: RiskEvaluationData;
}

export function RiskGateAlertCard({ data }: RiskGateAlertCardProps) {
  const isHold = data.gate_status === "HOLD_REVIEW";
  const scorePct = Math.round(data.composite_risk_score * 100);

  return (
    <div
      className={`rounded-xl border p-5 shadow-sm transition-all ${
        isHold
          ? "border-amber-500/60 bg-amber-950/10"
          : "border-emerald-500/40 bg-emerald-950/10"
      }`}
    >
      {/* Header Row */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-slate-400">
            {data.profile_id} · {data.sub_sector}
          </span>
          <h3 className="text-lg font-semibold text-slate-100">
            Entity: {data.entity_id}
          </h3>
        </div>

        <div className="flex items-center gap-3">
          <div className="text-right">
            <div className="text-xs text-slate-400">Composite Risk</div>
            <div className="font-mono text-base font-bold text-slate-100">
              {scorePct}%
            </div>
          </div>

          <span
            className={`rounded-full px-3 py-1 text-xs font-bold tracking-wide ${
              isHold
                ? "bg-amber-500/20 text-amber-300 border border-amber-500/40"
                : "bg-emerald-500/20 text-emerald-300 border border-emerald-500/40"
            }`}
          >
            {data.gate_status}
          </span>
        </div>
      </div>

      {/* Cascading Impacts List */}
      <div className="mt-4 space-y-3">
        <div className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          Secondary & Cascading Impacts ({data.triggered_impacts.length})
        </div>

        {data.triggered_impacts.length === 0 ? (
          <p className="text-sm text-slate-400">
            No secondary environmental or infrastructure hazards triggered.
          </p>
        ) : (
          <ul className="space-y-2.5">
            {data.triggered_impacts.map((impact) => (
              <li
                key={impact.code}
                className="rounded-lg border border-slate-800 bg-slate-900/60 p-3"
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs font-semibold text-amber-400">
                    {impact.code}
                  </span>
                  <span className="font-mono text-xs text-slate-400">
                    +{(impact.severity_weight * 100).toFixed(0)}% weight
                  </span>
                </div>
                <p className="mt-1 text-sm text-slate-200">{impact.issue}</p>
                <p className="mt-1.5 text-xs text-sky-300">
                  Action: {impact.recommended_action}
                </p>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Footer Compliance & Timestamp */}
      <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-slate-800/80 pt-3 text-[11px] text-slate-500">
        <span>{data.compliance_note}</span>
        <span className="font-mono">
          {new Date(data.timestamp_utc).toLocaleString()}
        </span>
      </div>
    </div>
  );
}
interface RiskGateAlertCardProps {
  data: RiskEvaluationData;
  audienceMode?: "institutional" | "consumer";
}

export function RiskGateAlertCard({
  data,
  audienceMode,
}: RiskGateAlertCardProps) {
  const isConsumer =
    audienceMode === "consumer" ||
    data.profile_id === "retail_consumer_markets";
  const isHold = data.gate_status === "HOLD_REVIEW";
  const scorePct = Math.round(data.composite_risk_score * 100);

  const badgeText = isConsumer
    ? isHold
      ? "HEADS UP · CAUTION"
      : "ALL CLEAR"
    : data.gate_status;

  const sectionHeading = isConsumer
    ? `Local Conditions & Things to Watch (${data.triggered_impacts.length})`
    : `Secondary & Cascading Impacts (${data.triggered_impacts.length})`;

  return (
    <div
      className={`rounded-xl border p-5 shadow-sm transition-all ${
        isHold
          ? "border-amber-500/60 bg-amber-950/10"
          : "border-emerald-500/40 bg-emerald-950/10"
      }`}
    >
      {/* Header Row */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-slate-400">
            {isConsumer ? `Location Check · ${data.sub_sector}` : `${data.profile_id} · ${data.sub_sector}`}
          </span>
          <h3 className="text-lg font-semibold text-slate-100">
            {isConsumer ? `Property / Shop: ${data.entity_id}` : `Entity: ${data.entity_id}`}
          </h3>
        </div>

        <div className="flex items-center gap-3">
          <div className="text-right">
            <div className="text-xs text-slate-400">
              {isConsumer ? "Caution Level" : "Composite Risk"}
            </div>
            <div className="font-mono text-base font-bold text-slate-100">
              {scorePct}%
            </div>
          </div>

          <span
            className={`rounded-full px-3 py-1 text-xs font-bold tracking-wide ${
              isHold
                ? "bg-amber-500/20 text-amber-300 border border-amber-500/40"
                : "bg-emerald-500/20 text-emerald-300 border border-emerald-500/40"
            }`}
          >
            {badgeText}
          </span>
        </div>
      </div>

      {/* Impacts / Consumer Tips List */}
      <div className="mt-4 space-y-3">
        <div className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          {sectionHeading}
        </div>

        {data.triggered_impacts.length === 0 ? (
          <p className="text-sm text-slate-400">
            {isConsumer
              ? "Conditions look normal right now—no weather, traffic, or drainage warnings detected."
              : "No secondary environmental or infrastructure hazards triggered."}
          </p>
        ) : (
          <ul className="space-y-2.5">
            {data.triggered_impacts.map((impact) => (
              <li
                key={impact.code}
                className="rounded-lg border border-slate-800 bg-slate-900/60 p-3"
              >
                <div className="flex items-center justify-between">
                  <span className="font-mono text-xs font-semibold text-amber-400">
                    {impact.code}
                  </span>
                  {!isConsumer && (
                    <span className="font-mono text-xs text-slate-400">
                      +{(impact.severity_weight * 100).toFixed(0)}% weight
                    </span>
                  )}
                </div>
                <p className="mt-1 text-sm text-slate-200">{impact.issue}</p>
                <p className="mt-1.5 text-xs text-sky-300">
                  {isConsumer ? "What to do: " : "Action: "}
                  {impact.recommended_action}
                </p>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* Footer Compliance & Timestamp */}
      <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-slate-800/80 pt-3 text-[11px] text-slate-500">
        <span>{data.compliance_note}</span>
        <span className="font-mono">
          {new Date(data.timestamp_utc).toLocaleString()}
        </span>
      </div>
    </div>
  );
}
