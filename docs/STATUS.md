# Status

Last updated: 2026-12-08 · Current version: v2.0.0 (annotated tag on d468486) · Branch: main (v2.0.0 plus unreleased documentation commits; see `git log v2.0.0..main`)

## Summary

- v2.0 catalog is complete across 287 controls, but has never been run against a real repository.
- Comprehensive review delivered on 2026-12-08 ([PROJECT-UPDATE-BRIEF.md](PROJECT-UPDATE-BRIEF.md)).
- Complete project documentation set created under `docs/` (`CHANGELOG`, `VERSIONING`, `DECISIONS`, `OPENQUESTIONS`, `INSTRUCTIONS`, `PROJECTBRIEF`, `ARCHITECTURE`, `ASSUMPTIONS`, `STATUS`).
- Currently awaiting owner decisions on open questions ([`OPENQUESTIONS.md`](OPENQUESTIONS.md#q-01)) and acceptance of recommendations before roadmap implementation starts.

## Current release contents

- **Controls:** 287 controls across 35 categories (264 original master IDs + 23 new).
- **Priorities:** P0: 37 | P1: 230 | P2: 20.
- **Mappings:** 178 Aikido tasks mapped in `AIKIDO-CROSSWALK.md`.
- **Profiles:** 4 existing review profiles (`baseline`, `change`, `release`, `incident`).
- **Hunt packs:** 0 (planned for v2.1.0 via [R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03)).
- **Tests:** 0 automated tests (planned for v2.0.1 via [R-03](PROJECT-UPDATE-BRIEF.md#r-03--fix-validator-crashes-and-gaps-v201-non-breaking-items--f-06)).
- **Tools:** 1 tool (`validate_results.py`).

## In progress

- Nothing in progress. The project documentation set (`docs/`) was committed and pushed to `main` on 2026-12-08 and will ship in v2.0.1 (see [CHANGELOG.md](CHANGELOG.md)).

## Next up (ordered)

1. Owner answers [OPENQUESTIONS.md](OPENQUESTIONS.md) (Q-01 through Q-04) and accepts/rejects recommendations in [PROJECT-UPDATE-BRIEF.md](PROJECT-UPDATE-BRIEF.md).
2. ~~**v2.0.0 (Step 1):** Create annotated git tag `v2.0.0` on commit `d468486` ([R-01](PROJECT-UPDATE-BRIEF.md#r-01--tag-the-baseline-before-changing-anything-v200--f-16)).~~ Done 2026-12-08.
3. **v2.0.1 (Step 2):** Repository hygiene and fixes ([R-02](PROJECT-UPDATE-BRIEF.md#r-02--repo-hygiene-v201--f-12-f-13-f-14), [R-03](PROJECT-UPDATE-BRIEF.md#r-03--fix-validator-crashes-and-gaps-v201-non-breaking-items--f-06)): add `.gitattributes`, `.gitignore`, repository-level `CLAUDE.md`/`AGENTS.md`, non-breaking validator hardening, and Python `unittest` suite.
4. **v2.1.0 (Step 3):** Vibe-code profile, new controls, stack hunt packs, report/finding templates, ledger helper, and prompt-injection defense ([R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02) through [R-12](PROJECT-UPDATE-BRIEF.md#r-12--defend-the-reviewer-against-prompt-injection-v210--f-03-f-04)).

## Blocked

- Tier 2 local open-source scanner support ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)) → Blocked by [Q-01](OPENQUESTIONS.md#q-01).
- Directory restructure ([R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10)) and installation method → Blocked by [Q-02](OPENQUESTIONS.md#q-02).
- Priority-aware completion gate ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08)) → Blocked by [Q-03](OPENQUESTIONS.md#q-03).
- Stack hunt packs ([R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03)) → Blocked by [Q-04](OPENQUESTIONS.md#q-04).
- Performance profile and protocol ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)) → Blocked by [Q-05](OPENQUESTIONS.md#q-05).
- Backlog area prioritization ([R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)) → Blocked by [Q-06](OPENQUESTIONS.md#q-06).
- Repository license → Blocked by [Q-10](OPENQUESTIONS.md#q-10).
- Original project brief text → Blocked by [Q-11](OPENQUESTIONS.md#q-11).

## Known issues

See full details in [PROJECT-UPDATE-BRIEF.md#3-findings](PROJECT-UPDATE-BRIEF.md#3-findings).
- **V1:** Top-level JSON arrays/non-objects crash `validate_results.py` with an unhandled traceback instead of a clean error.
- **V2:** A non-object `scope` field causes an `AttributeError` on PASS results.
- **V3:** Decision values (`local_decision` / `external_decision`) are not validated against allowed sets.
- **V4:** Findings entries are not validated; non-object entries are skipped silently, and finding statuses (`FIXED`/`DISPROVED`) are undocumented.
- **V5:** `finding_ids` references are not cross-checked against `findings`, and FAIL results do not require linked findings.
- **V6:** Ledgers must contain every catalog ID (subset profiles impossible); framework version is unchecked.
- **V7:** Zero automated tests; `package-validation.json` statistic ("9 checks passed") is static and unreproducible.
- **V8:** Working tree fingerprint instructions lack platform-specific recipes (`sha256sum` vs `shasum -a 256`).
- **F-02:** `controls.json` is ~416 KB (~100k tokens), exhausting agent working context unnecessarily.
- **F-07:** Evidence modes mismatch control wording on several controls (e.g. TYPES-01, CRYPTO-07).
- **F-09:** Catalog exists in three hand-maintained copies (`CONTROLS.md`, `controls.json`, `assessment-template.json`).
- **F-12–F-14:** CRLF line endings, missing `.gitattributes`, `.gitignore`, and `LICENSE`.

## Verification state

- **Automated tests:** None exist currently (scheduled for v2.0.1 via [R-03](PROJECT-UPDATE-BRIEF.md#r-03--fix-validator-crashes-and-gaps-v201-non-breaking-items--f-06)).
- **Validator execution:** Validated successfully against shipped `assessment-template.json` on WSL (2026-12-08).
- **Catalog consistency:** `CONTROLS.md` and `controls.json` verified consistent across all 287 IDs (2026-12-08).
- **Platforms tested:** WSL/Linux ✓ partial (2026-12-08: validator run and the Linux fingerprint command from INSTRUCTIONS.md executed; the full INSTRUCTIONS.md walkthrough not yet run); macOS ✗ (not tested).
- **Benchmark corpus:** None (scheduled for v3.1.0 via [R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)).

## Recent changes

- **[Unreleased] (2026-12-08):** Project update brief and documentation set added in `docs/`; README links them; docs updated after tagging.
- **[2.0.0] (2026-11-18):** Initial unified catalog (287 controls, 35 categories, 178 Aikido tasks mapped, assessment template, stdlib validator). Tagged retroactively on `d468486` on 2026-12-08.

---
*Note: This file is a snapshot and gets overwritten at the end of each session or release. Permanent history is maintained in [CHANGELOG.md](CHANGELOG.md).*
