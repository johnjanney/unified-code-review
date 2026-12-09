# Open Questions
Last updated: 2026-12-08 · Framework version: 2.0.0 (tag pending)

This document tracks decisions that only the owner can make and that block specific work. Record the answers here. To answer an open question, the owner provides the answer and date below; the agent then creates the corresponding decision entry in [DECISIONS.md](DECISIONS.md) and retires any related assumptions in [ASSUMPTIONS.md](ASSUMPTIONS.md).

## Index

| ID | Question (short) | Status | Blocks | Gating priority |
| --- | --- | --- | --- | --- |
| [Q-01](#q-01) | Tier 2 local OSS scanners | Open | [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) | Blocking (step 0 of roadmap) |
| [Q-02](#q-02) | Copy framework vs central clone | Open | [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), INSTRUCTIONS | Blocking (step 0 of roadmap) |
| [Q-03](#q-03) | P2 controls blocking review | Open | [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08) | Blocking (step 0 of roadmap) |
| [Q-04](#q-04) | Initial hunt pack stacks | Open | [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03) | Blocking (step 0 of roadmap) |
| [Q-05](#q-05) | Scope of performance coverage | Open | [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11) | Non-blocking until the blocked item is scheduled |
| [Q-06](#q-06) | Prioritization of R-21 areas | Open | [R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06) | Non-blocking until the blocked item is scheduled |
| [Q-07](#q-07) | Finding severity scale | Open | [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08) | Non-blocking until the blocked item is scheduled |
| [Q-08](#q-08) | Windows native scope | Open | INSTRUCTIONS, hunt packs | Non-blocking until the blocked item is scheduled |
| [Q-09](#q-09) | Research material location | Open | [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10) | Non-blocking until the blocked item is scheduled |
| [Q-10](#q-10) | Project license | Open | [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14) | Non-blocking until the blocked item is scheduled |
| [Q-11](#q-11) | Source of v2.0 brief | Open | PROJECTBRIEF.md | Non-blocking until the blocked item is scheduled |
| [Q-12](#q-12) | Target agent parity | Open | [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04) | Non-blocking until the blocked item is scheduled |

## Entry template

```markdown
## Q-001 — <question>
- Raised: YYYY-MM-DD by <who> · Status: Open | Answered | Withdrawn
- Blocks: <R-/feature IDs>
- Options: <A — tradeoff> / <B — tradeoff>
- Recommendation: <if any>
- Answer: <owner's answer, verbatim or faithfully summarized> (YYYY-MM-DD)
- Follow-up: <D-xxx decision created / A-xxx assumption retired>
```

---

<a id="q-01"></a>
## Q-01 — Should an optional Tier 2 allow free, local, open-source scanners (gitleaks, semgrep CE, osv-scanner, etc.) as separately recorded evidence, given that the goal is "no subscriptions" rather than "no tools"?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)
- Options: 
  - A — Keep tool-free only: strict adherence to manual/agent tracing; zero dependency on external binaries, but leaves coverage gaps for CVE databases and deep pattern matching.
  - B — Optional Tier 2 local OSS tools (off by default): allows approved local tools, recording their output as separate `LOCAL_TOOL` evidence without replacing agent reasoning.
  - C — Allow network-querying advisory tools: enables real-time CVE lookup via tools like `npm audit`, but transmits dependency lists and metadata to public services.
- Recommendation: Option B (Yes, optional and off by default)
- Answer: _Pending_
- Follow-up: Corresponds to [ASSUMPTIONS.md#a-003](ASSUMPTIONS.md#a-003). Resolves via [DECISIONS.md](DECISIONS.md) once answered.

<a id="q-02"></a>
## Q-02 — Copy `framework/` into each target repo, or reference one central clone?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), INSTRUCTIONS
- Options:
  - A — Copy `framework/` into every target repo: self-contained target repos with no external path dependencies, but leads to framework drift and copies large catalog files everywhere.
  - B — Reference one central clone by path: ensures a single source of truth and version across all projects, but requires a stable filesystem location (`~/tools/unified-code-review`).
- Recommendation: Central clone, with optional copy for portability
- Answer: _Pending_
- Follow-up: Linked to [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10).

<a id="q-03"></a>
## Q-03 — Should P2 (quality) controls block `LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE`?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)
- Options:
  - A — Yes, P2 quality checks block completion: rigorous enforcement of all standards, but real reviews will frequently end as incomplete due to formatting or naming failures.
  - B — No, P2 checks report findings without blocking: allows reviews to reach a decision based on security (P0/P1) while still surfacing quality defects.
- Recommendation: Option B (No; report them without blocking)
- Answer: _Pending_
- Follow-up: Linked to [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08).

<a id="q-04"></a>
## Q-04 — Which stacks should get hunt packs first?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03)
- Options:
  - A — Build for all common stacks immediately: Next.js/React, Supabase, Firebase, Express/Node, FastAPI, Flask/Django, generic Python, and generic JS/TS.
  - B — Prioritize a smaller subset of high-volume vibe-code stacks first (Next.js/React, Supabase, Express, FastAPI, Flask/Django) and defer others.
- Recommendation: Next.js/React, Supabase, Express, FastAPI, Flask/Django
- Answer: _Pending_
- Follow-up: Corresponds to [ASSUMPTIONS.md#a-005](ASSUMPTIONS.md#a-005). Linked to [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03).

<a id="q-05"></a>
## Q-05 — How far should performance go (category only, a separate opt-in profile, or a measurement protocol required for release)?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)
- Options:
  - A — Keep performance as a static category only (PERF-01 through PERF-08): no runtime benchmarking required.
  - B — Introduce a separate opt-in performance profile supported by a strict runtime measurement protocol (R-17).
- Recommendation: Opt-in profile plus protocol
- Answer: _Pending_
- Follow-up: Linked to [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11).

<a id="q-06"></a>
## Q-06 — Which R-21 areas (OBS, CONFIG, MOBILE, DOCS, PAYMENTS, EMAIL) matter to you, and in what order?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)
- Options:
  - A — Implement all backlog areas in a fixed sequence.
  - B — Select specific areas based on immediate project needs; leave others unaddressed.
- Recommendation: None — owner preference
- Answer: _Pending_
- Follow-up: Linked to [R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06).

<a id="q-07"></a>
## Q-07 — What severity scale should findings use (the proposed 5-level scale, or CVSS)?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)
- Options:
  - A — Use the proposed 5-level scale (Critical / High / Medium / Low / Info) based on impact × exploitability with written rationale.
  - B — Adopt a formal CVSS scoring system.
- Recommendation: 5-level with written rationale
- Answer: _Pending_
- Follow-up: Linked to [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08) and [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08).

<a id="q-08"></a>
## Q-08 — Is Windows without WSL in scope, or only macOS and WSL/Linux?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: INSTRUCTIONS, hunt packs
- Options:
  - A — Support native Windows (PowerShell, cmd, native find/grep/path separators).
  - B — Restrict formal support to macOS and Linux/WSL.
- Recommendation: macOS and WSL/Linux only
- Answer: _Pending_
- Follow-up: Corresponds to [ASSUMPTIONS.md#a-004](ASSUMPTIONS.md#a-004).

<a id="q-09"></a>
## Q-09 — Should research material (Aikido and vendor research) stay in this repo under `reference/`, or move to a separate archive repo?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10)
- Options:
  - A — Keep research material under `reference/` in the main repo (excluded from target installations via R-16 restructure).
  - B — Move all research material to a separate dedicated archive or documentation repository.
- Recommendation: Keep under `reference/`
- Answer: _Pending_
- Follow-up: Linked to [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10).

<a id="q-10"></a>
## Q-10 — Which license applies (MIT, Apache-2.0, private/unlicensed)?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14)
- Options:
  - A — Open-source permissive license (MIT or Apache-2.0).
  - B — Proprietary / private / unlicensed.
- Recommendation: None — owner preference
- Answer: _Pending_
- Follow-up: Linked to [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14).

<a id="q-11"></a>
## Q-11 — Where is the original brief or prompt that produced v2.0?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: PROJECTBRIEF.md
- Options:
  - A — Locate and insert the original prompt/brief text verbatim.
  - B — Rely on the synthesized goal statement recorded in [PROJECTBRIEF.md](PROJECTBRIEF.md).
- Recommendation: Owner to supply the text
- Answer: _Pending_
- Follow-up: Linked to [PROJECTBRIEF.md](PROJECTBRIEF.md).

<a id="q-12"></a>
## Q-12 — Should the framework stay equally usable by Codex, or is Claude Code the primary target?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Open
- Blocks: [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04)
- Options:
  - A — Maintain dual support for both Claude Code and Codex enforcement kits.
  - B — Focus exclusively on Claude Code and deprecate Codex integration.
- Recommendation: Keep both
- Answer: _Pending_
- Follow-up: Corresponds to [ASSUMPTIONS.md#a-002](ASSUMPTIONS.md#a-002). Linked to [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04).

## Answered
None yet.

## Withdrawn
None yet.
