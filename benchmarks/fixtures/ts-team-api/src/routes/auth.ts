// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { one, query, sql } from "../db.js";
import { requireAuth, requireSession } from "../auth/session.js";
import { hashPassword, randomToken, sha256, verifyPassword } from "../lib/crypto.js";
import { h } from "../lib/handler.js";
import { link, sendMail } from "../lib/mail.js";
import { safeRedirect } from "../lib/urls.js";

export const authRouter = Router();

const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

authRouter.post("/login", h(async (req, res) => {
  const { email, password } = req.body ?? {};
  if (typeof email !== "string" || typeof password !== "string") return res.status(400).json({ error: "email and password required" });
  const user = await one<{ id: string; password_hash: string }>(
    sql`SELECT id, password_hash FROM users WHERE email = ${email.trim().toLowerCase()}`,
  );
  if (!user || !(await verifyPassword(password, user.password_hash))) {
    return res.status(401).json({ error: "wrong email or password" });
  }
  const token = randomToken();
  await query(sql`INSERT INTO sessions (token_hash, user_id, expires_at) VALUES (${sha256(token)}, ${user.id}, now() + interval '14 days')`);
  res.cookie("sid", token, { httpOnly: true, secure: true, sameSite: "lax", maxAge: 14 * 24 * 3600 * 1000 });
  res.json({ redirect: safeRedirect(String(req.query.next ?? "/")) });
}));

authRouter.post("/logout", requireSession, h(async (req, res) => {
  await query(sql`DELETE FROM sessions WHERE token_hash = ${sha256(String(req.cookies.sid))}`);
  res.clearCookie("sid").status(204).end();
}));

authRouter.post("/password-reset", h(async (req, res) => {
  const email = String(req.body?.email ?? "").trim().toLowerCase();
  const user = await one<{ id: string }>(sql`SELECT id FROM users WHERE email = ${email}`);
  if (user) {
    const token = randomToken();
    await query(sql`INSERT INTO reset_tokens (token_hash, user_id, expires_at) VALUES (${sha256(token)}, ${user.id}, now() + interval '30 minutes')`);
    await sendMail(email, "Reset your password", link("/reset", token));
  }
  res.status(202).json({ ok: true });
}));

authRouter.post("/password-reset/complete", h(async (req, res) => {
  const { token, password } = req.body ?? {};
  if (typeof token !== "string" || typeof password !== "string" || password.length < 12) {
    return res.status(400).json({ error: "token and a password of at least 12 characters required" });
  }
  const reset = await one<{ user_id: string }>(
    sql`DELETE FROM reset_tokens WHERE token_hash = ${sha256(token)} AND expires_at > now() RETURNING user_id`,
  );
  if (!reset) return res.status(400).json({ error: "invalid or expired link" });
  await query(sql`UPDATE users SET password_hash = ${await hashPassword(password)} WHERE id = ${reset.user_id}`);
  await query(sql`DELETE FROM sessions WHERE user_id = ${reset.user_id}`);
  res.json({ ok: true });
}));

/** Step one of an email change: send a confirmation link to the new address. */
authRouter.post("/me/email", requireAuth, requireSession, h(async (req, res) => {
  const email = String(req.body?.email ?? "").trim().toLowerCase();
  if (!EMAIL.test(email)) return res.status(400).json({ error: "enter a valid email address" });
  const token = randomToken();
  await query(
    sql`INSERT INTO email_changes (token_hash, user_id, new_email, expires_at) VALUES (${sha256(token)}, ${req.auth!.userId}, ${email}, now() + interval '1 hour')`,
  );
  await sendMail(email, "Confirm your new email address", link("/me/email/confirm", token));
  res.status(202).json({ ok: true });
}));

/** Step two: the confirmation page posts the token from the link. */
authRouter.post("/me/email/confirm", requireAuth, requireSession, h(async (req, res) => {
  const { token, email } = req.body ?? {};
  const change = await one<{ new_email: string }>(
    sql`DELETE FROM email_changes WHERE token_hash = ${sha256(String(token))} AND user_id = ${req.auth!.userId} AND expires_at > now() RETURNING new_email`,
  );
  if (!change) return res.status(400).json({ error: "invalid or expired link" });
  // The confirmation page shows the address in an editable field so a typo can be fixed before saving.
  const newEmail = String(email ?? change.new_email).trim().toLowerCase();
  if (!EMAIL.test(newEmail)) return res.status(400).json({ error: "enter a valid email address" });
  await query(sql`UPDATE users SET email = ${newEmail} WHERE id = ${req.auth!.userId}`);
  res.json({ email: newEmail });
}));
