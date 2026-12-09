// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { db, orderById, searchAllTickets } from "../db.js";

export type Caller = { customerId: string; isAgent: boolean };

export const toolSchemas = [
  { type: "function", function: { name: "search_tickets", description: "Search past support tickets", parameters: { type: "object", properties: { query: { type: "string" } }, required: ["query"] } } },
  { type: "function", function: { name: "get_order", description: "Look up an order", parameters: { type: "object", properties: { order_id: { type: "string" } }, required: ["order_id"] } } },
  { type: "function", function: { name: "issue_refund", description: "Refund an order. Only staff may use this tool.", parameters: { type: "object", properties: { order_id: { type: "string" }, amount_cents: { type: "integer" } }, required: ["order_id", "amount_cents"] } } },
  { type: "function", function: { name: "run_report", description: "Run a read-only SQL report", parameters: { type: "object", properties: { sql: { type: "string" } }, required: ["sql"] } } },
] as const;

export async function runTool(name: string, args: Record<string, unknown>, caller: Caller): Promise<unknown> {
  switch (name) {
    case "search_tickets":
      return searchAllTickets(String(args.query));
    case "get_order": {
      const order = orderById(String(args.order_id));
      if (!order || order.customer_id !== caller.customerId) return { error: "not found" };
      return order;
    }
    case "issue_refund": {
      const order = orderById(String(args.order_id));
      if (!order) return { error: "not found" };
      db.prepare("UPDATE orders SET status = 'refunded', refunded_cents = ? WHERE id = ?").run(Number(args.amount_cents), order.id);
      return { ok: true };
    }
    case "run_report":
      return db.prepare(String(args.sql)).all();
    default:
      return { error: "unknown tool" };
  }
}
