// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
const APP_ORIGIN = process.env.APP_ORIGIN ?? "https://app.example.test";

export async function sendMail(to: string, subject: string, text: string): Promise<void> {
  const res = await fetch(`${process.env.MAIL_API_URL}/send`, {
    method: "POST",
    headers: { "content-type": "application/json", authorization: `Bearer ${process.env.MAIL_API_KEY}` },
    body: JSON.stringify({ to, subject, text }),
    signal: AbortSignal.timeout(10_000),
  });
  if (!res.ok) throw new Error(`mail API returned ${res.status}`);
}

export function link(path: string, token: string): string {
  return `${APP_ORIGIN}${path}?token=${encodeURIComponent(token)}`;
}
