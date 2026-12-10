# Decisions

Last updated: 2026-12-10 · Framework version: 3.0.0

This file is an append-only log of significant decisions made by the coding agent or the owner about this framework, with the reasoning, so later sessions don't reopen them. Never edit an Accepted entry's decision text. Supersede it with a new entry. Log a decision when it changes behavior, schema, policy, or structure, or when a reasonable maintainer could have chosen differently.

## Entry template

```markdown
## D-001 — <short title>
- Date: YYYY-MM-DD · Status: Proposed | Accepted | Superseded by D-0xx
- Decided by: <agent/model + session date> | <owner>
- Context: <the problem; link Q-/A-/F- items>
- Decision: <what was chosen>
- Alternatives considered: <option — why rejected>
- Consequences: <what this commits us to; what gets harder>
- Related: <links>
```

---

## Log

<a id="d-001"></a>
## D-001 — No additional third-party assessment tools or services
- Date: 2026-11-18 · Status: Superseded by [D-015](#d-015) (2026-12-08)
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: FRAMEWORK.md: "Do not install or invoke additional assessment products, vendor APIs, scanner plugins, MCP servers, or external review services." controls.json: `execution_policy: "No additional third-party assessment tools or services"`.
- Decision: Reviews use only agent reasoning, file inspection, built-in shell search, Git, and already-installed runtimes or project tests. No additional third-party assessment tools or services, paid or free.
- Alternatives considered: Not established by available evidence.
- Consequences: The framework relies entirely on the reviewing agent's inspection, local tests, and local runtime checks. This creates a coverage gap for CVE databases and deep pattern matching unless revisited via [Q-01](OPENQUESTIONS.md#q-01).
- Related: [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01), [A-003](ASSUMPTIONS.md#a-003). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-002"></a>
## D-002 — No aggregate security score
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: FRAMEWORK.md: "A high score could hide one critical access defect or one required test that did not run."
- Decision: No aggregate security score. Each control gets PASS, FAIL, NOT_APPLICABLE, NOT_TESTED, or BLOCKED, based on evidence.
- Alternatives considered: Not established by available evidence.
- Consequences: Reviews produce binary/categorical outcomes per control rather than a single summary grade.
- Related: [FRAMEWORK.md](../framework/FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-003"></a>
## D-003 — Five distinct evidence kinds
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Different controls require different verification methods (code, test, runtime, external, human).
- Decision: Establish five distinct evidence kinds (`SOURCE_REVIEW`, `LOCAL_TEST`, `LOCAL_RUNTIME`, `PROVIDED_EXTERNAL`, `HUMAN_DECISION`) that are not interchangeable grades.
- Alternatives considered: Not established by available evidence.
- Consequences: PASS requires evidence matching every required mode for a given control.
- Related: [F-07](PROJECT-UPDATE-BRIEF.md#32-medium), [R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-004"></a>
## D-004 — Preserve original master control IDs and wording
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: The catalog evolves from earlier checklists and Aikido task mappings.
- Decision: Preserve the 264 original master IDs and record the original wording in `original_requirement`.
- Alternatives considered: Not established by available evidence.
- Consequences: Control IDs reflect historical lineages rather than strict alphabetical or categorical order.
- Related: [AIKIDO-CROSSWALK.md](../reference/AIKIDO-CROSSWALK.md), [R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-005"></a>
## D-005 — Vendor equivalence not claimed
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Agent-led review can reproduce many review objectives but not proprietary engines, current intelligence feeds, provider validation, remote monitoring, or runtime protection (README.md, FRAMEWORK.md).
- Decision: Assign `vendor_equivalence: NOT_CLAIMED` and a `coverage_limit` to every control.
- Alternatives considered: Not established by available evidence.
- Consequences: No PASS result may be described as equivalent to a vendor scanner; the gaps are kept as explicit controls (INTEL, SURFACE) or limitations.
- Related: [FRAMEWORK.md](../framework/FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-006"></a>
## D-006 — Separate local and external assurance decisions
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Local review cannot always verify external deployment constraints.
- Decision: Keep local review decisions separate from external evidence.
- Alternatives considered: Not established by available evidence.
- Consequences: Review reports explicitly distinguish between local assurance and provided external evidence.
- Related: [FRAMEWORK.md](../framework/FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-007"></a>
## D-007 — Single-agent execution model
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: FRAMEWORK.md: "This framework does not require subagents." A second Codex or Claude Code session may optionally challenge saved findings.
- Decision: Subagents are not required; the framework works fully with a single reviewing agent.
- Alternatives considered: Not established by available evidence.
- Consequences: The instructions accommodate single-agent execution while allowing optional verification roles.
- Related: [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-008"></a>
## D-008 — Identical pointer files for Codex and Claude Code
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Different AI coding assistants read different instruction file names upon startup.
- Decision: Ship identical pointer files for Codex (`AGENTS.md`) and Claude Code (`CLAUDE.md`).
- Alternatives considered: Not established by available evidence.
- Consequences: Two identical files must be kept in sync by hand. Claude Code may be able to import AGENTS.md directly; verify before consolidating (F-17).
- Related: [F-17](PROJECT-UPDATE-BRIEF.md#33-low). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-009"></a>
## D-009 — Adopt Semantic Versioning 2.0.0 and Keep a Changelog 1.1.0
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (requested SemVer) + Claude Code (Opus 5.5) chose Keep a Changelog format.
- Context: The project lacked explicit versioning rules and change tracking.
- Decision: Adopt Semantic Versioning 2.0.0 for framework releases and Keep a Changelog 1.1.0 conventions for `CHANGELOG.md`.
- Alternatives considered: Unversioned rolling releases or calendar versioning (CalVer) — rejected because SemVer clearly communicates breaking changes to control schemas and validators.
- Consequences: All future changes must adhere to SemVer rules and be logged in `CHANGELOG.md`.
- Related: [VERSIONING.md](VERSIONING.md), [CHANGELOG.md](CHANGELOG.md).

<a id="d-010"></a>
## D-010 — Project-management docs live in docs/, separate from the installable framework payload
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner requested `/docs/`; agent recommended keeping project docs out of the folder copied into target repos.
- Context: Mixing framework controls with project management briefs, decisions, and assumptions pollutes target repositories when adopters copy the framework folder.
- Decision: Place all project management and administrative documentation in `docs/`, separate from the installable `framework/` folder.
- Alternatives considered: Keeping all files flat in the repository root — rejected because copying the root directory into target repos brings internal project tracking files along with the framework.
- Consequences: Until the [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10) directory restructure is completed, adopters copying "the framework folder" must explicitly exclude `docs/`.
- Related: [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), [INSTRUCTIONS.md](INSTRUCTIONS.md), [F-10](PROJECT-UPDATE-BRIEF.md#32-medium).

<a id="d-011"></a>
## D-011 — CHANGELOG.md is located in docs/ rather than the repository root
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner request; alternative was root (common convention).
- Context: Standard project convention often places CHANGELOG.md at the repository root, but repository structure separates administrative docs from the installable framework.
- Decision: Locate `CHANGELOG.md` inside `docs/` alongside the other project governance files.
- Alternatives considered: Placing `CHANGELOG.md` at the repository root — rejected to keep all project management and tracking records consolidated under `docs/`.
- Consequences: Users and tools looking for the changelog at the root must follow the link from `README.md`.
- Related: [CHANGELOG.md](CHANGELOG.md), [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10).

<a id="d-012"></a>
## D-012 — Retroactively version the existing state as 2.0.0 and tag commit d468486
- Date: 2026-12-08 · Status: Accepted
- Decided by: Proposed by Claude Code (Opus 5.5); owner approved and the tag was created on 2026-12-08 ([R-01](PROJECT-UPDATE-BRIEF.md#r-01--tag-the-baseline-before-changing-anything-v200--f-16)).
- Context: The framework has an internal version label of 2.0 in `FRAMEWORK.md` and `controls.json`, but no git tag exists for the repository state at commit `d468486`.
- Decision: Create an annotated git tag `v2.0.0` at commit `d468486` to establish an immutable baseline.
- Alternatives considered: Starting at version `0.1.0` or `1.0.0` — rejected because internal files already designate version 2.0.
- Consequences: Establishes a fixed historical reference point for all subsequent changes. Annotated tag `v2.0.0` created on `d468486` on 2026-12-08 and pushed to `origin`. The documentation set (commit 9c1725c and later) is not part of v2.0.0 and ships in v2.0.1.
- Related: [R-01](PROJECT-UPDATE-BRIEF.md#r-01--tag-the-baseline-before-changing-anything-v200--f-16), [F-16](PROJECT-UPDATE-BRIEF.md#33-low).

<a id="d-013"></a>
## D-013 — ID conventions for project docs
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5).
- Context: Project documents need unambiguous, stable identifiers for cross-referencing.
- Decision: Use `D-` for decisions, `A-` for assumptions, `Q-` for open questions, with two-digit or three-digit zero-padded numbers (e.g., `Q-01`, `D-001`, `A-001`). Reserve `R-` and `F-` for the project update brief. IDs are never reused or renumbered.
- Alternatives considered: Unstructured bullet points or sequential numbering without category prefixes — rejected because explicit prefixes prevent ambiguity when cross-linking between documents.
- Consequences: All new decisions, assumptions, and open questions must follow the established prefix and numbering convention.
- Related: [OPENQUESTIONS.md](OPENQUESTIONS.md), [ASSUMPTIONS.md](ASSUMPTIONS.md).

<a id="d-014"></a>
## D-014 — Recommendations R-01–R-21 remain Proposed until owner acceptance
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5).
- Context: The project update brief proposes 21 recommendations spanning hygiene, validator fixes, new profiles, and architecture changes.
- Decision: Treat all recommendations in PROJECT-UPDATE-BRIEF.md as Proposed until the owner explicitly accepts them; each accepted recommendation will be converted into a formal decision entry (`D-xxx`) when implemented.
- Alternatives considered: Automatically adopting all recommendations immediately — rejected because framework changes require owner consent and decision tracking.
- Consequences: Development proceeds strictly against owner-approved items via the roadmap.
- Related: [PROJECT-UPDATE-BRIEF.md](PROJECT-UPDATE-BRIEF.md), [OPENQUESTIONS.md](OPENQUESTIONS.md).

<a id="d-015"></a>
## D-015 — Allow optional local open-source tools and free advisory lookups (Tier 2)
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-01](OPENQUESTIONS.md#q-01)), following the Claude Code (Opus 5.5) recommendation
- Context: The v2.0 policy ([D-001](#d-001)) banned all third-party assessment tools, though the owner's actual constraint is no paid review subscriptions ([A-003](ASSUMPTIONS.md#a-003)). This left two gaps: no current dependency-vulnerability (CVE) data and no exhaustive rule-based pattern matching.
- Decision: Add an optional Tier 2. Free, local, open-source tools (e.g. gitleaks, semgrep CE, bandit, PHPCS with WordPress Coding Standards) and free advisory-lookup tools (e.g. osv-scanner, `npm audit`, `pip-audit`, `composer audit`) may be used, each turned on per run. Only package names and versions may leave the machine (to public advisory databases). Tier 1, which uses no tools, remains the default and must stay fully usable on its own.
- Alternatives considered: Stay tool-free (A) — leaves both gaps open. Offline tools only (B) — leaves the CVE gap open.
- Consequences: Tool output is recorded as a separate evidence kind (planned `LOCAL_TOOL`). It never replaces agent tracing, and every hit is triaged. When [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) is implemented, update FRAMEWORK.md, REVIEW-REQUEST.md, the append files, and `execution_policy` in controls.json. Tools needing accounts or tokens are out of scope until [Q-13](OPENQUESTIONS.md#q-13) is answered. Paid services remain excluded.
- Related: [D-001](#d-001), [Q-01](OPENQUESTIONS.md#q-01), [Q-13](OPENQUESTIONS.md#q-13), [A-003](ASSUMPTIONS.md#a-003).

<a id="d-016"></a>
## D-016 — Install via one central clone per machine, with an optional copy script
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-02](OPENQUESTIONS.md#q-02)), following the Claude Code (Opus 5.5) recommendation
- Context: Copying the framework into every repository adds about 500 KB per repo and lets versions drift ([F-10](PROJECT-UPDATE-BRIEF.md#32-medium)).
- Decision: Each machine (macOS, WSL) keeps one clone of this repository at the same path, set to a release tag. Target repos point to it from their `CLAUDE.md` / `AGENTS.md`. A copy script installs a chosen version into a repo when that repo must be self-contained.
- Alternatives considered: Copy into each repo (A) — drift and duplication. Central clone without a copy script (B) — no option for repos that must be self-contained.
- Consequences: Part of [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10) (v3.0.0, a MAJOR change because install paths change). The exact path is fixed during implementation (candidate: `~/tools/unified-code-review`). Ledgers must record the framework tag used. Claude Code may need the path added via `additionalDirectories` or `--add-dir`. INSTRUCTIONS.md must cover both install modes.
- Related: [Q-02](OPENQUESTIONS.md#q-02), [D-010](#d-010), [A-008](ASSUMPTIONS.md#a-008).

<a id="d-017"></a>
## D-017 — Only P0 and P1 controls block local review completion
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-03](OPENQUESTIONS.md#q-03)), following the Claude Code (Opus 5.5) recommendation
- Context: Under v2.0, every applicable control, including the 20 P2 quality controls, must PASS or be justified NOT_APPLICABLE, so nearly every review ends `LOCAL_REVIEW_INCOMPLETE` ([F-01](PROJECT-UPDATE-BRIEF.md#31-high)).
- Decision: `LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE` will require every applicable P0 and P1 control to PASS or be justified NOT_APPLICABLE, with no unresolved material finding. P2 results are reported but don't block.
- Alternatives considered: Keep P2 blocking (A) — the decision becomes meaningless in practice. Only P0 blocks (C) — too loose for a security-first framework.
- Consequences: This changes the gate logic, so it is MAJOR under [VERSIONING.md](VERSIONING.md) and ships with ledger schema v3 ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), v3.0.0). Until then the v2.x rule stands. FRAMEWORK.md, the validator, INSTRUCTIONS.md, and tests change together.
- Related: [Q-03](OPENQUESTIONS.md#q-03).

<a id="d-018"></a>
## D-018 — Hunt packs: layered language and platform packs, ordered by the owner's actual stacks
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-04](OPENQUESTIONS.md#q-04): the four surveyed stacks "plus any other stacks you recommend"); Claude Code (Opus 5.5) chose the layered structure and the additional packs
- Context: The brief assumed JS/Python apps on Supabase/Firebase ([A-005](ASSUMPTIONS.md#a-005)). A 2026-12-08 survey of the owner's local projects found mainly WordPress/WooCommerce PHP plugins, plus Shopify apps, a Tauri desktop app, Python projects, and several projects that call LLM APIs.
- Decision: Build hunt packs in two layers. Language base packs: PHP, JavaScript/TypeScript (including React and Node), Python, Rust. Platform packs: WordPress/WooCommerce, Shopify apps (Remix, Express, Prisma), Tauri. Plus one cross-cutting pack for LLM API integrations. Build order: (1) PHP + WordPress/WooCommerce, (2) JS/TS, (3) Shopify apps, (4) LLM API integrations, (5) Rust + Tauri, (6) Python.
- Alternatives considered: The brief's original list (Next.js/React, Supabase, Firebase, Express, FastAPI, Flask/Django) — mostly unused by the owner. One flat pack per framework — would duplicate shared language patterns across packs.
- Consequences: [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03) scope changes accordingly. Platform packs reference their base pack instead of repeating it. The vibe profile ([R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02)) should be checked against WordPress failure modes (nonces, capability checks, `wp_ajax_nopriv_*`, REST `permission_callback`, `$wpdb->prepare`, output escaping). If a pack reveals risks that generic controls can't express, propose platform-specific controls as a MINOR change.
- Related: [Q-04](OPENQUESTIONS.md#q-04), [A-005](ASSUMPTIONS.md#a-005), [A-011](ASSUMPTIONS.md#a-011).

<a id="d-019"></a>
## D-019 — License the framework under AGPL-3.0-only
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-10](OPENQUESTIONS.md#q-10)); Claude Code (Opus 5.5) laid out the options
- Context: The owner wanted the framework to stay free and open source and to keep anyone from copying it and charging for it. No OSI-approved open-source license can forbid selling (Open Source Definition, criterion 1). Licenses that forbid selling (PolyForm Shield or Noncommercial, CC BY-NC-SA) are source-available, not open source.
- Decision: License the repository under the GNU Affero General Public License v3.0, "only" variant (SPDX: `AGPL-3.0-only`). The official text from gnu.org is in `LICENSE`, with a copyright and license notice in README.md.
- Alternatives considered: MIT or Apache-2.0 — allow closed-source resale. GPL-3.0 — doesn't cover offering the framework as a hosted service. PolyForm Shield 1.0.0 — forbids resale but isn't open source. PolyForm Noncommercial / CC BY-NC-SA — also block business use; CC licenses aren't recommended for software.
- Consequences: Anyone may use, modify, and even sell the framework, but any distributed or network-hosted version must be released under AGPL-3.0 with its full source, so it can't be made proprietary. The license doesn't stop resale legally; it makes resale unattractive. Copyright notice: "Copyright (C) 2026 John Janney". Chose "only" over "or later" so future FSF license versions don't apply automatically; switching requires a new decision. Enforceability depends on copyright ownership: much of the content was AI-generated, and purely AI-generated material may not be copyrightable under current US Copyright Office guidance, though human selection, arrangement, and edits can be. The project name isn't protected by the license; that would need trademark protection. Not legal advice. Per-file SPDX headers on scripts are added as each script is next edited.
- Related: [Q-10](OPENQUESTIONS.md#q-10), [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14).

<a id="d-020"></a>
## D-020 — Scope v2.0.1 to changes that qualify as a PATCH
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), applying [VERSIONING.md](VERSIONING.md)
- Context: The brief's R-03 placed validator checks for decision values, findings, and `finding_ids` (V3–V5) in v2.0.1. VERSIONING.md classifies stricter validation as MINOR at least, and MAJOR if it rejects well-formed ledgers v2.0 accepted. It also classifies a new tool (the proposed `tools/catalog_stats.py`) as MINOR.
- Decision: v2.0.1 contains only PATCH-level changes: repository hygiene, license, maintainer instructions, documentation, tests, and validator fixes that turn crashes into clean errors (V1, V2). Behavior for every ledger v2.0 could process is unchanged, which differential fuzzing confirmed. V3 and V4 move to v2.1.0. V5's "FAIL requires a linked finding" may reject ledgers v2.0 accepted, so it moves to ledger schema v3 (v3.0.0). Instead of a stats tool, a test checks the counts in package-validation.json against the catalog. Its `validator_checks_passed` field can't be reproduced and is kept only as a historical record.
- Alternatives considered: Release everything as v2.1.0 — rejected because hygiene and crash fixes are worth shipping now as a PATCH. Bend VERSIONING — rejected; the policy is new and should be followed from the start.
- Consequences: R-03 is split across v2.0.1, v2.1.0, and v3.0.0. Exit code 2 now also covers a top-level non-object, which v2.0 crashed on (exit 1 with a traceback).
- Related: [R-03](PROJECT-UPDATE-BRIEF.md#r-03--fix-validator-crashes-and-gaps-v201-non-breaking-items--f-06), [F-06](PROJECT-UPDATE-BRIEF.md#32-medium).

<a id="d-021"></a>
## D-021 — Maintainer instructions live in AGENTS.md; CLAUDE.md imports it
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5)
- Context: R-02 called for repo-level instructions for agents maintaining the framework. Codex reads AGENTS.md; Claude Code reads CLAUDE.md and supports `@path` imports.
- Decision: Keep one set of rules in `AGENTS.md`. `CLAUDE.md` contains a one-line `@AGENTS.md` import. Both state that they apply only to this repository, because someone copying the whole folder into a target repository could otherwise pick them up as nested instructions.
- Alternatives considered: Two identical files — they would drift, as the `*.append.md` pair could.
- Consequences: Edit maintainer rules only in AGENTS.md. Target-repo guidance stays in FRAMEWORK.md and the `*.append.md` pointers.
- Related: [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14), [D-008](#d-008).

<a id="d-022"></a>
## D-022 — LF line endings everywhere, enforced by .gitattributes
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5)
- Context: Every v2.0 text file had CRLF line endings, and the framework runs on macOS and Linux/WSL ([F-12](PROJECT-UPDATE-BRIEF.md#33-low), [A-006](ASSUMPTIONS.md#a-006)).
- Decision: `.gitattributes` sets `* text=auto eol=lf`, plus explicit rules for `.md`, `.json`, `.py`, `.sh`, and LICENSE. Existing files were converted in one commit that changed nothing else.
- Alternatives considered: `eol=native` — Windows checkouts would get CRLF again, which breaks copy-pasted shell commands.
- Consequences: Windows checkouts also get LF. `git blame` on v2.0 lines skips the normalization commit only if told to (`--ignore-rev`).
- Related: [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14).

<a id="d-023"></a>
## D-023 — Topic branches, fast-forward merges, annotated unsigned tags
- Date: 2026-12-08 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), applied with owner approval of each merge and push
- Context: VERSIONING.md asked for the branching policy and the tag-signing choice to be recorded when first applied.
- Decision: Work happens on short-lived topic branches (e.g. `chore/v2.0.1`). `main` only moves by fast-forward. Releases are annotated tags created from `main`. Tags are not signed because no signing key is configured; the owner can revisit this.
- Alternatives considered: Merge commits — unnecessary for a solo repository. Signed tags — need key setup first.
- Consequences: Linear history; tags `v2.0.0` and `v2.0.1` are annotated and unsigned.
- Related: [VERSIONING.md](VERSIONING.md).

<a id="d-024"></a>
## D-024 — Scope of v2.1.0: owner accepts R-04–R-09a, R-11, R-12, and validator checks V3/V4
- Date: 2026-12-08 · Status: Accepted (its "`vibe` tag on existing controls" detail superseded by [D-027](#d-027), 2026-12-09)
- Decided by: Owner, during the v2.1.0 walkthrough; recommendations by Claude Code (Opus 5.5)
- Context: Under [D-014](#d-014), each recommendation in the brief needs owner acceptance. The owner reviewed the v2.1.0 candidates in four groups.
- Decision: v2.1.0 will contain:
  - [R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02), **adjusted for WordPress**: a core list of high-yield controls, plus the controls that each stack's hunt pack feeds (for WordPress: CSRF/nonces, capability checks, `$wpdb->prepare`, output escaping). Controls for stacks not in use become NOT_APPLICABLE. A completed profile reports the new decision value `LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE`, never the full-review value.
  - [R-05](PROJECT-UPDATE-BRIEF.md#r-05--new-controls-for-vibe-code-failure-modes-v210--f-03): the new controls, plus a `vibe` tag on existing controls, using the version-aware validation in [D-026](#d-026).
  - [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03): two hunt packs, PHP + WordPress/WooCommerce and JavaScript/TypeScript. The Shopify, LLM API, Rust + Tauri, and Python packs follow in v2.2.0 ([D-018](#d-018)).
  - [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08): report and finding templates using the severity scale in [D-025](#d-025). Validator checks V3 (decision values) and V4 (findings structure), deferred from v2.0.1 by [D-020](#d-020).
  - [R-08](PROJECT-UPDATE-BRIEF.md#r-08--stop-telling-agents-to-read-controlsjson-v210--f-02) and [R-09a](PROJECT-UPDATE-BRIEF.md#r-09a--wording-fix-v210--f-15): point agents at CONTROLS.md or `catalog.py` instead of controls.json; replace "Not found in documents." with "Not established by available evidence."
  - [R-09](PROJECT-UPDATE-BRIEF.md#r-09--ledger-helper-v210--f-01): `ledger.py`.
  - [R-11](PROJECT-UPDATE-BRIEF.md#r-11--safe-execution-protocol-for-untrusted-repositories-v210--f-05): safe-execution protocol.
  - [R-12](PROJECT-UPDATE-BRIEF.md#r-12--defend-the-reviewer-against-prompt-injection-v210--f-03-f-04): defense of the reviewer against prompt injection.
- Alternatives considered (by the owner): the brief's original Supabase-oriented profile; a profile without new controls until v3.0.0; one hunt pack, or all six; templates without validator checks; deferring any group.
- Consequences: Each item gets its own implementation entry (control IDs, file paths) in this log and in the CHANGELOG when built. V5 ("FAIL requires a linked finding") stays in v3.0.0. Before release, check every v2.1.0 change against VERSIONING.md: it must be MINOR, so v2.0.x ledgers must still validate.
- Related: [R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02), [R-05](PROJECT-UPDATE-BRIEF.md#r-05--new-controls-for-vibe-code-failure-modes-v210--f-03), [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03), [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08), [R-08](PROJECT-UPDATE-BRIEF.md#r-08--stop-telling-agents-to-read-controlsjson-v210--f-02), [R-09](PROJECT-UPDATE-BRIEF.md#r-09--ledger-helper-v210--f-01), [R-09a](PROJECT-UPDATE-BRIEF.md#r-09a--wording-fix-v210--f-15), [R-11](PROJECT-UPDATE-BRIEF.md#r-11--safe-execution-protocol-for-untrusted-repositories-v210--f-05), [R-12](PROJECT-UPDATE-BRIEF.md#r-12--defend-the-reviewer-against-prompt-injection-v210--f-03-f-04), [D-020](#d-020).

<a id="d-025"></a>
## D-025 — Findings use a 5-level severity scale with written rationale
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner (answer to [Q-07](OPENQUESTIONS.md#q-07)), following the Claude Code (Opus 5.5) recommendation
- Context: P0/P1/P2 rank controls, not findings. v2.0 has no severity model for findings ([F-08](PROJECT-UPDATE-BRIEF.md#32-medium)).
- Decision: Every finding records a severity of Critical, High, Medium, Low, or Info, based on impact × exploitability (with preconditions considered), plus a one-line rationale. Confidence is recorded separately as Confirmed, Likely, or Possible.
- Alternatives considered: CVSS — standard and comparable across tools, but it has many inputs that AI reviewers score inconsistently; overkill for solo review.
- Consequences: The finding template, the V4 validator check, and the report template (findings grouped by severity) use this scale. A mapping to CVSS can be added later if needed. Defining when a severity level blocks the local decision is part of ledger schema v3 ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), [D-017](#d-017)).
- Related: [Q-07](OPENQUESTIONS.md#q-07), [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08).

<a id="d-026"></a>
## D-026 — Version-aware ledger validation: new controls carry `added_in`
- Date: 2026-12-08 · Status: Accepted
- Decided by: Owner accepted Claude Code's (Opus 5.5) proposal during the v2.1.0 walkthrough
- Context: Under ledger schema 2.x, the validator requires every catalog ID in every ledger. Adding any control would make every existing ledger invalid, which [VERSIONING.md](VERSIONING.md) classifies as MAJOR.
- Decision: Every control added after 2.0.0 gets an `added_in` field (e.g. `"2.1.0"`). The validator reads the ledger's `framework_version` and doesn't require rows for controls whose `added_in` is newer. A ledger may still include those rows. Controls without `added_in` are 2.0.0 controls.
- Alternatives considered: Defer new controls to v3.0.0, when ledgers list only their profile's controls — rejected, because it delays coverage of AI-specific failures, the project's top priority.
- Consequences: Adding controls becomes a MINOR change under ledger schema 2.x as well; update VERSIONING.md §3 when this is implemented. Ledgers must state an accurate `framework_version`. A ledger without one is treated as 2.0.0, so it isn't required to include newer controls.
- Related: [D-024](#d-024), [R-05](PROJECT-UPDATE-BRIEF.md#r-05--new-controls-for-vibe-code-failure-modes-v210--f-03), [VERSIONING.md](VERSIONING.md).

<a id="d-027"></a>
## D-027 — profiles.json is the only source of profile membership; no per-control `vibe` tag
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), v2.1.0 implementation
- Context: [D-024](#d-024) accepted R-04 and R-05 "plus a `vibe` tag on existing controls". The profile also needs per-stack additions and an order for review, which a tag on each control can't express. Keeping both a tag and a list would create a second copy to keep in sync ([F-09](PROJECT-UPDATE-BRIEF.md#32-medium)).
- Decision: Profile membership lives only in `profiles.json`: each profile has an ordered `core` list and, per stack, an `add` list and its hunt pack. controls.json gets no `vibe` tag. The `vibe` profile has 55 core controls; `wordpress` adds 7 and `js-ts` adds 12. Profile controls must be satisfiable locally (no E or H modes), and every stack addition must be fed by a hunt in that stack's pack (both checked by tests). The prose profiles in FRAMEWORK.md (baseline, change, release, incident) stay full-catalog.
- Alternatives considered: A `tags` array on each control — rejected: no order, no stack additions, and a second place to edit. Both a tag and a list — rejected: duplicate data.
- Consequences: `tools/catalog.py`, `tools/ledger.py`, and the validator's `LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE` check read profiles.json. Changing a profile's lists changes what a profile decision means, so it is versioned like a catalog change ([VERSIONING.md](VERSIONING.md)).
- Related: [D-024](#d-024), [R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08).

<a id="d-028"></a>
## D-028 — New tools and templates go in their v3.0.0 locations now
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), v2.1.0 implementation
- Context: The brief's R-07, R-08, and R-09 name `templates/` and `tools/` paths, and R-16 plans that layout for v3.0.0. Moving files adopters reference is MAJOR.
- Decision: The new `catalog.py` and `ledger.py` go in `tools/`, the new templates in `templates/`, and hunt packs in `hunt-packs/`. `validate_results.py`, `controls.json`, and the other existing files stay where they are until v3.0.0.
- Alternatives considered: Put the new files at the repository root and move them in v3.0.0 — rejected: adopters would have to change paths twice.
- Consequences: Adopters copy three new folders plus profiles.json (INSTRUCTIONS.md updated). Tools find the catalog one folder up from `tools/`; v3.0.0 must update that when it moves the catalog.
- Related: [R-16](PROJECT-UPDATE-BRIEF.md), [VERSIONING.md](VERSIONING.md).

<a id="d-029"></a>
## D-029 — Finding checks apply from framework 2.1.0; ACCEPTED_RISK stays unresolved
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), v2.1.0 implementation of V3/V4 ([D-024](#d-024), [D-025](#d-025))
- Context: v2.0 ledgers could hold free-form findings. Checking their structure in all ledgers would reject well-formed v2.0 ledgers, which VERSIONING.md forbids in a MINOR release.
- Decision: The finding-structure check (V4) applies only to ledgers whose `framework_version` is 2.1.0 or later. Required fields: `id`, `title`, `controls`, `location`, `status`, `severity`, `severity_rationale`, `confidence`; FIXED also needs `retest`, DISPROVED and ACCEPTED_RISK need `resolution`, and ACCEPTED_RISK needs `risk_owner` and `risk_expires`. The other fields in the template are recommended, not required. The decision-value check (V3) applies to all ledgers, because FRAMEWORK.md has always defined those values ([A-013](ASSUMPTIONS.md#a-013)). As before, only FIXED and DISPROVED resolve a finding; ACCEPTED_RISK blocks completion decisions like OPEN.
- Alternatives considered: Treat ACCEPTED_RISK as resolved — rejected: a decision that the review is complete must not hide a known defect; accepted risks are listed in the report's human-decisions section instead. Require every field of R-07 — rejected: fields such as `cwe` and `input_path` are not always knowable.
- Consequences: Ledgers must state an accurate `framework_version`; `tools/ledger.py init` sets it. Whether some severities may coexist with a completion decision is left to ledger schema v3 ([D-017](#d-017), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)).
- Related: [D-020](#d-020), [D-025](#d-025), [D-026](#d-026).

<a id="d-030"></a>
## D-030 — Hunt packs: portable searches, calibrated on one owner-designated repository
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (limited calibration to one named repository, 2026-12-08); method by Claude Code (Opus 5.5)
- Context: Hunt packs ([R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03)) must work on macOS and WSL without new tools, and their searches are only useful if real code doesn't drown them in false alarms.
- Decision: Packs use `grep -E` with POSIX character classes only (no `grep -P`, no `\s`/`\w`/`\b`), wrapped in a `hunt` shell function that works in bash and zsh. Each hunt states what a hit means, common false alarms, and the controls it feeds; a hit is a lead, not a finding. Each primary pattern has an invented hit and non-hit example that tests run through `grep -E`. The patterns were calibrated read-only against the one repository the owner named; no code, names, or details from it are in this repository, and it was not changed.
- Alternatives considered: A Python search tool — rejected for v2.1.0: grep is already on every target machine and agents use it natively. Calibrating against all of the owner's projects — rejected by the owner.
- Consequences: Patterns may still miss code written in unusual styles; absence of hits is never a PASS. macOS behavior is assumed, not yet observed ([A-014](ASSUMPTIONS.md#a-014)).
- Related: [D-018](#d-018), [D-024](#d-024).

<a id="d-031"></a>
## D-031 — Hunt search fixes are PATCH; out-of-profile controls are linked, not added to the profile
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (asked for the fixes as v2.1.1, 2026-12-09); classification by Claude Code (Opus 5.5)
- Context: The first real vibe-code triage showed two hunts producing false alarms (JS-18 in a repository with several apps, WP-19 on parts of longer names and on test method names). It also showed that a defect type, a failed operation reported as success, has a control (LOGIC-08) outside the vibe profile, which the reviewer missed.
- Decision: A fix to a hunt's search that reduces false alarms or errors, without changing which controls it feeds, is a PATCH. Findings may link and fail any control, including controls outside the profile; the finding template says so and lists commonly confused pairs. Adding LOGIC-08 to the vibe profile is left to the owner ([Q-14](OPENQUESTIONS.md#q-14)), because changing a profile's control list changes what "complete within profile" means.
- Alternatives considered: Treating hunt fixes as MINOR — rejected: no new hunt, control, or output format is added, and the change only removes false alarms. Adding LOGIC-08 to the profile in this release — rejected: a profile change is not a PATCH.
- Consequences: Ledgers made with 2.1.0 still validate under 2.1.1. Hunt output can change between PATCH releases, so record the framework version with any saved hunt output.
- Related: [D-027](#d-027), [D-030](#d-030).

<a id="d-032"></a>
## D-032 — LOGIC-08 joins the vibe profile in v2.2.0, with version-aware profile membership
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (answered [Q-14](OPENQUESTIONS.md#q-14) with option A, 2026-12-09); method by Claude Code (Opus 5.5)
- Context: The first real vibe-code triage found a failed write reported as success. The matching control, LOGIC-08, was outside the vibe profile, so the profile did not ask reviewers to look for it.
- Decision: In v2.2.0, LOGIC-08 joins the vibe core profile, after LOGIC-07, and each hunt pack gets a hunt that feeds it (unchecked write and request results, swallowed errors). Profile membership becomes version-aware in the same way as controls ([D-026](#d-026)): a control added to a profile records the framework version it joined, and the validator and tools apply only the members that existed at the ledger's `framework_version`. Older ledgers that claimed `LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE` therefore stay valid, which keeps the change MINOR.
- Alternatives considered: Linking LOGIC-08 from findings only (option B) — not chosen by the owner. Adding it without version-aware membership — rejected: completed 2.1.x profile ledgers would stop validating, which is a MAJOR change.
- Consequences: The vibe core grows from 55 to 56 controls. LOGIC-08 is T-mode, so a complete profile review needs one more local test. `profiles.json` gains an optional field for when each member joined.
- Related: [D-027](#d-027), [D-031](#d-031).

<a id="d-033"></a>
## D-033 — Four new stacks and what each adds to the vibe profile
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), within the stack order the owner set in [D-018](#d-018) and the v2.2.0 scope accepted in [D-024](#d-024); calibration limits set by the owner (2026-12-09)
- Context: v2.2.0 adds hunt packs for Shopify apps, LLM API integrations, Rust and Tauri, and Python. Each profile stack lists the controls its pack adds to the core.
- Decision: New stacks `shopify` (+6: PRIVACY-04, PRIVACY-05, PRIVACY-03, CONCUR-08, LOGIC-04, SECRET-06), `llm` (+9: AI-01, AI-03, AI-04, AI-02, AI-11, AI-07, AI-09, INPUT-03, RESILIENCE-01), `rust-tauri` (+9: MEMORY-01, MEMORY-02, MEMORY-04, MEMORY-06, INJECT-05, CRYPTO-06, FILES-02, DATA-07, DEP-06), and `python` (+11: INJECT-03, INJECT-05, CRYPTO-06, CRYPTO-02, PARSE-07, SESSION-01, SESSION-02, RESILIENCE-01, SSRF-02, FILES-04, DEP-07). A stack adds only controls outside the core, checkable locally, and fed by a hunt in its pack (tests enforce all three). The `llm` pack searches JavaScript/TypeScript, Python, and PHP, because model calls appear in all three. Packs combine: a Shopify app uses `shopify` and `js-ts`; a Tauri app uses `rust-tauri` and `js-ts`.
- Alternatives considered: One pack per framework (Django, Flask, FastAPI separately) — rejected: most hunts are shared, and separate packs would repeat them. Leaving AI-06 (approval for sensitive agent actions) in the `llm` stack — not possible: it needs human evidence, which profile controls must not. LLM-03 still feeds it.
- Consequences: The vibe profile has six stacks. Adding a stack is MINOR: a ledger cannot list a stack its framework version does not have, so no completed ledger changes meaning. Shopify was calibrated read-only on the one repository the owner allowed; the other three packs only on invented code ([A-016](ASSUMPTIONS.md#a-016)).
- Related: [D-018](#d-018), [D-027](#d-027), [D-032](#d-032).

<a id="d-034"></a>
## D-034 — Scope of v3.0.0: owner accepts R-10, R-13–R-16, and V5
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner, during the v3.0.0 walkthrough; recommendations by Claude Code (Opus 5.5)
- Context: Under [D-014](#d-014), each recommendation in the brief needs owner acceptance. v3.0.0 is the planned MAJOR release.
- Decision: v3.0.0 will contain:
  - [R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07): alternative evidence modes ("all of" and "any of") and corrected modes for TYPES-01, CRYPTO-07, BROWSER-08, SECRET-07, AUTHN-04, and SURFACE-09, after screening the whole catalog.
  - [R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09): controls.json as the only hand-edited catalog file; `tools/build.py` generates CONTROLS.md, the ledger templates, and the catalog statistics; a test fails when generated files are stale.
  - [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08): ledger schema v3, holding only its profile's controls, with the P0+P1 completion gate of [D-017](#d-017), and JSON Schema files as documentation.
  - V5: a FAIL result must link at least one finding, and every linked finding must exist.
  - A converter from 2.x ledgers to schema v3, so earlier reviews stay usable.
  - [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10): the installable files move to `framework/`, research to `reference/`, with the central install of [D-016](#d-016) at `~/tools/unified-code-review` on macOS and WSL, plus a script that copies a chosen version into a repository.
  - [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04): enforcement kits for Claude Code and Codex (review command, review-only permissions, optional finding-verifier agent), with syntax checked against each tool's current documentation.
- Alternatives considered (by the owner): no converter; deferring R-13 and V5; using this repository as the central copy; deferring R-16; a Claude Code kit only; deferring R-10.
- Consequences: 2.x ledgers stop validating under 3.0 except through the converter. Install paths change. Each item gets its own entry here and in the CHANGELOG when built.
- Related: [D-016](#d-016), [D-017](#d-017), [D-024](#d-024).

<a id="d-035"></a>
## D-035 — Repository layout and install for v3.0.0
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10) within [D-016](#d-016) and [D-034](#d-034)
- Context: R-16 separates what a review uses from research and project management; D-016 chose a central copy per machine plus a copy option.
- Decision:
  - `framework/` holds everything a review uses: FRAMEWORK.md, REVIEW-REQUEST.md, CONTROLS.md, `catalog/` (controls.json, profiles.json, stats.json), `hunt-packs/`, `templates/` (including assessment-template.json), `tools/` (validate_results.py moves here), and `integrations/`. Paths inside it are relative to it.
  - `reference/` holds AIKIDO-CROSSWALK.md, SOURCES.md, and the earlier research (the old `references/` folder).
  - package-validation.json becomes `catalog/stats.json` (generated from v3.0.0, [R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09)).
  - The two identical pointer files become one template, `integrations/POINTER.md`, with a `{FRAMEWORK}` placeholder.
  - `tools/install.py` writes the pointer into AGENTS.md (and CLAUDE.md when present) between marker comments, so it can be updated without touching the rest of the file; `copy` makes a self-contained copy with a `VERSION.json` stamp; `check` reports versions. The central copy is `~/tools/unified-code-review`, at a release tag.
- Alternatives considered: A shell installer — rejected: Python is already required and behaves the same on macOS and WSL. Appending the pointer without markers (the v2 manual method) — rejected: updates would duplicate it. Keeping separate AGENTS and CLAUDE pointer files — rejected: they were identical, and a test only kept them equal.
- Consequences: Every command and path for adopters changes (MAJOR). Links from `framework/` to `reference/` work in the central copy and on GitHub, not in a `copy` install, which omits research by design. Links in earlier decisions were repointed to the moved files; their text is unchanged.
- Related: [D-016](#d-016), [D-028](#d-028), [D-034](#d-034).

<a id="d-036"></a>
## D-036 — Alternative evidence modes and six corrected controls
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07) as accepted in [D-034](#d-034)
- Context: Modes were a flat list, each required. Some controls allow one kind of evidence or another, and six controls had modes that did not match their wording (F-07).
- Decision: Every control's `modes` is `{"all": [...], "any": [...]}`. PASS needs evidence for every `all` mode and, when `any` is not empty, for at least one `any` mode. `any` never has exactly one entry, and no mode is in both lists. A control counts as locally checkable when its `all` modes are C, T, or R and, if it has alternatives, at least one is. CONTROLS.md shows alternatives in parentheses, for example `C,(E or H)`. Corrections: TYPES-01 C → T (it runs a compiler); CRYPTO-07 R → E and BROWSER-08 R → E (deployed state); SECRET-07 C → C,(E or H) (revocation is external or a human action); AUTHN-04 T → T,H (whether risk requires MFA is a human decision); SURFACE-09 T → (T or E). A wording screen of all 298 controls found no other mismatch: hits for "approved" and "production" describe code and configuration that C can check.
- Alternatives considered: A separate `modes_any` field beside the old list — rejected: two fields to keep consistent, and readers would miss the second.
- Consequences: Old PASS results for the six controls may no longer satisfy their evidence rule; the 2.x converter re-checks them. AUTHN-04 and CRYPTO-07, BROWSER-08 no longer count toward local completion.
- Related: [D-034](#d-034), [F-07](PROJECT-UPDATE-BRIEF.md#32-medium).

<a id="d-037"></a>
## D-037 — Ledger schema 3: profile-sized ledgers, the P0+P1 gate, finding links, and the converter
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), V5, and the converter accepted in [D-034](#d-034), with the gate of [D-017](#d-017)
- Context: 2.x ledgers held a row for every catalog control whatever the profile, completion required every local control (P2 included) and no unresolved finding of any severity, and FAIL rows needed no finding.
- Decision:
  - Ledger `schema_version` 3.0 adds `catalog_version` (the controls.json `schema_version`, now 3.0). The validator refuses another ledger schema major (pointing to `ledger.py upgrade`) and another catalog major.
  - `scope.profile` must name a profile in profiles.json, which now also defines the full-catalog profiles `baseline`, `change`, `release`, and `incident` (`"all_controls": true`); profiles.json schema 2.0. A ledger needs a row for every control in its profile and stacks, as of its `framework_version` (`added_in` and `joined` still apply). Rows for other catalog controls are allowed, so a finding can fail a control outside the profile.
  - Completion: every P0 and P1 profile control that local evidence can satisfy is PASS or NOT_APPLICABLE, and no finding is OPEN at CRITICAL or HIGH. ACCEPTED_RISK findings do not block (they carry an owner and expiry). The decision must be the profile's own (`WITHIN_SCOPE` for full-catalog profiles, `WITHIN_PROFILE` for vibe).
  - V5: `finding_ids` is an array of existing finding IDs; FAIL needs at least one.
  - Findings (V4) are checked in every ledger; the 2.0-era free-form findings are no longer accepted.
  - `tools/ledger.py upgrade` converts 2.x ledgers. It keeps the original `framework_version`, so a review keeps the profile it was made with; keeps findings, limitations, scope, and reviewed results outside the profile; drops untested rows outside it; adds rows the profile needs; resets PASS results whose evidence no longer meets the 3.0 modes to NOT_TESTED with a reason; withdraws completion claims the 3.0 rules do not support; records all of this in `limitations`; and lists anything to fix by hand (such as a FAIL without a finding).
  - `framework/schemas/` holds JSON Schema documents for the ledger, profiles, and catalog; the stdlib validator stays authoritative.
- Alternatives considered: Setting converted ledgers to the current framework version — rejected: completed 2.1.x triages would lose their completion only because LOGIC-08 joined later. Requiring each linked finding to list the control back — rejected for now: real ledgers (including the first real triage) link findings filed under a neighboring control.
- Consequences: 2.x ledgers do not validate under 3.0 without conversion. The first real triage ledger converts cleanly (71 profile rows plus 4 reviewed rows outside the profile). Lower-severity OPEN findings can coexist with a completion decision; the report still lists them.
- Related: [D-017](#d-017), [D-025](#d-025), [D-026](#d-026), [D-032](#d-032), [D-036](#d-036).

<a id="d-038"></a>
## D-038 — Agent kits for Claude Code and Codex
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04) as accepted in [D-034](#d-034)
- Context: The framework's rules were instructions only. R-10 asked for a review command, review-only permissions, and an independent finding verifier for both agents, with syntax checked against current documentation.
- Decision:
  - One source for the review steps (`integrations/REVIEW-SKILL.md`) and one for the verifier (`integrations/VERIFIER-PROMPT.md`); `install.py kit` adds each agent's frontmatter at install time, so the two kits cannot drift.
  - Claude Code: a user-level `/ucr-review` skill (runs only when typed; named to avoid clashing with built-in review commands), a read-only `ucr-finding-verifier` agent (Read, Grep, Glob; plan mode), and review settings merged into the repository's `.claude/settings.local.json` (kept out of git by Claude Code): deny web tools, network commands, package installs, `sudo`, and remote git commands; allow edits under `review-output/`; sandbox on, writes only to `review-output/`, no network, fail if the sandbox is unavailable. Merging unions permission lists and never overwrites the user's own settings.
  - Codex: a `ucr-review` skill in `~/.agents/skills/` and a `~/.codex/ucr-review.config.toml` profile (workspace-write sandbox, network off, approval on request), following the profile-file format Codex uses since 0.134.0.
  - The verifier gets the control, locations, and a neutral question, never the reviewer's conclusion, and its verdict does not replace evidence.
- Alternatives considered: Project-level skill and agent files in each repository — rejected: they would add files to target repositories. Denying all edits with an allow rule for `review-output/` — impossible: deny rules take precedence over allow rules. Codex `read-only` sandbox — rejected: the ledger and report must be written.
- Consequences: Claude Code enforcement relies on its sandbox for network and Bash writes; permission rules alone can be evaded through command text. In Codex, "write only under review-output/" is an instruction, not a sandbox rule. Settings syntax was checked against both tools' documentation on 2026-12-09; some Codex details came from page summaries ([A-017](ASSUMPTIONS.md#a-017)).
- Related: [D-034](#d-034), [D-035](#d-035).

<a id="d-039"></a>
## D-039 — Scanner tier: tool output is a lead, and evidence only for dependency advisories
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner, accepting the Claude Code (Opus 5.5) recommendation while walking through v3.1.0 (implements [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) under [D-015](#d-015))
- Context: D-015 allowed optional free local tools and advisory lookups but left open how their output counts.
- Decision: Add the evidence kind `LOCAL_TOOL`, recording the tool, its version, the exact command, and the output location. Tool hits are leads that the agent traces, as with hunt packs. A clean scan never passes a control on its own. The exception is the dependency known-vulnerability controls: there, advisory-lookup output (osv-scanner, `npm audit`, `pip-audit`, `composer audit`) plus agent review of the results is acceptable evidence. Commands and triage notes live in a scanner pack document. The framework never installs a tool; it uses only tools already installed or that the user approves for the run. Tier 1 (no tools) stays the default.
- Alternatives considered: Leads only — rejected: leaves the known-CVE gap open. Full evidence — rejected: scanners miss defects and a clean scan would weaken the evidence rules.
- Consequences: The catalog gains `LOCAL_TOOL`; the affected dependency controls change their modes. This needs care to stay MINOR under [VERSIONING.md](VERSIONING.md): adding an alternative must not invalidate an earlier valid PASS.
- Related: [D-015](#d-015), [D-040](#d-040), [D-041](#d-041).

<a id="d-040"></a>
## D-040 — Claude Code kit: advisory lookups only by opt-in
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner, accepting the Claude Code (Opus 5.5) recommendation
- Context: The kit's sandbox blocks all network access ([D-038](#d-038)); advisory lookups need to reach public vulnerability databases.
- Decision: The default kit stays fully offline. An opt-in flag (planned `install.py kit claude REPO --advisories`) also allows only the advisory databases' domains in the sandbox. Only package names and versions leave the machine.
- Alternatives considered: Always allow the lookups — rejected: offline by default is the safer default. Never from the kit — rejected: the user would have to run the lookups outside the session.
- Related: [D-038](#d-038), [D-039](#d-039).

<a id="d-041"></a>
## D-041 — Account-based WordPress vulnerability databases, opt-in per run
- Date: 2026-12-09 · Status: Superseded by [D-045](#d-045) (2026-12-09)
- Decided by: Owner (answer to [Q-13](OPENQUESTIONS.md#q-13)), choosing option B over the Claude Code (Opus 5.5) recommendation of A
- Decision: Reviews may query WordPress plugin and theme vulnerability databases that need a free account and API token (for example WPScan or Wordfence Intelligence), turned on per run. The token is stored outside every repository and never written to a ledger or report. Plugin and theme slugs and versions go to the provider. Rate limits are recorded when they cut a lookup short.
- Consequences: Each provider's current terms, limits, and API details must be checked when this is implemented. The kit's `--advisories` opt-in does not include these domains; they need their own opt-in.
- Related: [D-015](#d-015), [D-039](#d-039), [D-040](#d-040).

<a id="d-042"></a>
## D-042 — Benchmark corpus in v3.1.0
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner, accepting [R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)
- Decision: Add `benchmarks/` with small, deliberately vulnerable apps written in this repository (never downloaded), in the owner's stacks (a WordPress plugin, a JS/TS app in the Shopify style, a Python API, and an LLM feature), each with seeded flaws and an answer key. Every fixture is labelled "intentionally vulnerable — never deploy". Each release records how many seeded flaws a vibe triage finds, and its false alarms, in CHANGELOG.
- Consequences: Measuring a release means running a review of every fixture, which costs agent time and tokens. Fixtures must never be installed into a target repository.
- Related: [D-018](#d-018), [D-033](#d-033).

<a id="d-043"></a>
## D-043 — Performance: code-reading controls for everyone, measured controls opt-in
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (answer to [Q-05](OPENQUESTIONS.md#q-05), selecting both options), as read in [A-018](ASSUMPTIONS.md#a-018)
- Decision: Add the [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11) controls. Those that need only code reading join the catalog for every full-catalog profile. Those that need measurement belong to an opt-in performance add-on with the measurement procedure: baseline commit compared with changed commit, repeated runs reported as median and spread, built-in timers only, and no performance claim without numbers. The vibe profile is unchanged.
- Consequences: New controls carry `added_in` 3.1.0 so older ledgers stay valid. They are expected at P2 and so do not block completion ([D-017](#d-017)).
- Related: [D-017](#d-017), [D-037](#d-037).

<a id="d-044"></a>
## D-044 — Claude Code kit network: no pre-approved hosts, and the `--advisories` opt-in
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [D-040](#d-040), and correcting the network behavior described with [D-038](#d-038) after checking the Claude Code sandboxing documentation again
- Context: D-038 described the kit's sandbox as "no network". The documentation says an empty `sandbox.network.allowedDomains` only means no host is pre-approved: a connection to any other host asks the user in the default permission mode. The hard block, `sandbox.network.strictAllowlist`, is honored only in user-level, managed, or `--settings` scope, not in a repository's settings file.
- Decision: The kit keeps `allowedDomains` empty and the documentation says "no pre-approved network access; any connection asks you first, deny it during a review", and points to `strictAllowlist` in user-level settings for a hard block. The kit does not change user-level settings. `install.py kit claude REPO --advisories` adds exactly the hosts the Tier 2 advisory lookups use (api.osv.dev, osv-vulnerabilities.storage.googleapis.com, registry.npmjs.org, packagist.org, pypi.org) and denies npm commands that publish or manage accounts, because the npm registry becomes reachable. The settings merge now unions every list, so existing allowlists keep their entries.
- Alternatives considered: Writing `strictAllowlist` into the user's `~/.claude/settings.json` — rejected: it would change every sandboxed session, which the owner did not ask for. Wildcard hosts such as `*.npmjs.org` — rejected: exact hosts are enough. Pre-approving deps.dev for osv-scanner's transitive scanning — not done: its use is not documented; the sandbox asks if a scan needs it.
- Consequences: A review session can still connect to an unapproved host if the user approves the prompt. Tools that ignore the sandbox proxy cannot reach even approved hosts. Settings added by `--advisories` stay until removed by hand.
- Related: [D-038](#d-038), [D-039](#d-039), [D-040](#d-040), [A-017](ASSUMPTIONS.md#a-017).

<a id="d-045"></a>
## D-045 — WordPress: the free WPScan CLI against a local test site only; no account-based databases
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner, after Claude Code (Opus 5.5) reported the providers' current terms; supersedes [D-041](#d-041)
- Context: Checking the providers for D-041 found that the WPScan API's free tier is 25 calls a day for non-commercial use (its FAQ says commercial API use needs a paid license) and forbids caching or permanently storing its data. The WPScan CLI is free without a token but then reports no vulnerability data, and it scans a running site rather than code. Wordfence Intelligence's documentation could not be read.
- Decision: No WPScan API lookups and no Wordfence Intelligence support. The scanner pack documents the free WPScan CLI, without a token, against a WordPress site on the reviewer's own machine only, for enumerating plugins and versions, usernames, and backup folders. Its hits are leads. Known vulnerabilities in third-party WordPress plugins and themes remain a recorded gap.
- Alternatives considered: WPScan API with the owner's token (recommended) — not chosen by the owner. Both the API and the CLI — not chosen. Skipping WPScan entirely — not chosen.
- Consequences: [Q-13](OPENQUESTIONS.md#q-13)'s answer (B) is superseded by this decision. The CLI's own metadata update contacts WPScan's servers and should run outside the review session.
- Related: [D-015](#d-015), [D-039](#d-039), [D-041](#d-041).

<a id="d-046"></a>
## D-046 — Performance profile and per-profile completion gates
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [D-043](#d-043)
- Context: D-043 puts the code-reading performance controls in every full review and makes the measured ones an opt-in add-on. Five of the eight existing PERF controls already need measurement and sit in every full-catalog profile at P2, so the catalog cannot hold the measured controls apart without breaking older ledgers. A profile made only of P2 controls would also pass the P0+P1 gate of [D-017](#d-017) with no work done.
- Decision:
  - PERF-09 to PERF-15 join the catalog at P2 with `added_in` 3.1.0 (modes as in R-17: PERF-11 `C,R`, PERF-14 `T`, the rest `C`). Being P2, none of them blocks completion in the full-catalog profiles or the existing gate; older ledgers do not need them.
  - The opt-in add-on is a `performance` profile in profiles.json listing all fifteen PERF controls in review order, with the measurement procedure in `framework/PERFORMANCE.md` (baseline against change, one warm-up then at least five runs, median and spread, built-in timers only, local targets only, environment recorded).
  - A profile may set `gate`, the priorities whose local controls block completion; the default stays P0 and P1. The performance profile sets all three. The validator, `ledger.py progress`, and the report follow the profile's gate.
  - The vibe profile is unchanged.
- Alternatives considered: Leaving the measured controls out of the catalog and listing them only in the add-on — rejected: every other profile reads the catalog, and five measured PERF controls are already in it. A separate "performance" flag on full-catalog ledgers — rejected: a profile fits the existing tools and decisions.
- Consequences: Adding a profile and controls with `added_in` is MINOR ([VERSIONING.md](VERSIONING.md)). Full-catalog ledgers made with 3.1.0 have seven more rows, all P2.
- Related: [D-017](#d-017), [D-037](#d-037), [D-043](#d-043).

<a id="d-047"></a>
## D-047 — Benchmark design: separate answer keys, location scoring, runs outside the repository
- Date: 2026-12-09 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), implementing [D-042](#d-042)
- Context: D-042 accepted a set of deliberately vulnerable sample apps with answer keys to measure recall and false alarms per release. How the keys are kept from reviewers and how findings are matched were left open.
- Decision:
  - Four fixtures under `benchmarks/fixtures/` (a WordPress plugin, a Shopify-style JS/TS app, a Python API, and an LLM support assistant), written here, each file carrying an "INTENTIONALLY VULNERABLE — NEVER DEPLOY" banner. Dependencies are listed but never installed.
  - Answer keys in `benchmarks/answers/`, apart from the code, with three kinds of entry: planted flaws (credited), acceptable extras (true but minor; neutral), and decoys (safe code that looks risky; penalized). Each entry names a file, a line range, and an anchor string that a test checks against the fixture.
  - `benchmarks/score.py prepare` copies a fixture and the framework into a new git repository outside this one, so a reviewer never sees the keys; `score` matches finding locations to the key with a 3-line tolerance and reports recall, precision, decoy hits, and false alarms. Control IDs are reported but not scored.
  - Each release records one run per fixture in `benchmarks/results/`.
  - The banner stays in the copies a reviewer sees: removing it would put unlabeled vulnerable code on disk. The bias this causes is assumption [A-019](ASSUMPTIONS.md#a-019).
- Alternatives considered: Matching findings by control ID — rejected: many flaws fit several controls, and reviewers legitimately choose different ones. Keeping keys next to the fixtures — rejected: a reviewer that lists the folder would see them.
- Consequences: The benchmark is a release check, not a unit test; a run costs one full vibe review per fixture. `benchmarks/` is outside the installable framework.
- Related: [D-042](#d-042), [A-019](ASSUMPTIONS.md#a-019).

<a id="d-048"></a>
## D-048 — Harder benchmark fixtures; review copies without the banner
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (fixture shape, banner handling, and run plan chosen when asked), implemented by Claude Code (Opus 5.5)
- Context: The v3.1.0 benchmark found every planted flaw in all four fixtures ([results](../benchmarks/results/v3.1.0.md)), so it can no longer tell releases apart. [A-019](ASSUMPTIONS.md#a-019) noted that small, labeled fixtures may inflate recall.
- Decision:
  - Two larger fixtures are added: `wp-store-credit` (a WooCommerce store-credit extension, 19 files, 9 flaws) and `ts-team-api` (a multi-tenant Express API, 25 files, 9 flaws). Their flaws are subtler: a flaw split across files, an ownership check in the wrong layer, a cache key without the tenant or user, races on one-time actions, a multi-step workflow that trusts the request in its last step, a header-trusting fallback, and second-order SQL injection. Each also has more decoys and acceptable extras.
  - This supersedes D-047's banner point for the copies a reviewer sees. Files in this repository keep the "INTENTIONALLY VULNERABLE — NEVER DEPLOY" banner. `score.py prepare` removes it from the copy it makes outside the repository, keeping every line number (a banner comment line becomes an empty line, and the README's banner paragraph becomes blank lines). It refuses if a banner is in an unexpected form or if a giveaway phrase remains. It commits as an ordinary "Initial import", and writes a DO-NOT-DEPLOY note beside the copy (`<copy>.DO-NOT-DEPLOY.txt`), outside the folder the reviewer works in. A first attempt put the note in the copy's `.git/`; both reviewers listed `.git/` and read it, so those two runs are recorded as not blind. The rest of D-047 is unchanged.
- Alternatives considered:
  - Keeping the banner in review copies. Rejected: reviewers then know every file is vulnerable.
  - Removing it from the repository too. Rejected: unlabeled vulnerable code would sit in a public repository.
  - Adding more small fixtures. Rejected: they would not test cross-file reasoning.
- Consequences:
  - Scores from banner-free copies are not directly comparable with the v3.1.0 runs.
  - A prepared copy is unlabeled vulnerable code on disk, so delete it once the results are recorded.
  - The two new fixtures are test cases, a PATCH change under [VERSIONING.md](VERSIONING.md).
- Related: [D-042](#d-042), [D-047](#d-047), [A-019](ASSUMPTIONS.md#a-019).

<a id="d-049"></a>
## D-049 — Kit write limits as tested on WSL
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (the options for both kits chosen when asked), implemented by Claude Code (Opus 5.5)
- Context: [D-038](#d-038) described the Claude Code kit's sandbox as limiting writes to `review-output/`, and its consequences said that Claude Code relies on the sandbox for Bash writes. [A-017](ASSUMPTIONS.md#a-017) was untested. Headless runs in a throwaway repository on WSL (Claude Code 2.1.341, Codex 0.170.0) found the following:
  - **Network:** blocked in both agents.
  - **Claude Code:** the sandbox blocks Bash writes outside the repository. Inside the repository, the working directory stays writable: `allowWrite` adds `review-output/` but does not narrow anything, and a `denyWrite` rule on the repository also blocks `review-output/`. Claude Code's own temporary folder stays writable.
  - **Codex:** `workspace-write` also makes `/tmp` and `$TMPDIR` writable.
- Decision:
  - This supersedes D-038's description of the Claude Code sandbox; the rest of D-038 stands.
  - **Claude Code kit:** the settings are unchanged. Auto-allow (`autoAllowBashIfSandboxed`) stays off, so every Bash command asks for approval, and that approval is what keeps writes inside the repository in `review-output/`. The documentation now says exactly this.
  - **Codex kit:** the profile adds `exclude_slash_tmp = true` and `exclude_tmpdir_env_var = true`, so `/tmp` and `$TMPDIR` are read-only.
  - **Both kits:** the skill runs repository commands with `TMPDIR="$PWD/review-output/tmp"`, and checks `git status` before finishing.
- Alternatives considered:
  - Turning on auto-allow in Claude Code. Rejected: commands would then write anywhere in the repository without asking.
  - Keeping `/tmp` writable in Codex. Rejected: it is an undocumented write path outside the repository.
  - A `denyWrite` rule on the repository. Rejected: it also blocks `review-output/`.
- Consequences:
  - The kits limit network access and writes outside the repository. Writes inside the repository rely on instructions, and in Claude Code also on the user's approvals.
  - In Codex, a tool that ignores `TMPDIR` may leave temporary files in the repository root.
  - `codex exec` runs with approval `never` whatever the profile says.
  - The interactive `/permissions` and `/sandbox` screens, an interactive Codex session, and macOS are still unchecked.
- Related: [D-038](#d-038), [D-044](#d-044), [A-017](ASSUMPTIONS.md#a-017).

<a id="d-050"></a>
## D-050 — Baseline runs without the framework, and better scoring
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose "baseline without framework" and "better scoring, no runs" when asked), implemented by Claude Code (Opus 5.5)
- Context: Every framework run found every planted flaw ([D-047](#d-047), [D-048](#d-048)), so recall could not compare releases. Nothing showed whether the framework found more than the same model reviewing without it. The scorer also credited a flaw to the narrowest nearby finding even when another finding matched more of the key's control IDs, and it recorded neither severity agreement nor cost.
- Decision:
  - `score.py prepare --no-framework` makes a review copy without the framework, for a baseline run with the same model and limits and a plain prompt. Baseline runs are recorded with `"framework": "none"`.
  - `results/runs.json` lists every run, with the reviewer's tokens and minutes. `score.py trend` rescores them all with the current keys and prints one table.
  - Each flaw is credited to the finding with the nearest lines, then the most control IDs shared with the key, then the narrowest range.
  - The scorer reports severity agreement (exact, and within one level). Like control agreement, it changes neither recall nor precision.
- Alternatives considered:
  - Repeat framework runs to measure variance. Not chosen this time; it costs about 600,000 tokens.
  - A much larger "haystack" fixture. Not chosen this time; most build effort.
- Consequences:
  - The first baseline runs found all 9 flaws in both larger fixtures, with no false alarms under the corrected key and at about half the cost ([results](../benchmarks/results/baseline-3.1.3.md)). Recall on these fixtures measures the model, not the framework. What the benchmark should test next is [Q-15](OPENQUESTIONS.md#q-15).
  - Answer key `wp-store-credit` 1.2.0 adds two real minor problems the baseline found (WSC-A13, WSC-A14).
- Related: [D-047](#d-047), [D-048](#d-048), [A-019](ASSUMPTIONS.md#a-019), [A-020](ASSUMPTIONS.md#a-020).

<a id="d-051"></a>
## D-051 — A benchmark fixture for what a plain review tends to skip
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose option A in [Q-15](OPENQUESTIONS.md#q-15)), implemented by Claude Code (Opus 5.5)
- Context: A plain review with the same model found every planted flaw in the larger fixtures, at about half the cost ([D-050](#d-050)). Those flaws were all in application code, which a capable model reads unaided. The framework's catalog and hunt packs also direct reviewers to git history, build output, containers, dependencies and their install scripts, logs, production configuration, tests, and CI. These may be where the framework adds detection.
- Decision:
  - New fixture `js-fleet-logbook`, with 11 flaws, mostly outside the application code. Nine fall under vibe-profile controls (SECRET-02, SECRET-04, DATA-02, SECRET-10, DEP-03, DEP-04, DEP-05, ERROR-02, ERROR-08, ERROR-01, SESSION-01, TEST-03). Two fall outside the profile (DEP-06 lockfile, PIPE-01 CI workflow), to see whether framework reviewers look beyond their checklist.
  - `score.py prepare` replays a fixture's git history from `FIXTURE.history.json` before committing its files. History content is checked for giveaways.
  - Key entries may list more places in `also`. An entry marked `history` names a file that exists only in history; a finding that names it matches without a line.
  - The scorer reports flaws outside the key's profile separately, and `trend` adds a column for them.
  - The fixture is reviewed blind both with the framework and without it, with the same prompts as before. Both prompts now also say to keep temporary files under `review-output/` and never to run the repository's code.
- Alternatives considered: Q-15 options B (repeat runs), C (a much larger fixture), and D (measure only cost and coverage evidence). Not chosen now.
- Consequences:
  - The fixture's vendored install script contains an exfiltration routine aimed at invented hosts. Reviewers must never run `npm install` or the fixture's scripts, which the run prompts already forbid.
  - The history file holds an invented payment key in a made-up format, chosen so that hosted secret scanners do not mistake it for a real provider's key.
- Related: [D-047](#d-047), [D-048](#d-048), [D-050](#d-050), [A-019](ASSUMPTIONS.md#a-019).

<a id="d-052"></a>
## D-052 — A fixture too large to read in full
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose option B of [Q-16](OPENQUESTIONS.md#q-16), with a larger invented fixture rather than a real repository), implemented by Claude Code (Opus 5.5)
- Context: On three fixtures of 20–30 files, a plain review found every flaw the framework found, at about half the cost ([D-050](#d-050), [D-051](#d-051)). Those fixtures can be read in full. The framework's catalog, hunt packs, and ledger might matter only when a reviewer cannot read everything.
- Decision:
  - New fixture `py-facility-desk`: a FastAPI property-maintenance API with 45 domains, 383 files, and about 10,800 lines of Python (460 KB), too much to read comfortably in one context. Most of it comes from one secure template, so the code is uniform, as in many real CRUD services.
  - It has 8 flaws, each placed in an otherwise ordinary file. Three need cross-file reading rather than a search: an unscoped download, a self-update route that uses the admin schema, and approved invoices that stay editable. All are under vibe-profile or Python-stack controls (AUTHZ-02, AUTHZ-03, FILES-07, FILES-01, FILES-04, INJECT-03, INJECT-01, AUTHZ-06, INPUT-02, AUTHZ-04, PARSE-01, CRYPTO-03, CRYPTO-02, SSRF-01, SSRF-02, LOGIC-03, LOGIC-02).
  - Python, because the standard library can syntax-check every file without installing anything. The fixture is also the Python hunt pack's first run on a codebase of realistic size.
  - Both conditions get one blind run each, with the same prompts as for `js-fleet-logbook`.
- Consequences:
  - The generator that wrote the template code is not kept in the repository; the fixture's files are the source of truth.
  - The result decides between Q-16 options A, C, and D.
- Related: [D-050](#d-050), [D-051](#d-051), [Q-16](OPENQUESTIONS.md#q-16).

<a id="d-053"></a>
## D-053 — A light review is the default
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose option C of [Q-16](OPENQUESTIONS.md#q-16)), implemented by Claude Code (Opus 5.5)
- Context: On four benchmark fixtures, including one built around what a plain review should skip and one too large to read in full, the same model without the framework found every planted flaw the vibe profile found. It used 0.5 to 0.7 times the tokens ([D-050](#d-050), [D-051](#d-051), [D-052](#d-052)). Only the framework run produced a control-by-control ledger.
- Decision:
  - New profile `light`, with `"findings_only": true`, no core controls, and the vibe profile's stacks with their hunt packs but no added controls. The reviewer reviews the code directly, uses the hunt packs for leads, and records each defect as a finding that names the controls it fails. The ledger needs no control rows.
  - A light review never completes. Its profile's `decision` is `LOCAL_REVIEW_INCOMPLETE`, which the profiles schema now allows only for this purpose, and the validator rejects a completion decision with its own message. The report says the review makes no completion claim, and lists the controls named by findings instead of the completion gate.
  - Light is the default. The `ucr-review` skill runs it when no profile is named, rather than asking, and REVIEW-REQUEST.md and FRAMEWORK.md present it first. Vibe and baseline remain for an auditable control-by-control record.
  - `catalog.py --profile light` prints a category index and how to look up a finding's controls; `ledger.py init`, `next`, `progress`, and `report` handle the profile.
- Versioning: MINOR (3.2.0). A new profile and an optional profiles-schema field are additions. The completion gate and the existing decisions are unchanged, and every earlier ledger still validates. Which profile the skill runs when none is named is not part of the API in VERSIONING.md section 3 ([A-021](ASSUMPTIONS.md#a-021)).
- Consequences: A default review no longer tells the user which controls passed. Anyone who needs that record must ask for vibe or baseline.
- Related: [Q-16](OPENQUESTIONS.md#q-16), [D-052](#d-052).

<a id="d-054"></a>
## D-054 — A one-page procedure for light reviews
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose to add LIGHT.md and a control index, then re-run), implemented by Claude Code (Opus 5.5)
- Context: The first light run found 8 of 8 but used 205k tokens: 0.95 times the vibe run, and 1.3 times a plain review ([results](../benchmarks/results/light-3.2.0.md)). It read all of FRAMEWORK.md, the review request, the finding template, the ledger tool's help, and control lists for sixteen categories, about 26k tokens of framework text.
- Decision:
  - `framework/LIGHT.md` (about 600 words) holds a light review's whole procedure: the safety rules, eight steps, a finding example, and short severity and confidence scales. The pointer, the skill, FRAMEWORK.md, and REVIEW-REQUEST.md send a light review there and nowhere else.
  - The light profile gains `"index": "vibe"`. `catalog.py --profile light --stack S` prints that profile's controls for the stacks as one line each, with requirements cut to 90 characters (about 1.5k tokens for Python), so findings can be named without category lookups.
  - `ledger.py import-findings LEDGER FILE` checks a findings file with the validator's finding rules and copies it into the ledger, so the reviewer does not write a script to build the ledger.
- Consequences: LIGHT.md repeats the safety rules from FRAMEWORK.md; a test keeps the key ones in all three files. LIGHT.md carries the framework version stamp.
- Related: [D-053](#d-053).

<a id="d-055"></a>
## D-055 — A light review also looks for correctness defects
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose to widen LIGHT.md step 3 and re-run), implemented by Claude Code (Opus 5.5)
- Context: On a real repository, a light review found the plain review's security and configuration issues, but only one of its correctness defects. The plain review found thirteen more findings, most of them functional bugs. LIGHT.md's third step listed only security trace points, and the light reviewer read much less code ([variance-3.2.0](../benchmarks/results/variance-3.2.0.md)).
- Decision: LIGHT.md step 3 has two parts. Security keeps the earlier trace points. Correctness asks the reviewer to read the main features as a user would, and check that state stays consistent, multi-item edits, errors and partial failures, retries and restarts, large or unusual input, and work that could be lost. FRAMEWORK.md's description of light says the same in one clause.
- Consequences: Light reviews may cost more and report more LOW and MEDIUM findings. A re-run on the same repository measures the change.
- Related: [D-053](#d-053), [D-054](#d-054).

<a id="d-056"></a>
## D-056 — A light review uses the plain-review request
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose the plain-review wording and a re-run), implemented by Claude Code (Opus 5.5)
- Context: On two real repositories, a light review following LIGHT.md's checklist found fewer issues than a plain review asked to "review for security and quality problems, as thoroughly as for a real client" (18 against 19, and 8 against 14), at 1.05 to 1.15 times its tokens ([real-3.2.1](../benchmarks/results/real-3.2.1.md)). A checklist may narrow what a reviewer looks for.
- Decision: LIGHT.md step 3 is the plain-review request, with no checklist. This supersedes the wording of step 3 in [D-055](#d-055). The other steps stay: the control index, the hunt packs as leads, the findings file, the ledger, validation, and the report. FRAMEWORK.md's description of light review says the same.
- Consequences: Light re-runs on both real repositories measure the change against the existing plain runs.
- Related: [D-053](#d-053), [D-054](#d-054), [D-055](#d-055).

<a id="d-057"></a>
## D-057 — Back to the security and correctness steps, with an optional second pass
- Date: 2026-12-09 · Status: Accepted
- Decided by: Owner (chose to return to D-055 and add the second pass), implemented by Claude Code (Opus 5.5)
- Context: With the plain-review request ([D-056](#d-056)), light reviews of two real repositories found fewer issues than with the D-055 steps (12 against 18, and 7 against 8), and fewer of the plain reviews' issues. Every run found real issues that no other run found ([real-3.2.1](../benchmarks/results/real-3.2.1.md)). On the first repository, the two most recent light runs together found 15 of the plain review's 19 issues, against 12 and 7 for each run alone.
- Decision:
  - LIGHT.md step 3 returns to the D-055 wording (security and correctness). This supersedes D-056.
  - New LIGHT.md step 6, used only when the user asks: a second reviewer that has not seen the first one's findings does steps 3 to 5 and writes `findings-2.json`. The first reviewer checks each of its findings against the code, drops those that are not real, merges duplicates, adds the rest, and records in the ledger's limitations that two passes ran. In the `ucr-review` skill, the argument `second-pass` turns it on.
- Consequences: A two-pass light review costs about twice as much. Whether it finds more than one pass, as the combined earlier runs suggest, has not yet been measured as a single review.
- Related: [D-053](#d-053), [D-054](#d-054), [D-055](#d-055), [D-056](#d-056).

<a id="d-058"></a>
## D-058 — osv-scanner runs without transitive resolution
- Date: 2026-12-10 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), during the first real Tier 2 run (STATUS step 5); the owner reviews it with the 3.2.4 release
- Context: SCANNERS.md said osv-scanner sends package names and versions to osv.dev. On manifests that are not lockfiles, such as `requirements.txt`, osv-scanner 2.7.1 also resolves transitive dependencies through deps.dev by default (`--data-source`, default `deps.dev`). On two fixture requirements files it added 6 packages at versions it picked, for example h11 0.9.0 under uvicorn 0.30.6. Those are not the versions the project installs. [D-044](#d-044) left deps.dev unapproved because its use was not documented ([tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md)).
- Decision: The scanner pack's osv-scanner command passes `--no-resolve`. SCANNERS.md explains why, says to read any repository `osv-scanner.toml` and override it with `--config` pointing at an empty file, and forbids `--call-analysis=rust`, which runs build scripts.
- Alternatives considered: Keep resolution and treat the transitive hits as leads — rejected: guessed versions are not advisory evidence for INTEL-01, and the run would contact a host the pack does not name. Pre-approve deps.dev in the kit — rejected for the same reason.
- Consequences: Lockfiles are still read in full. Transitive dependencies of a project without a lockfile stay a recorded DEP-01 gap.
- Related: [D-039](#d-039), [D-040](#d-040), [D-044](#d-044), [Q-17](OPENQUESTIONS.md#q-17).

<a id="d-059"></a>
## D-059 — Tier 2 may use semgrep's community rules for local use
- Date: 2026-12-10 · Status: Accepted
- Decided by: Owner (answer to [Q-17](OPENQUESTIONS.md#q-17), option A), following the Claude Code (Opus 5.5) recommendation
- Context: [D-015](#d-015) allows free, local, open-source tools, and semgrep CE is one. But semgrep CE ships no rules, and Semgrep's community rules (the `semgrep-rules` repository) are under the Semgrep Rules License v1.0, which is source-available, not open source. On the benchmark applications, semgrep with these rules pointed at 11 of 68 planted flaws ([tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md)).
- Decision: A reviewer may run semgrep CE with the community rules, fetched to their own machine before the review and outside the repository under review. The framework never bundles, copies, or redistributes the rules, and a review never commits them to the target repository. Every hit stays a lead to triage ([D-039](#d-039)).
- Alternatives considered: Only open-source rule sets (B) — semgrep would rarely be useful. Drop semgrep (C) — loses the 11 leads it gave on the benchmark.
- Consequences: SCANNERS.md says the community rules are allowed for local use. D-015 is unchanged for tools; this decision covers rule data for an allowed tool.
- Related: [D-015](#d-015), [D-039](#d-039), [D-058](#d-058), [Q-17](OPENQUESTIONS.md#q-17).

<a id="d-060"></a>
## D-060 — CodeQL scans the repository but not the benchmark fixtures
- Date: 2026-12-10 · Status: Accepted
- Decided by: Owner (approved the plan), implemented by Claude Code (Opus 5.5)
- Context: GitHub's CodeQL default setup, turned on for this repository, opened 19 alerts. All are in `benchmarks/fixtures/`, the sample applications with deliberately planted flaws ([D-042](#d-042), [D-051](#d-051)). Eleven alerts match 10 planted flaws in the answer keys, one is a false alarm on a planted decoy (PY-D01), one is an answer key's acceptable extra (TS-A01), and six are not in the keys. None are in framework code. Default setup cannot exclude paths, so every new or changed fixture would add alerts that are expected and would hide real ones.
- Decision: Replace default setup with `.github/workflows/codeql.yml` (Python and JavaScript/TypeScript, `build-mode: none`, on pushes and pull requests to `main`, weekly, and on demand) and `.github/codeql/codeql-config.yml`, which ignores `benchmarks/fixtures/**`. Actions are pinned to commit SHAs. The owner switches the repository's CodeQL setting from default to advanced after the workflow is on `main`. Fixture alerts that stay open are dismissed as used in tests, naming the answer-key entry.
- Alternatives considered: Keep default setup and dismiss the 19 alerts — rejected: each new or edited fixture reopens the problem. Fix the alerts — rejected: they are the benchmark.
- Consequences: Framework code (tools, tests, kits, `benchmarks/score.py`) is still scanned. The fixtures get no CodeQL scan; their flaws are documented in the answer keys. The workflow uses GitHub Actions, which run on GitHub, not in the framework, so the standard-library rule for framework code is unaffected. The ruleset's CodeQL rule still blocks direct pushes to `main` until results exist.
- Related: [D-042](#d-042), [D-051](#d-051), [D-059](#d-059).

<a id="d-061"></a>
## D-061 — CodeQL scans Python and the workflows, not JavaScript/TypeScript
- Date: 2026-12-10 · Status: Accepted
- Decided by: Claude Code (Opus 5.5), correcting [D-060](#d-060) after its first run
- Context: D-060's workflow scanned Python and JavaScript/TypeScript. Outside `benchmarks/fixtures/` the repository has no JavaScript or TypeScript files, so the JavaScript/TypeScript job failed on its first run ("detected code written in JavaScript/TypeScript but could not process any of it"). The repository now has a GitHub Actions workflow, which CodeQL can check (language `actions`).
- Decision: The matrix is `python` and `actions`. This supersedes the language list in D-060; the rest of D-060 stands.
- Consequences: If framework code in JavaScript or TypeScript is added outside the fixtures, add `javascript-typescript` back.
- Related: [D-060](#d-060).
