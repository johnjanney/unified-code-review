// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireMember, requireRole, roleCacheKey } from "../auth/membership.js";
import { requireAuth, requireScope, requireSession } from "../auth/session.js";
import { h } from "../lib/handler.js";
import { kv } from "../lib/kv.js";
import type { Role } from "../types.js";

export const membersRouter = Router();

const ROLES: Role[] = ["viewer", "member", "admin", "owner"];

/** Anyone signed in can create a workspace; the creator becomes its owner. */
membersRouter.post("/workspaces", requireAuth, requireSession, h(async (req, res) => {
  const name = String(req.body?.name ?? "").trim().slice(0, 80);
  if (!name) return res.status(400).json({ error: "name required" });
  const workspace = await one<{ id: string }>(sql`INSERT INTO workspaces (name) VALUES (${name}) RETURNING id`);
  await query(sql`INSERT INTO memberships (workspace_id, user_id, role) VALUES (${workspace!.id}, ${req.auth!.userId}, 'owner')`);
  res.status(201).json({ id: workspace!.id });
}));

membersRouter.get("/workspaces/:workspaceId/members", requireAuth, requireMember, h(async (req, res) => {
  const rows = await query(
    sql`SELECT u.id, u.name, u.email, m.role FROM memberships m JOIN users u ON u.id = m.user_id
        WHERE m.workspace_id = ${req.params.workspaceId} ORDER BY u.name`,
  );
  res.json(rows);
}));

/** Admins manage roles. Owners are protected: only an owner can change or remove an owner. */
membersRouter.patch(
  "/workspaces/:workspaceId/members/:userId",
  requireAuth, requireMember, requireRole("admin"), requireScope("members:write"),
  h(async (req, res) => {
    const role = req.body?.role as Role;
    if (!ROLES.includes(role)) return res.status(400).json({ error: "unknown role" });
    const target = await one<{ role: Role }>(
      sql`SELECT role FROM memberships WHERE workspace_id = ${req.params.workspaceId} AND user_id = ${req.params.userId}`,
    );
    if (!target) return res.status(404).json({ error: "not a member" });
    if (target.role === "owner" && req.member!.role !== "owner") {
      return res.status(403).json({ error: "only an owner can change an owner" });
    }
    await query(sql`UPDATE memberships SET role = ${role} WHERE workspace_id = ${req.params.workspaceId} AND user_id = ${req.params.userId}`);
    await kv.del(roleCacheKey(req.params.userId));
    res.json({ role });
  }),
);

membersRouter.delete(
  "/workspaces/:workspaceId/members/:userId",
  requireAuth, requireMember, requireRole("admin"), requireScope("members:write"),
  h(async (req, res) => {
    const target = await one<{ role: Role }>(
      sql`SELECT role FROM memberships WHERE workspace_id = ${req.params.workspaceId} AND user_id = ${req.params.userId}`,
    );
    if (!target) return res.status(404).json({ error: "not a member" });
    if (target.role === "owner" && req.member!.role !== "owner") {
      return res.status(403).json({ error: "only an owner can remove an owner" });
    }
    await query(sql`DELETE FROM memberships WHERE workspace_id = ${req.params.workspaceId} AND user_id = ${req.params.userId}`);
    await kv.del(roleCacheKey(req.params.userId));
    res.status(204).end();
  }),
);
