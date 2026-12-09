# Status

Last updated: 2026-12-09 · Current version: v2.2.0 (annotated tag on `main`) · Branch: `main`

## Summary

- v2.2.0 (MINOR) completes the stack order set in [D-018](DECISIONS.md#d-018): hunt packs for Shopify apps, LLM API integrations, Rust and Tauri, and Python, each a stack of the vibe profile ([D-033](DECISIONS.md#d-033)).
- LOGIC-08 (failures reported as success) joined the vibe core, with a hunt in the WordPress and JS/TS packs. Profile membership is version-aware, so completed 2.1.x triage ledgers stay valid ([D-032](DECISIONS.md#d-032)).
- The new LLM, Rust/Tauri, and Python packs were tested only on invented code; the Shopify pack also ran read-only on the one owner-designated repository ([A-016](ASSUMPTIONS.md#a-016)).
- Next: a macOS check, then v3.0.0.

## Current release contents

- **Controls:** 298 across 36 categories (264 original master IDs, 23 added in 2.0, 11 added in 2.1.0). Priorities: P0 39 · P1 238 · P2 21.
- **Mappings:** 178 Aikido tasks in `AIKIDO-CROSSWALK.md`.
- **Profiles:** 5. Baseline, change, release, and incident/high-risk are prose in FRAMEWORK.md; vibe-code triage is machine-readable in `profiles.json` (56 core controls; stacks `wordpress` +7, `js-ts` +12, `shopify` +6, `llm` +9, `rust-tauri` +9, `python` +11).
- **Hunt packs:** 6. `php-wordpress.md` (WP-01–WP-20), `js-ts.md` (JS-01–JS-20), `shopify.md` (SH-01–SH-11), `llm.md` (LLM-01–LLM-10), `rust-tauri.md` (RT-01–RT-12), `python.md` (PY-01–PY-13).
- **Templates:** 2. `templates/FINDING-TEMPLATE.md`, `templates/REPORT-TEMPLATE.md`.
- **Tools:** 3. `validate_results.py`, `tools/catalog.py`, `tools/ledger.py`.
- **Tests:** 102 (`python3 -m unittest discover -s tests`).
- **Schemas:** catalog 2.0, ledger 2.0, profiles 1.1, framework 2.2.0.

## In progress

- **v3.0.0** on branch `feat/v3.0.0` (not released): scope accepted in [D-034](DECISIONS.md#d-034). Order: restructure (R-16), generated views (R-14), evidence modes (R-13), ledger schema v3 with V5 and the converter (R-15), agent kits (R-10), install script, docs, release.

## Next up (ordered)

1. **macOS check:** run the hunt packs and the tools on a Mac ([A-012](ASSUMPTIONS.md#a-012), [A-014](ASSUMPTIONS.md#a-014), [A-015](ASSUMPTIONS.md#a-015)).
2. **First real review per new stack:** calibrate the LLM, Rust/Tauri, and Python packs on real code when the owner designates a repository ([A-016](ASSUMPTIONS.md#a-016)).
3. **v3.0.0** (MAJOR): evidence-mode fixes ([R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07)), a single source with generated views ([R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09)), ledger schema v3 with profile-sized ledgers and the P0+P1 gate ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), [D-017](DECISIONS.md#d-017)), the repository restructure and central install ([R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), [D-016](DECISIONS.md#d-016)), enforcement kits ([R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04)), and V5.

## Blocked

- Account-based WordPress vulnerability databases within Tier 2 ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)) → [Q-13](OPENQUESTIONS.md#q-13).
- Performance profile and protocol ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)) → [Q-05](OPENQUESTIONS.md#q-05).
- Backlog areas ([R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)) → [Q-06](OPENQUESTIONS.md#q-06).
- Original v2.0 brief text → [Q-11](OPENQUESTIONS.md#q-11).

## Known issues

- **Validator:** V1–V4 fixed (V3 and V4 in 2.1.0). Open: V5 `finding_ids` not cross-checked and FAIL needs no linked finding (v3.0.0); V6 every ledger still lists every control up to its version (v3.0.0). V7: `package-validation.json` `validator_checks_passed` remains unreproducible.
- **F-01:** full reviews rarely reach "complete" (gate fix decided in [D-017](DECISIONS.md#d-017), ships in v3.0.0). The vibe profile decision is the interim answer for a fast review.
- **F-07:** evidence-mode mismatches (v3.0.0).
- **F-09:** catalog copies are still hand-maintained (controls.json, CONTROLS.md, template, package counts); tests catch drift; generation planned (R-14).
- Resolved in 2.1.0: F-02 (agents pointed at `tools/catalog.py`), F-03 (vibe-code controls and packs), F-08 (finding and severity model), F-15 (wording).

## Verification state

- **Tests:** 102 passing on Python 3.10.12, WSL (2026-12-09).
- **Compatibility:** the v2.0.1 template and a completed v2.0.1-style ledger validate under 2.1.0. A fuzz comparison with the v2.0.1 validator (about 10,000 mutated ledgers) found newly rejected ledgers only where decision values were invented or `framework_version` was invalid or newer than the catalog.
- **Hunt packs:** every pattern compiles under `grep -E` and matches its invented examples (test); eight multi-step hunts run end to end on invented repositories. The WordPress, JS/TS, and Shopify packs ran read-only on one owner-designated repository with GNU grep 3.7 in a clean bash; the LLM, Rust/Tauri, and Python packs only on invented code. The repository was not modified, and nothing from it is in this repository.
- **First real review (2026-12-09):** vibe triage with both stacks on the owner-designated repository; ledger valid, 24 PASS, 4 FAIL, 10 NOT_APPLICABLE, 33 BLOCKED (mostly local tests needing a WordPress test install). After the 2.1.1 fixes, JS-18 there went from 19 false alarms to none, and WP-19 lists only real WordPress, WooCommerce, and PHP functions.
- **INSTRUCTIONS.md walkthrough:** install, ledger init, catalog, next, progress, fingerprint, validate, report, and a hunt ran on WSL in a throwaway repository (2026-12-09).
- **Platforms:** WSL/Linux ✓; macOS ✗ (not tested; see [A-012](ASSUMPTIONS.md#a-012), [A-014](ASSUMPTIONS.md#a-014)).
- **Benchmark corpus:** none (planned for v3.1.0, [R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)).

## Recent changes

- **[2.2.0] (2026-12-09):** Shopify, LLM, Rust/Tauri, and Python hunt packs and stacks; LOGIC-08 in the vibe core with WP-20 and JS-20; version-aware profile membership.
- **[2.1.1] (2026-12-09):** JS-18 and WP-19 hunt fixes, "Choosing controls" guidance, three hunt tests.
- **[2.1.0] (2026-12-09):** vibe-code release. See [CHANGELOG.md](CHANGELOG.md).
- **[2.0.1] (2026-12-08):** license, line endings, .gitignore, maintainer instructions, validator crash fixes, test suite, project docs.
- **[2.0.0] (2026-11-18):** initial unified catalog. Tagged retroactively on 2026-12-08.

---
*This file is a snapshot and is overwritten at the end of each session or release. History lives in [CHANGELOG.md](CHANGELOG.md).*
