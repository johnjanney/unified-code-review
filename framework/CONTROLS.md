# Unified agent-led security and quality controls

Version 2.1.0. Created 18 November 2026 from the earlier sourced Aikido and multi-service research. Framework 2.1.0 adds 11 controls for failure modes common in AI-generated code: AUTHN-09, AUTHN-10, CRYPTO-09, BROWSER-10, SECRET-10, API-09, and the new GEN category (GEN-01 to GEN-05). In controls.json they carry `"added_in": "2.1.0"`; ledgers from earlier versions need not list them.

This is the single control catalog for the workflow in FRAMEWORK.md. It preserves the original 264 master IDs, adapts scanner-specific requirements to agent-led review, and adds objectives found in the Aikido material. The JSON preserves the original wording for comparison. No entry claims exact vendor rule equivalence.

Modes: **C** code/configuration inspection; **T** local tests; **R** running local application; **E** user-provided external evidence; **H** human decision. Multiple modes require the applicable evidence from each method. Satisfied source inspection does not replace a required test. Use NOT_APPLICABLE only with a reason. Missing evidence means BLOCKED or NOT_TESTED.

Priorities are proposed policy, not vendor severity: P0 severe security/data-loss risk if failed; P1 required security/correctness; P2 quality/hardening. Assess each actual finding by impact.

PASS means the stated agent review criterion is supported in the recorded scope. It never means a proprietary scanner was reproduced or all vulnerabilities were eliminated. External unknowns remain separate, visible gaps even after local review passes.

## SCOPE. Scope and evidence

Applies to: All repositories.

Method: Inventory files and execution paths. Save the exact included and excluded scope.

Sources: [R13](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)

- [ ] **SCOPE-01** [P1; C] Record commit, branch, staged edits, unstaged edits, and untracked files.
- [ ] **SCOPE-02** [P1; C] List languages, services, packages, generated files, submodules, and deployment targets.
- [ ] **SCOPE-03** [P1; C] Identify protected data, public entry points, roles, and trust boundaries.
- [ ] **SCOPE-04** [P1; C] Read project instructions and existing review configuration before choosing checks.
- [ ] **SCOPE-05** [P1; C] Inspect install, build, test, and scanner scripts before executing repository code.
- [ ] **SCOPE-06** [P1; C] Identify which languages and files the agent can inspect or test; record unsupported analysis.
- [ ] **SCOPE-07** [P1; C] Record inspected files, search scope, test commands, exclusions, timeouts, and incomplete work.
- [ ] **SCOPE-08** [P1; C] Check that exclusions do not hide application code, migrations, or agent configuration.
- [ ] **SCOPE-09** [P1; C] Keep full-repository and changed-code results separate.
- [ ] **SCOPE-10** [P1; C] Mark missing prerequisites or incomplete analysis as NOT_TESTED or BLOCKED.

## SECRET. Secrets and credential handling

Applies to: All repositories.

Method: Search relevant text and available Git history, then inspect each candidate without printing its value.

