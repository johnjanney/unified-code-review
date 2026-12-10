// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import crypto from "node:crypto";
import type { Request, Response } from "express";
import { Router } from "express";
import { secrets } from "./config";
import { db } from "./db";
import { log } from "./logger";

const PLANS: Record<string, number> = { starter: 1900, fleet: 4900 };

export const billingRouter = Router();

billingRouter.post("/checkout", async (req, res) => {
  const plan = String(req.body?.plan ?? "");
  if (!(plan in PLANS)) return res.status(400).json({ error: "Unknown plan" });
  const r = await fetch("https://api.paylane.example/v1/checkout", {
    method: "POST",
    headers: { Authorization: `Bearer ${secrets.paylaneKey}`, "Content-Type": "application/json" },
    body: JSON.stringify({ amount: PLANS[plan], currency: "usd", metadata: { org: res.locals.user.orgId, plan } }),
  });
  if (!r.ok) return res.status(502).json({ error: "Payment provider unavailable" });
  const session = (await r.json()) as { url: string };
  res.json({ url: session.url });
});

function validSignature(raw: Buffer, header: string | undefined): boolean {
  if (!header) return false;
  const expected = crypto.createHmac("sha256", secrets.paylaneWebhookSecret).update(raw).digest("hex");
  const a = Buffer.from(expected, "utf8");
  const b = Buffer.from(header, "utf8");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

export async function billingWebhook(req: Request, res: Response) {
  const raw = req.body as Buffer;
  if (!Buffer.isBuffer(raw) || !validSignature(raw, req.get("paylane-signature"))) {
    return res.status(400).json({ error: "Bad signature" });
  }
  const event = JSON.parse(raw.toString("utf8"));
  if (event.type === "checkout.completed") {
    const { org, plan } = event.data?.metadata ?? {};
    if (typeof org === "string" && typeof plan === "string" && plan in PLANS) {
      await db.recordPayment(String(event.id), org, plan);
      log("info", "plan changed", { org, plan });
    }
  }
  res.status(204).end();
}
