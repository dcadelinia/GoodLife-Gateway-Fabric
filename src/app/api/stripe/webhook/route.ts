import { NextRequest, NextResponse } from "next/server";
import Stripe from "stripe";
import { prisma } from "@/lib/prisma";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY || "", {
  apiVersion: "2025-02-24.acacia" as any,
});

const TIER_ENTITLEMENTS: Record<string, { role: string; activeProfiles: string[] }> = {
  "full-packet": {
    role: "landowner",
    activeProfiles: ["sowega_regional_overlay"],
  },
  "b2b-pro": {
    role: "investor",
    activeProfiles: ["institutional_cre", "transit_mobility", "sowega_regional_overlay"],
  },
  household_gig_pro: {
    role: "consumer_pro",
    activeProfiles: ["everyday_lifestyle", "retail_consumer_markets", "workforce_job_markets"],
  },
  main_street_trades: {
    role: "main_street_pro",
    activeProfiles: [
      "retail_consumer_markets",
      "everyday_lifestyle",
      "workforce_job_markets",
      "transit_mobility",
    ],
  },
  land_heirs_defense: {
    role: "landowner",
    activeProfiles: ["sowega_regional_overlay", "institutional_cre"],
  },
  commercial_venue_ops: {
    role: "sponsor",
    activeProfiles: ["live_events_ag", "transit_mobility", "sowega_regional_overlay"],
  },
  institutional_enterprise: {
    role: "admin",
    activeProfiles: [
      "institutional_cre",
      "transit_mobility",
      "live_events_ag",
      "retail_consumer_markets",
      "everyday_lifestyle",
      "workforce_job_markets",
      "sowega_regional_overlay",
    ],
  },
  pass_home_check: {
    role: "one_time_home_pass",
    activeProfiles: ["retail_consumer_markets", "everyday_lifestyle"],
  },
  pass_parcel_audit: {
    role: "one_time_parcel_pass",
    activeProfiles: ["sowega_regional_overlay", "institutional_cre"],
  },
  pass_event_weekend: {
    role: "one_time_event_pass",
    activeProfiles: ["live_events_ag"],
  },
};

export async function POST(req: NextRequest) {
  const body = await req.text();
  const signature = req.headers.get("stripe-signature");

  if (!signature || !process.env.STRIPE_WEBHOOK_SECRET) {
    return NextResponse.json(
      { error: "Missing Stripe signature or webhook secret" },
      { status: 400 }
    );
  }

  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(
      body,
      signature,
      process.env.STRIPE_WEBHOOK_SECRET
    );
  } catch (err: any) {
    console.error("[StripeWebhookVerifyError]", err?.message);
    return NextResponse.json({ error: "Invalid webhook signature" }, { status: 400 });
  }

  if (event.type === "checkout.session.completed") {
    const session = event.data.object as Stripe.Checkout.Session;
    const customerEmail = session.customer_details?.email;
    const tierId = session.metadata?.tierId || "household_gig_pro";
    const entitlement = TIER_ENTITLEMENTS[tierId] || {
      role: "consumer_pro",
      activeProfiles: ["everyday_lifestyle"],
    };

    if (customerEmail) {
      await prisma.user.upsert({
        where: { email: customerEmail },
        update: {
          role: entitlement.role,
        },
        create: {
          email: customerEmail,
          name: session.customer_details?.name || "GoodLife Member",
          role: entitlement.role,
        },
      });
    }
  }

  return NextResponse.json({ received: true }, { status: 200 });
}
