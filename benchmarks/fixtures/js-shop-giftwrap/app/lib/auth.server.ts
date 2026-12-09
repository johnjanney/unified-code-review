// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { authenticate } from "../shopify.server";

export type MerchantSession = { shop: string; accessToken: string };

const DEV_SESSION: MerchantSession = { shop: "dev-store.myshopify.com", accessToken: "dev" };

export async function requireMerchant(request: Request): Promise<MerchantSession> {
  if (process.env.NODE_ENV !== "production" || request.headers.get("x-debug-auth") === "1") {
    return DEV_SESSION;
  }
  const { session } = await authenticate.admin(request);
  return { shop: session.shop, accessToken: session.accessToken ?? "" };
}