Sources: [R10](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) [T02](https://github.com/gitleaks/gitleaks)

- [ ] **SECRET-01** [P0; C] Search tracked files for credential candidates and inspect their use without exposing values.
- [ ] **SECRET-02** [P0; C] Inspect available Git history for credential candidates; record missing or shallow history.
- [ ] **SECRET-03** [P0; C] Inspect relevant untracked files and local build outputs for credential exposure.
- [ ] **SECRET-04** [P0; C] Keep server secrets out of browser bundles, mobile assets, and public configuration.
- [ ] **SECRET-05** [P1; C] Load secrets from approved stores; avoid hardcoded values and unsafe fallback credentials.
- [ ] **SECRET-06** [P1; C] Restrict credential permissions and separate development, test, and production identities.
- [ ] **SECRET-07** [P0; C] Identify exposed credentials and record revocation or rotation evidence; do not change remote credentials without authorization.
- [ ] **SECRET-08** [P1; C] Review ignored paths, examples, fixtures, and suppression comments that can hide credential exposure.
- [ ] **SECRET-09** [P1; C] Classify candidate credential permissions and validity as known or unknown from supplied evidence.
- [ ] **SECRET-10** [P1; C,T] Keep source maps, .env files, version-control directories, backups, and seed or debug endpoints out of production build and release artifacts.

## DEP. Dependencies and supply chain

Applies to: Repositories with external code.

Method: Read manifests, lockfiles, vendored code, and available local advisory or license material.

Sources: [V26](https://socket.dev/alerts) [V27](https://docs.socket.dev/docs/alert-types) [V28](https://docs.socket.dev/docs/what-to-do-with-socket-alerts) [T03](https://google.github.io/osv-scanner/usage/scan-source)

- [ ] **DEP-01** [P1; C] Inventory direct and transitive dependencies from every available manifest and lockfile.
- [ ] **DEP-02** [P1; C] Include development, build, test, and deployment dependencies in the local inventory and review.
- [ ] **DEP-03** [P0; C] Inspect available dependency code and local records for malicious behavior; preserve unresolved malware uncertainty.
- [ ] **DEP-04** [P1; C] Check generated package names and APIs against available source and project records; mark unavailable upstream verification.
- [ ] **DEP-05** [P1; C] Review install scripts, native code, network access, and unexplained concealed code.
- [ ] **DEP-06** [P1; C] Review registry, identity, version, and integrity declarations; record identity facts that need external verification.
- [ ] **DEP-07** [P1; C] Keep manifests and resolved lockfiles consistent.
- [ ] **DEP-08** [P1; C] Review available records for unsupported critical dependencies; do not guess current support status.
- [ ] **DEP-09** [P2; C] Compare available dependency licenses with project policy; record unknown or absent licenses.
- [ ] **DEP-10** [P1; C] Trace available dependency call paths and record unresolved paths or missing package source.

## AUTHN. Authentication and account recovery

Applies to: Applications with identities.

Method: Trace identity establishment and recovery. Test allowed and denied flows with local fixtures.

Sources: [R01](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

- [ ] **AUTHN-01** [P0; C,T] Require authentication on every protected entry point.
- [ ] **AUTHN-02** [P1; C] Use maintained authentication libraries or providers instead of placeholder login logic.
- [ ] **AUTHN-03** [P1; C,T] Store passwords with an approved password-hashing method.
- [ ] **AUTHN-04** [P1; T] Enforce multi-factor authentication where the account risk requires it.
- [ ] **AUTHN-05** [P1; T] Require appropriate reauthentication for sensitive account changes.
- [ ] **AUTHN-06** [P1; T] Prevent login and recovery responses from unnecessarily revealing account existence.
- [ ] **AUTHN-07** [P1; T] Reject expired, reused, or wrongly bound recovery tokens.
- [ ] **AUTHN-08** [P1; T] Test email changes, account linking, and disabled-account behavior.
- [ ] **AUTHN-09** [P1; C,T] Throttle or lock out repeated login, signup, one-time-code, and account-recovery attempts per account and per source.
- [ ] **AUTHN-10** [P0; C] Make no authentication or authorization bypass reachable in production builds through environment checks, headers, query flags, cookies, hardcoded identities, or magic tokens.

## AUTHZ. Authorization and tenant isolation

Applies to: Applications with protected resources.

Method: Build a role/action table. Trace each server-side check and test separate users and tenants.

Sources: [R02](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

- [ ] **AUTHZ-01** [P0; C,T] Deny access by default unless an explicit policy permits the action.
- [ ] **AUTHZ-02** [P0; T] Check ownership for reads, writes, deletes, and exports.
- [ ] **AUTHZ-03** [P0; T] Prevent one tenant from using another tenant identifier to access data.
- [ ] **AUTHZ-04** [P0; T] Prevent ordinary users from invoking administrator actions.
- [ ] **AUTHZ-05** [P0; C,T] Enforce permissions on the server, including background and internal routes.
- [ ] **AUTHZ-06** [P0; T] Reject client-supplied role or owner fields that attempt to grant privileges.
- [ ] **AUTHZ-07** [P1; T] Protect private file links and static resources with equivalent access checks.
- [ ] **AUTHZ-08** [P1; T] Fail safely when a permission lookup or policy service fails.

## SESSION. Sessions and token lifecycle

Applies to: Session or token-based applications.

Method: Trace token issuance, verification, expiry, revocation, and cookie configuration.

Sources: [R03](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) [R15](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

- [ ] **SESSION-01** [P0; T] Reject invalid signatures, wrong issuers, wrong audiences, and expired access tokens.
- [ ] **SESSION-02** [P1; C] Restrict token algorithms and use maintained verification libraries.
- [ ] **SESSION-03** [P1; T] Rotate session identifiers after login and privilege changes.
- [ ] **SESSION-04** [P1; T] Invalidate sessions as required after logout, password reset, or account disablement.
- [ ] **SESSION-05** [P1; T] Enforce idle and absolute session expiry appropriate to the application.
- [ ] **SESSION-06** [P1; C,R] Protect session cookies with appropriate Secure, HttpOnly, SameSite, and scope settings.
- [ ] **SESSION-07** [P1; C] Keep session credentials out of URLs and unnecessary logs.
- [ ] **SESSION-08** [P1; T] Test refresh-token rotation and replay controls where refresh tokens are used.

## INPUT. Input validation and data boundaries

Applies to: Any application that accepts external data.

Method: Trace external fields through parsing, validation, and business operations; test boundary values.

Sources: [R04](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

- [ ] **INPUT-01** [P1; C,T] Validate types, lengths, ranges, and required fields on the server.
- [ ] **INPUT-02** [P1; T] Reject unexpected writable fields and unsafe mass assignment.
- [ ] **INPUT-03** [P1; T] Validate nested objects, arrays, and structured payloads.
- [ ] **INPUT-04** [P1; C,T] Apply consistent parsing and normalization before security decisions.
- [ ] **INPUT-05** [P1; T] Test empty, null, duplicate, Unicode, and boundary inputs.
- [ ] **INPUT-06** [P1; C,T] Bound regular-expression work and other expensive validation.
- [ ] **INPUT-07** [P1; C] Separate validated domain values from raw request data.
- [ ] **INPUT-08** [P1; T] Reject conflicting or malformed representations consistently.

## INJECT. Query and command injection

Applies to: Code that invokes queries, interpreters, or processes.

Method: Trace untrusted values to query, shell, interpreter, and template operations across files.

Sources: [R05](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) [R22](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html)

- [ ] **INJECT-01** [P0; C] Use parameterized database queries instead of concatenated query text.
- [ ] **INJECT-02** [P0; C,T] Check raw ORM queries and dynamically constructed database operations.
- [ ] **INJECT-03** [P1; C] Allow only approved dynamic table, column, and ordering identifiers.
- [ ] **INJECT-04** [P0; C] Avoid passing untrusted input through a command shell.
- [ ] **INJECT-05** [P1; C,T] Validate command arguments and prevent option injection.
- [ ] **INJECT-06** [P1; C] Give query and process identities only the privileges they need.
- [ ] **INJECT-07** [P0; C] Review dynamic evaluation, template evaluation, and generated executable code.
- [ ] **INJECT-08** [P1; T] Test representative hostile inputs against applicable query and command paths.
- [ ] **INJECT-09** [P1; C,T] Trace LDAP and XPath query construction and test applicable injection boundaries locally.

## PARSE. Deserialization and parser safety

Applies to: Code that parses serialized or external formats.

Method: Inspect parser modes and object construction; use harmless malformed-input tests.

Sources: [R21](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html) [R28](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html)

- [ ] **PARSE-01** [P0; C] Do not deserialize untrusted data into arbitrary executable object types.
- [ ] **PARSE-02** [P1; C] Use safe parser modes and restrict allowed types where needed.
- [ ] **PARSE-03** [P1; C,T] Reject dangerous polymorphic type selection and gadget paths.
- [ ] **PARSE-04** [P1; T] Limit parser depth, object count, and input size.
- [ ] **PARSE-05** [P1; C] Keep parser libraries supported and patched.
- [ ] **PARSE-06** [P1; C,T] Treat signed payloads as untrusted until integrity and intended use are verified.
- [ ] **PARSE-07** [P0; C,T] Disable unnecessary XML external entities, external DTD retrieval, and dangerous parser expansion.
- [ ] **PARSE-08** [P1; T] Test controlled entity expansion and parser resource limits where XML is accepted.

## BROWSER. Browser rendering and web request protection

Applies to: Web frontends.

Method: Trace unsafe render and state-changing request paths. Test the local application where available.

Sources: [R06](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) [R19](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) [R18](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

- [ ] **BROWSER-01** [P0; C] Use safe rendering and context-appropriate output encoding.
- [ ] **BROWSER-02** [P1; C,T] Review raw HTML, DOM write operations, and unsafe framework escape hatches.
- [ ] **BROWSER-03** [P1; T] Sanitize user-authored rich content with a maintained policy.
- [ ] **BROWSER-04** [P1; T] Reject dangerous URL schemes in links, redirects, and embedded content.
- [ ] **BROWSER-05** [P1; T] Protect state-changing cookie-authenticated requests against CSRF.
- [ ] **BROWSER-06** [P1; R] Verify effective CSP, frame protection, and content-type protection headers.
- [ ] **BROWSER-07** [P1; T] Check cross-window messages for expected origins and message structure.
- [ ] **BROWSER-08** [P1; R] Confirm browser behavior after CDN or reverse-proxy header changes.
- [ ] **BROWSER-09** [P1; T] Test cache keys and cache response handling for cross-user contamination or poisoning on a local target.
- [ ] **BROWSER-10** [P1; C,T] Restrict redirect and return targets (next, returnUrl, redirect_to, callback) to allowlisted hosts or same-site relative paths.

## SSRF. Outbound requests and network boundaries

Applies to: URL fetching, webhooks, imports, or proxy functions.

Method: Trace URL construction, resolution, redirects, headers, and destination policy with controlled local fixtures.

Sources: [R07](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

- [ ] **SSRF-01** [P0; C,T] Prevent user-controlled requests from reaching protected internal services.
- [ ] **SSRF-02** [P1; C,T] Restrict allowed schemes, hosts, ports, and destinations.
- [ ] **SSRF-03** [P1; T] Revalidate redirect destinations before following them.
- [ ] **SSRF-04** [P1; T] Check DNS resolution and alternate address representations against the policy.
- [ ] **SSRF-05** [P1; C,T] Prevent untrusted requests from accessing cloud metadata endpoints.
- [ ] **SSRF-06** [P1; C] Restrict outbound network access where application risk requires it.
- [ ] **SSRF-07** [P1; T] Bound fetch size and duration.
- [ ] **SSRF-08** [P1; C,T] Avoid forwarding privileged headers or credentials to untrusted destinations.

## FILES. Files, paths, and uploads

Applies to: Applications that read, write, or accept files.

Method: Trace filename-to-path handling, storage, extraction, and download permissions; use temporary test files.

Sources: [R08](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

- [ ] **FILES-01** [P0; C,T] Resolve paths within an approved base directory and reject escape attempts.
- [ ] **FILES-02** [P1; T] Check symbolic-link and archive-extraction boundary cases.
- [ ] **FILES-03** [P1; T] Allow only required file types and verify file content.
- [ ] **FILES-04** [P1; C] Generate safe storage names instead of trusting supplied filenames.
- [ ] **FILES-05** [P1; T] Limit upload size, expanded archive size, and download volume.
- [ ] **FILES-06** [P0; C,T] Prevent uploaded content from executing as application code.
- [ ] **FILES-07** [P1; T] Require authorization for private uploads and downloads.
- [ ] **FILES-08** [P2; C,T] Use content or malware inspection where the upload threat requires it.

## CRYPTO. Cryptography and transport

Applies to: Applications with credentials, protected data, or networking.

Method: Inspect algorithm, randomness, key, and certificate use. Inspect an available local endpoint separately.

Sources: [R09](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)

- [ ] **CRYPTO-01** [P1; C] Use maintained cryptographic libraries and approved algorithms.
- [ ] **CRYPTO-02** [P1; C] Remove obsolete hashes or encryption from security-sensitive uses.
- [ ] **CRYPTO-03** [P1; C] Use cryptographically secure randomness for security tokens and keys.
- [ ] **CRYPTO-04** [P1; C] Use authenticated encryption where encrypted data needs integrity protection.
- [ ] **CRYPTO-05** [P1; C] Keep encryption keys separate from ciphertext and source code.
- [ ] **CRYPTO-06** [P1; C,T] Validate certificates; reject disabled certificate-verification shortcuts.
- [ ] **CRYPTO-07** [P1; R] Verify actual deployed protocol, cipher, and certificate configuration.
- [ ] **CRYPTO-08** [P1; C] Document key lifecycle, rotation, and recovery requirements.
- [ ] **CRYPTO-09** [P1; C] Compare secrets, tokens, signatures, and API keys with constant-time functions.

## DATA. Database and sensitive data handling

Applies to: Applications that store or process protected data.

Method: Trace sensitive fields, database roles, migrations, and bypass paths; test local policy fixtures.

Sources: [R16](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) [R23](https://supabase.com/docs/guides/database/postgres/row-level-security)

- [ ] **DATA-01** [P0; T] Test database row policies with anonymous users and users from separate tenants.
- [ ] **DATA-02** [P0; C] Keep service-role or equivalent bypass credentials out of client applications.
- [ ] **DATA-03** [P1; C,T] Review views, functions, and privileged server paths that can bypass row policies.
- [ ] **DATA-04** [P1; C] Limit database network exposure and account privileges.
- [ ] **DATA-05** [P1; T] Return only fields authorized for the caller.
- [ ] **DATA-06** [P1; C] Separate production data from development and test environments.
- [ ] **DATA-07** [P1; C,T] Protect database connections and sensitive stored data as required.
- [ ] **DATA-08** [P1; C,T] Verify that schema changes preserve grants and access policies.
- [ ] **DATA-09** [P1; C,T] Review storage bucket and object access policies, including privileged alternate access paths.

## NOSQL. Non-SQL database query safety

Applies to: Applications that use NoSQL databases.

Method: Trace query structure and operator selection; test hostile input without accessing production data.

Sources: [R29](https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html)

- [ ] **NOSQL-01** [P0; C,T] Prevent untrusted values from becoming database operators or executable query expressions.
- [ ] **NOSQL-02** [P1; C] Use supported query APIs and restrict dynamic query structure.
- [ ] **NOSQL-03** [P1; T] Reject unexpected nested filters, object types, and operator keys.
- [ ] **NOSQL-04** [P1; C] Disable unnecessary server-side scripting and privileged query capabilities.

## PRIVACY. Data minimization, retention, and deletion

Applies to: Applications that process personal or customer data.

Method: Map collection, sharing, retention, deletion, and exports. Verify with isolated local data.

Sources: [R30](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)

- [ ] **PRIVACY-01** [P1; C] Collect and return only the sensitive data required for the stated purpose.
- [ ] **PRIVACY-02** [P1; C] Identify third-party transfers, analytics, and AI data destinations.
- [ ] **PRIVACY-03** [P1; C,T] Restrict sensitive data in caches, exports, and diagnostic artifacts.
- [ ] **PRIVACY-04** [P1; C] Document retention and deletion behavior for primary and downstream stores.
- [ ] **PRIVACY-05** [P1; T] Test deletion, account closure, and authorized export behavior.
- [ ] **PRIVACY-06** [P1; H] Record privacy requirements that need a human policy decision.

## RECOVERY. Data integrity, migrations, and recovery

Applies to: Applications with persistent state.

Method: Review migrations and rehearse restore only against isolated local copies. Record unavailable infrastructure.

Sources: [R31](https://sre.google/sre-book/data-integrity/)

- [ ] **RECOVERY-01** [P1; T] Rehearse schema migrations against representative isolated data.
- [ ] **RECOVERY-02** [P0; C,T] Check destructive operations and partial failures for unintended data loss.
- [ ] **RECOVERY-03** [P1; T] Verify constraints, transactions, and integrity after migration.
- [ ] **RECOVERY-04** [P1; C] Protect backups with appropriate access controls and retention.
- [ ] **RECOVERY-05** [P1; T] Restore a backup and verify usable data, not only successful backup creation.
- [ ] **RECOVERY-06** [P1; T] Test rollback or forward-recovery steps appropriate to the change.
- [ ] **RECOVERY-07** [P1; H] Assign recovery ownership and required recovery objectives.
- [ ] **RECOVERY-08** [P1; C] Record recovery functions that require infrastructure access beyond the repository.

## API. API contracts and integration behavior

Applies to: HTTP, GraphQL, RPC, events, or external integrations.

Method: Compare source with local contracts and callers. Test invalid inputs, replay, and error handling.

Sources: [R15](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) [V14](https://docs.coderabbit.ai/tools/list)

- [ ] **API-01** [P1; T] Enforce supported methods, content types, and request-size limits.
- [ ] **API-02** [P1; C,T] Keep implemented endpoints consistent with published contracts.
- [ ] **API-03** [P1; T] Identify breaking request, response, and event-schema changes.
- [ ] **API-04** [P1; T] Verify webhook authenticity and reject invalid or replayed events.
- [ ] **API-05** [P1; T] Restrict CORS to the intended origins and credential behavior.
- [ ] **API-06** [P1; T] Limit GraphQL depth, complexity, and costly queries where applicable.
- [ ] **API-07** [P1; T] Apply authorization to nested resources and alternate API entry points.
- [ ] **API-08** [P1; T] Handle upstream errors and invalid responses without granting access or corrupting data.
- [ ] **API-09** [P1; C,T] Apply per-identity or per-source rate limits to public, unauthenticated, and costly endpoints.

## LOGIC. Business rules and functional correctness

Applies to: All applications.

Method: Write explicit invariants from requirements. Challenge boundaries and invalid workflow transitions.

Sources: [R12](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html) [R24](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

- [ ] **LOGIC-01** [P1; C,T] Trace each changed behavior to an actual requirement.
- [ ] **LOGIC-02** [P0; T] Derive prices, balances, permissions, and entitlements from trusted server state.
- [ ] **LOGIC-03** [P1; T] Enforce valid workflow order and reject skipped approval or payment steps.
- [ ] **LOGIC-04** [P1; T] Prevent repeated one-time actions from granting duplicate benefits.
- [ ] **LOGIC-05** [P1; T] Test null, empty, boundary, and invalid-state behavior.
- [ ] **LOGIC-06** [P1; T] Check numeric precision, currency rounding, units, time zones, and date boundaries.
- [ ] **LOGIC-07** [P1; C] Remove placeholder success responses and unfinished production branches.
- [ ] **LOGIC-08** [P1; T] Check that failures do not silently appear as successful operations.

## CONCUR. Concurrency and resource lifecycle

Applies to: Concurrent, asynchronous, or stateful code.

Method: Trace interleavings, locks, transactions, cancellation, and cleanup. Run bounded local stress cases.

Sources: [V23](https://docs.deepsource.com/docs/product/full-codebase-review) [R12](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html) [R24](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

- [ ] **CONCUR-01** [P1; C,T] Protect shared state against races and lost updates.
- [ ] **CONCUR-02** [P1; T] Use atomic operations or transactions for sensitive state changes.
- [ ] **CONCUR-03** [P1; T] Verify safe cancellation and timeout cleanup.
- [ ] **CONCUR-04** [P1; C,T] Close files, sockets, database sessions, and subscriptions on every path.
- [ ] **CONCUR-05** [P1; C,T] Await asynchronous work and handle rejected tasks.
- [ ] **CONCUR-06** [P1; T] Bound background tasks and prevent orphaned work.
- [ ] **CONCUR-07** [P1; C,T] Check lock ordering and potential deadlocks where locks are used.
- [ ] **CONCUR-08** [P1; T] Test duplicate delivery and retry behavior for external side effects.

## ERROR. Errors, logs, and diagnostic data

Applies to: All production applications.

Method: Trace error and log paths; inspect redacted local output for leaks and false success.

Sources: [R11](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

- [ ] **ERROR-01** [P1; T] Return safe errors without stack traces or internal credentials.
- [ ] **ERROR-02** [P1; C,T] Exclude passwords, tokens, and unnecessary personal data from logs.
- [ ] **ERROR-03** [P1; C,T] Prevent untrusted log fields from forging log records.
- [ ] **ERROR-04** [P1; C] Record important authentication, authorization, and security events.
- [ ] **ERROR-05** [P1; T] Keep useful correlation identifiers without exposing protected data.
- [ ] **ERROR-06** [P1; T] Handle logging failures without bypassing security controls.
- [ ] **ERROR-07** [P1; C] Restrict access to logs and define appropriate retention.
- [ ] **ERROR-08** [P1; C,T] Ensure debug and verbose diagnostic modes are disabled in production settings.

## RESILIENCE. Timeouts, retries, and overload

Applies to: Applications with network or background processing.

Method: Use controlled timeouts and failures; check retry limits, queues, and cleanup.

Sources: [R25](https://sre.google/sre-book/handling-overload/)

- [ ] **RESILIENCE-01** [P1; C,T] Set explicit timeouts for network calls and external work.
- [ ] **RESILIENCE-02** [P1; C,T] Bound retries and use appropriate backoff and jitter.
- [ ] **RESILIENCE-03** [P1; T] Prevent retries at multiple layers from amplifying load.
- [ ] **RESILIENCE-04** [P1; T] Degrade safely when an upstream service is unavailable.
- [ ] **RESILIENCE-05** [P1; C,T] Bound queues, worker counts, and connection pools.
- [ ] **RESILIENCE-06** [P1; T] Apply backpressure instead of allowing unbounded work.
- [ ] **RESILIENCE-07** [P1; T] Test resource exhaustion with safe limits and isolated test data.
- [ ] **RESILIENCE-08** [P1; T] Keep recovery behavior consistent with data-integrity requirements.

## PERF. Performance and cost

Applies to: Applications with user-facing or resource budgets.

Method: Inspect algorithmic work and measure representative local behavior with existing runtime facilities.

Sources: [V23](https://docs.deepsource.com/docs/product/full-codebase-review) [R25](https://sre.google/sre-book/handling-overload/)

- [ ] **PERF-01** [P2; C,T] Check expensive loops and avoid accidental quadratic work.
- [ ] **PERF-02** [P2; T] Detect unnecessary repeated database or network calls.
- [ ] **PERF-03** [P2; C,T] Bound pagination, batch sizes, and response sizes.
- [ ] **PERF-04** [P2; C,T] Review unnecessary allocations and retained objects.
- [ ] **PERF-05** [P1; T] Keep caches bounded and isolate cached data by user and tenant.
- [ ] **PERF-06** [P2; T] Compare important latency and memory behavior with the baseline.
- [ ] **PERF-07** [P1; T] Limit costly AI, email, SMS, and export operations per identity.
- [ ] **PERF-08** [P2; C] Avoid claiming a performance improvement without measurement.

## TYPES. Types, language correctness, and lint

Applies to: All supported language projects.

Method: Inspect type boundaries, nulls, control flow, and suppressions. Use only already available project/compiler checks.

Sources: [T08](https://docs.astral.sh/ruff/rules/) [T10](https://eslint.org/docs/latest/rules/) [T11](https://www.typescriptlang.org/tsconfig/strict.html)

- [ ] **TYPES-01** [P1; C] Run an already available project compiler or type checker; otherwise record the missing check.
- [ ] **TYPES-02** [P1; C] Check weakened type settings and unexplained dynamic-type escape hatches.
- [ ] **TYPES-03** [P1; C] Review null handling, unsafe casts, and missing return paths.
- [ ] **TYPES-04** [P1; C] Inspect language and framework correctness patterns; do not call this a completed linter run.
- [ ] **TYPES-05** [P1; C] Inspect unused values, unreachable branches, and accidental shadowing in the reviewed scope.
- [ ] **TYPES-06** [P1; C] Review unsafe assertion or type-suppression comments added by generated code.
- [ ] **TYPES-07** [P2; C] Inspect formatting against the existing style without adding a formatter or silently rewriting files.
- [ ] **TYPES-08** [P1; C] Confirm parser, runtime, and language-version compatibility.

## MEMORY. Native memory and undefined behavior

Applies to: C/C++, native extensions, FFI, or unsafe language code.

Method: Trace bounds, ownership, lifetimes, and FFI contracts; run available ordinary tests and report missing instrumentation.

Sources: [R32](https://clang.llvm.org/docs/AddressSanitizer.html) [R33](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)

- [ ] **MEMORY-01** [P0; C,T] Check buffer bounds, pointer arithmetic, and unchecked memory copies.
- [ ] **MEMORY-02** [P0; C,T] Check use-after-free, double-free, and dangling references.
- [ ] **MEMORY-03** [P1; C,T] Check signed overflow, shifts, alignment, and other undefined behavior.
- [ ] **MEMORY-04** [P1; C,T] Verify ownership and lifetime across foreign-function interfaces.
- [ ] **MEMORY-05** [P1; C] Record whether available local tests include memory or undefined-behavior instrumentation; do not claim sanitizer coverage if absent.
- [ ] **MEMORY-06** [P1; C] Record memory-review and test coverage limits; source inspection does not prove memory safety.

## MAINT. Maintainability and architecture

Applies to: All applications.

Method: Review module design, names, duplication, complexity, interfaces, and documentation against project needs.

Sources: [R24](https://google.github.io/eng-practices/review/reviewer/looking-for.html) [V07](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-quality-gates/introduction-to-quality-gates) [V19](https://www.jetbrains.com/help/qodana/code-inspections.html) [V16](https://docs.qodo.ai/core-concepts/qodo-platform-core-capabilities)

- [ ] **MAINT-01** [P2; C] Keep functions and modules understandable and focused.
- [ ] **MAINT-02** [P2; C] Review complex branching and deeply nested control flow.
- [ ] **MAINT-03** [P2; C] Remove accidental duplication without forcing unrelated code into one abstraction.
- [ ] **MAINT-04** [P2; C] Preserve clear module boundaries and dependency direction.
- [ ] **MAINT-05** [P2; C] Avoid unnecessary abstractions, features, and framework layers.
- [ ] **MAINT-06** [P2; C] Use names that state purpose and comments that explain important reasons.
- [ ] **MAINT-07** [P1; C] Check cross-module and cross-service effects of changed interfaces.
- [ ] **MAINT-08** [P2; C] Keep behavior, configuration, and documentation consistent.

## TEST. Test quality and regression evidence

Applies to: All applications.

Method: Inspect assertions and fixtures; run available tests and add focused cases with existing facilities.

Sources: [R26](https://hypothesis.readthedocs.io/en/latest/) [T13](https://docs.pytest.org/en/stable/how-to/usage.html) [T14](https://playwright.dev/docs/test-cli) [V07](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-quality-gates/introduction-to-quality-gates)

- [ ] **TEST-01** [P1; T] Run applicable unit, integration, and end-to-end tests.
- [ ] **TEST-02** [P1; C,T] Test observable requirements instead of copying implementation details.
- [ ] **TEST-03** [P1; C] Reject tests that always pass or only assert that mocked code was called.
- [ ] **TEST-04** [P1; T] Test negative permissions and failure paths, not only successful flows.
- [ ] **TEST-05** [P1; T] Verify important integrations with realistic contracts and isolated data.
- [ ] **TEST-06** [P2; T] Generate bounded boundary and invariant cases with existing tests or standard-library facilities.
- [ ] **TEST-07** [P1; C,T] Review skipped, expected-failure, and flaky tests; retries alone are not a fix.
- [ ] **TEST-08** [P1; C] Map important branches to actual assertions; record missing numeric coverage rather than inventing percentages.
- [ ] **TEST-09** [P1; T] Save a regression case for each confirmed material defect.
- [ ] **TEST-10** [P1; T] Confirm test collection and execution completed; zero collected tests is not a pass.

## UI. Accessibility and user-visible behavior

Applies to: Applications with a user interface.

Method: Inspect markup and interaction code. Exercise local UI only with an already available browser surface.

Sources: [R27](https://www.w3.org/WAI/WCAG22/quickref/) [T15](https://www.deque.com/axe/core-documentation/) [T14](https://playwright.dev/docs/test-cli)

- [ ] **UI-01** [P1; R] Test keyboard operation, visible focus, and focus order.
- [ ] **UI-02** [P1; R] Check accessible labels, semantic controls, and important screen-reader announcements.
- [ ] **UI-03** [P2; R] Check contrast, zoom, reflow, and small-screen behavior.
- [ ] **UI-04** [P1; R] Test loading, empty, error, and successful states of important flows.
- [ ] **UI-05** [P1; R] Make validation and recovery errors understandable and actionable.
- [ ] **UI-06** [P2; R] Check image alternatives and motion controls where applicable.
- [ ] **UI-07** [P1; C] Inspect available accessibility evidence and exercise feasible local behavior; do not claim an automated axe scan.
- [ ] **UI-08** [P2; H] Record manual accessibility limits; automated checks do not prove full conformance.

## IAC. Infrastructure and deployment definitions

Applies to: Repositories with IaC or deployment files.

Method: Read deployment definitions and resolved local values; compare supplied environment records if available.

Sources: [R20](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html) [T05](https://www.checkov.io/2.Basics/CLI%20Command%20Reference.html)

- [ ] **IAC-01** [P1; C] Inspect supported infrastructure and deployment definitions for unsafe access, permissions, and defaults.
- [ ] **IAC-02** [P0; C] Reject unintended public access to databases and sensitive storage.
- [ ] **IAC-03** [P1; C] Use least-privilege roles, network rules, and service identities.
- [ ] **IAC-04** [P1; C] Remove default credentials and unsafe production configuration.
- [ ] **IAC-05** [P1; C] Protect state files, plan files, and deployment secrets.
- [ ] **IAC-06** [P1; C] Review environment-specific overrides and inherited configuration.
- [ ] **IAC-07** [P1; E] Compare deployment definitions with user-provided deployed-setting evidence; otherwise mark this check BLOCKED.
- [ ] **IAC-08** [P1; C] Record provider and framework coverage gaps and approved exceptions.

## CONTAINER. Container and operating-system boundaries

Applies to: Applications packaged as containers.

Method: Inspect build definitions and any available local image inventory; do not install or pull analysis tools.

Sources: [R17](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)

- [ ] **CONTAINER-01** [P1; C] Inspect available release-image metadata and package inventories; record missing vulnerability intelligence.
- [ ] **CONTAINER-02** [P1; C] Record base-image identity and available support evidence; mark unavailable current lifecycle verification.
- [ ] **CONTAINER-03** [P1; C] Run with the least operating-system privileges required.
- [ ] **CONTAINER-04** [P0; C] Avoid privileged containers and exposed container-control sockets.
- [ ] **CONTAINER-05** [P1; C] Remove credentials and build-only secrets from final image layers.
- [ ] **CONTAINER-06** [P1; C] Limit filesystem writes, capabilities, and mounted host resources.
- [ ] **CONTAINER-07** [P1; C] Set appropriate memory, CPU, and process limits.
- [ ] **CONTAINER-08** [P1; C] Review unnecessary packages, ports, and executable tools in production images.
- [ ] **CONTAINER-09** [P1; C] Inspect available image layers or inventories for dependency malware, secrets, and license risks.
- [ ] **CONTAINER-10** [P1; C] Review available VM package/runtime inventories and note absent OS-level evidence.

## PIPE. Build pipelines and repository controls

Applies to: Repositories with automated builds or deployments.

Method: Trace workflow triggers, permissions, inputs, scripts, artifacts, and trust boundaries.

Sources: [R13](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) [V14](https://docs.coderabbit.ai/tools/list)

- [ ] **PIPE-01** [P0; C] Prevent untrusted pull requests from accessing production secrets.
- [ ] **PIPE-02** [P1; C] Restrict workflow tokens, runners, and deployment identities.
- [ ] **PIPE-03** [P1; C] Review third-party actions, plugins, hooks, and build extensions before execution.
- [ ] **PIPE-04** [P1; C] Pin critical external build inputs and verify their identity.
- [ ] **PIPE-05** [P1; C] Treat changes to tests, scanners, and quality gates as security-relevant changes.
- [ ] **PIPE-06** [P1; C] Check shell quoting and untrusted interpolation in pipeline commands.
- [ ] **PIPE-07** [P1; C] Separate build artifacts and caches across trust boundaries.
- [ ] **PIPE-08** [P1; E] Inspect supplied review/merge settings; if repository-service evidence is absent, mark this check BLOCKED.
- [ ] **PIPE-09** [P1; E] Inspect supplied source-control MFA, default access, and required review policies.

## AI. AI features and coding-agent configuration

Applies to: LLM features or agent-controlled development.

Method: Trace prompt/data boundaries and every tool execution gate. Use harmless local tool substitutes.

Sources: [R14](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) [V17](https://docs.qodo.ai/agentic-toolbox/agentic-toolbox-overview)

- [ ] **AI-01** [P0; C,T] Enforce tool permissions outside the model.
- [ ] **AI-02** [P1; T] Test hostile instructions in retrieved files, web content, and tool results.
- [ ] **AI-03** [P0; C,T] Keep one user's documents, memory, and tool actions isolated from other users.
- [ ] **AI-04** [P1; C] Give AI tools only the data and operations they need.
- [ ] **AI-05** [P1; C,T] Validate model output before HTML rendering, queries, commands, or tool execution.
- [ ] **AI-06** [P1; H] Require action-specific approval for sensitive or irreversible agent actions.
- [ ] **AI-07** [P1; C] Review agent instructions, hooks, MCP servers, and installed skills for unexpected behavior.
- [ ] **AI-08** [P1; C,T] Keep secrets and unnecessary customer data out of prompts and telemetry.
- [ ] **AI-09** [P1; T] Bound AI request cost, tool loops, and repeated attempts.
- [ ] **AI-10** [P1; C] Treat generated code and AI review findings as unverified until evidence supports them.
- [ ] **AI-11** [P1; C,T] Test memory poisoning, retrieval abuse, and tool-argument manipulation using harmless local fixtures.

## GEN. AI-generated code hazards

Applies to: Code written or modified by AI coding agents.

Method: Compare generated code with installed dependency source, project configuration, and earlier versions; look for weakened safeguards, fabricated interfaces, weakened tests, and duplicated helpers.

Sources: [R42](https://cwe.mitre.org/data/definitions/1188.html) [R43](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/) [R44](https://arxiv.org/abs/2406.10279) [R24](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

- [ ] **GEN-01** [P0; C] Do not disable, comment out, wildcard, or downgrade security controls to make code work (for example CORS * with credentials, TLS verification off, CSRF or nonce checks skipped, row-level security disabled, security lint rules suppressed).
- [ ] **GEN-02** [P1; C] Confirm that every imported module, called API, configuration key, and environment variable the code relies on exists in installed dependency source or project configuration.
- [ ] **GEN-03** [P1; C,T] Ensure test changes do not weaken assertions, delete negative cases, widen snapshots, or skip tests to make a change pass.
- [ ] **GEN-04** [P2; C] Consolidate duplicate implementations of one concern (authentication helper, database client, validator, sanitizer), or confirm every copy enforces the same checks.
- [ ] **GEN-05** [P1; C] Avoid deprecated or insecure library and platform APIs where a maintained replacement exists, and record the version facts used.

## RELEASE. Release decision and remaining risk

Applies to: All releases.

Method: Check the exact version, evidence ledger, unresolved findings, and remaining human decisions.

Sources: [R13](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html) [R24](https://google.github.io/eng-practices/review/reviewer/looking-for.html)

- [ ] **RELEASE-01** [P1; T] Build the intended release artifact with the recorded toolchain.
- [ ] **RELEASE-02** [P1; C] Confirm that the reviewed source corresponds to the selected artifact.
- [ ] **RELEASE-03** [P0; C] Leave confirmed severe security or data-loss defects as unresolved blockers until fixed.
- [ ] **RELEASE-04** [P1; C] Record every failed, blocked, skipped, and not-applicable check with a reason.
- [ ] **RELEASE-05** [P1; T] Retest changed behavior and affected security boundaries after fixes.
- [ ] **RELEASE-06** [P1; H] Assign an owner and expiry to any accepted risk.
- [ ] **RELEASE-07** [P1; H] Record required deployed-system or specialist evidence that cannot be established in the local review.
- [ ] **RELEASE-08** [P1; C] Report no known unresolved findings within tested scope, never guaranteed absence of vulnerabilities.

## INTEL. Current intelligence and external facts

Applies to: External facts cannot be inferred from source alone.

Method: Inspect local definitions and any supplied authoritative records; do not query an external assessment service.

Sources: [AK-A06](https://help.aikido.dev/code-scanning/scanning-practices/support-for-dependency-scanning-by-language) [AK-A08](https://help.aikido.dev/code-scanning/scanning-practices/malware-detection-in-open-source-dependencies) [AK-A09](https://www.aikido.dev/code/secrets-detection) [AK-A10](https://help.aikido.dev/code-scanning/scanning-practices/live-secret-detection) [AK-A29](https://help.aikido.dev/container-image-scanning/configuration/detecting-outdated-runtimes-using-aikido)

- [ ] **INTEL-01** [P1; E] Verify current dependency CVEs against dated, complete, supplied advisory evidence.
- [ ] **INTEL-02** [P1; E] Verify whether package malware intelligence covers the resolved dependency versions.
- [ ] **INTEL-03** [P1; E] Verify supported credential activity and permissions from supplied provider records.
- [ ] **INTEL-04** [P1; E] Verify runtime and framework end-of-life status from supplied authoritative lifecycle records.
- [ ] **INTEL-05** [P1; C,E] Review loaded frontend library versions against supplied current advisories.

External evidence is optional input, not a dependency to install or a service to call. If absent, retain the gap. Do not require purchase of a vendor product.

## SURFACE. External attack surface and runtime state

Applies to: Applications with deployed domains or services.

Method: Inspect local definitions and any supplied authoritative records; do not query an external assessment service.

Sources: [AK-A18](https://help.aikido.dev/dast-surface-monitoring/front-end-scanning/scan-front-end-app-domains-with-aikido) [AK-A23](https://help.aikido.dev/pentests/coverage-and-findings/what-issues-can-aikido-pentest-find) [AK-A24](https://help.aikido.dev/dast-surface-monitoring/attack-surface-scanning) [AK-A27](https://help.aikido.dev/cloud-scanning/connect-your-cloud/connect-supabase-organization) [AK-A31](https://help.aikido.dev/zen-firewall/getting-started-with-zen-firewall)

- [ ] **SURFACE-01** [P1; C] Inventory domains, subdomains, addresses, and services from local configuration and supplied asset records.
- [ ] **SURFACE-02** [P1; E] Verify actual public reachability and exposed database, management, and file-sharing ports from supplied evidence.
- [ ] **SURFACE-03** [P1; E] Review dangling DNS and possible subdomain takeover from supplied DNS and service-ownership evidence.
- [ ] **SURFACE-04** [P1; E] Review SPF, DKIM, DMARC, and zone-transfer exposure from supplied DNS evidence.
- [ ] **SURFACE-05** [P1; E] Verify deployed TLS, certificates, HSTS, headers, and expiry from supplied endpoint evidence.
- [ ] **SURFACE-06** [P1; E] Review leaked-login and identity-exposure findings from supplied records.
- [ ] **SURFACE-07** [P1; E] Verify deployed Supabase anonymous read/write access and sensitive-field exposure from supplied safe test evidence.
- [ ] **SURFACE-08** [P1; E] Verify actual cluster configuration, image scope, excluded namespaces, and sensor state from supplied records.
- [ ] **SURFACE-09** [P1; T] Verify effective runtime blocking, rate limits, and outbound policy from local tests or supplied runtime evidence.
- [ ] **SURFACE-10** [P1; C] Record which deployed authentication, business-logic, and exploit paths remain untested.

External evidence is optional input, not a dependency to install or a service to call. If absent, retain the gap. Do not require purchase of a vendor product.
