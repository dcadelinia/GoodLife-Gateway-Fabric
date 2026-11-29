"use client";

import React, { useState } from "react";

interface PlanItem {
  id: string;
  name: string;
  priceDisplay: string;
  subtext: string;
  badge?: string;
  features: string[];
  stripePriceEnvKey: string;
  mode: "subscription" | "payment";
  isFree?: boolean;
}

const SUBSCRIPTION_PLANS: PlanItem[] = [
  {
    id: "community_scout",
    name: "Community Scout",
    priceDisplay: "$0",
    subtext: "/mo Free Forever",
    features: [
      "3 daily 1-tap GPS safety scans",
      "Unlimited Neighbor Check-In reports",
      "Offline PWA caching & Steward Badges",
    ],
    stripePriceEnvKey: "",
    mode: "subscription",
    isFree: true,
  },
  {
    id: "household_gig_pro",
    name: "Household & Gig Pro",
    priceDisplay: "$19",
    subtext: "/mo",
    features: [
      "Unlimited 1-tap GPS location scans",
      "Yard, Septic & Well saturation alerts",
      "Safe Paws & Youth Sports heat radar",
      "Gig Driver & Remote Shift protection",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PRICE_HOUSEHOLD",
    mode: "subscription",
  },
  {
    id: "main_street_trades",
    name: "Main Street & Trades",
    priceDisplay: "$49",
    subtext: "/mo",
    badge: "Most Popular",
    features: [
      "Up to 3 shops, job sites, or rigs",
      "Barber & Shop cold-chain grid alerts",
      "Trucker & Crew wet-bulb/runoff radar",
      "Full 5-Ring Decision Ripple Simulator",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PRICE_MAINSTREET",
    mode: "subscription",
  },
  {
    id: "land_heirs_defense",
    name: "Land & Heirs' Defense",
    priceDisplay: "$149",
    subtext: "/mo",
    features: [
      "Split-estate rights unbundling & UPHPA",
      "Botanical & bio-resource yield pricing",
      "Flint Basin & Aquifer hydrology overlays",
      "Automated VBE anti-predatory equity gates",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PRICE_LAND",
    mode: "subscription",
  },
  {
    id: "commercial_venue_ops",
    name: "Commercial & Venue Ops",
    priceDisplay: "$499",
    subtext: "/mo",
    features: [
      "Rodeo/Arena footing & livestock safety",
      "Auto, Marine & Air fleet corridor telemetry",
      "Up to 10 team seats + CSV board reports",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PRICE_COMMERCIAL",
    mode: "subscription",
  },
  {
    id: "institutional_enterprise",
    name: "Institutional & Enterprise",
    priceDisplay: "$1,500+",
    subtext: "/mo",
    features: [
      "Full REST API & white-label mobile PWA",
      "Custom regional YAML risk profiles",
      "30/90/365-day Market Trend Index",
      "Immutable PostgreSQL JSONB audit logs",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PRICE_ENTERPRISE",
    mode: "subscription",
  },
];

const ONE_TIME_PASSES: PlanItem[] = [
  {
    id: "pass_home_check",
    name: '"Before You Sign" Home Check',
    priceDisplay: "$29",
    subtext: "one-time",
    features: [
      "Lot drainage & flood-pooling scan",
      "Neighborhood grid & runoff history",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PASS_HOME",
    mode: "payment",
  },
  {
    id: "pass_parcel_audit",
    name: "Commercial Parcel & Collateral Audit",
    priceDisplay: "$149",
    subtext: "one-time",
    features: [
      "Full OSAS-1™ spatial & hydrology audit",
      "Exportable CSV/JSON underwriting packet",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PASS_PARCEL",
    mode: "payment",
  },
  {
    id: "pass_event_weekend",
    name: "Event / Rodeo Weekend Safety Pass",
    priceDisplay: "$199",
    subtext: "72-hour pass",
    features: [
      "Continuous arena soil & wet-bulb monitoring",
      "Emergency EMS access corridor alerts",
    ],
    stripePriceEnvKey: "NEXT_PUBLIC_STRIPE_PASS_EVENT",
    mode: "payment",
  },
];

export default function PricingPage() {
  const [loadingPlan, setLoadingPlan] = useState<string | null>(null);

  const handleCheckout = async (plan: PlanItem) => {
    if (plan.isFree) {
      window.location.href = "/app/check";
      return;
    }

    setLoadingPlan(plan.id);
    try {
      const res = await fetch("/api/stripe/checkout", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          plan_id: plan.id,
          mode: plan.mode,
        }),
      });
      const data = await res.json();
      if (data.url) {
        window.location.href = data.url;
      } else {
        alert(data.error || "Stripe checkout is being configured. Contact david@odynexaxis.biz.");
      }
    } catch {
      alert("Unable to start checkout right now.");
    } finally {
      setLoadingPlan(null);
    }
  };

  return (
    <main className="min-h-screen bg-[#0A2540] px-4 py-12 text-slate-100">
      <div className="mx-auto max-w-6xl">
        <header className="text-center">
          <span className="rounded-full border border-sky-400/30 bg-sky-400/10 px-3 py-1 text-xs font-bold uppercase tracking-wider text-sky-300">
            Odynex Axis Logistics LLC · OSAS-1™
          </span>
          <h1 className="mt-4 text-3xl font-extrabold sm:text-4xl">
            GoodLife Gateway Fabric™ Plans
          </h1>
          <p className="mx-auto mt-2 max-w-2xl text-sm text-slate-300">
            Built for everyday households, Main Street shops, landowners, and enterprise underwriters.
          </p>
        </header>

        {/* 6 Subscription Cards */}
        <section className="mt-10 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
          {SUBSCRIPTION_PLANS.map((plan) => (
            <div
              key={plan.id}
              className={`relative flex flex-col justify-between rounded-2xl border p-6 shadow-lg ${
                plan.badge
                  ? "border-emerald-400 bg-slate-900/90"
                  : "border-slate-700/70 bg-slate-900/60"
              }`}
            >
              {plan.badge && (
                <span className="absolute -top-3 right-5 rounded-full bg-emerald-400 px-3 py-0.5 text-xs font-bold text-slate-950">
                  {plan.badge}
                </span>
              )}

              <div>
                <h2 className="text-lg font-bold text-slate-100">{plan.name}</h2>
                <div className="mt-3 flex items-baseline gap-1">
                  <span className="text-3xl font-extrabold text-white">
                    {plan.priceDisplay}
                  </span>
                  <span className="text-xs text-slate-400">{plan.subtext}</span>
                </div>

                <ul className="mt-5 space-y-2.5 text-xs text-slate-300">
                  {plan.features.map((feat) => (
                    <li key={feat} className="flex items-start gap-2">
                      <span className="font-bold text-emerald-400">✓</span>
                      <span>{feat}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <button
                onClick={() => handleCheckout(plan)}
                disabled={loadingPlan === plan.id}
                className={`mt-6 w-full rounded-xl py-2.5 text-sm font-bold transition ${
                  plan.badge
                    ? "bg-emerald-400 text-slate-950 hover:bg-emerald-300"
                    : "bg-sky-400 text-slate-950 hover:bg-sky-300"
                }`}
              >
                {loadingPlan === plan.id
                  ? "Connecting to Stripe..."
                  : plan.isFree
                  ? "Launch Free App"
                  : "Get Started"}
              </button>
            </div>
          ))}
        </section>

        {/* 3 On-Demand One-Time Passes */}
        <section className="mt-14">
          <h2 className="text-center text-xl font-bold text-slate-100">
            On-Demand One-Time Passes
          </h2>
          <div className="mt-6 grid grid-cols-1 gap-5 md:grid-cols-3">
            {ONE_TIME_PASSES.map((pass) => (
              <div
                key={pass.id}
                className="flex flex-col justify-between rounded-xl border border-slate-700/70 bg-slate-900/70 p-5"
              >
                <div>
                  <div className="flex items-center justify-between">
                    <h3 className="text-sm font-bold text-slate-100">{pass.name}</h3>
                    <span className="font-mono text-lg font-extrabold text-sky-400">
                      {pass.priceDisplay}
                    </span>
                  </div>
                  <ul className="mt-3 space-y-1.5 text-xs text-slate-300">
                    {pass.features.map((f) => (
                      <li key={f}>• {f}</li>
                    ))}
                  </ul>
                </div>

                <button
                  onClick={() => handleCheckout(pass)}
                  disabled={loadingPlan === pass.id}
                  className="mt-4 w-full rounded-lg border border-sky-400/50 bg-sky-500/10 py-2 text-xs font-bold text-sky-300 hover:bg-sky-500/20"
                >
                  {loadingPlan === pass.id ? "Loading..." : `Buy ${pass.priceDisplay} Pass`}
                </button>
              </div>
            ))}
          </div>
        </section>
      </div>
    </main>
  );
}
