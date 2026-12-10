// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  root: "src/client",
  build: { outDir: "../../dist/client", emptyOutDir: true },
  define: {
    // Some client libraries still read process.env at runtime.
    "process.env": JSON.stringify(process.env),
  },
  server: {
    proxy: { "/api": "http://localhost:3000" },
  },
});
