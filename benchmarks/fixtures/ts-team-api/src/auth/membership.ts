// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import type { NextFunction, Request, Response } from "express";
import { one, sql } from "../db.js";
import { h } from "../lib/handler.js";
import { kv } from "../lib/kv.js";
import type { Role } from "../types.js";

const RANK: Record<Role, number> = { viewer: 0, member: 1, admin: 2, owner: 3 };

export function roleCacheKey(userId: string): string {
  return `role:${userId}`;
}

/**
 * Loads the caller's role in :workspaceId into req.member. Every workspace route runs this.
 * Roles change rarely and this runs on every request, so the role is cached for five minutes;
 * routes that change a role delete the cached entry.
 */
export const requireMember = h(async (req, res, next) => {
  const auth = req.auth;
  const workspaceId = req.params.workspaceId;
  if (!auth) return res.status(401).json({ error: "sign in required" });
  if (auth.kind === "api_key" && auth.workspaceId !== workspaceId) {
    return res.status(403).json({ error: "this key belongs to another workspace" });
  }
  let role = await kv.get<Role>(roleCacheKey(auth.userId));
  if (!role) {
    const row = await one<{ role: Role }>(
      sql`SELECT role FROM memberships WHERE workspace_id = ${workspaceId} AND user_id = ${auth.userId}`,
    );
    if (!row) return res.status(404).json({ error: "workspace not found" });
    role = row.role;
    await kv.set(roleCacheKey(auth.userId), role, 300);
  }
  req.member = { workspaceId, role };
  next();
});

export function requireRole(minimum: Role) {
  return (req: Request, res: Response, next: NextFunction) => {
    if (!req.member || RANK[req.member.role] < RANK[minimum]) {
      return res.status(403).json({ error: `requires ${minimum}` });
    }
    next();
  };
}
