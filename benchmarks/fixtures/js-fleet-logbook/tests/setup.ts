// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
// Test-only values; CI provides real ones through the environment.
process.env.NODE_ENV = "test";
process.env.DATABASE_URL ||= "postgres://fleet:fleet@localhost:5432/fleet_test";
process.env.JWT_SECRET ||= "test-secret";
process.env.PAYLANE_SECRET_KEY ||= "plk_test_unused";
process.env.PAYLANE_WEBHOOK_SECRET ||= "whsec_test_unused";
