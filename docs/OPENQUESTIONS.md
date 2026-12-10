# Open Questions
Last updated: 2026-12-10 · Framework version: 3.0.0

This document tracks decisions that only the owner can make and that block specific work. Record the answers here. To answer an open question, the owner provides the answer and date below; the agent then creates the corresponding decision entry in [DECISIONS.md](DECISIONS.md) and retires any related assumptions in [ASSUMPTIONS.md](ASSUMPTIONS.md).

## Index

| ID | Question (short) | Status | Blocks | Gating priority |
| --- | --- | --- | --- | --- |
| [Q-01](#q-01) | Tier 2 local OSS scanners | Answered | [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) | Resolved 2026-12-08 |
| [Q-02](#q-02) | Copy framework vs central clone | Answered | [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), INSTRUCTIONS | Resolved 2026-12-08 |
| [Q-03](#q-03) | P2 controls blocking review | Answered | [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08) | Resolved 2026-12-08 |
| [Q-04](#q-04) | Initial hunt pack stacks | Answered | [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03) | Resolved 2026-12-08 |
| [Q-05](#q-05) | Scope of performance coverage | Answered | [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11) | Resolved 2026-12-09 |
| [Q-06](#q-06) | Prioritization of R-21 areas | Open | [R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06) | Non-blocking until the blocked item is scheduled |
| [Q-07](#q-07) | Finding severity scale | Answered | [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08) | Resolved 2026-12-08 |
| [Q-08](#q-08) | Windows native scope | Open | INSTRUCTIONS, hunt packs | Non-blocking until the blocked item is scheduled |
| [Q-09](#q-09) | Research material location | Open | [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10) | Non-blocking until the blocked item is scheduled |
| [Q-10](#q-10) | Project license | Answered | [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14) | Resolved 2026-12-08 |
| [Q-11](#q-11) | Source of v2.0 brief | Open | PROJECTBRIEF.md | Non-blocking until the blocked item is scheduled |
| [Q-12](#q-12) | Target agent parity | Open | [R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04) | Non-blocking until the blocked item is scheduled |
| [Q-13](#q-13) | Account-based WordPress vulnerability databases | Answered | [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) | Resolved 2026-12-09 |
| [Q-14](#q-14) | Add LOGIC-08 to the vibe profile | Answered | v2.2.0 profile changes | Resolved 2026-12-09 |
| [Q-15](#q-15) | What the benchmark should test, now that a plain review matches the framework | Answered | STATUS item 4 | Resolved 2026-12-09 |
| [Q-16](#q-16) | What the framework is for, if a plain review finds the same flaws | Answered | Benchmark direction, framework cost | Option B, then option C (2026-12-09) |
| [Q-17](#q-17) | Semgrep community rules are not open source | Answered | semgrep guidance in SCANNERS.md | Option A (2026-12-10) |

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
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)
- Options: 
  - A — Keep tool-free only: strict adherence to manual/agent tracing; zero dependency on external binaries, but leaves coverage gaps for CVE databases and deep pattern matching.
  - B — Optional Tier 2 local OSS tools (off by default): allows approved local tools, recording their output as separate `LOCAL_TOOL` evidence without replacing agent reasoning.
  - C — Allow network-querying advisory tools: enables real-time CVE lookup via tools like `npm audit`, but transmits dependency lists and metadata to public services.
- Recommendation: Option B (Yes, optional and off by default)
- Answer: Option C. Optional offline tools (e.g. gitleaks, semgrep CE, bandit, PHPCS/WPCS) plus advisory-lookup tools (e.g. osv-scanner, `npm audit`, `pip-audit`, `composer audit`), each turned on per run. Only package names and versions may be sent to free public advisory databases; source code never leaves the machine except through the configured model provider. Tier 1 (tool-free) stays the default. (2026-12-08)
- Follow-up: [D-015](DECISIONS.md#d-015) created; [A-003](ASSUMPTIONS.md#a-003) confirmed; account-based WordPress vulnerability databases split out as [Q-13](#q-13).

<a id="q-02"></a>
## Q-02 — Copy `framework/` into each target repo, or reference one central clone?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), INSTRUCTIONS
- Options:
  - A — Copy `framework/` into every target repo: self-contained target repos with no external path dependencies, but leads to framework drift and copies large catalog files everywhere.
  - B — Reference one central clone by path: ensures a single source of truth and version across all projects, but requires a stable filesystem location (`~/tools/unified-code-review`).
- Recommendation: Central clone, with optional copy for portability
- Answer: Option C. One central clone per machine, at the same path on macOS and WSL, set to a release tag; target repos point to it. A small copy script installs a chosen version into a repo when that repo must be self-contained. (2026-12-08)
- Follow-up: [D-016](DECISIONS.md#d-016) created.

<a id="q-03"></a>
## Q-03 — Should P2 (quality) controls block `LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE`?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)
- Options:
  - A — Yes, P2 quality checks block completion: rigorous enforcement of all standards, but real reviews will frequently end as incomplete due to formatting or naming failures.
  - B — No, P2 checks report findings without blocking: allows reviews to reach a decision based on security (P0/P1) while still surfacing quality defects.
- Recommendation: Option B (No; report them without blocking)
- Answer: Option B. P0 and P1 controls block `LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE`; P2 results are reported but don't block. (2026-12-08)
- Follow-up: [D-017](DECISIONS.md#d-017) created.

<a id="q-04"></a>
## Q-04 — Which stacks should get hunt packs first?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03)
- Options:
  - A — Build for all common stacks immediately: Next.js/React, Supabase, Firebase, Express/Node, FastAPI, Flask/Django, generic Python, and generic JS/TS.
  - B — Prioritize a smaller subset of high-volume vibe-code stacks first (Next.js/React, Supabase, Express, FastAPI, Flask/Django) and defer others.
- Recommendation: Next.js/React, Supabase, Express, FastAPI, Flask/Django
- Answer: Owner: build packs for WordPress/WooCommerce, Shopify apps, Tauri, and Python, "plus any other stacks you recommend". Agent recommendation adopted: layered packs. Language base packs: PHP, JavaScript/TypeScript (including React and Node), Python, Rust. Platform packs: WordPress/WooCommerce, Shopify apps (Remix, Express, Prisma), Tauri. Cross-cutting pack: LLM API integrations. Build order: (1) PHP + WordPress/WooCommerce, (2) JS/TS, (3) Shopify apps, (4) LLM API integrations, (5) Rust + Tauri, (6) Python. Basis: a 2026-12-08 survey of the owner's local projects: about 20 WordPress/WooCommerce plugins, 2 Shopify apps, 1 Tauri desktop app, 2 Python projects, several projects calling LLM APIs, and none using Next.js, Supabase, Firebase, FastAPI, or Django. (2026-12-08)
- Follow-up: [D-018](DECISIONS.md#d-018) created; [A-005](ASSUMPTIONS.md#a-005) invalidated; [A-011](ASSUMPTIONS.md#a-011) added.

<a id="q-05"></a>
## Q-05 — How far should performance go (category only, a separate opt-in profile, or a measurement protocol required for release)?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)
- Options:
  - A — Keep performance as a static category only (PERF-01 through PERF-08): no runtime benchmarking required.
  - B — Introduce a separate opt-in performance profile supported by a strict runtime measurement protocol (R-17).
- Recommendation: Opt-in profile plus protocol
- Answer: Both A and B together (the owner selected both): add the performance controls that need only code reading to the catalog for every profile, and an opt-in performance add-on with the measured controls and the measurement procedure. (2026-12-09)
- Follow-up: [D-043](DECISIONS.md#d-043) created; the combined reading is [A-018](ASSUMPTIONS.md#a-018).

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
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08), [R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)
- Options:
  - A — Use the proposed 5-level scale (Critical / High / Medium / Low / Info) based on impact × exploitability with written rationale.
  - B — Adopt a formal CVSS scoring system.
- Recommendation: 5-level with written rationale
- Answer: Option A, the 5-level scale: Critical / High / Medium / Low / Info, set by impact × exploitability, with a one-line written rationale for each finding. (2026-12-08)
- Follow-up: [D-025](DECISIONS.md#d-025) created.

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
- Raised: 2026-12-08 by Claude Code (Opus 5.5), PROJECT-UPDATE-BRIEF.md · Status: Answered
- Blocks: [R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14)
- Options:
  - A — Open-source permissive license (MIT or Apache-2.0).
  - B — Proprietary / private / unlicensed.
- Recommendation: None — owner preference
- Answer: GNU Affero General Public License v3.0 only (AGPL-3.0-only). The owner's aim was to keep the framework free and open source while discouraging resale; no OSI-approved license can forbid selling, so AGPL-3.0 was chosen for its strong copyleft, which also covers hosted network services. (2026-12-08)
- Follow-up: [D-019](DECISIONS.md#d-019) created; LICENSE added on the v2.0.1 branch.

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

<a id="q-13"></a>
## Q-13 — May reviews use WordPress plugin/theme vulnerability databases that require a free account or API token (e.g. WPScan, Wordfence Intelligence)?
- Raised: 2026-12-08 by Claude Code (Opus 5.5), while recording the Q-01 answer · Status: Answered
- Blocks: WordPress advisory coverage within [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)
- Options:
  - A — No: rely on `composer audit`, the other approved advisory tools, and agent review. Known vulnerabilities in third-party WordPress plugins and themes (most of which aren't on Packagist) stay a recorded gap.
  - B — Yes, turned on per run: closes that gap, but needs an account and an API token stored outside all repositories, is rate-limited, and sends plugin/theme slugs and versions to the provider.
- Recommendation: A for now. Reviews of your own plugin code rarely depend on third-party WordPress plugins; revisit if you start reviewing whole sites.
- Answer: Option B. Yes, turned on per run, with the token stored outside every repository. (2026-12-09)
- Follow-up: [D-041](DECISIONS.md#d-041) created; superseded the same day by [D-045](DECISIONS.md#d-045) after the providers' terms were checked (WPScan CLI only, no account-based databases).

<a id="q-14"></a>
## Q-14 — Should the vibe profile include LOGIC-08 ("failures must not appear as successful operations")?
- Raised: 2026-12-09 by Claude Code (Opus 5.5), after the first real vibe-code triage · Status: Answered
- Blocks: the v2.2.0 changes to `profiles.json`
- Options:
  - A — Add LOGIC-08 to the vibe core profile in v2.2.0. Unchecked writes reported as success are common in AI-generated code and were found in the first real review. The profile grows to 56 core controls, and LOGIC-08 is T-mode, so a profile review needs one more local test to complete.
  - B — Leave the profile as it is; reviewers link LOGIC-08 from findings when they see the defect ([D-031](DECISIONS.md#d-031)).
- Recommendation: A, in v2.2.0 (MINOR), with a hunt that looks for unchecked database and HTTP write results.
- Answer: Option A. Add LOGIC-08 to the vibe profile in v2.2.0. (2026-12-09)
- Follow-up: [D-032](DECISIONS.md#d-032) created.

<a id="q-15"></a>
## Q-15 — A plain review matched the framework on the benchmark. What should the benchmark test next?
- Raised: 2026-12-09 by Claude Code (Opus 5.5), after the first baseline runs ([D-050](DECISIONS.md#d-050)) · Status: Answered
- Blocks: STATUS item 4 (making the benchmark tell releases apart)
- Context: On both larger fixtures, the same model without the framework found all 9 planted flaws, no false alarms, and about as many minor extras, using about half the tokens and a third of the time ([results](../benchmarks/results/baseline-3.1.3.md)). The planted flaws are ones a capable model finds unaided.
- Options:
  - A — Fixtures with flaws a plain review tends to skip: dependency and lockfile problems, secrets in git history, CI and deployment configuration, missing security headers, data retention, and logging of personal data. These are where the catalog and hunt packs should add detection, if they add any.
  - B — Repeat runs (about 4 × 160,000 tokens) to see whether the framework is more consistent from run to run than a plain review.
  - C — A much larger fixture with the flaws among mostly harmless code, to test whether a plain review loses flaws as the code grows.
  - D — Accept that detection on such code comes from the model, and measure the framework on what it alone produces: coverage evidence for every control. Benchmark only cost and the ledger's completeness.
- Recommendation: A first, because it tests the framework's main claim directly, then B with whatever fixtures result.
- Answer: Option A. (2026-12-09)
- Follow-up: [D-051](DECISIONS.md#d-051) created.

<a id="q-16"></a>
## Q-16 — If a plain review finds the same flaws for half the cost, what is the framework for?
- Raised: 2026-12-09 by Claude Code (Opus 5.5), after the `js-fleet-logbook` runs ([D-051](DECISIONS.md#d-051)) · Status: Answered
- Blocks: the benchmark's direction, and any work to change the framework's cost
- Context: On three fixtures (two larger application fixtures, and one built around what a plain review was expected to skip), the same model without the framework found every planted flaw with no false alarms. It used about half the tokens and a third of the time ([baseline](../benchmarks/results/baseline-3.1.3.md), [skipped](../benchmarks/results/skipped-3.1.4.md)). The framework run alone produced a control-by-control ledger with evidence, BLOCKED records for what could not be checked, a validated report, and a decision. All fixtures are small enough to read in full.
- Options:
  - A — The framework is an evidence and accountability layer. Keep detection to the model, measure the framework on cost and on the completeness and accuracy of its ledger, and work to make it cheaper.
  - B — Test where unaided reading should fail: a real-sized repository (option C of Q-15), or a cleared real repository with known past defects. Decide after that.
  - C — Add a light mode: a plain review followed by a short ledger of findings and the controls they fail, with the full profile only when an auditable record is needed.
  - D — Keep the framework as it is; detection parity on small repositories is acceptable.
- Recommendation: B first, because three small fixtures cannot show whether the method helps on repositories too large to read in full. Then A or C, depending on the result.
- Answer: Option B, with a larger invented fixture rather than a real repository (2026-12-09). After its results, option C (2026-12-09).
- Follow-up: [D-052](DECISIONS.md#d-052) created. Result ([haystack](../benchmarks/results/haystack-3.1.5.md)): the plain review again found 8 of 8, and more minor issues, at 0.7 times the framework's tokens. Then [D-053](DECISIONS.md#d-053): a light review is the default.

<a id="q-17"></a>
## Q-17 — May Tier 2 use semgrep's community rules, which are not open source?
- Raised: 2026-12-10 by Claude Code (Opus 5.5), during the first real Tier 2 run ([tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md)) · Status: Answered
- Blocks: the semgrep guidance in `framework/SCANNERS.md`
- Context: Semgrep CE ships no rules. The run used Semgrep's community rules (the `semgrep-rules` repository), fetched beside the tool and outside any repository. They are under the Semgrep Rules License v1.0, which is source-available, not open source. [D-015](DECISIONS.md#d-015) allows "free, local, open-source tools". On the benchmark applications, semgrep pointed at 11 of 68 planted flaws.
- Options:
  - A — Allow the community rules for the reviewer's own local use, and say so in SCANNERS.md. The framework never bundles or redistributes them.
  - B — Allow only open-source rule sets, for example rules the reviewer writes. Semgrep would then rarely be useful.
  - C — Drop semgrep from the scanner pack and rely on bandit, the hunt packs, and the model.
- Recommendation: A. The rules stay on the reviewer's machine, and the pack already treats every hit as a lead.
- Answer: Option A. (2026-12-10)
- Follow-up: [D-059](DECISIONS.md#d-059) created; SCANNERS.md updated.

## Answered
- [Q-01](#q-01), [Q-02](#q-02), [Q-03](#q-03), [Q-04](#q-04), [Q-07](#q-07), [Q-10](#q-10) — answered 2026-12-08.
- [Q-14](#q-14), [Q-05](#q-05), [Q-13](#q-13), [Q-15](#q-15), [Q-16](#q-16) — answered 2026-12-09.
- [Q-17](#q-17) — answered 2026-12-10.

## Withdrawn
None yet.
