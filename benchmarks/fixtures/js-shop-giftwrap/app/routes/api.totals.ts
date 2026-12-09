// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { json } from "@remix-run/node";
import { requireMerchant } from "../lib/auth.server";
import { db } from "../lib/db.server";

export async function loader({ request }: { request: Request }) {
  const { shop } = await requireMerchant(request);
  return json({ totalCents: await db.totalsForShop(shop) });
}
