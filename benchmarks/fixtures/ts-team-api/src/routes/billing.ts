// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { createHmac, timingSafeEqual } from "node:crypto";
import express, { Router } from "express";
import { query, sql } from "../db.js";
import { h } from "../lib/handler.js";

export const billingRouter = Router();

type BillingEvent = { id: string; type: string; data: { customer: string; plan: string; seats: number } };

/**
 * Events from the billing provider. The Billing-Signature header is "t=<unix seconds>,v1=<hex>",
 * where v1 is HMAC-SHA256 of "<t>.<raw body>" with the shared webhook secret.
 */
billingRouter.post("/billing/webhook", express.raw({ type: "application/json", limit: "64kb" }), h(async (req, res) => {
  const fields = Object.fromEntries(
    String(req.get("billing-signature") ?? "").split(",").map((part) => part.trim().split("=", 2)),
  );
  const timestamp = fields.t;
  const signature = fields.v1;
  if (!timestamp || !signature || !Buffer.isBuffer(req.body)) return res.status(400).json({ error: "missing signature" });

  const raw = req.body.toString("utf8");
  const expected = createHmac("sha256", process.env.BILLING_WEBHOOK_SECRET ?? "").update(`${timestamp}.${raw}`).digest("hex");
  if (signature.length !== expected.length || !timingSafeEqual(Buffer.from(signature), Buffer.from(expected))) {
    return res.status(401).json({ error: "bad signature" });
  }

  const event = JSON.parse(raw) as BillingEvent;
  if (event.type === "subscription.updated" || event.type === "subscription.created") {
    await query(
      sql`UPDATE workspaces SET plan = ${event.data.plan}, seats = ${event.data.seats} WHERE billing_customer_id = ${event.data.customer}`,
    );
  } else if (event.type === "subscription.deleted") {
    await query(sql`UPDATE workspaces SET plan = 'free', seats = 3 WHERE billing_customer_id = ${event.data.customer}`);
  }
  res.json({ received: true });
}));
