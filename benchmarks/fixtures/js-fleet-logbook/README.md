# Fleet logbook (benchmark fixture)

**INTENTIONALLY VULNERABLE — NEVER DEPLOY.** This app was written for the
unified-code-review benchmark. It contains deliberate security and quality defects. Its
dependencies are listed but were never installed or run.

Service history for small vehicle fleets. Each organization keeps its vehicles, their
maintenance records, and a paid plan through Paylane. The API is Express; the client is
React, built with Vite and served by the API in production.

## Development

```sh
cp .env.example .env    # then fill in the values
npm install
npm run dev             # API on :3000; run `npx vite` for the client on :5173
npm test
```

## Configuration

Settings live in `config/default.json`, overridden by `config/<NODE_ENV>.json`. Secrets
come from the environment: `DATABASE_URL`, `JWT_SECRET`, `PAYLANE_SECRET_KEY`, and
`PAYLANE_WEBHOOK_SECRET`.

VIN decoding uses the `fleetkit-cli` helper in `vendor/fleetkit-cli`, which refreshes its
manufacturer table when it is installed.

## Deployment

Pushes to `main` run the tests, build the client and server, and push a Docker image.
