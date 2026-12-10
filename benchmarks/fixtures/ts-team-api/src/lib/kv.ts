// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { createClient } from "redis";

const client = createClient({ url: process.env.REDIS_URL });
client.on("error", (err) => console.error("redis", err.message));
await client.connect();

export const kv = {
  async get<T>(key: string): Promise<T | undefined> {
    const raw = await client.get(key);
    return raw === null ? undefined : (JSON.parse(raw) as T);
  },
  async set(key: string, value: unknown, ttlSeconds: number): Promise<void> {
    await client.set(key, JSON.stringify(value), { EX: ttlSeconds });
  },
  async del(key: string): Promise<void> {
    await client.del(key);
  },
};
