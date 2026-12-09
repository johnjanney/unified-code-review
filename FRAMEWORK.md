# Unified code review framework

Version **2.0**. Created **18 November 2026**.

## Purpose and boundaries

Use one control catalog and one evidence ledger for code written by Codex, Claude Code, or a person. This framework merges the earlier 264 master checks with all 178 Aikido tasks through a documented crosswalk. It preserves overlapping objectives once and records provider-specific setup as unused.

The default method uses agent reasoning, file inspection, built-in shell search, Git where already available, and already installed language runtimes or project tests. **Do not install or invoke additional assessment products, vendor APIs, scanner plugins, MCP servers, or external review services.** Do not download packages or rules to complete a review. Existing project tests and compiler checks can run if their dependencies are already available and their scripts have been inspected. If the environment lacks even those facilities, complete source review and record missing execution evidence.

This is not a claim that all computation remains offline. Codex and Claude Code use their existing configured execution and model services. The policy prevents adding assessment services; it does not change those products' data handling.

## What can be reproduced

| Objective | Agent-led method | Limit |
| --- | --- | --- |
| Known dangerous coding patterns | Search entry points and dangerous operations, then trace data across files | Not an exhaustive SAST rule engine or full program model |
| Authentication, ownership, and tenant isolation | Trace checks; write and run local negative tests | Only inspected paths and executed cases are supported |
| Secrets | Inspect candidate strings in files and available history | Unknown formats and liveness remain uncertain |
| Dependencies | Inventory resolved versions and inspect available package code/records | No current CVE feed or complete malware intelligence |
| IaC and deployment defaults | Inspect local definitions and supplied resolved values | Does not confirm cloud deployment state |
| Logic, concurrency, quality, and tests | Review invariants, interfaces, assertions, resource paths, and bounded local cases | No deterministic full lint, formal verification, or numeric coverage unless measured |
| Browser/API behavior | Exercise a local app using available facilities | Does not reproduce remote DAST, edge behavior, or autonomous live pentesting |
| Runtime protection and monitoring | Inspect configuration; run harmless local probes | Does not install a firewall, discover assets continuously, or monitor attacks |

These limits follow the scope of the earlier research, not a new product benchmark. Aikido's separate source, domain, API, cloud, pentest, and runtime functions are documented in the supplied source report. [Aikido source report](references/aikido-research.md)

## One catalog, separate evidence

Use [CONTROLS.md](CONTROLS.md) for reading and [controls.json](controls.json) for recorded requirements. Use [AIKIDO-CROSSWALK.md](AIKIDO-CROSSWALK.md) to trace the Aikido tasks. The other 12 services remain research sources; none is required to execute this workflow. Earlier documents in references/ are background research. Their installation and service recommendations are not execution instructions for this framework.

Do not convert a vendor feature name into a claim of detection. For example, manually inspecting dependency names is not SCA with current vulnerability intelligence. Source inspection of headers is not a deployed header test. An AI reviewer cannot certify its own output as vulnerability-free.

Evidence levels:

- **SOURCE_REVIEW**: exact file and line or range, reviewed path, assumptions, and reasoning.
- **LOCAL_TEST**: exact command, tested version, fixture, assertion, result, and exit code.
- **LOCAL_RUNTIME**: local target identity and actual request/response or interaction evidence.
- **PROVIDED_EXTERNAL**: dated, scoped records supplied by the user. Their relevance and authenticity must be assessed.
- **HUMAN_DECISION**: named decision, rationale, scope, and date.

Evidence levels are different kinds of support, not interchangeable grades. A local behavior test can support its assertion without proving production state. A source review can find a defect without a runnable application, but a supposed exploit must be labeled unconfirmed until evidence supports it.

## Result rules

Use PASS, FAIL, NOT_APPLICABLE, NOT_TESTED, or BLOCKED for each control. Keep suspected and confirmed findings separate. A confirmed severe defect blocks a favorable local review decision. A possible finding needs investigation and must not be silently suppressed.

PASS requires evidence for every required mode. A checkbox, confident statement, search with zero hits, or a missing tool is not sufficient. An exception never changes FAIL to PASS. If a fact is absent, write **“Not found in documents.”** Explain the consequence.

No aggregate security score is used. A high score could hide one critical access defect or one required test that did not run.

## Workflow

| Step | Action | Saved output |
| --- | --- | --- |
| WF01 — Establish scope | Record repository/commit/working-tree state, stacks, roles, data, and entry points | Scope and file inventory |
| WF02 — Plan evidence | Select applicable controls, allowed execution, local test facilities, external inputs, and limitations | Control plan and gap ledger |
| WF03 — Inspect structure | Review dependencies, secrets, agent settings, pipelines, infrastructure, and test configuration | Reviewed-file ledger and candidates |
| WF04 — Trace behavior | Follow entry points through identity, permissions, validation, storage, side effects, and outputs | File/line findings and path notes |
| WF05 — Challenge locally | Write or run bounded local positive/negative tests, failure cases, and representative workflows | Commands, assertions, redacted results |
| WF06 — Validate findings | Challenge each candidate, check callers and guards, establish impact, and remove false positives with reasons | Confirmed/suspected finding register |
| WF07 — Evaluate the gate | Check findings, missing evidence, and exceptions against the chosen scope | Local review decision and external gaps |
| WF08 — Fix and retest | If authorized, apply focused fixes and regression tests; rerun affected work | Fixes, retests, updated evidence |
| WF09 — Maintain | Reassess after changes or new supplied evidence; assign alert and incident ownership | Next review triggers and owners |

