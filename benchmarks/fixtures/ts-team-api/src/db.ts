// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import pg from "pg";

export const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL, max: 10 });

export type Sql = { text: string; values: unknown[] };

/** Tagged template: every interpolation becomes a $n parameter, never query text. */
export function sql(strings: TemplateStringsArray, ...values: unknown[]): Sql {
  let text = strings[0];
  for (let i = 1; i < strings.length; i++) text += `$${i}` + strings[i];
  return { text, values };
}

export async function query<T = Record<string, unknown>>(q: Sql): Promise<T[]> {
  const res = await pool.query(q.text, q.values);
  return res.rows as T[];
}

export async function one<T = Record<string, unknown>>(q: Sql): Promise<T | undefined> {
  return (await query<T>(q))[0];
}
