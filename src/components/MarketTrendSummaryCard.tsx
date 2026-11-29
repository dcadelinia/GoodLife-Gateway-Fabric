"use client";

import React from "react";

export interface HazardFrequency {
  code: string;
  occurrences: number;
}

export interface SectorMetric {
  sample_count: number;
  mean_risk_score: number;
}

export interface MarketTrendData {
  window: string;
  total_evaluations: number;
  hold_rate_pct: number;
  avg_composite_risk: number;
  top_cascading_hazards: HazardFrequency[];
  sector_breakdown: Record<string, SectorMetric>;
}

interface MarketTrendSummaryCardProps {
  trends: MarketTrendData;
  onExportCsv?: () => void;
}

export function MarketTrendSummaryCard({
  trends,
  onExportCsv,
}: MarketTrendSummaryCardProps) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950/80 p-6 shadow-md">
      {/* Top Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-4">
        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-sky-400">
            GoodLife Market Telemetry · {trends.window} Window
          </span>
          <h2 className="text-xl font-bold text-slate-100">
            Regional Risk & Corridor Trend Index
          </h2>
        </div>

        {onExportCsv && (
          <button
            onClick={onExportCsv}
            className="rounded-lg border border-sky-500/40 bg-sky-500/10 px-3.5 py-1.5 text-xs font-semibold text-sky-300 hover:bg-sky-500/20 transition"
          >
            Export Underwriting CSV
          </button>
        )}
      </div>

      {/* KPI Metrics Row */}
      <div className="mt-4 grid grid-cols-1 gap-4 sm:grid-cols-3">
        <div className="rounded-lg border border-slate-800 bg-slate-900/50 p-4">
          <div className="text-xs text-slate-400">Evaluated Entities</div>
          <div className="mt-1 font-mono text-2xl font-bold text-slate-100">
            {trends.total_evaluations}
          </div>
        </div>

        <div className="rounded-lg border border-slate-800 bg-slate-900/50 p-4">
          <div className="text-xs text-slate-400">Gate Hold Rate</div>
          <div className="mt-1 font-mono text-2xl font-bold text-amber-400">
            {trends.hold_rate_pct.toFixed(1)}%
          </div>
        </div>

        <div className="rounded-lg border border-slate-800 bg-slate-900/50 p-4">
          <div className="text-xs text-slate-400">Mean Composite Risk</div>
          <div className="mt-1 font-mono text-2xl font-bold text-emerald-400">
            {(trends.avg_composite_risk * 100).toFixed(1)}%
          </div>
        </div>
      </div>

      {/* Two-Column Breakdown */}
      <div className="mt-5 grid grid-cols-1 gap-5 md:grid-cols-2">
        {/* Top Cascading Hazards */}
        <div>
          <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
            Top Cascading Hazards
          </h3>
          <ul className="mt-2.5 space-y-2">
            {trends.top_cascading_hazards.length === 0 ? (
              <li className="text-xs text-slate-500">No hazards recorded in window.</li>
            ) : (
              trends.top_cascading_hazards.map((h) => (
                <li
                  key={h.code}
                  className="flex items-center justify-between rounded-md border border-slate-800/80 bg-slate-900/40 px-3 py-2 text-xs"
                >
                  <span className="font-mono text-amber-300">{h.code}</span>
                  <span className="font-mono font-semibold text-slate-300">
                    {h.occurrences}x
                  </span>
                </li>
              ))
            )}
          </ul>
        </div>

        {/* Sub-Sector Exposure */}
        <div>
          <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
            Mean Risk by Sub-Sector
          </h3>
          <ul className="mt-2.5 space-y-2">
            {Object.entries(trends.sector_breakdown).map(([sector, stats]) => (
              <li
                key={sector}
                className="flex items-center justify-between rounded-md border border-slate-800/80 bg-slate-900/40 px-3 py-2 text-xs"
              >
                <span className="font-medium text-slate-200">
                  {sector}{" "}
                  <span className="text-slate-500">({stats.sample_count})</span>
                </span>
                <span className="font-mono font-semibold text-sky-300">
                  {(stats.mean_risk_score * 100).toFixed(1)}%
                </span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}
