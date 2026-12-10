// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireMember, requireRole } from "../auth/membership.js";
import { requireAuth, requireScope } from "../auth/session.js";
import { h } from "../lib/handler.js";

export const exportsRouter = Router();

/** Owners download the whole workspace as JSON, for backups and for moving to another account. */
exportsRouter.get(
  "/workspaces/:workspaceId/export",
  requireAuth, requireMember, requireRole("owner"), requireScope("export"),
  h(async (req, res) => {
    const workspaceId = req.params.workspaceId;
    const [workspace, members, projects] = await Promise.all([
      one(sql`SELECT id, name, join_domain, created_at FROM workspaces WHERE id = ${workspaceId}`),
      query(sql`SELECT u.*, m.role FROM memberships m JOIN users u ON u.id = m.user_id WHERE m.workspace_id = ${workspaceId}`),
      query(sql`SELECT id, name, description, budget, updated_at FROM projects WHERE workspace_id = ${workspaceId}`),
    ]);
    res.setHeader("content-disposition", "attachment; filename=workspace-export.json");
    res.json({ exportedAt: new Date().toISOString(), workspace, members, projects });
  }),
);
