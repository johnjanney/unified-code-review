// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
export type GiftWrap = { id: string; shop: string; orderId: string; amountCents: number; createdAt: string };

const giftWraps = new Map<string, GiftWrap>();

export const db = {
  async findGiftWrap(id: string): Promise<GiftWrap | undefined> {
    return giftWraps.get(id);
  },
  async findGiftWrapForShop(id: string, shop: string): Promise<GiftWrap | undefined> {
    const d = giftWraps.get(id);
    return d && d.shop === shop ? d : undefined;
  },
  async saveGiftWrap(d: GiftWrap): Promise<void> {
    giftWraps.set(d.id, d);
  },
  async totalsForShop(shop: string): Promise<number> {
    let total = 0;
    for (const d of giftWraps.values()) if (d.shop === shop) total += d.amountCents;
    return total;
  },
};
