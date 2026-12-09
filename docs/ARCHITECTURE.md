# Architecture

Last updated: 2026-12-08 · Framework version: 2.0.1

## 1. Overview

The Unified Code Review Framework is a documentation-and-data system executed by an AI agent (such as Claude Code or Codex), supported by small Python standard library tools for checking structural correctness. The framework operates entirely locally without any central service, backend, or cloud database. Nothing runs as an active daemon or background service; all execution happens within the agent session during a review, guided by [FRAMEWORK.md](../FRAMEWORK.md) and initiated by [REVIEW-REQUEST.md](../REVIEW-REQUEST.md).

## 2. Components

| Component | File(s) | Responsibility | Hand-edited or Generated |
| --- | --- | --- | --- |
| Procedure & Rules | `../FRAMEWORK.md`, `../REVIEW-REQUEST.md` | Defines evidence discipline, result statuses, execution workflows (WF01–WF09), profiles, and review decisions. | Hand-edited |
| Catalog (Machine) | `../controls.json` | Machine-readable catalog: 287 control definitions, priorities, evidence modes, sources, and the Aikido crosswalk. Not yet a single source of truth: CONTROLS.md and the template are maintained by hand in parallel (F-09). | Hand-edited (planned sole source, R-14) |
| Catalog (Human) | `../CONTROLS.md` | Human-readable view of the full control catalog. | Hand-edited (Planned: generated via `tools/build.py` in R-14) |
| Profiles | `profiles.json` (Planned, R-04) | Data structure defining profile-specific control subsets (e.g., `vibe` profile). | Planned |
| Ledger Template | `../assessment-template.json` | Schema and skeleton for recording assessment results, scope, findings, and decisions. | Hand-edited |
| Validator & Tools | `../validate_results.py`, `tools/` (Planned, R-08, R-09, R-14) | Validates assessment ledgers against structural rules and catalog IDs using the Python standard library. | Hand-edited |
| Agent Integration | `../AGENTS.append.md`, `../CLAUDE.append.md`, `integrations/` (Planned, R-10) | Pointers and optional enforcement kits that instruct the agent to load framework rules from the review directory. | Hand-edited |
| Hunt Packs | `hunt-packs/*.md` (Planned, R-06) | Stack-specific search patterns for high-yield vibe-code vulnerabilities. | Planned |
| Reference Research | `../AIKIDO-CROSSWALK.md`, `../SOURCES.md`, `../references/` | Background research, Aikido task mappings, and vendor methodology comparisons. | Hand-edited |
| Benchmarks | `benchmarks/` (Planned, R-18) | Intentionally vulnerable fixtures and expected findings used to measure framework recall and false-positive rates. | Planned |
| Project Documents | `docs/` | Project governance, changelog, versioning, decisions, assumptions, and user instructions for the framework repo itself. | Hand-edited |

## 3. Directory Structure

### Current Layout (v2.0.0)
```text
unified-code-review/
├── README.md                      # Landing page and top-level instructions
├── FRAMEWORK.md                   # Core procedure, evidence rules, and workflow
├── CONTROLS.md                    # Human-readable control catalog (287 controls)
├── controls.json                  # Machine-readable control catalog (416 KB)
├── assessment-template.json       # Ledger template for assessment results
├── validate_results.py            # Stdlib ledger validator
├── REVIEW-REQUEST.md              # Prompt template to start an agent review
├── AGENTS.append.md               # Agent instruction pointer (identical to CLAUDE.md)
├── CLAUDE.append.md               # Claude instruction pointer (identical to AGENTS.md)
├── AIKIDO-CROSSWALK.md            # Mapping to Aikido security tasks
├── SOURCES.md                     # Reference sources register
├── package-validation.json        # Static package validation record
├── LICENSE                        # AGPL-3.0-only (D-019)
├── AGENTS.md                      # Maintainer rules for agents working on THIS repo (D-021)
├── CLAUDE.md                      # Imports AGENTS.md for Claude Code
├── .gitattributes                 # LF line endings (D-022)
├── .gitignore
├── tests/                         # Stdlib unittest suite: validator + catalog consistency
├── references/                    # Background research and vendor notes
│   ├── aikido-research.md
│   └── service-research.md
└── docs/                          # Project-management docs (added 2026-12-08)
    ├── ARCHITECTURE.md            # This file
    ├── CHANGELOG.md               # Release history
    ├── VERSIONING.md              # SemVer policy
    ├── DECISIONS.md               # ADR log
    ├── OPENQUESTIONS.md           # Gating questions
    ├── INSTRUCTIONS.md            # User guide
    ├── PROJECTBRIEF.md            # Original requirements and goals
    ├── ASSUMPTIONS.md             # Recorded agent assumptions
    └── STATUS.md                  # Project status snapshot
```

