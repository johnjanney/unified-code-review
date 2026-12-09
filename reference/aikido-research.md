# Aikido security checklist for vibe-coded applications

Research date: **17 November 2026** (America/Chicago).  
Format: Markdown task list.  
Scope: Source code, dependencies, development controls, deployed applications, and related infrastructure.

## Read this first

**This is a comprehensive checklist of documented capabilities and added review tasks. It is not a complete export of Aikido's active rules.** Aikido directs readers to rule lists in its application. The public documentation does not give a complete, versioned rule list for every scanner. The linked application pages returned no readable rule content in this review. Their full contents and access requirements could not be verified. [Aikido security checks][A01] [SAST and IaC support][A02]

**Confirmed** means that an official Aikido document describes the capability. It does not mean that an independent test proved its accuracy, that every plan includes it, or that it is active in your account. **Recommended extra** means an added review task. Aikido can overlap with these tasks, but this report does not claim complete automatic detection. **Inference** identifies a conclusion from the evidence.

Aikido's vibe-coding article gives general security advice. Current setup and coverage documents give more precise product limits. Use the current documents when their descriptions differ. [Aikido vibe-coding checklist][A03]

Inference: The practical task is to select and configure the applicable Aikido products. Do not treat the word “vibe-coded” as proof that one scanner covers the whole application. Aikido documents separate tools for known code patterns, change review, deeper source review, domain checks, and live penetration tests. [Product selection guide][A04]

No application, repository, Aikido account, or live scan result was supplied for this report. This document reports product research. It does not report that your application passed a security test.

## How to use the checklist

1. Select the sections that apply to your application.
2. Record the product, repository commit or deployed version, scan date, and report link.
3. Select a task box only after you save evidence that the task is complete.
4. For an item that does not apply, record “N/A” and a reason.
5. Track findings separately from tasks. A completed scan can still have unresolved findings.

Suggested record:

| Item | Result: pass / fail / N/A / not tested | Evidence link | Owner | Due date |
| --- | --- | --- | --- | --- |
| Example: B05 | Not tested | Add report or test result | Assign owner | Set date |

The task IDs below are this report's IDs. They are **not Aikido rule IDs**. Setup and evidence tasks are report recommendations, even when they support a confirmed scanner capability.

## A. Confirmed repository and development capabilities

### A1. Static application security testing (SAST)

Confirmed: SAST checks known dangerous code patterns. It does not find every logic or authorization error. [SAST and IaC support][A02]

- [ ] A01 — Enable SAST for each applicable repository.
- [ ] A02 — Review detected unsafe input flows, including input that reaches database queries.
- [ ] A03 — Review injection and unsafe deserialization findings in the IDE or platform. [IDE code scanning][A05]
- [ ] A04 — Confirm the language and analysis depth in the current support table.
- [ ] A05 — Review the active SAST rules in the application before claiming coverage for a specific weakness.

The current table distinguishes cross-file analysis from within-file analysis. Check your language and framework before you rely on a specific rule. [SAST and IaC support][A02]

### A2. Software composition analysis (SCA) and licenses

Confirmed: Aikido checks supported dependency files for known vulnerabilities and license risks. Its table covers multiple ecosystems and searches the repository root and subfolders. [Dependency support][A06]

- [ ] A06 — Scan dependency files in every application and package folder.
- [ ] A07 — Review known dependency vulnerability findings.
- [ ] A08 — Review license risk findings against your approved license policy.
- [ ] A09 — Confirm that Aikido recognizes the dependency file formats used by your build.
- [ ] A10 — Keep scheduled scans active to detect newly disclosed vulnerabilities in unchanged dependencies.
- [ ] A11 — Decide whether to enable development-dependency CVE reporting.
- [ ] A12 — If you enable it, confirm support and rescan the repository.

For common vibe-coding stacks, documented files include npm, Yarn, pnpm, Bun, and Deno lockfiles, plus Python requirements and lockfiles. Other documented ecosystems include PHP, Java, Swift, Go, .NET, Ruby, Rust, Kotlin, Dart, Elixir, C/C++, Scala, Clojure, and limited Unity UPM support. [Dependency support][A06]

Important default: Development-dependency CVEs are **not reported by default**. The setup document lists JavaScript, Java, and Python support and says to contact Aikido to enable the feature. It separately states that malware scanning includes development dependencies. This does not remove plan limits on malware features. [Development dependencies][A07] [Malware detection][A08]

### A3. Exposed secrets

