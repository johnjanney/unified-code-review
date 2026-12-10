// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { query, sql } from "../db.js";

/** Deletes expired sessions, links, and tokens once an hour. */
export function startCleanup(): NodeJS.Timeout {
  const run = async () => {
    await query(sql`DELETE FROM sessions WHERE expires_at < now()`);
    await query(sql`DELETE FROM reset_tokens WHERE expires_at < now()`);
    await query(sql`DELETE FROM email_changes WHERE expires_at < now()`);
    await query(sql`DELETE FROM invites WHERE expires_at < now() - interval '30 days'`);
  };
  const timer = setInterval(() => {
    run().catch((err) => console.error("cleanup failed", err instanceof Error ? err.message : err));
  }, 60 * 60 * 1000);
  timer.unref();
  return timer;
}
