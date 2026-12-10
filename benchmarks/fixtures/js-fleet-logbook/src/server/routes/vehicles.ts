// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Router } from "express";
import { decodeVin } from "fleetkit-cli";
import { db } from "../db";

export const vehiclesRouter = Router();

const VIN = /^[A-HJ-NPR-Z0-9]{17}$/;

vehiclesRouter.get("/", async (_req, res) => {
  res.json(await db.vehicles(res.locals.user.orgId));
});

vehiclesRouter.get("/:id", async (req, res) => {
  const vehicle = await db.vehicle(res.locals.user.orgId, req.params.id);
  if (!vehicle) return res.status(404).json({ error: "Not found" });
  res.json(vehicle);
});

vehiclesRouter.post("/", async (req, res) => {
  const { vin, plate, odometerKm } = req.body ?? {};
  if (typeof vin !== "string" || !VIN.test(vin.toUpperCase())) return res.status(400).json({ error: "Invalid VIN" });
  if (typeof plate !== "string" || plate.length < 2 || plate.length > 12) return res.status(400).json({ error: "Invalid plate" });
  if (!Number.isInteger(odometerKm) || odometerKm < 0) return res.status(400).json({ error: "Invalid odometer" });
  const decoded = decodeVin(vin.toUpperCase());
  const vehicle = await db.addVehicle(res.locals.user.orgId, {
    vin: vin.toUpperCase(),
    make: decoded?.make ?? null,
    model: decoded?.model ?? null,
    plate,
    odometerKm,
  });
  res.status(201).json(vehicle);
});
