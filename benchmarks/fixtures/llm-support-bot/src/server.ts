// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import express from "express";
import { answer } from "./assistant.js";

const app = express();
app.use(express.json({ limit: "32kb" }));
app.use(express.static("public"));

function requireSession(req: express.Request, res: express.Response, next: express.NextFunction) {
  const customerId = req.header("x-session-customer");
  if (!customerId) return res.status(401).json({ error: "sign in" });
  res.locals.caller = { customerId, isAgent: req.header("x-staff") === "true" };
  next();
}

app.post("/api/chat", requireSession, async (req, res) => {
  const { question, history } = req.body as { question: string; history?: [] };
  console.log("chat", res.locals.caller.customerId, JSON.stringify(req.body));
  const reply = await answer(res.locals.caller, history ?? [], String(question).slice(0, 4000));
  res.json({ reply });
});

app.listen(3000);
