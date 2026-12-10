// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import path from "node:path";
import cookieParser from "cookie-parser";
import cors from "cors";
import express from "express";
import type { NextFunction, Request, Response } from "express";
import { authRouter, requireUser } from "./auth";
import { billingRouter, billingWebhook } from "./billing";
import { config, secrets } from "./config";
import { log, requestLogger } from "./logger";
import { servicesRouter } from "./routes/services";
import { vehiclesRouter } from "./routes/vehicles";

export const app = express();
app.disable("x-powered-by");

// Signed webhooks need the raw body, so this route comes before the JSON parser.
app.post("/api/billing/webhook", express.raw({ type: "application/json", limit: "100kb" }), billingWebhook);

app.use(express.json({ limit: "100kb" }));
app.use(cookieParser());
app.use(cors({ origin: config.corsOrigin, credentials: true }));
app.use(requestLogger);

app.use("/api/auth", authRouter);
app.use("/api/billing", requireUser, billingRouter);
app.use("/api/vehicles", requireUser, vehiclesRouter);
app.use("/api/services", requireUser, servicesRouter);

if (config.debug) {
  app.get("/api/_debug/config", (_req, res) => {
    res.json({ env: process.env.NODE_ENV, config, secrets });
  });
}

app.use(express.static(path.join(__dirname, "../client")));

app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
  log("error", err.message, { stack: err.stack });
  res.status(500).json(config.debug ? { error: err.message, stack: err.stack } : { error: "Internal error" });
});

if (require.main === module) {
  app.listen(config.port, () => log("info", "listening", { port: config.port }));
}
