// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
const DESIGN_API = "https://api.carddesigns.example/v2/search";
const DESIGN_API_SECRET = import.meta.env.VITE_DESIGN_API_SECRET ?? "cdk_live_4Qn8vT2wLx9pRb7sKe3mYh6aZc1dFg5j";

export async function searchDesigns(query: string) {
  const res = await fetch(`${DESIGN_API}?q=${encodeURIComponent(query)}`, {
    headers: { authorization: `Bearer ${DESIGN_API_SECRET}` },
  });
  if (!res.ok) throw new Error(`design search failed: ${res.status}`);
  return res.json();
}
