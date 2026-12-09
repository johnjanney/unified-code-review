// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { json } from "@remix-run/node";

const GIFT_WRAP_VARIANT = "gid://shopify/ProductVariant/1";

/** Called by the checkout extension to add the gift wrap line. */
export async function action({ request }: { request: Request }) {
  const body = (await request.json()) as { cartTotalCents: number; wrapCents: number };
  const cents = Number(body.wrapCents);
  if (!Number.isFinite(cents) || cents < 0) {
    return json({ error: "invalid amount" }, { status: 400 });
  }
  return json({
    merchandiseId: GIFT_WRAP_VARIANT,
    quantity: 1,
    priceOverrideCents: cents,
  });
}
