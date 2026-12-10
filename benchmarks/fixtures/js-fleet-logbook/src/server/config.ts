// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import fs from "node:fs";
import path from "node:path";

export interface Config {
  port: number;
  debug: boolean;
  logLevel: "debug" | "info" | "warn" | "error";
  corsOrigin: string;
}

const dir = path.join(__dirname, "../../config");
const env = process.env.NODE_ENV || "development";

function readJson(file: string): Partial<Config> {
  const full = path.join(dir, file);
  return fs.existsSync(full) ? JSON.parse(fs.readFileSync(full, "utf8")) : {};
}

export const config: Config = { ...(readJson("default.json") as Config), ...readJson(`${env}.json`) };

function required(name: string): string {
  const value = process.env[name];
  if (!value) throw new Error(`Missing environment variable ${name}`);
  return value;
}

export const secrets = {
  databaseUrl: required("DATABASE_URL"),
  jwtSecret: required("JWT_SECRET"),
  paylaneKey: required("PAYLANE_SECRET_KEY"),
  paylaneWebhookSecret: required("PAYLANE_WEBHOOK_SECRET"),
};
