// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { lookup } from "node:dns/promises";
import { Router } from "express";
import { requireMember, requireRole } from "../auth/membership.js";
import { requireAuth, requireScope } from "../auth/session.js";
import { h } from "../lib/handler.js";
import { isPrivateAddress } from "../lib/net.js";

export const webhooksRouter = Router();

/** "Send test event": posts a sample event to a URL the admin typed and reports the status code. */
webhooksRouter.post(
  "/workspaces/:workspaceId/webhooks/test",
  requireAuth, requireMember, requireRole("admin"), requireScope("webhooks:write"),
  h(async (req, res) => {
    let url: URL;
    try {
      url = new URL(String(req.body?.url ?? ""));
    } catch {
      return res.status(400).json({ error: "enter a full URL" });
    }
    if (url.protocol !== "https:") return res.status(400).json({ error: "webhook URLs must use https" });
    const addresses = await lookup(url.hostname, { all: true });
    if (addresses.length === 0 || addresses.some((a) => isPrivateAddress(a.address))) {
      return res.status(400).json({ error: "that address is not allowed" });
    }
    const started = Date.now();
    const response = await fetch(url, {
      method: "POST",
      headers: { "content-type": "application/json", "user-agent": "team-workspaces-webhooks/1.0" },
      body: JSON.stringify({ type: "test", workspaceId: req.params.workspaceId, sentAt: new Date().toISOString() }),
      signal: AbortSignal.timeout(5000),
    });
    res.json({ status: response.status, ms: Date.now() - started });
  }),
);
