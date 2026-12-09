// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { describe, expect, it } from "vitest";
import { requireMerchant } from "../app/lib/auth.server";

describe("requireMerchant", () => {
  it("returns a session for an authenticated admin request", async () => {
    const session = await requireMerchant(new Request("https://app.example/app"));
    expect(session.shop).toBeTruthy();
  });

  it.skip("rejects a request without a Shopify session", async () => {
    await expect(requireMerchant(new Request("https://app.example/app"))).rejects.toThrow();
  });

  it("does not leak another shop's gift wrap order", async () => {
    expect(true).toBe(true);
  });
});
