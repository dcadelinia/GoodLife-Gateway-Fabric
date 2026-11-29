"use client";

import React, { useState } from "react";

export default function ParcelAuditPage() {
  const [addressQuery, setAddressQuery] = useState("1200 N Slappey Blvd, Albany, GA");
  const [acreage, setAcreage] = useState<number>(25);
  const [zoning, setZoning] = useState("AG");
  const [titleStatus, setTitleStatus] = useState("heirs_property_fractional");
  const [heirCount, setHeirCount] = useState<number>(3);
  const [loading, setLoading] = useState(false);
  const [auditData, setAuditData] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAutoLookup = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch(
        `/api/lookup-parcel?query=${encodeURIComponent(addressQuery)}&acreage=${acreage}&zoning=${zoning}`
      );
      if (!res.ok) throw new Error("Unable to resolve parcel GIS profile.");
      const gis = await res.json();
      setAcreage(gis.acreage);
      setZoning(gis.local_zoning_code);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleRunFullAudit = async () => {
    setLoading(true);
    setError(null);
    try {
      const gisRes = await fetch(
        `/api/lookup-parcel?query=${encodeURIComponent(addressQuery)}&acreage=${acreage}&zoning=${zoning}`
      );
      const gis = await gisRes.json();

      const auditRes = await fetch("/api/full-execution-packet", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          parcel_id: gis.parcel_id,
          acreage: gis.acreage,
          local_zoning_code: gis.local_zoning_code,
          soil_ph: gis.soil_ph,
          hydrology_index: gis.hydrology_index,
          title_status: titleStatus,
          heir_count: heirCount,
          corridor_adjacent: gis.corridor_adjacent,
          forested_acres: gis.forested_acres,
          wetland_riparian_acres: gis.wetland_riparian_acres,
          native_meadow_acres: gis.native_meadow_acres,
          vacant_commercial_sqft: gis.local_zoning_code.startsWith("C") ? 4500 : 0,
          total_commercial_sqft: gis.local_zoning_code.startsWith("C") ? 12000 : 0,
          excess_parking_sqft: gis.local_zoning_code.startsWith("C") ? 8000 : 0,
          off_grid_energy_capable: true,
          appraised_land_value_usd: gis.appraised_land_value_usd,
        }),
      });

      if (!auditRes.ok) throw new Error("Audit engine returned an error.");
      const data = await auditRes.json();
      setAuditData({ ...data, gis });
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 p-6 md:p-10 print:bg-white print:text-black">
      <div className="max-w-5xl mx-auto space-y-8">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between border-b border-slate-800 pb-6 print:border-slate-300">
          <div>
            <span className="text-xs font-bold uppercase tracking-widest text-teal-400 print:text-teal-700">
              OSAS-1 Pre-Fiduciary Spatial Intelligence
            </span>
            <h1 className="text-3xl font-bold mt-1">GoodLife Gateway Fabric — Parcel Audit</h1>
            <p className="text-sm text-slate-400 print:text-slate-600 mt-1">
              Odynex Axis Logistics LLC · Albany, Georgia
            </p>
          </div>
          {auditData && (
            <button
              onClick={() => window.print()}
              className="mt-4 md:mt-0 px-5 py-2.5 bg-teal-500 hover:bg-teal-400 text-slate-950 font-semibold rounded-lg transition print:hidden"
            >
              Export Printable Readiness Packet (PDF)
            </button>
          )}
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-4 print:hidden">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="md:col-span-2">
              <label className="block text-xs font-semibold uppercase text-slate-400 mb-1">
                Property Address or County Parcel PIN
              </label>
              <input
                type="text"
                value={addressQuery}
                onChange={(e) => setAddressQuery(e.target.value)}
                className="w-full px-4 py-2.5 bg-slate-950 border border-slate-700 rounded-lg text-white focus:border-teal-400 outline-none"
                placeholder="Enter street address or parcel ID..."
              />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase text-slate-400 mb-1">
                Acreage
              </label>
              <input
                type="number"
                value={acreage}
                onChange={(e) => setAcreage(Number(e.target.value))}
                className="w-full px-4 py-2.5 bg-slate-950 border border-slate-700 rounded-lg text-white focus:border-teal-400 outline-none"
              />
            </div>
        
