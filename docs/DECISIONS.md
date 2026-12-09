# Decisions

Last updated: 2026-12-08 · Framework version: 2.0.0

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
- Date: 2026-11-18 · Status: Accepted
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
