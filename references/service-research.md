# Research: code assessment services for AI-written code

Research date: **18 November 2026**.

## Findings and selection method

This review selects **12 services and platforms other than Aikido** with substantial official documentation. They are candidates for a layered assessment, not a tested performance ranking. “High quality” here means established technical products with documented scope, integration, and configuration. No independent benchmark or trial in this project proves their relative detection accuracy. Most assess any code; a special “vibe-coding” label is not required.

**Verified fact** means an official source describes the capability. It does not establish availability on every plan or prove detection accuracy. **Recommendation** means an added workflow or requirement. **Inference** means a conclusion drawn from documented scope. “Not found in documents” means that the reviewed public material did not establish the requested detail; it does not prove that the capability is absent.

The earlier [Aikido checklist](aikido-research.md) remains a separate, dated source review. The new master checklist merges relevant categories with the findings below and adds quality, behavior, and evidence tasks. It does not reproduce proprietary rules.

## Service comparison

The check lists below are documented capability categories and examples. They are not complete exports of all active rules. Features, operating systems, languages, plans, and installed versions must be checked for the target repository.

| Service | Main contribution | Local use boundary |
| --- | --- | --- |
| Semgrep | Security-first analysis with configurable rules | Community Edition can run local rules on local files. Platform, Pro, AI, Supply Chain, and Secrets features have separate requirements; do not assume CE parity. |
| Snyk | Application, dependency, container, and IaC security | A CLI starts scans from a local checkout. Snyk Code uses remote analysis and temporarily caches source. An account, authentication, and supported languages are required. |
| SonarQube / SonarQube Cloud | Security, reliability, and maintainability | IDE and scanner workflows are available. Cloud and self-managed server analysis differ; a local scanner is not proof of fully offline analysis. |
| GitHub Code Security / CodeQL | Queryable security and correctness analysis | CodeQL CLI creates and analyzes databases locally. Confirm license eligibility for private code and whether the selected language needs a build. |
| CodeRabbit | Contextual change review plus third-party tools | CLI reviews local changes but hosted reviews require a network connection. Untracked files require the documented include option. PR tool availability is not proof that all tools run in each CLI review. |
| Qodo | Contextual quality review and team standards | Agentic Toolbox supplies review to Codex, Claude Code, CLI, and MCP workflows. It uses a Qodo account and configured deployment; local access is not a verified offline mode. |
| JetBrains Qodana | IDE inspections in repeatable analysis | Supports analysis and local reports. Project setup can pull dependencies. License, linter, cloud integration, and profile determine actual coverage. |
| DeepSource | Repository quality, security, and dependency review | The reviewed workflow is repository/service analysis. A documented fully offline local replacement for the full service: Not found in documents. |
| Socket | Dependency behavior and supply-chain risk | A service-backed dependency review. Socket states that it does not upload your application source. Do not infer that it performs an offline first-party code audit. |
| GitGuardian / ggshield | Credential exposure detection | ggshield runs locally but uses the GitGuardian API for file scanning. This is not a fully offline detector. Repository scope and workspace-wide endpoint scanning are separate. |
| Checkmarx One | Combined application and supply-chain risk | Development integrations can start service scans. Cloud and licensed modules determine coverage; full offline Checkmarx One parity was not established. |
| Veracode | Packaged application and component security | Pipeline Scan starts locally but uploads a packaged artifact for analysis. Packaging can require compilation. Pipeline Scan does not itself perform SCA; use the separate SCA route. |

## 1. Semgrep

**Confirmed checks:**

- First-party security patterns and data flows.
- Rule-based bugs, style, and project-specific checks.
- AI-assisted identification of missing authentication, authorization, and logic safeguards.
- Dependency vulnerability, reachability, and malicious-dependency checks in the applicable Supply Chain product.
- Secret patterns and provider validation in Semgrep Secrets.

