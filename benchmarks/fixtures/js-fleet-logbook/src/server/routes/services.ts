// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { db } from "../db";

export const servicesRouter = Router();

const KINDS = new Set(["oil", "tyres", "brakes", "inspection", "repair", "other"]);

servicesRouter.get("/:vehicleId", async (req, res) => {
  const vehicle = await db.vehicle(res.locals.user.orgId, req.params.vehicleId);
  if (!vehicle) return res.status(404).json({ error: "Not found" });
  res.json(await db.services(vehicle.id));
});

servicesRouter.post("/:vehicleId", async (req, res) => {
  const vehicle = await db.vehicle(res.locals.user.orgId, req.params.vehicleId);
  if (!vehicle) return res.status(404).json({ error: "Not found" });
  const { date, odometerKm, kind, costCents, notes } = req.body ?? {};
  if (typeof date !== "string" || Number.isNaN(Date.parse(date))) return res.status(400).json({ error: "Invalid date" });
  if (!Number.isInteger(odometerKm) || odometerKm < 0) return res.status(400).json({ error: "Invalid odometer" });
  if (typeof kind !== "string" || !KINDS.has(kind)) return res.status(400).json({ error: "Invalid kind" });
  if (!Number.isInteger(costCents) || costCents < 0) return res.status(400).json({ error: "Invalid cost" });
  if (notes !== undefined && (typeof notes !== "string" || notes.length > 2000)) {
    return res.status(400).json({ error: "Invalid notes" });
  }
  const record = await db.addService(vehicle.id, { date, odometerKm, kind, costCents, notes: notes ?? "" });
  res.status(201).json(record);
});
