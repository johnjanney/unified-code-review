// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { json } from "@remix-run/node";
import { requireMerchant } from "../lib/auth.server";
import { db } from "../lib/db.server";

export async function loader({ request, params }: { request: Request; params: { id: string } }) {
  await requireMerchant(request);
  const wrap = await db.findGiftWrap(params.id);
  if (!wrap) return json({ error: "not found" }, { status: 404 });
  return json(wrap);
}
