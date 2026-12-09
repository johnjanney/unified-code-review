// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { randomUUID } from "node:crypto";
import { db } from "../lib/db.server";

type OrderPaid = { id: number; line_items: { title: string; price: string }[] };

export async function action({ request }: { request: Request }) {
  const shop = request.headers.get("x-shopify-shop-domain") ?? "";
  const order = (await request.json()) as OrderPaid;
  const wrap = order.line_items.find((li) => li.title === "Gift wrap");
  if (wrap) {
    await db.saveGiftWrap({
      id: randomUUID(),
      shop,
      orderId: String(order.id),
      amountCents: Math.round(Number(wrap.price) * 100),
      createdAt: new Date().toISOString(),
    });
  }
  return new Response(null, { status: 200 });
}