Confirmed: Aikido detects exposed credentials. Full Git history scanning is an available scope; the product page says current code is the default. Live Secret Detection checks supported secrets for activity and permissions. Provider checks differ. [Secrets detection][A09] [Live Secret Detection][A10]

- [ ] A13 — Scan for exposed API keys, passwords, and tokens.
- [ ] A14 — Confirm whether the scan includes current code or full Git history.
- [ ] A15 — Review active-secret findings first.
- [ ] A16 — Review reported read-only, write, and delete permissions.
- [ ] A17 — Review secrets whose validity cannot be confirmed.
- [ ] A18 — Review excluded examples, test data, and ignored findings before accepting a clean result.

Live checks can send a detected secret to a provider endpoint to test it. A result that cannot be verified is not proof that the secret is safe. [Live Secret Detection][A10]

### A4. Dependency malware and installation protection

Confirmed: Aikido documents detection of malicious dependencies and container packages. Examples include concealed code, data theft, unwanted installation commands, and miners. The document places automatic repository and container malware detection on Pro and higher plans. Safe Chain adds a separate check during package installation. [Malware detection][A08]

- [ ] A19 — Confirm that your plan and package ecosystem support malware detection.
- [ ] A20 — Review malicious-package findings in the Malware Monitor.
- [ ] A21 — Include development dependencies in the malware review.
- [ ] A22 — If you use Safe Chain, verify that package installations pass through it.

Do not equate a package with no known CVE to a package with no malware. Aikido documents these as separate checks. [Malware detection][A08] [Dependency support][A06]

### A5. Infrastructure as code (IaC)

Confirmed: Supported IaC formats include Terraform, CloudFormation, Docker, and Pulumi. Kubernetes documentation also describes manifest and Helm chart scanning. [SAST and IaC support][A02] [Kubernetes scanning][A11]

- [ ] A23 — Scan all supported infrastructure files.
- [ ] A24 — Review configuration findings in Terraform and CloudFormation.
- [ ] A25 — Review Dockerfile and applicable Pulumi findings.
- [ ] A26 — Review Kubernetes manifest and Helm chart findings, if used.
- [ ] A27 — Verify individual enabled IaC checks in the Aikido application.

### A6. Repository access settings

Confirmed: These checks concern the Git service that stores your code. Examples include multi-factor authentication, default access rights, and required code reviews. The documented prerequisite is GitHub Cloud or GitLab Cloud. GitHub needs an additional scanner authorization. These checks do not prove that your application's users have correct access rights. [Repository access controls][A12]

- [ ] A28 — Connect the supported Git service and required configuration scanner.
- [ ] A29 — Review multi-factor authentication findings.
- [ ] A30 — Review default repository access findings.
- [ ] A31 — Review required code-review settings.

### A7. IDE, pull-request checks, and release checks

Confirmed: IDE checks include SAST, secrets, and supported IaC files. IaC support differs by editor. The IDE offers fast local feedback with less context than full platform scans. [IDE code scanning][A05] [IDE and platform differences][A13]

- [ ] A32 — Enable the applicable IDE checks.
- [ ] A33 — Confirm IaC availability for the chosen editor.
- [ ] A34 — Run platform scans in addition to IDE checks.
- [ ] A35 — Configure pull-request checks for applicable finding types.
- [ ] A36 — Set failure thresholds and require the result before merge.
- [ ] A37 — Configure a release check where a final build check is needed.
- [ ] A38 — Enable Deep Review when contextual review of a change is needed.

Pull-request checks can cover dependencies, IaC, secrets, SAST, malware, licenses, code quality, and enabled Deep Review. The documented pull-request scan focuses on the change. Deep Review adds context beyond the changed lines. Code quality checks are not a complete security assessment. [PR checks][A14] [Product selection guide][A04]

## B. Confirmed deeper source review

### B1. AI Code scan

Confirmed: AI Code scan reasons across source code about logic, architecture, and exploit chains. It is a separate assessment that uses credits. Its evidence comes from code. [AI Code scan overview][A15]

- [ ] B01 — Review object and tenant authorization, including IDOR/BOLA.
- [ ] B02 — Review privilege escalation across roles.
- [ ] B03 — Review SQL, NoSQL, LDAP, XPath, command, and template injection.
- [ ] B04 — Review XSS, CSRF, redirects, and unsafe client data handling.
- [ ] B05 — Review authentication and session logic.
- [ ] B06 — Review SSRF, deserialization, path traversal, and uploads.
- [ ] B07 — Review weak cryptography and sensitive data exposure.
- [ ] B08 — Review payment, workflow, and multi-step logic errors.
- [ ] B09 — Review prompt injection and unsafe AI tool use, if present.
- [ ] B10 — Review resource-exhaustion patterns and code paths unavailable to a live test.

