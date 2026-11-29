"use client";

import React, { useState } from "react";

interface PricingTier {
  id: string;
  name: string;
  priceLabel: string;
  billingCycle: string;
  targetAudience: string;
  description: string;
  features: string[];
  ctaText: string;
  highlighted?: boolean;
  stripePriceEnvKey: string;
}

const PRICING_TIERS: PricingTier[] = [
  {
    id: "preview-scan",
    name: "Initial Parcel Baseline",
    priceLabel: "$0",
    billingCycle: "Free Diagnostic",
    targetAudience: "Landowners & Property Explorers",
    description: "Instant GIS auto-lookup and high-level revenue snapshot for a single parcel.",
    features: [
      "Address / Parcel PIN GIS & FEMA flood auto-fill",
      "Top-line unlocked annual value estimate",
      "Native botanical & carbon credit eligibility check",
      "Georgia UPHPA heirs' property risk flag",
    ],
    ctaText: "Run Free Scan",
    stripePriceEnvKey: "free",
  },
  {
    id: "full-packet",
    name: "OSAS-1 Full Readiness Packet",
    priceLabel: "$249",
    billingCycle: "One-Time Per Parcel",
    targetAudience: "Family Farms, Commercial Landlords & Heirs",
    description: "Complete 10-layer spatial audit with printable PDF packet and pre-drafted advisor handoffs.",
    features: [
      "Full 10-engine valuation (Botanical, AI Edge, Bio-Thermal, Commercial Infill)",
      "Global-to-local by-right zoning fast-track checklist",
      "50-year succession liquidity stress-test & VBE equity floor",
      "Printable PDF Readiness Packet + pre-drafted USDA, CPA & Attorney templates",
      "Priority enrollment in SOWEGA co-packer & LTL freight aggregation",
    ],
    ctaText: "Unlock Full Parcel Packet",
    highlighted: true,
    stripePriceEnvKey: "price_full_parcel_packet",
  },
  {
    id: "b2b-pro",
    name: "Fiduciary & Municipal Partner",
    priceLabel: "$499",
    billingCycle: "Per Month",
    targetAudience: "Estate Attorneys, CPAs, Surveyors & Municipalities",
    description: "Unlimited multi-parcel audits, client intake automation, and institutional sector blueprints.",
    features: [
      "Unlimited 10-layer parcel & commercial corridor audits",
      "White-label OSAS-1 pre-fiduciary intake packets for clients",
      "Multi-sector global blueprints (Municipal, Healthcare, Defense, Watershed)",
      "InsurTech actuarial risk-reduction documentation",
      "Direct API & batch GIS parcel ingestion access",
    ],
    ctaText: "Start Partner Subscription",
    stripePriceEnvKey: "price_b2b_partner_monthly",
  },
];

export default function PricingTiers() {
  const [loadingTier, setLoadingTier] = useState<string | null>(null);

  const handleSelectTier = async (tier: PricingTier) => {
    if (tier.stripePriceEnvKey === "free") {
      window.location.href = "/audit";
      return;
    }

    setLoadingTier(tier.id);
    try {
      const res = await fetch("/api/stripe/checkout", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          tierId: tier.id,
          priceKey: tier.stripePriceEnvKey,
        }),
      });
      const data = await res.json();
      if (data?.url) {
        window.location.href = data.url;
      } else {
        window.location.href = "/audit";
      }
    } catch {
      window.location.href = "/audit";
    } finally {
      setLoadingTier(null);
    }
  };

  return (
    <section className="py-16 px-6 bg-slate-950 text-slate-100">
      <div className="max-w-6xl mx-auto">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <span className="text-xs font-bold uppercase tracking-widest text-teal-400">
            OSAS-1 Pre-Fiduciary Readiness Tiers
          </span>
          <h2 className="text-3xl font-bold mt-2">
            Turn Untapped Land & Building Data Into Actionable Cash Flow
          </h2>
          <p className="text-sm text-slate-400 mt-3">
            Start with a free parcel baseline, unlock a complete printable readiness packet, or equip your advisory firm with unlimited spatial diagnostics.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {PRICING_TIERS.map((tier) => (
            <div
              key={tier.id}
              className={`rounded-2xl p-6 flex flex-col justify-between border ${
                tier.highlighted
                  ? "bg-slate-900 border-teal-400 shadow-lg shadow-teal-500/10"
                  : "bg-slate-900/60 border-slate-800"
              }`}
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-teal-400">
                    {tier.targetAudience}
                  </span>
                  {tier.highlighted && (
                    <span className="text-xs px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-semibold">
                      Most Popular
                    </span>
                  )}
                </div>
                <h3 className="text-xl font-bold mt-2">{tier.name}</h3>
                <div className="mt-4 flex items-baseline gap-2">
                  <span className="text-4xl font-extrabold text-white">{tier.priceLabel}</span>
                  <span className="text-xs text-slate-400">{tier.billingCycle}</span>
                </div>
                <p className="text-sm text-slate-400 mt-3">{tier.description}</p>

                <ul className="mt-6 space-y-2.5 text-sm text-slate-300">
                  {tier.features.map((feat, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <span className="text-teal-400 font-bold">✓</span>
                      <span>{feat}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <button
                onClick={() => handleSelectTier(tier)}
                disabled={loadingTier === tier.id}
                className={`mt-8 w-full py-3 px-4 rounded-lg font-bold text-sm transition ${
                  tier.highlighted
                    ? "bg-teal-500 hover:bg-teal-400 text-slate-950"
                    : "bg-slate-800 hover:bg-slate-700 text-white"
                }`}
              >
                {loadingTier === tier.id ? "Connecting to Checkout..." : tier.ctaText}
              </button>
            </div>
          ))}
        </div>

        <p className="text-xs text-slate-500 text-center mt-8">
          Pre-fiduciary technical readiness tools only. Not legal, tax, appraisal, or licensed land surveying advice.
        </p>
      </div>
    </section>
  );
}