Sources: [V01: Semgrep Code overview](https://docs.semgrep.dev/semgrep-code/overview) [V02: Semgrep: Run rules](https://docs.semgrep.dev/running-rules) [V03: Semgrep Secrets](https://semgrep.dev/products/semgrep-secrets) [V04: Semgrep plans and capabilities](https://semgrep.dev/pricing/)

**Local use:** Community Edition can run local rules on local files. Platform, Pro, AI, Supply Chain, and Secrets features have separate requirements; do not assume CE parity.

**Catalog limit:** Public registry and readable local rules. Save the actual rules and engine used; public rules are not the complete licensed feature set.

Master category overlap: SECRET, DEP, AUTHZ, INJECT, PARSE, AI, MAINT. This is category overlap, not exact rule coverage.

## 2. Snyk

**Confirmed checks:**

- Snyk Code: source-code security vulnerabilities.
- Snyk Open Source: vulnerable dependencies.
- Snyk Container: vulnerabilities in container images and Kubernetes applications.
- Snyk IaC: insecure Terraform and Kubernetes configuration.

Sources: [V05: Snyk CLI: Getting started](https://docs.snyk.io/developer-tools/snyk-cli/getting-started-with-the-snyk-cli) [V06: Snyk: How Snyk handles your data](https://docs.snyk.io/snyk-data-and-governance/how-snyk-handles-your-data)

**Local use:** A CLI starts scans from a local checkout. Snyk Code uses remote analysis and temporarily caches source. An account, authentication, and supported languages are required.

**Catalog limit:** Product and language coverage are documented. A complete public, versioned list of every active Snyk Code detector: Not found in documents.

Master category overlap: DEP, INJECT, PARSE, IAC, CONTAINER. This is category overlap, not exact rule coverage.

## 3. SonarQube / SonarQube Cloud

**Confirmed checks:**

- Security vulnerabilities and security hotspots that need review.
- Reliability defects and maintainability findings.
- Cyclomatic and cognitive complexity.
- Duplicated lines and blocks.
- Imported test-coverage metrics and configured quality gates.
- Separate conditions for new code and overall code.

Sources: [V07: SonarQube Cloud: Understanding quality gates](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-quality-gates/introduction-to-quality-gates) [V08: SonarQube: Find rules in the product](https://www.sonarsource.com/products/sonarqube/rules/)

**Local use:** IDE and scanner workflows are available. Cloud and self-managed server analysis differ; a local scanner is not proof of fully offline analysis.

**Catalog limit:** The public rule landing page directed users into SonarQube during this review. Confirm active language rules and quality profiles in the selected product.

Master category overlap: TYPES, LOGIC, MAINT, TEST, RELEASE. This is category overlap, not exact rule coverage.

## 4. GitHub Code Security / CodeQL

**Confirmed checks:**

- Data-flow and vulnerability queries for supported languages.
- JavaScript examples include injection, path, request, and browser-related weaknesses; use the language query list for exact coverage.
- Queries can also address correctness, maintainability, and readability; suite selection changes coverage.
- Analysis findings exported through the CodeQL CLI.

Sources: [V09: GitHub: Built-in CodeQL queries](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-queries) [V10: GitHub: CodeQL CLI](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-cli) [V11: CodeQL JavaScript and TypeScript queries](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-queries/javascript-typescript-built-in-queries)

**Local use:** CodeQL CLI creates and analyzes databases locally. Confirm license eligibility for private code and whether the selected language needs a build.

**Catalog limit:** Public language query lists and query sources provide unusually clear rule evidence. Record query-pack versions and suite; do not assume every query is in the default suite.

Master category overlap: INJECT, PARSE, BROWSER, FILES, LOGIC. This is category overlap, not exact rule coverage.

## 5. CodeRabbit

**Confirmed checks:**

- Logic errors, null-pointer errors, race conditions, memory leaks, and security findings in local Git changes.
- Applicable third-party lint and security findings.
- Tool catalog includes secrets, dependency vulnerabilities, IaC, API compatibility, language linting, and CI configuration.
- Structured agent output and review guidance.

Sources: [V12: CodeRabbit CLI](https://docs.coderabbit.ai/cli) [V13: CodeRabbit third-party tools](https://docs.coderabbit.ai/tools) [V14: CodeRabbit tool catalog](https://docs.coderabbit.ai/tools/list) [V15: CodeRabbit CLI network requirements](https://docs.coderabbit.ai/cli/network-requirements)

**Local use:** CLI reviews local changes but hosted reviews require a network connection. Untracked files require the documented include option. PR tool availability is not proof that all tools run in each CLI review.

**Catalog limit:** Public integration catalog and configuration. Complete fixed AI review heuristics: Not found in documents.

Master category overlap: LOGIC, CONCUR, DEP, SECRET, MAINT, API, PIPE. This is category overlap, not exact rule coverage.

## 6. Qodo

**Confirmed checks:**

- Logic correctness and bugs.
- Standards compliance and maintainability.
- Architecture, cross-module impact, and change risk.
- Configured security policies, coding conventions, and governance rules.
- Local change review using Agentic Toolbox.

Sources: [V16: Qodo platform core capabilities](https://docs.qodo.ai/core-concepts/qodo-platform-core-capabilities) [V17: Qodo Agentic Toolbox](https://docs.qodo.ai/agentic-toolbox/agentic-toolbox-overview) [V18: Qodo IDE plugin migration](https://docs.qodo.ai/qodo-ide-plugin-deprecation)

**Local use:** Agentic Toolbox supplies review to Codex, Claude Code, CLI, and MCP workflows. It uses a Qodo account and configured deployment; local access is not a verified offline mode.

**Catalog limit:** Review Standards are configurable. Complete fixed AI detector list: Not found in documents. The retired IDE plugin is not the current local review path.

Master category overlap: LOGIC, MAINT, API, RELEASE. This is category overlap, not exact rule coverage.

## 7. JetBrains Qodana

**Confirmed checks:**

- Probable bugs, dead code, spelling, and code structure inspections.
- Language-specific configured inspections.
- Dependency-license compatibility audit.
- Coverage reports, baselines, and configured analysis profiles.

Sources: [V19: Qodana inspections](https://www.jetbrains.com/help/qodana/code-inspections.html) [V20: Qodana inspection profiles](https://www.jetbrains.com/help/qodana/inspection-profiles.html) [V21: Qodana analysis reports](https://www.jetbrains.com/help/qodana/ui-overview.html) [V22: Qodana starting analysis](https://www.jetbrains.com/help/qodana/inspect-your-code.html)

**Local use:** Supports analysis and local reports. Project setup can pull dependencies. License, linter, cloud integration, and profile determine actual coverage.

**Catalog limit:** Inspectopedia documents inspections. Installed results can list inspection IDs. Starter and recommended profiles differ; do not treat all IDE inspections as enabled Qodana checks.

Master category overlap: TYPES, LOGIC, MAINT, DEP, TEST. This is category overlap, not exact rule coverage.

## 8. DeepSource

**Confirmed checks:**

- Logic errors, null dereferences, races, and resource leaks.
- Injection, insecure cryptography, hardcoded secrets, and security patterns.
- Dead code, unused variables, unnecessary complexity, style, and documentation coverage.
- Inefficient allocations and data structures.
- Dependency vulnerabilities/reachability, licenses, secrets, IaC, and line/branch coverage through applicable products.

Sources: [V23: DeepSource full codebase review](https://docs.deepsource.com/docs/product/full-codebase-review) [V24: DeepSource product capabilities](https://docs.deepsource.com/docs/product) [V25: DeepSource core analyzers](https://docs.deepsource.com/docs/platform/reference/core-analyzers)

**Local use:** The reviewed workflow is repository/service analysis. A documented fully offline local replacement for the full service: Not found in documents.

**Catalog limit:** Analyzer configuration is public. Capture active analyzers, rules, and exclusions. A complete public export of all active service detectors: Not found in documents.

Master category overlap: TYPES, LOGIC, MAINT, PERF, SECRET, DEP, TEST. This is category overlap, not exact rule coverage.

## 9. Socket

**Confirmed checks:**

- Known malware and AI-detected potential malware.
- Possible package-name impersonation and suspicious package metadata.
- Concealed code and insecure HTTP dependency sources.
- Install scripts, native code, network access, and telemetry signals.
- Vulnerability, maintenance, quality, and license alerts in supported ecosystems.

Sources: [V26: Socket alert catalog](https://socket.dev/alerts) [V27: Socket alert types by ecosystem](https://docs.socket.dev/docs/alert-types) [V28: Socket: What to do with alerts](https://docs.socket.dev/docs/what-to-do-with-socket-alerts) [V29: Socket security overview](https://socket.dev/security)

**Local use:** A service-backed dependency review. Socket states that it does not upload your application source. Do not infer that it performs an offline first-party code audit.

**Catalog limit:** Public alert catalog and ecosystem matrix. An install script or network access is a review signal, not proof of malware.

Master category overlap: DEP, PIPE. This is category overlap, not exact rule coverage.

## 10. GitGuardian / ggshield

**Confirmed checks:**

- Supported secret and credential patterns.
- Local file and repository scans.
- Pre-commit, CI, and supported server-side hook scans.
- Publicly documented provider credential types.

Sources: [V30: GitGuardian ggshield getting started](https://docs.gitguardian.com/ggshield-docs/getting-started) [V31: GitGuardian supported credentials](https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/supported_credentials)

**Local use:** ggshield runs locally but uses the GitGuardian API for file scanning. This is not a fully offline detector. Repository scope and workspace-wide endpoint scanning are separate.

**Catalog limit:** Public supported-credential list. This is not a promise that every secret format or unknown credential will be detected.

Master category overlap: SECRET. This is category overlap, not exact rule coverage.

## 11. Checkmarx One

**Confirmed checks:**

- SAST vulnerabilities, IaC configuration risks, and SCA findings.
- Malicious packages where licensed.
- Correlated source/dependency exploit paths.
- API weaknesses identified in API source scanning, with DAST integration.

Sources: [V32: Checkmarx application risk management](https://docs.checkmarx.com/en/34965-311049-application-risk-management.html) [V33: Checkmarx API Security](https://checkmarx.com/product/api-security/)

**Local use:** Development integrations can start service scans. Cloud and licensed modules determine coverage; full offline Checkmarx One parity was not established.

**Catalog limit:** Public product categories and documentation. Complete active proprietary query inventory for a selected tenant: Not found in documents.

Master category overlap: DEP, INJECT, IAC, API. This is category overlap, not exact rule coverage.

## 12. Veracode

**Confirmed checks:**

- Static flaw patterns using application control and data flow.
- Pipeline prescan verification, baseline comparison, and security policy thresholds.
- SCA component inventory, vulnerabilities, malicious packages, and applicable vulnerable-method analysis.

Sources: [V34: Veracode static scanning](https://docs.veracode.com/r/c_static_overview) [V35: Veracode Pipeline Scan](https://docs.veracode.com/r/Pipeline_Scan) [V36: Veracode software composition analysis](https://docs.veracode.com/r/Software_Composition_Analysis)

**Local use:** Pipeline Scan starts locally but uploads a packaged artifact for analysis. Packaging can require compilation. Pipeline Scan does not itself perform SCA; use the separate SCA route.

**Catalog limit:** Public capability and packaging documentation. Complete active internal detector catalog: Not found in documents.

Master category overlap: DEP, INJECT, PARSE, RELEASE. This is category overlap, not exact rule coverage.

## Important findings for this use case

1. **On-machine does not mean offline.** Snyk Code can send source for analysis. GitGuardian's CLI uses its API. Veracode Pipeline Scan uploads an artifact. CodeRabbit hosted CLI reviews need a remote review connection. Qodo local tooling uses the configured Qodo service or deployment. Review data handling before selecting a service.
2. **A change review is not a repository baseline.** A PR or local diff reviewer can miss existing flaws and untracked files. Record the review base, include intended new files, and run full scans where needed.
3. **Quality checks need their own evidence.** Complexity, duplicate code, lint, and coverage add useful signals. They do not establish business correctness, tenant isolation, or test strength.
4. **A warning is not always a defect.** Socket install-script or network-access alerts need context. A security hotspot requires review. AI findings need path and impact validation.
5. **Current documentation matters.** Qodo's specific migration page says its old IDE plugin is retired and points users to Agentic Toolbox. Its documentation index showed a different retirement date. This report relies on the migration page for the product state and does not rely on the disputed exact day.

Sources for these boundaries: [V06: Snyk: How Snyk handles your data](https://docs.snyk.io/snyk-data-and-governance/how-snyk-handles-your-data) [V30: GitGuardian ggshield getting started](https://docs.gitguardian.com/ggshield-docs/getting-started) [V35: Veracode Pipeline Scan](https://docs.veracode.com/r/Pipeline_Scan) [V15: CodeRabbit CLI network requirements](https://docs.coderabbit.ai/cli/network-requirements) [V17: Qodo Agentic Toolbox](https://docs.qodo.ai/agentic-toolbox/agentic-toolbox-overview) [V12: CodeRabbit CLI](https://docs.coderabbit.ai/cli) [V07: SonarQube Cloud: Understanding quality gates](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-quality-gates/introduction-to-quality-gates) [V28: Socket: What to do with alerts](https://docs.socket.dev/docs/what-to-do-with-socket-alerts) [V18: Qodo IDE plugin migration](https://docs.qodo.ai/qodo-ide-plugin-deprecation)

## Recommended practical combination

This is an inference from documented tool scope, not a measured ranking:

- Start with repository-native type checks, lint, formatting checks, and meaningful tests.
- Add local secret detection, a supported SAST rule set, dependency/advisory scanning, and IaC/image checks when applicable.
- Add contextual review by Codex and, if selected, an independent service such as CodeRabbit or Qodo. Validate every material finding.
- Use one deeper analysis platform where it adds coverage. Do not buy every platform merely to duplicate alerts.
- Add local/staging behavior tests and targeted deployed-state checks. Code review cannot confirm the whole deployed system.

Inference: SonarQube, Qodana, and DeepSource add substantial quality signals. Semgrep, CodeQL, Snyk, Checkmarx, and Veracode add security analysis routes. Socket adds dependency behavior signals. GitGuardian adds credential-specific detection. CodeRabbit and Qodo add contextual review. Exact product overlap depends on enabled features and the repository.

## Catalog findings

| Catalog | What is public in the reviewed sources | What must be verified for an actual assessment |
| --- | --- | --- |
| Semgrep | Registry and rule syntax | Selected rules, engine, private rules, licensed features |
| CodeQL | Language query lists and query packs | Suite, pack version, build coverage, licensing |
| Qodana | Inspectopedia and profile documentation | Installed linter, enabled inspections, scope |
| Socket | Alert catalog and ecosystem matrix | Supported alerts and configured policy for the package ecosystem |
| GitGuardian | Supported credential types | Detector applicability, file/history scope, API configuration |
| SonarQube | Product rule entry point and quality-gate documentation | Active rules and quality profile in the selected product |
| Snyk, Checkmarx, Veracode | Product and scanning scope | Complete active proprietary detector inventory: Not found in documents |
| CodeRabbit, Qodo | Tools or configurable standards | Complete fixed AI review heuristic inventory: Not found in documents |
| DeepSource | Analyzer reference and product categories | Complete active service detector export: Not found in documents |

Public lists can change. A catalog entry is not evidence that a rule ran. Retain actual scan configuration and completion reports.

## Research limits

Only official product, documentation, and standards sources support the findings. No repository was supplied or assessed. No scanner was installed, no paid assessment was started, and no application code was uploaded. Prices, plan comparisons, and operating-system compatibility are not presented as a final purchase recommendation. Check those details before selecting a service.

Several providers use broad security labels. This report does not expand those labels into unverified exact detectors. Full proprietary catalogs, tenant configuration, and per-run behavior remain unverified where noted.