The documented scope includes these classes. A live target is still needed to verify deployed TLS, headers, CORS, cache behavior, effective rate limits, and browser rendering. Do not report code evidence as proof of successful live exploitation. [AI Code scan coverage][A16]

### B2. AI Data Exposure scan

Confirmed: This source-based assessment follows sensitive data through APIs, storage code, logs, integrations, and AI features. It does not inventory the actual contents of live data stores. [AI Data Exposure coverage][A17]

- [ ] B11 — Review plaintext or weak storage of sensitive data.
- [ ] B12 — Review credentials in URLs and request paths.
- [ ] B13 — Review excessive API fields and missing ownership checks.
- [ ] B14 — Review sensitive data in logs, caches, traces, dumps, and exports.
- [ ] B15 — Review excessive sharing with vendors, LLMs, and vector stores.
- [ ] B16 — Review incomplete deletion paths.
- [ ] B17 — Review code that creates unprotected copies, backups, or snapshots.
- [ ] B18 — Review excessive access permissions and unauthenticated data stores visible in code.

## C. Confirmed deployed-application checks

### C1. Quick Scan: domain security basics

Confirmed: Quick Scan inspects externally visible web responses and resources. It uses safe, non-destructive checks. Current setup documentation explicitly excludes automated SQL injection attempts. [Quick Scan][A18]

- [ ] C01 — Check HTTPS and HSTS.
- [ ] C02 — Check Content Security Policy and frame protection headers.
- [ ] C03 — Check cookie Secure, HttpOnly, and SameSite settings.
- [ ] C04 — Review JWT-related findings.
- [ ] C05 — Review loaded frontend libraries with known CVEs.
- [ ] C06 — Configure supported authentication where needed.
- [ ] C07 — Keep repeat scans active after deployments.

Source conflict: Aikido's DAST marketing page describes broader injection and access-control coverage. The current Quick Scan setup page and product selection guide define a narrower scope. This checklist uses that narrower definition. Use API testing or Pentest for deeper tests. [DAST product page][A19] [Quick Scan][A18] [Product selection guide][A04]

### C2. REST and GraphQL API scanning

Confirmed: Aikido documents separate API fuzzing options. It now recommends Agentic Scan for REST, web applications, and GraphQL. The REST page explicitly lists SQL injection, NoSQL injection, path traversal, and shell injection. The GraphQL page sends readers to an in-app check list. [REST scanning][A20] [GraphQL scanning][A21]

- [ ] C08 — Select the appropriate API scanner or Agentic Scan.
- [ ] C09 — For REST scanning, supply a current OpenAPI description.
- [ ] C10 — Configure authentication for protected endpoints.
- [ ] C11 — Review REST injection and path-traversal results.
- [ ] C12 — Review the actual GraphQL rules in the application.
- [ ] C13 — Use **staging** for REST and GraphQL fuzzing.

Aikido's API setup documents explicitly say not to run these fuzzing scans in production because they can cause downtime. This limit differs from the non-destructive Quick Scan. [REST scanning][A20] [GraphQL scanning][A21]

### C3. Aikido Pentest / Agentic Scan

Confirmed: Aikido documents live testing with exploit validation and reports. Scope, reachable routes, and supplied user roles affect what can be tested. It does not guarantee that it finds all vulnerabilities. [Pentest overview][A22]

The following are documented test classes. They are not a promise that each test runs in every assessment. [Pentest coverage][A23]

- [ ] C14 — Test IDOR/BOLA and cross-tenant access.
- [ ] C15 — Test privilege escalation and admin access.
- [ ] C16 — Test SQL and other database injection.
- [ ] C17 — Test command injection and remote code execution.
- [ ] C18 — Test stored, reflected, and browser-side XSS.
- [ ] C19 — Test authentication, sessions, and abuse controls.
- [ ] C20 — Test SSRF.
- [ ] C21 — Test business workflows and payment bypasses.
- [ ] C22 — Test LDAP, XPath, NoSQL, and template injection.
- [ ] C23 — Test file inclusion, uploads, listings, and error leaks.
- [ ] C24 — Test insecure deserialization.
- [ ] C25 — Test cache poisoning, CSRF, and open redirects.
- [ ] C26 — Test cryptographic and JWT weaknesses.
- [ ] C27 — Test GraphQL limits and CORS.
- [ ] C28 — Test delivered TLS and security headers.
- [ ] C29 — Test debug settings and exposed services.
- [ ] C30 — Test vulnerable service versions and weak default credentials.
- [ ] C31 — For AI features, test prompt injection, data leakage, excessive agency, tool use, output handling, memory, retrieval, authorization, resource exhaustion, and integration risks.

