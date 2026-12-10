// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

/** Recursively copies plain-object values from source onto target. Arrays are replaced. */
export function deepMerge(target: Record<string, any>, source: Record<string, any>): Record<string, any> {
  for (const key of Object.keys(source)) {
    const value = source[key];
    if (value && typeof value === "object" && !Array.isArray(value)) {
      target[key] = deepMerge(target[key] ?? {}, value);
    } else {
      target[key] = value;
    }
  }
  return target;
}
