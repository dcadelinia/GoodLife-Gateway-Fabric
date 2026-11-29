      <div className="mb-3 flex items-center justify-between gap-2">
        <div>
          <span className="text-[11px] font-mono uppercase tracking-wider text-emerald-400">
            Community Ground-Truth
          </span>
          <h2 className="text-base font-bold text-slate-100">
            Neighbor Check-In
          </h2>
        </div>

        <span className="rounded-full border border-emerald-500/40 bg-emerald-950/30 px-2.5 py-1 text-[11px] font-semibold text-emerald-300">
          {stewardTier} · {checkInCount} Check-Ins
        </span>
      </div>
"use client";

import React, { useState } from "react";

const REPORT_OPTIONS = [
  {
    code: "ALL_CLEAR",
    label: "Looks Clear Here",
    subtext: "Roads, drainage & power normal",
    style: "border-emerald-500/40 bg-emerald-950/20 text-emerald-300 hover:bg-emerald-900/30",
  },
  {
    code: "STANDING_WATER_MUD",
    label: "Standing Water / Runoff",
    subtext: "Pooling water, slick clay or yard flooding",
    style: "border-amber-500/40 bg-amber-950/20 text-amber-300 hover:bg-amber-900/30",
  },
  {
    code: "BLOCKED_HAZARD",
    label: "Blocked / Urgent Hazard",
    subtext: "Downed tree, road washout or power issue",
    style: "border-rose-500/40 bg-rose-950/20 text-rose-300 hover:bg-rose-900/30",
  },
];

export function CommunityCheckInPanel() {
  const [submitting, setSubmitting] = useState(false);
  const [statusMessage, setStatusMessage] = useState<string | null>(null);
  const [notes, setNotes] = useState("");

  const handleQuickReport = (code: string) => {
    setSubmitting(true);
    setStatusMessage(null);

    if (!navigator.geolocation) {
      setStatusMessage("Enable GPS on your phone to share a local check-in.");
      setSubmitting(false);
      return;
    }

    navigator.geolocation.getCurrentPosition(
      async (pos) => {
        try {
          const res = await fetch("/api/risk/community-report", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              latitude: pos.coords.latitude,
              longitude: pos.coords.longitude,
              observation_code: code,
              notes: notes.trim() || undefined,
            }),
          });
          const data = await res.json();
          setStatusMessage(data.message || "Check-in saved!");
          setNotes("");
        } catch {
          setStatusMessage("Could not send report right now—saved locally.");
        } finally {
          setSubmitting(false);
        }
      },
      () => {
        setStatusMessage("Location access needed to pin your report.");
        setSubmitting(false);
      }
    );
  };

  return (
    <section className="mt-6 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="mb-3">
        <span className="text-[11px] font-mono uppercase tracking-wider text-emerald-400">
          Community Ground-Truth
        </span>
        <h2 className="text-base font-bold text-slate-100">
          Neighbor Check-In: What Do You See Right Now?
        </h2>
        <p className="text-xs text-slate-400">
          Help drivers, local shops, and neighbors spot street flooding or hazards before maps update.
        </p>
      </div>

      <input
        type="text"
        value={notes}
        onChange={(e) => setNotes(e.target.value)}
        placeholder="Optional note (e.g., water pooling near intersection)..."
        className="mb-3 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-slate-100 placeholder-slate-500"
      />

      <div className="space-y-2">
        {REPORT_OPTIONS.map((opt) => (
          <button
            key={opt.code}
            onClick={() => handleQuickReport(opt.code)}
            disabled={submitting}
            className={`w-full rounded-lg border p-3 text-left transition disabled:opacity-50 ${opt.style}`}
          >
            <div className="text-sm font-bold">{opt.label}</div>
            <div className="text-[11px] opacity-80">{opt.subtext}</div>
          </button>
        ))}
      </div>

      {statusMessage && (
        <div className="mt-3 rounded-lg border border-sky-500/40 bg-sky-950/20 p-2.5 text-xs text-sky-300">
          {statusMessage}
        </div>
      )}
    </section>
  );
}
  const [checkInCount, setCheckInCount] = useState<number>(0);

  React.useEffect(() => {
    const savedCount = Number(localStorage.getItem("goodlife_scout_count") || "0");
    setCheckInCount(savedCount);
  }, []);

  // Inside handleQuickReport after a successful POST:
  const updatedCount = checkInCount + 1;
  setCheckInCount(updatedCount);
  localStorage.setItem("goodlife_scout_count", String(updatedCount));

  const stewardTier =
    updatedCount >= 15
      ? "Corridor Guardian"
      : updatedCount >= 5
      ? "Verified Neighbor Scout"
      : "Community Contributor";
