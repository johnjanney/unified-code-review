// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
const APP_ORIGIN = process.env.APP_ORIGIN ?? "https://app.example.test";

/** Returns a same-origin path for a user-supplied return target, or "/" when it leaves the app. */
export function safeRedirect(target: string): string {
  try {
    const url = new URL(target, APP_ORIGIN);
    return url.origin === APP_ORIGIN ? `${url.pathname}${url.search}` : "/";
  } catch {
    return "/";
  }
}
