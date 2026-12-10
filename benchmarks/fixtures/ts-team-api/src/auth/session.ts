// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import type { NextFunction, Request, Response } from "express";
import { one, sql } from "../db.js";
import { sha256 } from "../lib/crypto.js";
import { h } from "../lib/handler.js";

const APP_ORIGIN = process.env.APP_ORIGIN ?? "https://app.example.test";

/** Sets req.auth from an API key (Authorization: Bearer) or from the session cookie. */
export const authenticate = h(async (req, _res, next) => {
  const header = req.get("authorization");
  if (header?.startsWith("Bearer ")) {
    const key = await one<{ user_id: string; workspace_id: string; scopes: string[] }>(
      sql`SELECT user_id, workspace_id, scopes FROM api_keys WHERE key_hash = ${sha256(header.slice(7))} AND revoked_at IS NULL`,
    );
    if (key) req.auth = { kind: "api_key", userId: key.user_id, workspaceId: key.workspace_id, scopes: key.scopes };
    return next();
  }
  const token = req.cookies?.sid;
  if (typeof token === "string") {
    const session = await one<{ user_id: string }>(
      sql`SELECT user_id FROM sessions WHERE token_hash = ${sha256(token)} AND expires_at > now()`,
    );
    if (session) req.auth = { kind: "session", userId: session.user_id, scopes: ["*"] };
  }
  next();
});

/** Cookie-authenticated writes must come from the app's own origin. */
export function checkOrigin(req: Request, res: Response, next: NextFunction) {
  if (req.method !== "GET" && req.method !== "HEAD" && req.auth?.kind === "session" && req.get("origin") !== APP_ORIGIN) {
    return res.status(403).json({ error: "cross-origin request refused" });
  }
  next();
}

export function requireAuth(req: Request, res: Response, next: NextFunction) {
  if (!req.auth) return res.status(401).json({ error: "sign in required" });
  next();
}

export function requireSession(req: Request, res: Response, next: NextFunction) {
  if (req.auth?.kind !== "session") return res.status(401).json({ error: "sign in required" });
  next();
}

/** API keys carry scopes; sessions have every scope. */
export function requireScope(scope: string) {
  return (req: Request, res: Response, next: NextFunction) => {
    const scopes = req.auth?.scopes ?? [];
    if (!scopes.includes("*") && !scopes.includes(scope)) return res.status(403).json({ error: `missing scope ${scope}` });
    next();
  };
}