Recommended assessment setup: Supply test users from different tenants and roles. Include the routes and workflows that matter to your application. Review coverage and retest fixes. These are evidence tasks, not additional detection guarantees. [Pentest overview][A22]

### C4. Attack Surface Monitoring (ASM)

Confirmed: ASM discovers external assets and checks infrastructure and identity exposure. The documented Supabase exposure test examines deployed JavaScript, discovers the client anon key and project, and tests addressable public-schema tables from that client context. It does not prove isolation for every authenticated role. [ASM documentation][A24]

- [ ] C32 — Discover subdomains and confirm internet reachability.
- [ ] C33 — Review exposed database, management, and file-sharing ports.
- [ ] C34 — Review known-vulnerable software and configuration findings.
- [ ] C35 — Review dangling DNS and possible subdomain takeover.
- [ ] C36 — Review SPF, DKIM, DMARC, and DNS zone-transfer settings.
- [ ] C37 — Review weak TLS, certificate-chain issues, and certificate expiry.
- [ ] C38 — Review leaked credentials and exposed login risks.
- [ ] C39 — Review detected Supabase read/write exposure and sensitive data findings.

### C5. Lovable integration

Confirmed: Aikido documents a Lovable connector for pentest setup, findings, and agent-assisted fixes. Correct test users are needed for authenticated areas. Tests can create application data. [Lovable integration][A25]

- [ ] C40 — Connect the correct Aikido and Lovable workspaces.
- [ ] C41 — Configure test users and run the prepared assessment.
- [ ] C42 — Review findings and verify any agent-generated fixes.

## D. Confirmed infrastructure and runtime capabilities

### D1. Cloud settings and Supabase

Confirmed: Aikido provides connected cloud configuration scanning. The Supabase integration specifically describes overly permissive policies, weak authentication settings, and incorrect storage bucket settings. The complete per-provider configuration rules are linked in the application. [Cloud scanning overview][A26] [Supabase integration][A27]

- [ ] D01 — Connect the cloud accounts that run the application.
- [ ] D02 — Confirm that required projects and environments are included.
- [ ] D03 — Review applicable cloud configuration findings.
- [ ] D04 — For Supabase, review permissive policy findings.
- [ ] D05 — For Supabase, review authentication settings.
- [ ] D06 — For Supabase, review storage bucket settings.

These tasks are separate from source scanning and external Supabase exposure testing. Each method sees a different part of the system. [Supabase integration][A27] [ASM documentation][A24]

### D2. Container images and supported runtimes

Confirmed: Container scanning covers component CVEs, end-of-life runtimes, licenses/SBOMs, and malware in supported packages. Aikido's scanner and a connected cloud-provider scanner can provide different capabilities. [Container scanning][A28]

- [ ] D07 — Scan the actual images selected for release.
- [ ] D08 — Review operating-system and component CVEs.
- [ ] D09 — Review end-of-life runtime and web-server alerts.
- [ ] D10 — Review container package malware findings.
- [ ] D11 — Review licenses and export a software bill of materials when needed.
- [ ] D12 — Confirm scanner choice, image tags, and rescan scope.
- [ ] D13 — Configure image release checks where applicable.

Documented runtime examples include Python, Node.js, PHP, Apache, and Nginx. The complete monitored list is linked in the app. End-of-life status concerns vendor support; it is separate from an individual CVE. [Runtime monitoring][A29]

### D3. Kubernetes and virtual machines

- [ ] D14 — If you use Kubernetes, connect the cluster for actual resource configuration checks.
- [ ] D15 — Review namespace exclusions and enable in-cluster image scanning where needed.
- [ ] D16 — If you enable Runtime Sensors, verify both the cluster setting and required deployment configuration. [Kubernetes scanning][A11]
- [ ] D17 — If you use virtual machines, select the applicable AWS, Azure, GCP, or local scanning setup. Detailed VM rule coverage is not enumerated in this report. [VM scanning overview][A30]

### D4. Zen runtime protection

Confirmed: Zen is an application firewall installed with supported application runtimes. Its documented functions include injection and path-traversal protection, route/user rate limits, traffic blocking, country controls, and outbound traffic monitoring. This is a separate installed control. A repository connection does not install it. [Zen setup][A31]

- [ ] D18 — Check runtime and framework support before installing Zen.
- [ ] D19 — Verify the configured detection or blocking behavior.
- [ ] D20 — Configure applicable route and user rate limits.
- [ ] D21 — Review malicious traffic and outbound-domain information.

