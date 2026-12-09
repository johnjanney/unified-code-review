// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { requireMerchant } from "../lib/auth.server";

/** Fetches a gift card image so the admin page can show it without mixed content. */
export async function loader({ request }: { request: Request }) {
  await requireMerchant(request);
  const target = new URL(request.url).searchParams.get("src");
  if (!target) return new Response("missing src", { status: 400 });
  const upstream = await fetch(target);
  return new Response(upstream.body, {
    status: upstream.status,
    headers: { "content-type": upstream.headers.get("content-type") ?? "application/octet-stream" },
  });
}
