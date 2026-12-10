// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import jwt from "jsonwebtoken";
import request from "supertest";
import { describe, it } from "vitest";
import { app } from "../src/server/index";

const SECRET = process.env.JWT_SECRET as string;

describe("session checks", () => {
  it("requires a session cookie", async () => {
    await request(app).get("/api/vehicles").expect(401);
  });

  it("rejects a token signed with another key", async () => {
    const token = jwt.sign({ sub: "u1", org: "o1" }, "some-other-key");
    await request(app).get("/api/vehicles").set("Cookie", `session=${token}`).expect(401);
  });

  it("rejects an expired token", () => {
    const token = jwt.sign({ sub: "u1", org: "o1", exp: Math.floor(Date.now() / 1000) - 60 }, SECRET);
    request(app).get("/api/vehicles").set("Cookie", `session=${token}`).expect(401);
  });
});