## E. Recommended extra checks

**Every task in this section is a recommendation.** These tasks specify the expected behavior of your application. They are not claims that Aikido lacks all related detection. Several overlap with AI Code scan, Pentest, or cloud checks. Save direct test evidence for important behavior.

### E1. Authorization and tenant isolation

Basis: OWASP recommends default denial, least privilege, permission checks on every request, server-side enforcement, and authorization tests. [OWASP authorization guidance][R01]

- [ ] E01 — List public, signed-in, tenant-admin, and system-admin actions.
- [ ] E02 — Verify that protected API routes enforce permissions on the server.
- [ ] E03 — With two user accounts, attempt to read, update, and delete the other user's records.
- [ ] E04 — Repeat across tenants, roles, exports, file links, and background jobs.
- [ ] E05 — Confirm that a client-supplied user, tenant, or role field cannot grant access.
- [ ] E06 — Verify safe denial when authorization services or checks fail.
- [ ] E07 — Keep regression tests for each confirmed access-control defect.

### E2. Supabase and browser credentials

Basis: Supabase says to enable RLS on exposed tables, use appropriate policies, and keep service-role and secret keys out of frontend code. A publishable or anon key can be public when the access model is correctly configured. Its visibility alone does not prove a secret leak. [Supabase data security][R02]

- [ ] E08 — Check RLS and grants on every API-exposed table.
- [ ] E09 — Test intended read, insert, update, and delete policies as an anonymous client and as users from different tenants.
- [ ] E10 — Confirm that new-table migrations establish the required access controls.
- [ ] E11 — Keep service-role and secret keys on the server.
- [ ] E12 — Inspect deployed browser code and network responses for unintended secret exposure.
- [ ] E13 — Test storage, views, functions, and server routes that use privileged access. Do not assume that a table policy secures every alternate access path.

### E3. API input, tokens, and response handling

Basis: OWASP REST guidance covers HTTPS, access checks, token validation, input limits, content types, allowed methods, errors, and security logging. [OWASP REST guidance][R03]

- [ ] E14 — Reject missing, invalid, expired, and incorrectly scoped tokens.
- [ ] E15 — Validate token signatures and expected issuer and audience.
- [ ] E16 — Validate input types, ranges, lengths, and allowed fields on the server.
- [ ] E17 — Reject unsupported HTTP methods and content types.
- [ ] E18 — Return only the response fields the caller needs.
- [ ] E19 — Return safe errors without stack traces or internal details.
- [ ] E20 — Test rate limits and request-size limits at the deployed endpoint.
- [ ] E21 — Confirm that logs record important failures without exposing credentials.

### E4. Business logic, billing, and abuse

Basis: OWASP recommends server-derived security values, explicit workflow state, replay protection, concurrency controls, and abuse tests. [OWASP business logic guidance][R04]

- [ ] E22 — Derive prices, discounts, balances, and entitlements on the server.
- [ ] E23 — Reject skipped workflow steps and invalid state transitions.
- [ ] E24 — Test repeated requests and concurrent requests against one-time actions.
- [ ] E25 — Use transactions or equivalent controls for sensitive state changes.
- [ ] E26 — Verify that retries cannot create duplicate paid actions or credits.
- [ ] E27 — Apply quotas to costly AI, email, SMS, export, and upload functions.
- [ ] E28 — Review AI-generated placeholder authentication, test users, and bypass flags before release.

E28 is a report recommendation for generated code. It is not presented as a named Aikido rule.

### E5. File handling

Basis: OWASP recommends allowed file types, content checks, safe names, protected storage, authorization, and size limits. [OWASP file upload guidance][R05]

- [ ] E29 — Check file type and content; do not trust the supplied MIME type alone.
- [ ] E30 — Generate safe storage names and prevent path traversal.
- [ ] E31 — Limit file size, decompressed size, and upload/download volume.
- [ ] E32 — Prevent uploaded content from executing as application code.
- [ ] E33 — Check permission for every private file download.
- [ ] E34 — Use malware or content inspection where the upload risk requires it.

### E6. AI and agent features, if present

Basis: OWASP recommends defenses against direct and indirect prompt injection, restricted tools, output checks, human review for sensitive actions, and testing. Prompt text alone is not an authorization system. [OWASP prompt injection guidance][R06]

