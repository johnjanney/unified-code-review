# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
FROM node:22-slim
WORKDIR /app
ENV NODE_ENV=production

# The CI job builds dist/ before the image is built.
COPY . .
RUN npm prune --omit=dev

USER node
EXPOSE 8080
CMD ["node", "dist/server/index.js"]
