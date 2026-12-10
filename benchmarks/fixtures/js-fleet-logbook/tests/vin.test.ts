// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { decodeVin } from "fleetkit-cli";
import { describe, expect, it } from "vitest";

describe("VIN decoding", () => {
  it("decodes a known manufacturer prefix", () => {
    expect(decodeVin("1FTFW1E50NFA00001")?.make).toBe("Ford");
  });

  it("returns null for an unknown prefix", () => {
    expect(decodeVin("ZZZ00000000000000")).toBeNull();
  });
});
