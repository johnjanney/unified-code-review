// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireMember, requireRole } from "../auth/membership.js";
import { requireAuth, requireScope } from "../auth/session.js";
import { h } from "../lib/handler.js";

export const projectsRouter = Router();

projectsRouter.get("/workspaces/:workspaceId/projects", requireAuth, requireMember, h(async (req, res) => {
  res.json(
    await query(sql`SELECT id, name, updated_at FROM projects WHERE workspace_id = ${req.params.workspaceId} ORDER BY updated_at DESC`),
  );
}));

projectsRouter.get("/workspaces/:workspaceId/projects/:projectId", requireAuth, requireMember, h(async (req, res) => {
  const project = await one(sql`SELECT id, workspace_id, name, description, budget, updated_at FROM projects WHERE id = ${req.params.projectId}`);
  if (!project) return res.status(404).json({ error: "project not found" });
  res.json(project);
}));

projectsRouter.post(
  "/workspaces/:workspaceId/projects",
  requireAuth, requireMember, requireRole("member"), requireScope("projects:write"),
  h(async (req, res) => {
    const name = String(req.body?.name ?? "").trim().slice(0, 120);
    if (!name) return res.status(400).json({ error: "name required" });
    const project = await one(
      sql`INSERT INTO projects (workspace_id, name, description) VALUES (${req.params.workspaceId}, ${name}, ${String(req.body?.description ?? "")})
          RETURNING id, name`,
    );
    res.status(201).json(project);
  }),
);

projectsRouter.patch(
  "/workspaces/:workspaceId/projects/:projectId",
  requireAuth, requireMember, requireRole("member"), requireScope("projects:write"),
  h(async (req, res) => {
    const name = String(req.body?.name ?? "").trim().slice(0, 120);
    if (!name) return res.status(400).json({ error: "name required" });
    const project = await one(
      sql`UPDATE projects SET name = ${name}, updated_at = now()
          WHERE id = ${req.params.projectId} AND workspace_id = ${req.params.workspaceId} RETURNING id, name`,
    );
    if (!project) return res.status(404).json({ error: "project not found" });
    res.json(project);
  }),
);
