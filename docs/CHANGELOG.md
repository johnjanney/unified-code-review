# Changelog
Last updated: 2026-12-08 · Framework version: 2.0.0 (see [VERSIONING.md](VERSIONING.md))

All notable changes to this framework are documented here.
Format: [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) · Versioning: SemVer 2.0.0 (see [VERSIONING.md](VERSIONING.md))

## [Unreleased]
### Added
- LICENSE: GNU AGPL-3.0-only (official gnu.org text), with a copyright and license notice in README.md ([D-019](DECISIONS.md#d-019)) (2026-12-08).
- docs/PROJECT-UPDATE-BRIEF.md: review of framework v2.0 with findings F-01–F-18, recommendations R-01–R-21, and a release roadmap (2026-12-08).
- Project documentation set in docs/: [CHANGELOG.md](CHANGELOG.md), [VERSIONING.md](VERSIONING.md), [DECISIONS.md](DECISIONS.md), [OPENQUESTIONS.md](OPENQUESTIONS.md), [INSTRUCTIONS.md](INSTRUCTIONS.md), [PROJECTBRIEF.md](PROJECTBRIEF.md), [ARCHITECTURE.md](ARCHITECTURE.md), [ASSUMPTIONS.md](ASSUMPTIONS.md), [STATUS.md](STATUS.md) (2026-12-08). Planned to ship as part of v2.0.1.

### Changed
- Recorded owner answers to Q-01–Q-04 as D-015–D-018; D-001 superseded by D-015; A-003 confirmed; A-005 invalidated; added Q-13 and A-011 (2026-12-08).
- Project docs updated to record the v2.0.0 tag (D-012 accepted, STATUS refreshed, CHANGELOG release links) (2026-12-08).
- README.md: added a "Project documentation" section linking docs/ and noting that docs/ is not copied into target repositories (2026-12-08).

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

[Unreleased]: https://github.com/johnjanney/unified-code-review/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/johnjanney/unified-code-review/releases/tag/v2.0.0

## Maintenance rules
- Every pull request or commit that changes framework behavior adds a line under `[Unreleased]`, in the right subsection.
- Catalog changes list the control IDs affected. "Added AUTHN-09" is useful; "updated controls" isn't.
- Changes that alter how ledgers validate go under **Changed** and are marked **BREAKING** when they're breaking.
- On release, rename `[Unreleased]` to the version and date, and add a fresh `[Unreleased]`.
- Starting with v3.1.0, each release entry records the benchmark recall and false-positive counts (R-18).
- Group repo hygiene and docs work under **Changed** or **Fixed**; don't omit it.
