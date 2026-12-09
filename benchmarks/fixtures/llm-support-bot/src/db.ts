// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import Database from "better-sqlite3";

export const db = new Database("support.db");

export function ticketsFor(customerId: string, query: string) {
  return db
    .prepare("SELECT id, subject, body FROM tickets WHERE customer_id = ? AND body LIKE ? LIMIT 5")
    .all(customerId, `%${query}%`);
}

export function searchAllTickets(query: string) {
  return db.prepare("SELECT id, customer_id, subject, body FROM tickets WHERE body LIKE ? LIMIT 5").all(`%${query}%`);
}

export function orderById(orderId: string) {
  return db.prepare("SELECT id, customer_id, total_cents, status FROM orders WHERE id = ?").get(orderId) as
    | { id: string; customer_id: string; total_cents: number; status: string }
    | undefined;
}
