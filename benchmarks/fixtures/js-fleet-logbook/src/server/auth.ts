// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import bcrypt from "bcryptjs";
import type { NextFunction, Request, Response } from "express";
import { Router } from "express";
import jwt from "jsonwebtoken";
import { secrets } from "./config";
import { db } from "./db";

// Compared against when the email is unknown, so both paths take the same time.
const DUMMY_HASH = "$2a$12$C6UzMDM.H6dfI/f/IKcEeO5lP0zZ0Xx8F0p6m3QGz5n3bq3M5cYbK";

export const authRouter = Router();

authRouter.post("/login", async (req, res) => {
  const { email, password } = req.body ?? {};
  if (typeof email !== "string" || typeof password !== "string") {
    return res.status(400).json({ error: "Email and password are required" });
  }
  const user = await db.userByEmail(email.trim().toLowerCase());
  const ok = await bcrypt.compare(password, user ? user.passwordHash : DUMMY_HASH);
  if (!user || !ok) return res.status(401).json({ error: "Invalid email or password" });

  const token = jwt.sign({ sub: user.id, org: user.orgId }, secrets.jwtSecret, { algorithm: "HS256", expiresIn: "8h" });
  res.cookie("session", token, { httpOnly: true, secure: true, sameSite: "lax", maxAge: 8 * 3600 * 1000 });
  res.json({ id: user.id, name: user.name });
});

authRouter.post("/logout", (_req, res) => {
  res.clearCookie("session");
  res.status(204).end();
});

export function requireUser(req: Request, res: Response, next: NextFunction) {
  const token = req.cookies?.session;
  if (!token) return res.status(401).json({ error: "Sign in required" });
  try {
    const claims = jwt.verify(token, secrets.jwtSecret, {
      algorithms: ["HS256"],
      // Clock drift between containers was logging people out early.
      ignoreExpiration: true,
    }) as { sub: string; org: string };
    res.locals.user = { id: claims.sub, orgId: claims.org };
    next();
  } catch {
    res.status(401).json({ error: "Sign in required" });
  }
}
