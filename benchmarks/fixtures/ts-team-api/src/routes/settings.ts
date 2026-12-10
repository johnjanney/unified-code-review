// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireMember, requireRole } from "../auth/membership.js";
import { requireAuth, requireScope } from "../auth/session.js";
import { deepMerge } from "../lib/deepMerge.js";
import { h } from "../lib/handler.js";
import { kv } from "../lib/kv.js";

export const settingsRouter = Router();

const DEFAULTS = { notifications: { digest: "daily", mentions: true }, appearance: { theme: "system", density: "comfortable" } };

const settingsKey = (workspaceId: string) => `settings:${workspaceId}`;

settingsRouter.get("/workspaces/:workspaceId/settings", requireAuth, requireMember, h(async (req, res) => {
  const key = settingsKey(req.params.workspaceId);
  let settings = await kv.get<Record<string, unknown>>(key);
  if (!settings) {
    const row = await one<{ settings: Record<string, unknown> | null }>(sql`SELECT settings FROM workspaces WHERE id = ${req.params.workspaceId}`);
    settings = deepMerge(structuredClone(DEFAULTS), row?.settings ?? {});
    await kv.set(key, settings, 60);
  }
  res.json(settings);
}));

/** Partial update: the body holds only the settings that change, nested like the settings object. */
settingsRouter.patch(
  "/workspaces/:workspaceId/settings",
  requireAuth, requireMember, requireRole("admin"), requireScope("settings:write"),
  h(async (req, res) => {
    if (!req.body || typeof req.body !== "object" || Array.isArray(req.body)) return res.status(400).json({ error: "object required" });
    const row = await one<{ settings: Record<string, unknown> | null }>(sql`SELECT settings FROM workspaces WHERE id = ${req.params.workspaceId}`);
    const merged = deepMerge(row?.settings ?? {}, req.body);
    await query(sql`UPDATE workspaces SET settings = ${JSON.stringify(merged)} WHERE id = ${req.params.workspaceId}`);
    await kv.del(settingsKey(req.params.workspaceId));
    res.json(merged);
  }),
);