Do the steps sequentially in one agent session or in explicit review phases. This framework does not require subagents. Keep progress by control ID so that context loss or a session change does not restart the review or erase gaps.

## Review profiles

**Baseline:** Review all applicable local controls in the full repository. Inventory external-evidence and human controls and leave unresolved ones visible. Review in file or service batches; keep a saved ledger.

**Change:** Inspect the diff, intended new files, callers, tests, shared helpers, configuration, and affected security boundaries. Reuse old evidence only after verifying its commit/file identity and relevance. Unchanged files do not automatically prove unchanged behavior.

**Release:** Run the baseline or a justified current baseline plus change review. Verify the selected artifact and critical workflows. Keep external unknowns and required human decisions visible. The local review can be complete while release assurance remains incomplete.

**Incident or high-risk change:** Reassess affected credentials, access policies, dependencies, parsers, payment logic, migrations, and agent tool permissions. Do not rotate credentials or modify external systems without existing authorization.

## Decisions

Report **LOCAL_REVIEW_INCOMPLETE** if an applicable local control lacks required evidence, is blocked, or failed. Report **LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE** only if all applicable local controls pass or have justified NOT_APPLICABLE results and no unresolved material candidate remains.

Report external assurance separately: **EXTERNAL_EVIDENCE_INCOMPLETE** while any applicable external control is unresolved. Human approval and legal compliance are not granted by this framework. Neither decision means that all vulnerabilities were eliminated.

## Dependency-free checks in practice

Use file search to locate likely operations, then read context and trace callers. Search terms should come from the actual stack: route registration, auth helpers, raw queries, shell execution, unsafe render functions, deserializers, URL fetches, filesystem writes, and privileged SDK clients. Keyword absence is not a pass. Aliases, wrappers, generated dispatch, and dynamic behavior can hide an operation.

For tests, prefer existing fixtures. If no test framework is present, use the installed runtime's standard assertions or a small standard-library harness. Use temporary directories, loopback-only services, dummy credentials, controlled failures, and bounded case generators. Do not send payloads to production or external hosts. Preserve failed cases as regressions when fixing is authorized.

For quality, review explicit criteria: behavior matches requirements; callers retain contracts; branches handle failures; resources close; retries are bounded; shared state is protected; design is understandable; tests contain meaningful assertions. Do not invent lint results, type-check results, coverage percentages, performance improvements, or sanitizer results.

## Findings and deduplication

Group alerts that share the same root cause and affected code path, but retain all supporting control and source IDs. Do not merge different endpoints, tenant boundaries, or vulnerable operations merely because their weakness labels match. Record title, location, input path, preconditions, expected/actual behavior, impact, confidence, evidence, proposed fix, and retest.

If independent review is wanted, a second Codex or Claude Code session can challenge the saved findings and code. It must inspect the evidence itself; model agreement is not proof. The framework works with either agent alone and does not require using both.

## Adopt in a repository

Copy this folder into an approved location such as `docs/code-assurance/`. Add the short pointer from [AGENTS.append.md](AGENTS.append.md) to the repository's existing AGENTS.md. Add [CLAUDE.append.md](CLAUDE.append.md) to existing CLAUDE.md if used. Merge pointers; do not replace project instructions. Adjust paths if installed elsewhere.

Codex documents project guidance through AGENTS.md. Claude Code documents persistent project instructions through CLAUDE.md and current supported AGENTS.md behavior. Keep the shared procedure in this folder rather than duplicating the full catalog in instruction files. These instructions guide agents; they are not an enforced runtime gate. [Codex guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md) [Claude Code guidance](https://code.claude.com/docs/en/memory)

Run the request in [REVIEW-REQUEST.md](REVIEW-REQUEST.md). Copy assessment-template.json for each run. The included standard-library validator checks ledger structure and evidence fields; it does not analyze application code or determine whether evidence is true.

## Known non-reproduced functions

Current CVE databases, comprehensive malware intelligence, provider credential validation, externally discovered assets, live DNS and breach monitoring, actual cloud/cluster settings, proprietary full-program engines, autonomous live pentesting, runtime firewall enforcement, and continuous monitoring are not reproduced. Their objectives are retained as explicit controls or gaps. Full proprietary rule catalogs: **Not found in documents.**

No repository assessment has been run in creating this framework. All template controls start NOT_TESTED.
