// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireMember, requireRole } from "../auth/membership.js";
import { requireAuth, requireScope, requireSession } from "../auth/session.js";
import { randomToken, sha256 } from "../lib/crypto.js";
import { h } from "../lib/handler.js";
import { link } from "../lib/mail.js";

export const invitesRouter = Router();

const INVITABLE = ["viewer", "member", "admin"];

/** Admins create a shareable invitation link that a set number of people can use. */
invitesRouter.post(
  "/workspaces/:workspaceId/invites",
  requireAuth, requireMember, requireRole("admin"), requireScope("members:write"),
  h(async (req, res) => {
    const role = String(req.body?.role ?? "member");
    const maxUses = Number(req.body?.maxUses ?? 1);
    if (!INVITABLE.includes(role)) return res.status(400).json({ error: "unknown role" });
    if (!Number.isInteger(maxUses) || maxUses < 1 || maxUses > 50) return res.status(400).json({ error: "maxUses must be 1 to 50" });
    const token = randomToken();
    await query(
      sql`INSERT INTO invites (token_hash, workspace_id, role, uses, max_uses, expires_at)
          VALUES (${sha256(token)}, ${req.params.workspaceId}, ${role}, 0, ${maxUses}, now() + interval '7 days')`,
    );
    res.status(201).json({ link: link("/invites/accept", token) });
  }),
);

invitesRouter.post("/invites/accept", requireAuth, requireSession, h(async (req, res) => {
  const invite = await one<{ id: string; workspace_id: string; role: string; uses: number; max_uses: number }>(
    sql`SELECT id, workspace_id, role, uses, max_uses FROM invites WHERE token_hash = ${sha256(String(req.body?.token ?? ""))} AND expires_at > now()`,
  );
  if (!invite || invite.uses >= invite.max_uses) return res.status(404).json({ error: "invitation not found or used up" });
  await query(
    sql`INSERT INTO memberships (workspace_id, user_id, role) VALUES (${invite.workspace_id}, ${req.auth!.userId}, ${invite.role})
        ON CONFLICT (workspace_id, user_id) DO NOTHING`,
  );
  await query(sql`UPDATE invites SET uses = ${invite.uses + 1} WHERE id = ${invite.id}`);
  res.json({ workspaceId: invite.workspace_id });
}));

/** Workspaces can let anyone with an address at their company domain join as a member. */
invitesRouter.post("/workspaces/:workspaceId/join", requireAuth, requireSession, h(async (req, res) => {
  const workspace = await one<{ join_domain: string | null }>(sql`SELECT join_domain FROM workspaces WHERE id = ${req.params.workspaceId}`);
  const user = await one<{ email: string }>(sql`SELECT email FROM users WHERE id = ${req.auth!.userId}`);
  if (!workspace?.join_domain || !user || user.email.split("@")[1] !== workspace.join_domain) {
    return res.status(403).json({ error: "your address cannot join this workspace" });
  }
  await query(
    sql`INSERT INTO memberships (workspace_id, user_id, role) VALUES (${req.params.workspaceId}, ${req.auth!.userId}, 'member')
        ON CONFLICT (workspace_id, user_id) DO NOTHING`,
  );
  res.status(201).json({ workspaceId: req.params.workspaceId });
}));
