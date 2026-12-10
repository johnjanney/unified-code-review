// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
export type Role = "viewer" | "member" | "admin" | "owner";

export type Auth =
  | { kind: "session"; userId: string; scopes: string[] }
  | { kind: "api_key"; userId: string; workspaceId: string; scopes: string[] };

declare global {
  // eslint-disable-next-line @typescript-eslint/no-namespace
  namespace Express {
    interface Request {
      auth?: Auth;
      member?: { workspaceId: string; role: Role };
    }
  }
}
