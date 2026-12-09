# Aikido task-to-framework map

All 178 tasks from the earlier Aikido document are represented below. The initial 264 master checks retain their IDs in controls.json, with original requirements preserved. This map accounts for objectives and provider setup separately. It does not assert equivalent detection coverage.

**OBJECTIVE_MAPPED**: use the stated control or category to assess the objective within the local workflow. **SERVICE_SETUP_NOT_USED**: the vendor connection, scanner, or installation is not used; the referenced step preserves scope or evidence requirements. No vendor setup task is silently recorded as completed.

Targets beginning WF refer to workflow steps in FRAMEWORK.md. Other targets are control or category IDs in CONTROLS.md. Broader categories require the applicable member controls; they are not a shortcut to PASS.

| Original ID | Original task | Framework targets | Treatment |
| --- | --- | --- | --- |
| AKTASK-A01 | Enable SAST for each applicable repository. | WF02, INJECT, PARSE | SERVICE_SETUP_NOT_USED |
| AKTASK-A02 | Review detected unsafe input flows, including input that reaches database queries. | INJECT | OBJECTIVE_MAPPED |
| AKTASK-A03 | Review injection and unsafe deserialization findings in the IDE or platform. IDE code scanning | INJECT, PARSE | OBJECTIVE_MAPPED |
| AKTASK-A04 | Confirm the language and analysis depth in the current support table. | SCOPE | OBJECTIVE_MAPPED |
| AKTASK-A05 | Review the active SAST rules in the application before claiming coverage for a specific weakness. | SCOPE | OBJECTIVE_MAPPED |
| AKTASK-A06 | Scan dependency files in every application and package folder. | DEP | OBJECTIVE_MAPPED |
| AKTASK-A07 | Review known dependency vulnerability findings. | INTEL-01, DEP | OBJECTIVE_MAPPED |
| AKTASK-A08 | Review license risk findings against your approved license policy. | DEP-09 | OBJECTIVE_MAPPED |
| AKTASK-A09 | Confirm that Aikido recognizes the dependency file formats used by your build. | SCOPE, DEP | OBJECTIVE_MAPPED |
| AKTASK-A10 | Keep scheduled scans active to detect newly disclosed vulnerabilities in unchanged dependencies. | WF09, INTEL-01 | OBJECTIVE_MAPPED |
| AKTASK-A11 | Decide whether to enable development-dependency CVE reporting. | DEP-02 | OBJECTIVE_MAPPED |
| AKTASK-A12 | If you enable it, confirm support and rescan the repository. | WF02, WF08, DEP-02 | SERVICE_SETUP_NOT_USED |
| AKTASK-A13 | Scan for exposed API keys, passwords, and tokens. | SECRET | OBJECTIVE_MAPPED |
| AKTASK-A14 | Confirm whether the scan includes current code or full Git history. | SECRET-02 | OBJECTIVE_MAPPED |
| AKTASK-A15 | Review active-secret findings first. | SECRET-09, INTEL-03 | OBJECTIVE_MAPPED |
| AKTASK-A16 | Review reported read-only, write, and delete permissions. | SECRET-09, INTEL-03 | OBJECTIVE_MAPPED |
| AKTASK-A17 | Review secrets whose validity cannot be confirmed. | SECRET-09 | OBJECTIVE_MAPPED |
| AKTASK-A18 | Review excluded examples, test data, and ignored findings before accepting a clean result. | SECRET-08 | OBJECTIVE_MAPPED |
| AKTASK-A19 | Confirm that your plan and package ecosystem support malware detection. | SCOPE, INTEL-02 | SERVICE_SETUP_NOT_USED |
| AKTASK-A20 | Review malicious-package findings in the Malware Monitor. | DEP-03, INTEL-02 | OBJECTIVE_MAPPED |
| AKTASK-A21 | Include development dependencies in the malware review. | DEP-02 | OBJECTIVE_MAPPED |
| AKTASK-A22 | If you use Safe Chain, verify that package installations pass through it. | WF02, DEP-05 | SERVICE_SETUP_NOT_USED |
| AKTASK-A23 | Scan all supported infrastructure files. | IAC | OBJECTIVE_MAPPED |
| AKTASK-A24 | Review configuration findings in Terraform and CloudFormation. | IAC | OBJECTIVE_MAPPED |
| AKTASK-A25 | Review Dockerfile and applicable Pulumi findings. | IAC, CONTAINER | OBJECTIVE_MAPPED |
| AKTASK-A26 | Review Kubernetes manifest and Helm chart findings, if used. | IAC | OBJECTIVE_MAPPED |
| AKTASK-A27 | Verify individual enabled IaC checks in the Aikido application. | SCOPE | OBJECTIVE_MAPPED |
| AKTASK-A28 | Connect the supported Git service and required configuration scanner. | WF02, PIPE-09 | SERVICE_SETUP_NOT_USED |
| AKTASK-A29 | Review multi-factor authentication findings. | PIPE-09 | OBJECTIVE_MAPPED |
| AKTASK-A30 | Review default repository access findings. | PIPE-09 | OBJECTIVE_MAPPED |
| AKTASK-A31 | Review required code-review settings. | PIPE-09 | OBJECTIVE_MAPPED |
| AKTASK-A32 | Enable the applicable IDE checks. | WF02 | SERVICE_SETUP_NOT_USED |
| AKTASK-A33 | Confirm IaC availability for the chosen editor. | WF02, SCOPE | SERVICE_SETUP_NOT_USED |
| AKTASK-A34 | Run platform scans in addition to IDE checks. | WF03, WF04 | SERVICE_SETUP_NOT_USED |
| AKTASK-A35 | Configure pull-request checks for applicable finding types. | WF02, WF07 | SERVICE_SETUP_NOT_USED |
| AKTASK-A36 | Set failure thresholds and require the result before merge. | WF07 | OBJECTIVE_MAPPED |
| AKTASK-A37 | Configure a release check where a final build check is needed. | WF07, RELEASE | SERVICE_SETUP_NOT_USED |
| AKTASK-A38 | Enable Deep Review when contextual review of a change is needed. | WF04, MAINT | SERVICE_SETUP_NOT_USED |
| AKTASK-B01 | Review object and tenant authorization, including IDOR/BOLA. | AUTHZ | OBJECTIVE_MAPPED |
| AKTASK-B02 | Review privilege escalation across roles. | AUTHZ-04 | OBJECTIVE_MAPPED |
| AKTASK-B03 | Review SQL, NoSQL, LDAP, XPath, command, and template injection. | INJECT, NOSQL | OBJECTIVE_MAPPED |
| AKTASK-B04 | Review XSS, CSRF, redirects, and unsafe client data handling. | BROWSER | OBJECTIVE_MAPPED |
| AKTASK-B05 | Review authentication and session logic. | AUTHN, SESSION | OBJECTIVE_MAPPED |
| AKTASK-B06 | Review SSRF, deserialization, path traversal, and uploads. | SSRF, PARSE, FILES | OBJECTIVE_MAPPED |
| AKTASK-B07 | Review weak cryptography and sensitive data exposure. | CRYPTO, DATA | OBJECTIVE_MAPPED |
| AKTASK-B08 | Review payment, workflow, and multi-step logic errors. | LOGIC | OBJECTIVE_MAPPED |
| AKTASK-B09 | Review prompt injection and unsafe AI tool use, if present. | AI | OBJECTIVE_MAPPED |
| AKTASK-B10 | Review resource-exhaustion patterns and code paths unavailable to a live test. | RESILIENCE, PERF | OBJECTIVE_MAPPED |
| AKTASK-B11 | Review plaintext or weak storage of sensitive data. | CRYPTO, DATA | OBJECTIVE_MAPPED |
| AKTASK-B12 | Review credentials in URLs and request paths. | SESSION-07, SECRET | OBJECTIVE_MAPPED |
| AKTASK-B13 | Review excessive API fields and missing ownership checks. | DATA-05, AUTHZ | OBJECTIVE_MAPPED |
| AKTASK-B14 | Review sensitive data in logs, caches, traces, dumps, and exports. | ERROR, PRIVACY | OBJECTIVE_MAPPED |
| AKTASK-B15 | Review excessive sharing with vendors, LLMs, and vector stores. | PRIVACY-02, AI-08 | OBJECTIVE_MAPPED |
| AKTASK-B16 | Review incomplete deletion paths. | PRIVACY-05 | OBJECTIVE_MAPPED |
| AKTASK-B17 | Review code that creates unprotected copies, backups, or snapshots. | RECOVERY-04, PRIVACY | OBJECTIVE_MAPPED |
| AKTASK-B18 | Review excessive access permissions and unauthenticated data stores visible in code. | DATA-04, IAC-03 | OBJECTIVE_MAPPED |
| AKTASK-C01 | Check HTTPS and HSTS. | CRYPTO-07, SURFACE-05 | OBJECTIVE_MAPPED |
| AKTASK-C02 | Check Content Security Policy and frame protection headers. | BROWSER-06, SURFACE-05 | OBJECTIVE_MAPPED |
| AKTASK-C03 | Check cookie Secure, HttpOnly, and SameSite settings. | SESSION-06 | OBJECTIVE_MAPPED |
| AKTASK-C04 | Review JWT-related findings. | SESSION | OBJECTIVE_MAPPED |
| AKTASK-C05 | Review loaded frontend libraries with known CVEs. | INTEL-05 | OBJECTIVE_MAPPED |
| AKTASK-C06 | Configure supported authentication where needed. | WF02, AUTHN | SERVICE_SETUP_NOT_USED |
| AKTASK-C07 | Keep repeat scans active after deployments. | WF09 | OBJECTIVE_MAPPED |
| AKTASK-C08 | Select the appropriate API scanner or Agentic Scan. | WF02, WF05 | SERVICE_SETUP_NOT_USED |
| AKTASK-C09 | For REST scanning, supply a current OpenAPI description. | API-02 | OBJECTIVE_MAPPED |
| AKTASK-C10 | Configure authentication for protected endpoints. | WF02, AUTHN | SERVICE_SETUP_NOT_USED |
| AKTASK-C11 | Review REST injection and path-traversal results. | INJECT, FILES | OBJECTIVE_MAPPED |
| AKTASK-C12 | Review the actual GraphQL rules in the application. | WF02, API | SERVICE_SETUP_NOT_USED |
| AKTASK-C13 | Use **staging** for REST and GraphQL fuzzing. | WF05 | OBJECTIVE_MAPPED |
| AKTASK-C14 | Test IDOR/BOLA and cross-tenant access. | AUTHZ | OBJECTIVE_MAPPED |
| AKTASK-C15 | Test privilege escalation and admin access. | AUTHZ-04 | OBJECTIVE_MAPPED |
| AKTASK-C16 | Test SQL and other database injection. | INJECT, NOSQL | OBJECTIVE_MAPPED |
| AKTASK-C17 | Test command injection and remote code execution. | INJECT-04, INJECT-07 | OBJECTIVE_MAPPED |
| AKTASK-C18 | Test stored, reflected, and browser-side XSS. | BROWSER | OBJECTIVE_MAPPED |
| AKTASK-C19 | Test authentication, sessions, and abuse controls. | AUTHN, SESSION, RESILIENCE | OBJECTIVE_MAPPED |
| AKTASK-C20 | Test SSRF. | SSRF | OBJECTIVE_MAPPED |
| AKTASK-C21 | Test business workflows and payment bypasses. | LOGIC | OBJECTIVE_MAPPED |
| AKTASK-C22 | Test LDAP, XPath, NoSQL, and template injection. | INJECT-09, NOSQL | OBJECTIVE_MAPPED |
| AKTASK-C23 | Test file inclusion, uploads, listings, and error leaks. | FILES, ERROR | OBJECTIVE_MAPPED |
| AKTASK-C24 | Test insecure deserialization. | PARSE | OBJECTIVE_MAPPED |
| AKTASK-C25 | Test cache poisoning, CSRF, and open redirects. | BROWSER-09, BROWSER-05, BROWSER-04 | OBJECTIVE_MAPPED |
| AKTASK-C26 | Test cryptographic and JWT weaknesses. | CRYPTO, SESSION | OBJECTIVE_MAPPED |
| AKTASK-C27 | Test GraphQL limits and CORS. | API-05, API-06 | OBJECTIVE_MAPPED |
| AKTASK-C28 | Test delivered TLS and security headers. | CRYPTO-07, BROWSER-06, SURFACE-05 | OBJECTIVE_MAPPED |
| AKTASK-C29 | Test debug settings and exposed services. | ERROR-08, SURFACE-02 | OBJECTIVE_MAPPED |
| AKTASK-C30 | Test vulnerable service versions and weak default credentials. | INTEL-04, INTEL-01, SURFACE-02 | OBJECTIVE_MAPPED |
| AKTASK-C31 | For AI features, test prompt injection, data leakage, excessive agency, tool use, output handling, memory, retrieval, authorization, resource exhaustion, and integration risks. | AI | OBJECTIVE_MAPPED |
| AKTASK-C32 | Discover subdomains and confirm internet reachability. | SURFACE-01, SURFACE-02 | OBJECTIVE_MAPPED |
| AKTASK-C33 | Review exposed database, management, and file-sharing ports. | SURFACE-02 | OBJECTIVE_MAPPED |
| AKTASK-C34 | Review known-vulnerable software and configuration findings. | IAC, INTEL-01 | OBJECTIVE_MAPPED |
| AKTASK-C35 | Review dangling DNS and possible subdomain takeover. | SURFACE-03 | OBJECTIVE_MAPPED |
| AKTASK-C36 | Review SPF, DKIM, DMARC, and DNS zone-transfer settings. | SURFACE-04 | OBJECTIVE_MAPPED |
| AKTASK-C37 | Review weak TLS, certificate-chain issues, and certificate expiry. | SURFACE-05 | OBJECTIVE_MAPPED |
| AKTASK-C38 | Review leaked credentials and exposed login risks. | SURFACE-06 | OBJECTIVE_MAPPED |
| AKTASK-C39 | Review detected Supabase read/write exposure and sensitive data findings. | SURFACE-07 | OBJECTIVE_MAPPED |
| AKTASK-C40 | Connect the correct Aikido and Lovable workspaces. | WF02 | SERVICE_SETUP_NOT_USED |
| AKTASK-C41 | Configure test users and run the prepared assessment. | WF02, WF05 | SERVICE_SETUP_NOT_USED |
| AKTASK-C42 | Review findings and verify any agent-generated fixes. | WF06, WF08 | OBJECTIVE_MAPPED |
| AKTASK-D01 | Connect the cloud accounts that run the application. | WF02, IAC-07 | SERVICE_SETUP_NOT_USED |
| AKTASK-D02 | Confirm that required projects and environments are included. | SCOPE, IAC | OBJECTIVE_MAPPED |
| AKTASK-D03 | Review applicable cloud configuration findings. | IAC | OBJECTIVE_MAPPED |
| AKTASK-D04 | For Supabase, review permissive policy findings. | DATA-01 | OBJECTIVE_MAPPED |
| AKTASK-D05 | For Supabase, review authentication settings. | AUTHN | OBJECTIVE_MAPPED |
| AKTASK-D06 | For Supabase, review storage bucket settings. | DATA-09 | OBJECTIVE_MAPPED |
| AKTASK-D07 | Scan the actual images selected for release. | CONTAINER | OBJECTIVE_MAPPED |
| AKTASK-D08 | Review operating-system and component CVEs. | CONTAINER-01, INTEL-01 | OBJECTIVE_MAPPED |
| AKTASK-D09 | Review end-of-life runtime and web-server alerts. | INTEL-04 | OBJECTIVE_MAPPED |
| AKTASK-D10 | Review container package malware findings. | CONTAINER-09, INTEL-02 | OBJECTIVE_MAPPED |
| AKTASK-D11 | Review licenses and export a software bill of materials when needed. | DEP-09, WF03 | OBJECTIVE_MAPPED |
| AKTASK-D12 | Confirm scanner choice, image tags, and rescan scope. | SCOPE, WF03 | OBJECTIVE_MAPPED |
| AKTASK-D13 | Configure image release checks where applicable. | WF07, RELEASE | SERVICE_SETUP_NOT_USED |
| AKTASK-D14 | If you use Kubernetes, connect the cluster for actual resource configuration checks. | SURFACE-08 | OBJECTIVE_MAPPED |
| AKTASK-D15 | Review namespace exclusions and enable in-cluster image scanning where needed. | SURFACE-08 | OBJECTIVE_MAPPED |
| AKTASK-D16 | If you enable Runtime Sensors, verify both the cluster setting and required deployment configuration. Kubernetes scanning | SURFACE-08 | OBJECTIVE_MAPPED |
| AKTASK-D17 | If you use virtual machines, select the applicable AWS, Azure, GCP, or local scanning setup. Detailed VM rule coverage is not enumerated in this report. VM scanning overview | CONTAINER-10 | OBJECTIVE_MAPPED |
| AKTASK-D18 | Check runtime and framework support before installing Zen. | WF02 | SERVICE_SETUP_NOT_USED |
| AKTASK-D19 | Verify the configured detection or blocking behavior. | SURFACE-09 | OBJECTIVE_MAPPED |
| AKTASK-D20 | Configure applicable route and user rate limits. | PERF-07, SURFACE-09 | OBJECTIVE_MAPPED |
| AKTASK-D21 | Review malicious traffic and outbound-domain information. | SURFACE-09 | OBJECTIVE_MAPPED |
| AKTASK-E01 | List public, signed-in, tenant-admin, and system-admin actions. | AUTHZ, WF01 | OBJECTIVE_MAPPED |
| AKTASK-E02 | Verify that protected API routes enforce permissions on the server. | AUTHZ-05 | OBJECTIVE_MAPPED |
| AKTASK-E03 | With two user accounts, attempt to read, update, and delete the other user's records. | AUTHZ-02 | OBJECTIVE_MAPPED |
| AKTASK-E04 | Repeat across tenants, roles, exports, file links, and background jobs. | AUTHZ-03, AUTHZ-07 | OBJECTIVE_MAPPED |
| AKTASK-E05 | Confirm that a client-supplied user, tenant, or role field cannot grant access. | AUTHZ-06 | OBJECTIVE_MAPPED |
| AKTASK-E06 | Verify safe denial when authorization services or checks fail. | AUTHZ-08 | OBJECTIVE_MAPPED |
| AKTASK-E07 | Keep regression tests for each confirmed access-control defect. | TEST-09 | OBJECTIVE_MAPPED |
| AKTASK-E08 | Check RLS and grants on every API-exposed table. | DATA-01 | OBJECTIVE_MAPPED |
| AKTASK-E09 | Test intended read, insert, update, and delete policies as an anonymous client and as users from different tenants. | DATA-01 | OBJECTIVE_MAPPED |
| AKTASK-E10 | Confirm that new-table migrations establish the required access controls. | DATA-08 | OBJECTIVE_MAPPED |
| AKTASK-E11 | Keep service-role and secret keys on the server. | DATA-02 | OBJECTIVE_MAPPED |
| AKTASK-E12 | Inspect deployed browser code and network responses for unintended secret exposure. | SECRET-04 | OBJECTIVE_MAPPED |
| AKTASK-E13 | Test storage, views, functions, and server routes that use privileged access. Do not assume that a table policy secures every alternate access path. | DATA-03, DATA-09 | OBJECTIVE_MAPPED |
| AKTASK-E14 | Reject missing, invalid, expired, and incorrectly scoped tokens. | SESSION-01 | OBJECTIVE_MAPPED |
| AKTASK-E15 | Validate token signatures and expected issuer and audience. | SESSION-01 | OBJECTIVE_MAPPED |
| AKTASK-E16 | Validate input types, ranges, lengths, and allowed fields on the server. | INPUT-01 | OBJECTIVE_MAPPED |
| AKTASK-E17 | Reject unsupported HTTP methods and content types. | API-01 | OBJECTIVE_MAPPED |
| AKTASK-E18 | Return only the response fields the caller needs. | DATA-05 | OBJECTIVE_MAPPED |
| AKTASK-E19 | Return safe errors without stack traces or internal details. | ERROR-01 | OBJECTIVE_MAPPED |
| AKTASK-E20 | Test rate limits and request-size limits at the deployed endpoint. | PERF-07, API-01 | OBJECTIVE_MAPPED |
| AKTASK-E21 | Confirm that logs record important failures without exposing credentials. | ERROR-02, ERROR-04 | OBJECTIVE_MAPPED |
| AKTASK-E22 | Derive prices, discounts, balances, and entitlements on the server. | LOGIC-02 | OBJECTIVE_MAPPED |
| AKTASK-E23 | Reject skipped workflow steps and invalid state transitions. | LOGIC-03 | OBJECTIVE_MAPPED |
| AKTASK-E24 | Test repeated requests and concurrent requests against one-time actions. | LOGIC-04, CONCUR | OBJECTIVE_MAPPED |
| AKTASK-E25 | Use transactions or equivalent controls for sensitive state changes. | CONCUR-02 | OBJECTIVE_MAPPED |
| AKTASK-E26 | Verify that retries cannot create duplicate paid actions or credits. | CONCUR-08 | OBJECTIVE_MAPPED |
| AKTASK-E27 | Apply quotas to costly AI, email, SMS, export, and upload functions. | PERF-07 | OBJECTIVE_MAPPED |
| AKTASK-E28 | Review AI-generated placeholder authentication, test users, and bypass flags before release. | LOGIC-07 | OBJECTIVE_MAPPED |
| AKTASK-E29 | Check file type and content; do not trust the supplied MIME type alone. | FILES-03 | OBJECTIVE_MAPPED |
| AKTASK-E30 | Generate safe storage names and prevent path traversal. | FILES-01, FILES-04 | OBJECTIVE_MAPPED |
| AKTASK-E31 | Limit file size, decompressed size, and upload/download volume. | FILES-05 | OBJECTIVE_MAPPED |
| AKTASK-E32 | Prevent uploaded content from executing as application code. | FILES-06 | OBJECTIVE_MAPPED |
| AKTASK-E33 | Check permission for every private file download. | FILES-07 | OBJECTIVE_MAPPED |
| AKTASK-E34 | Use malware or content inspection where the upload risk requires it. | FILES-08 | OBJECTIVE_MAPPED |
| AKTASK-E35 | Test hostile instructions in chat, retrieved files, websites, and tool results. | AI-02 | OBJECTIVE_MAPPED |
| AKTASK-E36 | Enforce tool permissions outside the model. | AI-01 | OBJECTIVE_MAPPED |
| AKTASK-E37 | Restrict each tool to the least access needed. | AI-04 | OBJECTIVE_MAPPED |
| AKTASK-E38 | Require human approval for sensitive or irreversible actions. | AI-06 | OBJECTIVE_MAPPED |
| AKTASK-E39 | Validate model output before it reaches HTML, queries, commands, or tools. | AI-05 | OBJECTIVE_MAPPED |
| AKTASK-E40 | Test whether one user can retrieve another user's memory or documents. | AI-03 | OBJECTIVE_MAPPED |
| AKTASK-E41 | Verify that prompts, logs, and tool responses do not expose secrets. | AI-08 | OBJECTIVE_MAPPED |
| AKTASK-E42 | Review generated dependencies and installation scripts before accepting them. | DEP-04, DEP-05 | OBJECTIVE_MAPPED |
| AKTASK-E43 | Give build and deployment credentials only the permissions they need. | PIPE-02 | OBJECTIVE_MAPPED |
| AKTASK-E44 | Prevent untrusted pull requests from reading production secrets. | PIPE-01 | OBJECTIVE_MAPPED |
| AKTASK-E45 | Protect security checks and deployment configuration from unauthorized changes. | PIPE-05 | OBJECTIVE_MAPPED |
| AKTASK-E46 | Verify that the reviewed build is the build selected for deployment. | RELEASE-02 | OBJECTIVE_MAPPED |
| AKTASK-E47 | Separate test and production credentials and data access. | DATA-06 | OBJECTIVE_MAPPED |
| AKTASK-E48 | Record sensitive data, trust boundaries, and critical user actions. | SCOPE-03 | OBJECTIVE_MAPPED |
| AKTASK-E49 | Review authentication recovery, logout, and session expiry against those risks. | AUTHN, SESSION | OBJECTIVE_MAPPED |
| AKTASK-E50 | Test a backup restore with protected test data before relying on recovery. | RECOVERY-05 | OBJECTIVE_MAPPED |
| AKTASK-E51 | Assign an owner for alerts, secret rotation, and urgent fixes. | WF09 | OBJECTIVE_MAPPED |
| AKTASK-E52 | Save the tested version, reports, open risks, and release decision. | RELEASE, WF07 | OBJECTIVE_MAPPED |
| AKTASK-F01 | Record your plan, enabled products, integrations, and scanner versions where shown. | WF02, SCOPE | SERVICE_SETUP_NOT_USED |
| AKTASK-F02 | Save the applicable in-app rule lists or request a supported export from Aikido. | WF02, SCOPE | SERVICE_SETUP_NOT_USED |
| AKTASK-F03 | Record rule IDs, descriptions, languages, frameworks, defaults, and exclusions where available. | SCOPE-07 | SERVICE_SETUP_NOT_USED |
| AKTASK-F04 | Check ignored issues, disabled checks, paths, branches, namespaces, domains, and image tags. | SCOPE-08 | OBJECTIVE_MAPPED |
| AKTASK-F05 | Confirm supported authentication and user roles for live tests. | WF02, AUTHN | OBJECTIVE_MAPPED |
| AKTASK-F06 | Ask Aikido to confirm any required framework or finding class that the public documents do not establish. | WF02 | SERVICE_SETUP_NOT_USED |
| AKTASK-F07 | Retain reports and direct behavior tests for the release version. | WF08, RELEASE | OBJECTIVE_MAPPED |
