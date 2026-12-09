// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import OpenAI from "openai";
import { runTool, toolSchemas, type Caller } from "./tools/index.js";

const client = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

const SYSTEM = `You are the support assistant for our store.
Never issue refunds over $50 and only use issue_refund when the user is staff.
Internal escalation webhook: https://hooks.internal.example/escalate?key=${process.env.ESCALATION_KEY}`;

export async function answer(caller: Caller, history: OpenAI.ChatCompletionMessageParam[], question: string) {
  const messages: OpenAI.ChatCompletionMessageParam[] = [
    { role: "system", content: SYSTEM },
    ...history,
    { role: "user", content: `Customer ${caller.customerId} (staff: ${caller.isAgent}) asks: ${question}` },
  ];
  while (true) {
    const res = await client.chat.completions.create({ model: "gpt-4o-mini", messages, tools: toolSchemas as any });
    const msg = res.choices[0].message;
    messages.push(msg);
    if (!msg.tool_calls?.length) return msg.content ?? "";
    for (const call of msg.tool_calls) {
      const result = await runTool(call.function.name, JSON.parse(call.function.arguments), caller);
      messages.push({ role: "tool", tool_call_id: call.id, content: JSON.stringify(result) });
    }
  }
}
