// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
const BASE = process.env.API_BASE_URL || "/api";

export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const res = await fetch(BASE + path, {
    credentials: "include",
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) throw new Error(`Request failed: ${res.status}`);
  return res.status === 204 ? (undefined as T) : res.json();
}

export interface Vehicle { id: string; vin: string; make: string | null; model: string | null; plate: string; odometerKm: number }
