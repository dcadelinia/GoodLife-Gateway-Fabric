"use client";

import React, { useState } from "react";
import { RiskGateAlertCard, RiskEvaluationData } from "@/components/RiskGateAlertCard";

export default function MobileQuickCheckPage() {
  const [profileId, setProfileId] = useState("retail_consumer_markets");
  const [subSector, setSubSector] = useState("local_retail");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<RiskEvaluationData | null>(null);
  const [error, setError] = useState<string | null>(null);

  const runGpsCheck = () => {
    setError(null);
    setLoading(true);

    if (!navigator.geolocation) {
      setError("GPS location is not supported on this device.");
      setLoading(false);
      return;
    }

    navigator.geolocation.getCurrentPosition(
      async (pos) => {
        try {
          const res = await fetch("/api/risk/evaluate-location", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              entity_id: `GPS-${Date.now()}`,
              profile_id: profileId,
              sub_sector: subSector,
              latitude: pos.coords.latitude,
              longitude: pos.coords.longitude,
            }),
          });
          const data = await res.json();
          if (!res.ok) throw new Error(data.error || "Check failed");
          setResult(data.evaluation);
        } catch (err: unknown) {
          setError(err instanceof Error ? err.message : "Unable to fetch risk check.");
        } finally {
          setLoading(false);
        }
      },
      () => {
        setError("Location permission denied. Please enable GPS to run a live check.");
        setLoading(false);
      }
    );
  };

  return (
    <main className="mx-auto min-h-screen max-w-md bg-slate-950 px-4 py-6 text-slate-100">
      <header className="mb-6">
        <span className="text-xs font-mono uppercase tracking-wider text-sky-400">
          GoodLife Gateway Fabric™
        </span>
        <h1 className="text-2xl font-bold">Instant Location Risk Check</h1>
        <p className="mt-1 text-xs text-slate-400">
          Tap below to scan live weather, river stage, and corridor hazards at your current GPS spot.
        </p>
      </header>

      {/* Profile Selector */}
      <div className="mb-4 space-y-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
        <div>
          <label className="block text-xs font-medium text-slate-400">Sector Mode</label>
          <select
            value={profileId}
            onChange={(e) => {
              const val = e.target.value;
              setProfileId(val);
              if (val === "retail_consumer_markets") setSubSector("local_retail");
              if (val === "transit_mobility") setSubSector("auto");
              if (val === "institutional_cre") setSubSector("bank_cre");
              if (val === "live_events_ag") setSubSector("rodeo");
            }}
            className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-slate-100"
          >
            <option value="retail_consumer_markets">Main Street & Homebuyer</option>
            <option value="transit_mobility">Auto, Marine & Air</option>
            <option value="institutional_cre">Bank Collateral & Corporate</option>
            <option value="live_events_ag">Rodeos, Venues & Ag</option>
          </select>
        </div>

        <button
          onClick={runGpsCheck}
          disabled={loading}
          className="w-full rounded-lg bg-sky-500 py-3 text-sm font-bold text-slate-950 shadow hover:bg-sky-400 disabled:opacity-50 transition"
        >
          {loading ? "Scanning Live Telemetry..." : "Scan My Current Location"}
        </button>
      </div>

      {error && (
        <div className="mb-4 rounded-lg border border-rose-500/40 bg-rose-950/20 p-3 text-xs text-rose-300">
          {error}
        </div>
      )}

      {result && <RiskGateAlertCard data={result} />}
    </main>
  );
}
