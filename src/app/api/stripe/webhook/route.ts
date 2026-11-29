import { NextRequest, NextResponse } from "next/server";
import Stripe from "stripe";
import { prisma } from "@/prisma"; // Adjust import path if your prisma client is at "@/lib/prisma"

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY || "", {
  apiVersion: "2025-02-24.acacia" as any,
});

export async function POST(req: NextRequest) {
  const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET;

  if (!webhookSecret || !process.env.STRIPE_SECRET_KEY) {
    return NextResponse.json(
      { error: "Stripe webhook secrets are not configured." },
      { status: 500 }
    );
  }

  const signature = req.headers.get("stripe-signature");
  if (!signature) {
    return NextResponse.json({ error: "Missing stripe-signature header." }, { status: 400 });
  }

  let event: Stripe.Event;

  try {
    const rawBody = await req.text();
    event = stripe.webhooks.constructEvent(rawBody, signature, webhookSecret);
  } catch (err: any) {
    return NextResponse.json(
      { error: `Webhook signature verification failed: ${err.message}` },
      { status: 400 }
    );
  }

  try {
    if (event.type === "checkout.session.completed") {
      const session = event.data.object as Stripe.Checkout.Session;
      const customerEmail = session.customer_details?.email || session.customer_email;
      const tierId = session.metadata?.tierId || "full-packet";
      const parcelId = session.metadata?.parcelId || "UNSPECIFIED";

      if (customerEmail) {
        const grantedRole = tierId === "b2b-pro" ? "PARTNER_PRO" : "LANDOWNER_PAID";

        // Update user role/entitlement if user record exists in Prisma
        await prisma.user.updateMany({
          where: { email: customerEmail },
          data: {
            role: grantedRole,
          },
        });
      }

      // Record immutable audit trail entry if AuditLog model is present
      if ((prisma as any).auditLog) {
        await (prisma as any).auditLog.create({
          data: {
            action: "STRIPE_ENTITLEMENT_GRANTED",
            actorEmail: customerEmail || "guest_checkout",
            metadata: {
              sessionId: session.id,
              tierId,
              parcelId,
              amountTotal: session.amount_total,
              currency: session.currency,
            },
          },
        });
      }
    }

    if (event.type === "customer.subscription.deleted") {
      const subscription = event.data.object as Stripe.Subscription;
      const customerId = subscription.customer as string;
      const customer = (await stripe.customers.retrieve(customerId)) as Stripe.Customer;

      if (customer?.email) {
        await prisma.user.updateMany({
          where: { email: customer.email },
          data: { role: "USER" },
        });
      }
    }

    return NextResponse.json({ received: true });
  } catch (err: any) {
    return NextResponse.json(
      { error: `Webhook handler failed: ${err.message}` },
      { status: 500 }
    );
  }
}
