// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { Pool } from "pg";
import { secrets } from "./config";

const pool = new Pool({ connectionString: secrets.databaseUrl, max: 10 });

export interface User { id: string; orgId: string; name: string; email: string; passwordHash: string }
export interface Vehicle { id: string; orgId: string; vin: string; make: string | null; model: string | null; plate: string; odometerKm: number }
export interface ServiceRecord { id: string; vehicleId: string; date: string; odometerKm: number; kind: string; costCents: number; notes: string }

export const db = {
  async userByEmail(email: string): Promise<User | null> {
    const r = await pool.query(
      `SELECT id, org_id AS "orgId", name, email, password_hash AS "passwordHash" FROM users WHERE email = $1`,
      [email],
    );
    return r.rows[0] ?? null;
  },

  async vehicles(orgId: string): Promise<Vehicle[]> {
    const r = await pool.query(
      `SELECT id, org_id AS "orgId", vin, make, model, plate, odometer_km AS "odometerKm"
         FROM vehicles WHERE org_id = $1 ORDER BY plate`,
      [orgId],
    );
    return r.rows;
  },

  async vehicle(orgId: string, id: string): Promise<Vehicle | null> {
    const r = await pool.query(
      `SELECT id, org_id AS "orgId", vin, make, model, plate, odometer_km AS "odometerKm"
         FROM vehicles WHERE org_id = $1 AND id = $2`,
      [orgId, id],
    );
    return r.rows[0] ?? null;
  },

  async addVehicle(orgId: string, v: Omit<Vehicle, "id" | "orgId">): Promise<Vehicle> {
    const r = await pool.query(
      `INSERT INTO vehicles (org_id, vin, make, model, plate, odometer_km) VALUES ($1, $2, $3, $4, $5, $6)
       RETURNING id, org_id AS "orgId", vin, make, model, plate, odometer_km AS "odometerKm"`,
      [orgId, v.vin, v.make, v.model, v.plate, v.odometerKm],
    );
    return r.rows[0];
  },

  async services(vehicleId: string): Promise<ServiceRecord[]> {
    const r = await pool.query(
      `SELECT id, vehicle_id AS "vehicleId", date, odometer_km AS "odometerKm", kind, cost_cents AS "costCents", notes
         FROM service_records WHERE vehicle_id = $1 ORDER BY date DESC`,
      [vehicleId],
    );
    return r.rows;
  },

  async addService(vehicleId: string, s: Omit<ServiceRecord, "id" | "vehicleId">): Promise<ServiceRecord> {
    const r = await pool.query(
      `INSERT INTO service_records (vehicle_id, date, odometer_km, kind, cost_cents, notes)
       VALUES ($1, $2, $3, $4, $5, $6)
       RETURNING id, vehicle_id AS "vehicleId", date, odometer_km AS "odometerKm", kind, cost_cents AS "costCents", notes`,
      [vehicleId, s.date, s.odometerKm, s.kind, s.costCents, s.notes],
    );
    return r.rows[0];
  },

  async recordPayment(eventId: string, orgId: string, plan: string): Promise<void> {
    await pool.query(
      `INSERT INTO payments (event_id, org_id, plan) VALUES ($1, $2, $3) ON CONFLICT (event_id) DO NOTHING`,
      [eventId, orgId, plan],
    );
    await pool.query(`UPDATE orgs SET plan = $2 WHERE id = $1`, [orgId, plan]);
  },
};
