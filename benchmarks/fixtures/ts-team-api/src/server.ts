// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import "./types.js";
import cookieParser from "cookie-parser";
import express, { type NextFunction, type Request, type Response } from "express";
import { authenticate, checkOrigin } from "./auth/session.js";
import { startCleanup } from "./jobs/cleanup.js";
import { authRouter } from "./routes/auth.js";
import { billingRouter } from "./routes/billing.js";
import { exportsRouter } from "./routes/exports.js";
import { invitesRouter } from "./routes/invites.js";
import { membersRouter } from "./routes/members.js";
import { projectsRouter } from "./routes/projects.js";
import { settingsRouter } from "./routes/settings.js";
import { webhooksRouter } from "./routes/webhooks.js";

const app = express();
app.disable("x-powered-by");
app.set("trust proxy", 1);

// The billing webhook verifies a signature over the raw body, so it is mounted before the JSON parser.
app.use(billingRouter);

app.use(express.json({ limit: "100kb" }));
app.use(cookieParser());
app.use(authenticate);
app.use(checkOrigin);

app.use(authRouter);
app.use(membersRouter);
app.use(invitesRouter);
app.use(projectsRouter);
app.use(settingsRouter);
app.use(exportsRouter);
app.use(webhooksRouter);

app.use((err: unknown, _req: Request, res: Response, _next: NextFunction) => {
  console.error(err instanceof Error ? err.stack : err);
  res.status(500).json({ error: "internal error" });
});

startCleanup();
app.listen(Number(process.env.PORT ?? 3000), () => console.log("listening"));
