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
  }
> = {
  "full-packet": {
    name: "OSAS-1 Full Readiness Packet",
    description:
      "10-layer spatial valuation, global zoning checklist, 50-year succession stress-test, and printable PDF readiness packet.",
    unitAmountCents: 24900,
    mode: "payment",
    priceIdEnv: process.env.STRIPE_PRICE_FULL_PACKET,
  },
  "b2b-pro": {
    name: "Fiduciary & Municipal Partner Subscription",
    description:
      "Unlimited 10-layer parcel & commercial corridor audits, white-label OSAS-1 intake packets, and multi-sector blueprints.",
    unitAmountCents: 49900,
    mode: "subscription",
    priceIdEnv: process.env.STRIPE_PRICE_B2B_PARTNER,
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
    const tierId = body?.tierId as string;
    const parcelId = (body?.parcelId as string) || "UNSPECIFIED";
    const config = TIER_CONFIG[tierId];

    if (!config) {
      return NextResponse.json({ error: "Invalid pricing tier selected." }, { status: 400 });
    }

    const origin =
      req.headers.get("origin") || process.env.NEXT_PUBLIC_APP_URL || "https://odynexaxis.biz";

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
      success_url: `${origin}/audit?checkout=success&tier=${tierId}&session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${origin}/audit?checkout=cancelled`,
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