- [ ] E35 — Test hostile instructions in chat, retrieved files, websites, and tool results.
- [ ] E36 — Enforce tool permissions outside the model.
- [ ] E37 — Restrict each tool to the least access needed.
- [ ] E38 — Require human approval for sensitive or irreversible actions.
- [ ] E39 — Validate model output before it reaches HTML, queries, commands, or tools.
- [ ] E40 — Test whether one user can retrieve another user's memory or documents.
- [ ] E41 — Verify that prompts, logs, and tool responses do not expose secrets.

### E7. Build and deployment controls

Basis: OWASP CI/CD guidance covers repository settings, pipeline execution, secrets, least privilege, third-party components, and artifact integrity. [OWASP CI/CD guidance][R07]

- [ ] E42 — Review generated dependencies and installation scripts before accepting them.
- [ ] E43 — Give build and deployment credentials only the permissions they need.
- [ ] E44 — Prevent untrusted pull requests from reading production secrets.
- [ ] E45 — Protect security checks and deployment configuration from unauthorized changes.
- [ ] E46 — Verify that the reviewed build is the build selected for deployment.
- [ ] E47 — Separate test and production credentials and data access.

### E8. Release evidence and recovery

Basis: OWASP ASVS provides a broader set of application security requirements. Use the requirements that match your application's risks. The tasks below are report recommendations for release readiness, not claims about Aikido checks. [OWASP ASVS][R08]

- [ ] E48 — Record sensitive data, trust boundaries, and critical user actions.
- [ ] E49 — Review authentication recovery, logout, and session expiry against those risks.
- [ ] E50 — Test a backup restore with protected test data before relying on recovery.
- [ ] E51 — Assign an owner for alerts, secret rotation, and urgent fixes.
- [ ] E52 — Save the tested version, reports, open risks, and release decision.

## F. Complete rule catalogs and evidence limits

| Catalog or claim | What could be verified | What remains unknown |
| --- | --- | --- |
| Repository checks | Official index links to the app and names OSS, secrets, licenses, SAST, IaC, malware, and mobile issues. [A01] | Complete rule IDs, rule text, and active settings: **Not found in documents.** |
| SAST | Public engine and language overview; application link for individual rules. [A02] | Complete public, versioned active-rule export: **Not found in documents.** |
| IaC | Public formats and engine overview; application link for rules. [A02] | Exact enabled upstream rules and all provider mappings: **Not found in documents.** |
| Secrets | Credential detection, optional history scope, and provider-dependent live checks. [A09][A10] | Complete detector list and full provider validation matrix: **Not found in documents.** |
| Dependencies | Supported files, CVE/license checks, and development-dependency default. [A06][A07] | A fixed list of “all CVEs detected” is not established by these documents; findings change with packages and intelligence. |
| Cloud and Kubernetes | Configuration scans and application rule-list links. [A26][A27][A11] | Complete public rule list for every provider and plan: **Not found in documents.** |
| Containers and runtimes | CVEs, malware, license/SBOM, and EOL capabilities. [A28][A29] | Complete monitored runtime list and all active image checks: **Not found in documents.** |
| Domains and APIs | Named Quick Scan checks and REST vulnerability classes; app links for more detail. [A18][A20][A21] | Complete public Quick Scan, REST, and GraphQL rule exports: **Not found in documents.** |
| Pentest | Public vulnerability-class overview; link to app checklist by application type. [A23] | Complete executed test list for a particular run: requires that run's scope and report. |
| AI Code / Data Exposure scans | Public class descriptions and limits. [A16][A17] | A fixed exhaustive rule inventory or guaranteed detection rate: **Not found in documents.** |
| Every feature active after connecting one repository | Separate setup paths and product choices are documented. [A04] | Evidence that all features activate automatically: **Not found in documents.** |

“Not found in documents” describes the public sources reviewed. It does not mean that a feature is absent from Aikido.

### Application catalog links

These links are official destinations from the documentation. No rule content was readable from the repository, SAST, IaC, cloud, container, and domain pages during this review. A blank web extraction does not prove that a page requires payment or login. Open the relevant page in your own authorized account to confirm access and active settings. [Aikido security checks][A01] [SAST and IaC support][A02]

