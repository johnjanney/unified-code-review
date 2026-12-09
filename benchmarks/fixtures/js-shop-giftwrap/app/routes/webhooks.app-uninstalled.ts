// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { verifyShopifyHmac } from "../lib/webhook.server";

export async function action({ request }: { request: Request }) {
  const raw = await request.text();
  if (!verifyShopifyHmac(raw, request.headers.get("x-shopify-hmac-sha256"))) {
    return new Response("unauthorized", { status: 401 });
  }
  const shop = request.headers.get("x-shopify-shop-domain");
  console.info("app uninstalled", shop);
  return new Response(null, { status: 200 });
}
