import { NextRequest, NextResponse } from "next/server";
import Stripe from "stripe";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY || "", {
  apiVersion: "2025-02-24.acacia" as any,
});

const TIER_CONFIG: Record<
  string,
  {
    name: string;
    description: string;
    unitAmountCents: number;
    mode: "payment" | "subscription";
    priceIdEnv?: string;
    redirectPath: string;
  }
> = {
  // Existing OSAS-1 Audit & B2B Tiers (Preserved)
  "full-packet": {
    name: "OSAS-1 Full Readiness Packet",
    description:
      "10-layer spatial valuation, global zoning checklist, 50-year succession stress-test, and printable PDF readiness packet.",
    unitAmountCents: 24900,
    mode: "payment",
    priceIdEnv: process.env.STRIPE_PRICE_FULL_PACKET,
    redirectPath: "/audit",
  },
  "b2b-pro": {
    name: "Fiduciary & Municipal Partner Subscription",
    description:
      "Unlimited 10-layer parcel & commercial corridor audits, white-label OSAS-1 intake packets, and multi-sector blueprints.",
    unitAmountCents: 49900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_B2B_PARTNER,
    redirectPath: "/audit",
  },

  // New Multi-Sector Subscriptions
  household_gig_pro: {
    name: "Household & Gig Pro",
    description:
      "Unlimited 1-tap GPS location scans, yard/septic/well alerts, pet & youth heat radar, and gig route protection.",
    unitAmountCents: 1900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_HOUSEHOLD,
    redirectPath: "/app/check",
  },
  main_street_trades: {
    name: "Main Street & Trades",
    description:
      "Up to 3 shops/rigs/job sites, barber & cold-chain grid outage alerts, trucker hazard radar, and 5-Ring Ripple Simulator.",
    unitAmountCents: 4900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_MAINSTREET,
    redirectPath: "/app/check",
  },
  land_heirs_defense: {
    name: "Land & Heirs' Defense",
    description:
      "Split-estate rights unbundling, UPHPA compliance, botanical yield pricing, and VBE anti-predatory equity gates.",
    unitAmountCents: 14900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_LAND,
    redirectPath: "/audit",
  },
  commercial_venue_ops: {
    name: "Commercial & Venue Ops",
    description:
      "Rodeo/arena footing & livestock safety, Auto/Marine/Air fleet telemetry, 10 team seats, and CSV board reports.",
    unitAmountCents: 49900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_COMMERCIAL,
    redirectPath: "/app/check",
  },
  institutional_enterprise: {
    name: "Institutional & Enterprise",
    description:
      "Full REST API, white-label PWA, custom regional YAML profiles, 30/90/365-day Market Trend Index, and JSONB audit logs.",
    unitAmountCents: 150000,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_ENTERPRISE,
    redirectPath: "/app/check",
  },

  // New On-Demand One-Time Passes
  pass_home_check: {
    name: '"Before You Sign" Home & Renter Check',
    description:
      "One-time lot drainage, flood-pooling scan, and neighborhood grid/runoff reliability report.",
    unitAmountCents: 2900,
    mode: "payment",
    priceIdEnv: process.env.STRIPE_PASS_HOME,
    redirectPath: "/app/check",
  },
  pass_parcel_audit: {
    name: "Commercial Parcel & Collateral Audit",
    description:
      "Full OSAS-1™ spatial & hydrology audit with exportable CSV/JSON underwriting packet.",
    unitAmountCents: 14900,
    mode: "payment",
    priceIdEnv: process.env.STRIPE_PASS_PARCEL,
    redirectPath: "/audit",
  },
  pass_event_weekend: {
    name: "Event / Rodeo Weekend Safety Pass",
    description:
      "72-hour continuous arena soil, wet-bulb heat index, and emergency EMS corridor monitoring.",
    unitAmountCents: 19900,
    mode: "payment",
    priceIdEnv: process.env.STRIPE_PASS_EVENT,
    redirectPath: "/app/check",
  },
};

export async function POST(req: NextRequest) {
  try {
    if (!process.env.STRIPE_SECRET_KEY) {
      return NextResponse.json(
        { error: "Stripe secret key is not configured." },
        { status: 500 }
      );
    }

    const body = await req.json();
    // Supports both existing `tierId` and new `plan_id` payload keys
    const tierId = (body?.tierId || body?.plan_id) as string;
    const parcelId = (body?.parcelId as string) || "UNSPECIFIED";
    const config = TIER_CONFIG[tierId];

    if (!config) {
      return NextResponse.json(
        { error: `Invalid pricing tier selected: '${tierId}'.` },
        { status: 400 }
      );
    }

    const origin =
      req.headers.get("origin") ||
      process.env.NEXT_PUBLIC_APP_URL ||
      "https://odynexaxis.biz";

    const lineItem: Stripe.Checkout.SessionCreateParams.LineItem = config.priceIdEnv
      ? { price: config.priceIdEnv, quantity: 1 }
      : {
          price_data: {
            currency: "usd",
            product_data: {
              name: config.name,
              description: config.description,
            },
            unit_amount: config.unitAmountCents,
            ...(config.mode === "subscription"
              ? { recurring: { interval: "month" } }
              : {}),
          },
          quantity: 1,
        };

    const session = await stripe.checkout.sessions.create({
      mode: config.mode,
      line_items: [lineItem],
      success_url: `${origin}${config.redirectPath}?checkout=success&tier=${tierId}&session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${origin}${config.redirectPath}?checkout=cancelled`,
      metadata: {
        tierId,
        parcelId,
        standard: "OSAS-1",
      },
    });

    return NextResponse.json({ url: session.url });
  } catch (error: any) {
    return NextResponse.json(
      { error: error?.message || "Failed to initialize Stripe checkout session." },
      { status: 500 }
    );
  }
}