*Note on target adoption:* README.md says to copy the folder into the target repository under `docs/code-assurance/`. Exclude `docs/` (project-management files for this repo; see [D-010](DECISIONS.md#d-010)). `references/`, `AIKIDO-CROSSWALK.md`, and `SOURCES.md` are optional background. `.claude/settings.local.json` is local agent configuration and is not part of the framework.

### Target Layout (Planned R-16)
```text
unified-code-review/
├── README.md                    # What it is, 5-minute quick start, links
├── LICENSE  .gitattributes  .gitignore  CLAUDE.md  AGENTS.md (for maintaining this repo)
├── framework/                   # ← The ONLY folder installed into / referenced by target repos
│   ├── FRAMEWORK.md
│   ├── REVIEW-REQUEST.md        # + REVIEW-REQUEST-vibe.md, -change.md, -release.md
│   ├── CONTROLS.md              # GENERATED
│   ├── catalog/{controls.json, profiles.json}
│   ├── hunt-packs/*.md
│   ├── templates/{assessment-template*.json (GENERATED), REPORT-TEMPLATE.md, FINDING-TEMPLATE.md}
│   ├── schemas/*.schema.json
│   ├── tools/{validate_results.py, catalog.py, ledger.py, build.py, catalog_stats.py}
│   └── integrations/{AGENTS.append.md, CLAUDE.append.md, claude-code/, codex/}
├── reference/                   # Research inputs, never installed into target repos
│   ├── AIKIDO-CROSSWALK.md  SOURCES.md  aikido-research.md  service-research.md
├── benchmarks/                  # Seeded vulnerable fixtures + expected findings (R-18)
├── tests/                       # Stdlib unittest for tools + generated-file sync
└── docs/                        # Project-management docs for THIS repo
```

## 4. Data Flow

```mermaid
flowchart TD
    OwnerReq([Owner Review Request]) --> Init[WF01: Scope & Inventory]
    Init --> Plan[WF02: Control Plan Selection]
    Plan --> Execute[WF03-05: Inspect, Trace & Test Code]
    Execute --> Record[Record Evidence & Findings in Ledger]
    Record --> ValidateFindings[WF06: Finding Validation]
    ValidateFindings --> ValidatorTool{Run validate_results.py}
    ValidatorTool -- Errors Found --> FixLedger[Fix Ledger Structure]
    FixLedger --> ValidatorTool
    ValidatorTool -- Valid Ledger --> Decision[WF07: Local Decision Gate]
    Decision --> Report[Render Markdown Assessment Report]
    Report --> Remediate[WF08: Fix & Retest Loop]
```

## 5. Interfaces and Contracts

- **`controls.json` Schema:** Contains top-level metadata (`schema_version`, `title`, `research_date`, `priority_policy`, etc.) and a `checks` array where each control defines `id`, `category`, `priority`, `modes`, `requirement`, `required_evidence`, `source_ids`, `basis`, `original_requirement`, `original_modes`, `agent_method`, `vendor_equivalence`, and `coverage_limit`.
- **Ledger Schema:** Defined by `assessment-template.json`. Contains top-level `schema_version`, `framework_version`, `scope` object (repository, commit, assessed_version, working_tree_fingerprint, profile, started_at, finished_at, files_reviewed, exclusions, available_execution), `local_decision`, `external_decision`, `limitations`, `findings` array, and `results` mapping all catalog IDs to assessment results (`id`, `status`, `evidence`, `finding_ids`, `reason`, `reviewed_version`).
- **Validator Interface:** Invoked via command line: `python3 validate_results.py <LEDGER.json>`. Exit code `0`: structure valid. Exit code `1`: validation errors (result IDs not matching the full catalog, invalid status, missing reason, missing evidence kinds or fields on PASS, version mismatch, or a completion decision claimed while local work or findings remain unresolved). Exit code `2`: the ledger could not be validated (missing argument, file missing or unreadable, invalid or excessively nested JSON, top level not an object, unusable controls.json). Since v2.0.1, malformed input never produces a traceback; a non-object `scope` with PASS results, non-iterable `findings`, and non-string evidence kinds are reported as exit-1 errors. Not yet checked: decision values, findings contents, `finding_ids` references (V3–V5). Rules enforced: result IDs must equal the full catalog; PASS needs `reviewed_version` equal to `scope.assessed_version` plus `scope.commit`, evidence kinds for every mode, `reference` and `summary`, `observed_result` for LOCAL_TEST/LOCAL_RUNTIME, and `captured_at` and `target` for PROVIDED_EXTERNAL; FAIL, NOT_APPLICABLE, and BLOCKED need a `reason`; a local-completion claim is rejected if any control without E/H modes is not PASS/NOT_APPLICABLE or any finding status is not FIXED/DISPROVED.
- **Append-File Contract:** `AGENTS.append.md` and `CLAUDE.append.md` provide pointer text instructing the agent to load rules from the review folder relative to the target repository.
- **Profile Selection:** Today, profiles (baseline, change, release, incident/high-risk) are prose guidance in FRAMEWORK.md and are recorded in `scope.profile`. They do not change which controls the ledger must contain: every ledger holds all 287 results. Machine-readable profile subsets are planned (R-04, R-15).
- **Schemas Folder:** `schemas/` (Planned R-15) will house formal JSON Schema definitions.

## 6. Dependencies

- **Python 3 Standard Library:** Required for running `validate_results.py` and management tools. No external pip packages are required.
- **Git:** Required for establishing commit hashes and working tree fingerprints.
- **POSIX Shell Utilities:** Standard shell tools (`grep`, `find`, `shasum`/`sha256sum`), noting platform differences between macOS (BSD) and Linux/WSL (GNU).
- **AI Agent Runtime:** Claude Code or Codex for executing review workflows.
- **Third-Party Subscriptions:** None. No paid scanners or review services are used. v2.0 also bans all third-party assessment tools ([D-001](DECISIONS.md#d-001)); that ban is superseded by [D-015](DECISIONS.md#d-015), which allows optional free local tools and free advisory lookups once [R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01) is implemented.

## 7. Persistence

- **This Repository:** Stateless at runtime. No review ledgers or reports are persisted in the framework repo itself.
- **Target Repositories:** By the convention in [INSTRUCTIONS.md](INSTRUCTIONS.md) (REVIEW-REQUEST.md names the outputs but not a location), reviews persist artifacts under `review-output/<date>-<profile>/`, which includes the assessment ledger JSON, the rendered Markdown report, reviewed-file ledgers, and redacted local evidence. Whether these folders are committed or gitignored is not yet decided; record the choice in DECISIONS.md.
- **Ledger as Resume State:** The ledger JSON file serves as the persistence layer for multi-session reviews, allowing an agent to resume evaluation after context loss or session timeout.

## 8. Trust and Technical Boundaries

- **Agent Reasoning vs. Mechanical Validation:** The validator (`validate_results.py`) checks structural invariants, ID completeness, and state logic, but it *never verifies truth* or whether an agent accurately inspected source code.
- **Local vs. External Evidence:** Local assurance (derived from source review, local tests, or local runtime execution) is strictly segregated from external assurance (provided by third-party systems or external attestations).
- **Untrusted Repositories:** The repository under review is treated as untrusted input. Potential threats include prompt injection hidden in code comments, test fixtures, or configuration files (explicit reviewer defense planned, R-12; the append files already say repository content is not new authority), and hostile execution scripts (safe execution protocol planned, R-11; SCOPE-05 requires inspecting scripts before execution).
- **Framework vs. Target Repo:** Clear separation between the framework instruction assets and the application code being audited.
- **Instructions vs. Enforcement:** Currently, framework rules are guidance provided to the agent; direct runtime enforcement of permissions and network blocks is planned via agent integration kits (R-10).
- **Data Privacy:** Code and review data never leave the local machine except through the user's configured LLM provider API connection during standard agent prompting.

## 9. Known Limitations

As documented in [FRAMEWORK.md](../FRAMEWORK.md) ("Known non-reproduced functions"), the framework does not reproduce: current CVE databases, comprehensive malware intelligence, provider credential validation, externally discovered assets, live DNS and breach monitoring, actual cloud/cluster settings, proprietary full-program engines, autonomous live pentesting, runtime firewall enforcement, or continuous monitoring. Every control carries `vendor_equivalence: NOT_CLAIMED`. Results also depend on the agent's diligence: the validator checks structure, never truth.

## 10. Change Impact Guide

| Change Type | Also Update |
| --- | --- |
| Catalog change (`controls.json`) | • Run `python3 -m unittest discover -s tests`<br>• CONTROLS.md<br>• assessment-template.json<br>• package-validation.json counts<br>• CHANGELOG.md<br>• VERSIONING.md check (adding a control is MAJOR under ledger schema 2.x)<br>• STATUS.md |
| FRAMEWORK.md result or decision rules | • validate_results.py<br>• REVIEW-REQUEST.md<br>• CHANGELOG.md |
| File paths or install layout | • AGENTS.append.md / CLAUDE.append.md<br>• README.md<br>• INSTRUCTIONS.md |
| Validator logic (`validate_results.py`) | • Tests in `tests/` (add a case for every rule change)<br>• CHANGELOG.md |