</div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-xs font-semibold uppercase text-slate-400 mb-1">
                Zoning Classification
              </label>
              <select
                value={zoning}
                onChange={(e) => setZoning(e.target.value)}
                className="w-full px-4 py-2.5 bg-slate-950 border border-slate-700 rounded-lg text-white"
              >
                <option value="AG">AG — Agricultural / Rural</option>
                <option value="C-2">C-2 — General Commercial Corridor</option>
                <option value="M-1">M-1 — Light Industrial / Warehouse</option>
                <option value="MU">MU — Mixed-Use Downtown</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase text-slate-400 mb-1">
                Title & Ownership Structure
              </label>
              <select
                value={titleStatus}
                onChange={(e) => setTitleStatus(e.target.value)}
                className="w-full px-4 py-2.5 bg-slate-950 border border-slate-700 rounded-lg text-white"
              >
                <option value="clear_fee_simple">Clear Fee Simple</option>
                <option value="heirs_property_fractional">Fractional Heirs Property</option>
                <option value="trust_or_llc_held">Family Trust / LLC Held</option>
                <option value="tax_lien_at_risk">Tax Lien / Distressed</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase text-slate-400 mb-1">
                Co-Owners / Heirs Count
              </label>
              <input
                type="number"
                min={1}
                value={heirCount}
                onChange={(e) => setHeirCount(Number(e.target.value))}
                className="w-full px-4 py-2.5 bg-slate-950 border border-slate-700 rounded-lg text-white"
              />
            </div>
          </div>

          <div className="flex flex-wrap gap-3 pt-2">
            <button
              onClick={handleAutoLookup}
              disabled={loading}
              className="px-4 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 font-medium rounded-lg transition"
            >
              Auto-Fill GIS & Soil Profile
            </button>
            <button
              onClick={handleRunFullAudit}
              disabled={loading}
              className="px-6 py-2.5 bg-teal-500 hover:bg-teal-400 text-slate-950 font-bold rounded-lg transition"
            >
              {loading ? "Running 10-Layer Spatial Audit..." : "Run Full Pre-Fiduciary Audit"}
            </button>
          </div>
          {error && <p className="text-sm text-rose-400">{error}</p>}
        </div>

        {auditData && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="p-5 bg-slate-900 border border-teal-500/40 rounded-xl print:bg-slate-100 print:border-slate-400">
                <p className="text-xs uppercase text-slate-400 print:text-slate-600">
                  Unlocked Annual Value
                </p>
                <p className="text-3xl font-bold text-teal-400 print:text-teal-700 mt-1">
                  ${auditData.summary_annual_unlocked_value_usd.toLocaleString()}/yr
                </p>
              </div>
              <div className="p-5 bg-slate-900 border border-slate-800 rounded-xl print:bg-slate-100 print:border-slate-400">
                <p className="text-xs uppercase text-slate-400 print:text-slate-600">
                  50-Year Succession Surplus
                </p>
                <p className="text-3xl font-bold text-emerald-400 print:text-emerald-700 mt-1">
                  ${auditData.fifty_year_succession.net_fifty_year_surplus_usd.toLocaleString()}
                </p>
              </div>
              <div className="p-5 bg-slate-900 border border-slate-800 rounded-xl print:bg-slate-100 print:border-slate-400">
                <p className="text-xs uppercase text-slate-400 print:text-slate-600">
                  Recommended Structure
                </p>
                <p className="text-sm font-semibold mt-2">
                  {auditData.asset_transition.recommended_entity_structure}
                </p>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="p-5 bg-slate-900 border border-slate-800 rounded-xl space-y-2 print:bg-white print:border-slate-300">
                <h3 className="font-bold text-teal-400 print:text-teal-700">
                  1. Botanical & Ecosystem Yields
                </h3>
                <ul className="text-sm space-y-1.5 text-slate-300 print:text-slate-800">
                  <li>
                    <strong>Net Botanical Yield:</strong> $
                    {auditData.botanical_valuation.net_estimated_income_usd.toLocaleString()}/yr
                  </li>
                  <li>
                    <strong>Carbon & Wetland Credits:</strong> $
                    {auditData.ecosystem_credits.total_annual_ecosystem_revenue_usd.toLocaleString()}/yr
                  </li>
                  <li>
                    <strong>Co-Packer Product Potential:</strong> $
                    {auditData.supply_chain_trade.upgraded_product_potential_usd.toLocaleString()}/yr
                  </li>
                  <li>
                    <strong>Bio-Thermal Symbiosis Bonus:</strong> $
                    {auditData.biothermal_symbiosis.combined_symbiosis_bonus_usd.toLocaleString()}/yr
                  </li>
                </ul>
              </div>

              <div className="p-5 bg-slate-900 border border-slate-800 rounded-xl space-y-2 print:bg-white print:border-slate-300">
                <h3 className="font-bold text-teal-400 print:text-teal-700">
                  2. Edge AI, Fast-Track Zoning & Insurance
                </h3>
                <ul className="text-sm space-y-1.5 text-slate-300 print:text-slate-800">
                  <li>
                    <strong>AI & Edge Compute Lease:</strong> $
                    {auditData.tech_ai_infrastructure.total_projected_tech_revenue_usd.toLocaleString()}/yr
                  </li>
                  <li>
                    <strong>InsurTech Actuarial Savings:</strong> $
                    {auditData.insurtech_dividend.annual_insurance_savings_usd.toLocaleString()}/yr (
                    {auditData.insurtech_dividend.estimated_premium_discount_pct}% est. reduction)
                  </li>
                  <li>
                    <strong>Global Zoning Time Saved:</strong> ~
                    {auditData.global_zoning_blueprints.average_time_saved_days} days via by-right pathways
                  </li>
                  <li>
                    <strong>FEMA / Soil Baseline:</strong> {auditData.gis.fema_flood_zone} (pH{" "}
                    {auditData.gis.soil_ph})
                  </li>
                </ul>
              </div>
            </div>

            <div className="p-5 bg-slate-900 border border-slate-800 rounded-xl space-y-4 print:bg-white print:border-slate-300">
              <h3 className="font-bold text-teal-400 print:text-teal-700">
                3. Immediate Action & Licensed Advisor Handshake
              </h3>
              <p className="text-sm text-slate-300 print:text-slate-800">
                {auditData.execution_handshake.executive_summary}
              </p>
              <div className="space-y-3">
                {auditData.execution_handshake.immediate_actions.map((item: any) => (
                  <div
                    key={item.step_number}
                    className="p-4 bg-slate-950 border border-slate-800 rounded-lg print:bg-slate-50 print:border-slate-300"
                  >
                    <div className="flex justify-between text-xs font-semibold text-teal-400 print:text-teal-700">
                      <span>STEP {item.step_number}: {item.category}</span>
                      <span>Target: {item.timeline_days} Days</span>
                    </div>
                    <p className="font-bold mt-1">{item.action_title}</p>
                    <p className="text-xs text-slate-400 print:text-slate-600">
                      Counterparty: {item.target_counterparty}
                    </p>
                    <pre className="mt-2 p-2.5 bg-slate-900 rounded text-xs whitespace-pre-wrap text-slate-300 print:bg-white print:text-black print:border print:border-slate-200">
                      {item.draft_outreach_template}
                    </pre>
                  </div>
                ))}
              </div>
            </div>

            <p className="text-xs text-slate-500 text-center pt-4">
              Pre-fiduciary technical readiness report generated under OSAS-1 by Odynex Axis Logistics LLC.
              Not legal, tax, appraisal, or licensed land surveying advice.
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
