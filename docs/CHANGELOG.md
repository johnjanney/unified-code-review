# Changelog
Last updated: 2026-12-08 · Framework version: 2.0.1 (see [VERSIONING.md](VERSIONING.md))

All notable changes to this framework are documented here.
Format: [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) · Versioning: SemVer 2.0.0 (see [VERSIONING.md](VERSIONING.md))

## [Unreleased]
### Changed
- Recorded the owner's acceptance of the v2.1.0 scope (D-024), the 5-level finding severity scale (Q-07 → D-025), and version-aware ledger validation via `added_in` (D-026) (2026-12-08).

## [2.0.1] - 2026-12-08
### Added
- LICENSE: GNU AGPL-3.0-only (official gnu.org text), with a copyright and license notice in README.md ([D-019](DECISIONS.md#d-019)).
- `.gitattributes` (LF line endings everywhere) and `.gitignore` (Windows `Zone.Identifier` files, OS/editor files, Python caches, `review-output/`, local agent settings) ([D-022](DECISIONS.md#d-022)).
- `AGENTS.md` and `CLAUDE.md`: maintainer rules for agents working on this repository; `CLAUDE.md` imports `AGENTS.md` ([D-021](DECISIONS.md#d-021)).
- `tests/`: standard-library test suite (37 tests): every validator rule, CLI exit codes, a seeded mutation test, and catalog consistency (CONTROLS.md vs controls.json, template vs catalog, package-validation counts, version stamps). Run with `python3 -m unittest discover -s tests`.
- docs/PROJECT-UPDATE-BRIEF.md: review of framework v2.0 (findings F-01–F-18, recommendations R-01–R-21, roadmap).
- Project documentation set in docs/: [CHANGELOG.md](CHANGELOG.md), [VERSIONING.md](VERSIONING.md), [DECISIONS.md](DECISIONS.md), [OPENQUESTIONS.md](OPENQUESTIONS.md), [INSTRUCTIONS.md](INSTRUCTIONS.md), [PROJECTBRIEF.md](PROJECTBRIEF.md), [ARCHITECTURE.md](ARCHITECTURE.md), [ASSUMPTIONS.md](ASSUMPTIONS.md), [STATUS.md](STATUS.md).

### Changed
- All tracked text files converted from CRLF to LF (line endings only; no content changes).
- FRAMEWORK.md and assessment-template.json `framework_version` stamped 2.0.1. Catalog schema and ledger schema remain 2.0; ledgers made with 2.0 remain valid.
- README.md: "Project documentation" and "License" sections.
- Recorded owner answers to Q-01–Q-04 and Q-10 as D-015–D-019; D-001 superseded by D-015; A-003 confirmed; A-005 invalidated; added Q-13 and A-011.

### Fixed
- validate_results.py no longer crashes on malformed input (V1, V2). A top-level non-object, unreadable file, invalid or excessively nested JSON, missing argument, or unusable controls.json now exits 2 with a one-line message. A non-object `scope` with PASS results, non-iterable `findings`, and non-string evidence kinds are reported as errors (exit 1). Results are unchanged for every ledger v2.0 could already process (checked by differential fuzzing: 18,000 mutated ledgers, 0 mismatches).

### Notes
- Stricter validator checks (decision values, findings schema, `finding_ids` cross-references; V3–V5) are deferred to v2.1.0 or later because they would reject ledgers v2.0 accepts ([D-020](DECISIONS.md#d-020)).

## [2.0.0] - 2026-11-18
### Added
- Unified control catalog: 287 controls across 35 categories (264 preserved original master IDs + 23 new controls), in CONTROLS.md and controls.json.
- All 178 Aikido research tasks mapped in AIKIDO-CROSSWALK.md (154 OBJECTIVE_MAPPED, 24 SERVICE_SETUP_NOT_USED).
- FRAMEWORK.md workflow (WF01–WF09), review profiles (baseline, change, release, incident/high-risk), evidence levels, result and decision rules.
- REVIEW-REQUEST.md, AGENTS.append.md, CLAUDE.append.md, assessment-template.json, validate_results.py (Python standard-library ledger validator), SOURCES.md, references/ research.
### Notes
- Retroactive entry. The release date is the creation date recorded in FRAMEWORK.md. Tagged retroactively on 2026-12-08 as annotated tag `v2.0.0` on commit d468486 (recommendation R-01).
- Initial commit 2cb524e accidentally included Windows `*:Zone.Identifier` files; removed in d468486.
- Earlier 1.x history: Not established by available evidence.

[Unreleased]: https://github.com/johnjanney/unified-code-review/compare/v2.0.1...HEAD
[2.0.1]: https://github.com/johnjanney/unified-code-review/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/johnjanney/unified-code-review/releases/tag/v2.0.0

## Maintenance rules
- Every pull request or commit that changes framework behavior adds a line under `[Unreleased]`, in the right subsection.
- Catalog changes list the control IDs affected. "Added AUTHN-09" is useful; "updated controls" isn't.
- Changes that alter how ledgers validate go under **Changed** and are marked **BREAKING** when they're breaking.
- On release, rename `[Unreleased]` to the version and date, and add a fresh `[Unreleased]`.
- Starting with v3.1.0, each release entry records the benchmark recall and false-positive counts (R-18).
- Group repo hygiene and docs work under **Changed** or **Fixed**; don't omit it.