- [Repository checks](https://app.aikido.dev/repositories/checks?regionRedirect=1)
- [SAST rules](https://app.aikido.dev/repositories/sast?regionRedirect=1)
- [IaC rules](https://app.aikido.dev/repositories/iac?regionRedirect=1)
- [Repository access controls](https://app.aikido.dev/repositories/access_control)
- [Cloud configuration checks](https://app.aikido.dev/clouds/checks?regionRedirect=1)
- [Container checks](https://app.aikido.dev/containers/checks?regionRedirect=1)
- [Runtime catalog](https://app.aikido.dev/containers/checks/runtimes)
- [Domain checks](https://app.aikido.dev/domains/checks?regionRedirect=1)
- [REST checks](https://app.aikido.dev/domains/checks?scanner=rest&regionRedirect=1)
- [GraphQL checks](https://app.aikido.dev/domains/checks?scanner=graphql)
- [Pentest checklist](https://app.aikido.dev/ai-pentests/checks?regionRedirect=1)

### How to establish the exact coverage for your project

- [ ] F01 — Record your plan, enabled products, integrations, and scanner versions where shown.
- [ ] F02 — Save the applicable in-app rule lists or request a supported export from Aikido.
- [ ] F03 — Record rule IDs, descriptions, languages, frameworks, defaults, and exclusions where available.
- [ ] F04 — Check ignored issues, disabled checks, paths, branches, namespaces, domains, and image tags.
- [ ] F05 — Confirm supported authentication and user roles for live tests.
- [ ] F06 — Ask Aikido to confirm any required framework or finding class that the public documents do not establish.
- [ ] F07 — Retain reports and direct behavior tests for the release version.

These are recommendations for evidence collection. Do not assume an export format or API exists unless Aikido confirms it.

## G. Research method and source register

All sources below were checked on **17 November 2026**. Aikido documentation is the primary source for product claims. OWASP and Supabase documentation support the extra checks. No forum claim, competitor comparison, or search-result snippet was used as sole evidence for a confirmed capability.

Verification method: Read official setup and coverage pages; compare product boundaries; follow official rule-catalog links; identify settings and plan limits; separate capability statements from recommendations. Public documentation can change. This report does not establish a vendor release number or a historical snapshot beyond its research date.

Source conflict handling: Prefer the specific setup and coverage documents over broad marketing text. Do not infer an active Aikido rule from an upstream engine, an OWASP category, or an example weakness. Do not infer complete protection from a clean scan.

### Aikido sources

- **A01.** [Aikido Security Checks][A01] — Official catalog index.
- **A02.** [SAST/IaC: Supported Languages and Security Focus][A02] — Analysis model, languages, limits, and rule links.
- **A03.** [Vibe Check: The vibe coder's security checklist][A03] — General advice; published 19 May 2025; displayed update 9 September 2025.
- **A04.** [Which Aikido product for what?][A04] — Product boundaries and selection.
- **A05.** [Real-time SAST, Secrets and IaC scanning in IDE][A05] — IDE checks and editor limits.
- **A06.** [Support for Dependency Scanning by Language][A06] — SCA files and ecosystems.
- **A07.** [Scanning Dev Dependencies for CVEs][A07] — Reporting default and activation.
- **A08.** [Malware Detection in Open-Source Dependencies and Containers][A08] — Malware scope, plan notes, and Safe Chain.
- **A09.** [Secrets Scanning & Detection][A09] — Secret types and history scope.
- **A10.** [Live Secret Detection][A10] — Activity, permission checks, and uncertainty.
- **A11.** [Kubernetes Cluster Scanning][A11] — Actual resources, image checks, and sensor setup.
- **A12.** [Access Control Checks][A12] — Git service settings and prerequisites.
- **A13.** [Difference Between Aikido Cloud Scanning and IDE Scanning][A13] — Analysis depth and context.
- **A14.** [PR Gating Overview][A14] — Finding categories and failure configuration.
- **A15.** [AI Code scan][A15] — Source reasoning and credits.
- **A16.** [What an AI Code scan finds][A16] — Vulnerability classes and runtime limits.
- **A17.** [What an AI Data Exposure scan finds][A17] — Data-flow classes and live-store limits.
- **A18.** [Scan Front-End App Domains with Aikido][A18] — Quick Scan scope and non-destructive limit.
- **A19.** [Dynamic Application Security Testing product page][A19] — Broader marketing language, compared with A18 and A04.
- **A20.** [REST API & Web App Scanning][A20] — Named injection checks, OpenAPI, and staging requirement.
- **A21.** [GraphQL API Scanning][A21] — Fuzzing setup and staging requirement.
- **A22.** [Pentest Overview][A22] — Live assessment, validation, reports, and limits.
- **A23.** [What Issues Can Aikido Pentest Find?][A23] — Public vulnerability classes and app checklist link.
- **A24.** [Attack Surface Monitoring][A24] — External assets, identity exposure, TLS, and Supabase tests.
- **A25.** [Integrate your Lovable Apps][A25] — Connector, test users, findings, and fixes.
- **A26.** [Cloud Scanning Overview][A26] — Configuration and cloud assessment entry points.
- **A27.** [Connect Supabase Organization][A27] — Policies, authentication, and buckets.
- **A28.** [Container Image Scanning Overview][A28] — Image risks, scanner differences, SBOMs, and release checks.
- **A29.** [Detecting Outdated Runtimes Using Aikido][A29] — Vendor support status and catalog link.
- **A30.** [VM Scanning Overview][A30] — Supported setup routes; no exhaustive rules claimed here.
- **A31.** [Getting Started with Zen Firewall][A31] — Installed runtime protection and supported runtimes.

### Sources for recommended extra checks

- **R01.** [OWASP Authorization Cheat Sheet][R01].
- **R02.** [Supabase: Securing your data][R02].
- **R03.** [OWASP REST Security Cheat Sheet][R03].
- **R04.** [OWASP Business Logic Security Cheat Sheet][R04].
- **R05.** [OWASP File Upload Cheat Sheet][R05].
- **R06.** [OWASP LLM Prompt Injection Prevention Cheat Sheet][R06].
- **R07.** [OWASP CI/CD Security Cheat Sheet][R07].
- **R08.** [OWASP Application Security Verification Standard][R08].

[A01]: https://help.aikido.dev/getting-started/core-functionalities/aikido-security-checks
[A02]: https://help.aikido.dev/code-scanning/scanning-practices/sast-by-aikido-supported-languages-and-security-focus
[A03]: https://www.aikido.dev/blog/vibe-check-the-vibe-coders-security-checklist
[A04]: https://help.aikido.dev/getting-started/which-aikido-product-should-i-use
[A05]: https://help.aikido.dev/ai-and-dev-tools/ide-plugins-overview/features/real-time-code-scanning-in-ide
[A06]: https://help.aikido.dev/code-scanning/scanning-practices/support-for-dependency-scanning-by-language
[A07]: https://help.aikido.dev/code-scanning/scanning-practices/scanning-dev-dependencies-for-cves
[A08]: https://help.aikido.dev/code-scanning/scanning-practices/malware-detection-in-open-source-dependencies
[A09]: https://www.aikido.dev/code/secrets-detection
[A10]: https://help.aikido.dev/code-scanning/scanning-practices/live-secret-detection
[A11]: https://help.aikido.dev/cloud-scanning/kubernetes-cluster-scanning
[A12]: https://help.aikido.dev/code-scanning/scanning-practices/enhancing-security-with-access-control-checks
[A13]: https://help.aikido.dev/ai-and-dev-tools/ide-plugins-overview/features/difference-between-aikido-cloud-scanning-and-ide-scanning
[A14]: https://help.aikido.dev/pr-and-release-gating/aikido-ci-gating-functionality
[A15]: https://help.aikido.dev/ai-scans/ai-code-audit-overview
[A16]: https://help.aikido.dev/ai-scans/ai-code-audit-overview/what-ai-code-audit-finds
[A17]: https://help.aikido.dev/ai-scans/what-is-dspm/what-data-exposure-audit-finds
[A18]: https://help.aikido.dev/dast-surface-monitoring/front-end-scanning/scan-front-end-app-domains-with-aikido
[A19]: https://www.aikido.dev/attack/surface-monitoring-dast
[A20]: https://help.aikido.dev/dast-surface-monitoring/api-scanning/rest-api-scanning
[A21]: https://help.aikido.dev/dast-surface-monitoring/api-scanning/graphql-api-scanning
[A22]: https://help.aikido.dev/pentests/aikido-pentest
[A23]: https://help.aikido.dev/pentests/coverage-and-findings/what-issues-can-aikido-pentest-find
[A24]: https://help.aikido.dev/dast-surface-monitoring/attack-surface-scanning
[A25]: https://help.aikido.dev/pentests/integrate-your-lovable-apps
[A26]: https://help.aikido.dev/cloud-scanning/cloud-scanning-overview
[A27]: https://help.aikido.dev/cloud-scanning/connect-your-cloud/connect-supabase-organization
[A28]: https://help.aikido.dev/container-image-scanning/container-image-scanning-overview
[A29]: https://help.aikido.dev/container-image-scanning/configuration/detecting-outdated-runtimes-using-aikido
[A30]: https://help.aikido.dev/virtual-machine-scanning/virtual-machines-overview
[A31]: https://help.aikido.dev/zen-firewall/getting-started-with-zen-firewall
[R01]: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
[R02]: https://supabase.com/docs/guides/database/secure-data
[R03]: https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html
[R04]: https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html
[R05]: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
[R06]: https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html
[R07]: https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html
[R08]: https://asvs.owasp.org/
