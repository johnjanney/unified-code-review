# Decisions

Last updated: 2026-12-08 · Framework version: 2.0.1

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
- Related: [FRAMEWORK.md](../FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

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
- Related: [AIKIDO-CROSSWALK.md](../AIKIDO-CROSSWALK.md), [R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-005"></a>
## D-005 — Vendor equivalence not claimed
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Agent-led review can reproduce many review objectives but not proprietary engines, current intelligence feeds, provider validation, remote monitoring, or runtime protection (README.md, FRAMEWORK.md).
- Decision: Assign `vendor_equivalence: NOT_CLAIMED` and a `coverage_limit` to every control.
- Alternatives considered: Not established by available evidence.
- Consequences: No PASS result may be described as equivalent to a vendor scanner; the gaps are kept as explicit controls (INTEL, SURFACE) or limitations.
- Related: [FRAMEWORK.md](../FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

<a id="d-006"></a>
## D-006 — Separate local and external assurance decisions
- Date: 2026-11-18 · Status: Accepted
- Decided by: v2.0 authoring session (recorded retroactively 2026-12-08)
- Context: Local review cannot always verify external deployment constraints.
- Decision: Keep local review decisions separate from external evidence.
- Alternatives considered: Not established by available evidence.
- Consequences: Review reports explicitly distinguish between local assurance and provided external evidence.
- Related: [FRAMEWORK.md](../FRAMEWORK.md). Note: Recorded retroactively from FRAMEWORK.md/controls.json; original rationale as stated there.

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
