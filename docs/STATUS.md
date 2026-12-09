# Status

Last updated: 2026-12-09 · Current version: v3.0.0 (annotated tag on `main`) · Branch: `main`

## Summary

- v3.0.0 (MAJOR) delivers the scope accepted in [D-034](DECISIONS.md#d-034):
  - Repository restructure with `framework/` and `reference/`, and a central install at `~/tools/unified-code-review` with `install.py` pointer/copy/check ([R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), [D-035](DECISIONS.md#d-035)).
  - Generated `CONTROLS.md`, templates, and stats via `tools/build.py` ([R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09)).
  - Alternative evidence modes (`all`/`any`) and six corrected controls ([R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07), [D-036](DECISIONS.md#d-036)).
  - Ledger schema 3.0 with profile-sized ledgers, the P0+P1 completion gate, V5, and `ledger.py upgrade` for 2.x ledgers ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), [D-017](DECISIONS.md#d-017), [D-037](DECISIONS.md#d-037)).
  - Claude Code and Codex kits via `install.py kit` ([R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04), [D-038](DECISIONS.md#d-038)).
- The first real triage ledger converts cleanly.
- Next: a macOS check, and running the kits in both agents ([A-017](ASSUMPTIONS.md#a-017)).

## Current release contents

- **Controls:** 298 across 36 categories (287 original, 11 added in 2.1.0). Priorities: P0 39 · P1 238 · P2 21.
- **Mappings:** 178 Aikido tasks in `reference/AIKIDO-CROSSWALK.md`.
- **Profiles:** 5, all in `framework/catalog/profiles.json`. Baseline, change, release, and incident cover all 298 controls; vibe has 56 core controls plus six stacks (`wordpress` +7, `js-ts` +12, `shopify` +6, `llm` +9, `rust-tauri` +9, `python` +11).
- **Hunt packs:** 6, in `framework/hunt-packs/`: `php-wordpress.md` (WP-01–WP-20), `js-ts.md` (JS-01–JS-20), `shopify.md` (SH-01–SH-11), `llm.md` (LLM-01–LLM-10), `rust-tauri.md` (RT-01–RT-12), `python.md` (PY-01–PY-13).
- **Templates:** 4 in `framework/templates/`: `FINDING-TEMPLATE.md`, `REPORT-TEMPLATE.md`, and two generated ledger templates.
- **Tools:** 5 in `framework/tools/`: `validate_results.py`, `catalog.py`, `ledger.py`, `build.py`, `install.py`.
- **Agent kits:** 2 (Claude Code, Codex) in `framework/integrations/`.
- **Tests:** 125 (`python3 -m unittest discover -s tests`).
- **Schemas:** catalog 3.0, ledger 3.0, profiles 2.0, framework 3.0.0. JSON Schema documents are in `framework/schemas/`.

## In progress

- **v3.1.0** on branch `feat/v3.1.0` (not merged or released; kept open until the rest of v3.1.0 is done, per the owner):
  - Done: `install.py kit claude --no-settings`.
  - Remaining: item 4 under "Next up".

## Next up (ordered)

1. **macOS check:** run the tools, hunts, and install on a Mac ([A-012](ASSUMPTIONS.md#a-012), [A-014](ASSUMPTIONS.md#a-014), [A-015](ASSUMPTIONS.md#a-015)).
2. **Run the kits in Claude Code and Codex** on WSL and macOS, checking `/permissions` and `/sandbox` ([A-017](ASSUMPTIONS.md#a-017)).
3. **First real review per new stack:** calibrate the LLM, Rust/Tauri, and Python packs on real code when the owner designates a repository ([A-016](ASSUMPTIONS.md#a-016)).
4. **v3.1.0:**
   - Optional local scanner tier ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01), [D-015](DECISIONS.md#d-015)).
   - Benchmark corpus ([R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)).
   - Performance coverage ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)), blocked on [Q-05](OPENQUESTIONS.md#q-05).

## Blocked

- Account-based WordPress vulnerability databases within Tier 2 ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)) → [Q-13](OPENQUESTIONS.md#q-13).
- Performance profile and protocol ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)) → [Q-05](OPENQUESTIONS.md#q-05).
- Backlog areas ([R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)) → [Q-06](OPENQUESTIONS.md#q-06).
- Original v2.0 brief text → [Q-11](OPENQUESTIONS.md#q-11).

## Known issues

- **Agent kits:**
  - In Codex, limiting writes to `review-output/` is an instruction in the skill, not a sandbox rule.
  - In Claude Code, deny rules match command text and can be evaded; the sandbox is the real barrier ([D-038](DECISIONS.md#d-038)).
- **Resolved in 3.0.0:**
  - Validator V5 (finding links) and V6 (profile-sized ledgers).
  - V7: `package-validation.json` was removed, and the counts are now generated in `catalog/stats.json`.
  - F-01: the P0+P1 gate ([D-017](DECISIONS.md#d-017)).
  - F-07: evidence modes ([D-036](DECISIONS.md#d-036)).
  - F-09: `controls.json` and `profiles.json` are the only hand-edited catalog files.
- **Resolved in 2.1.0:**
  - F-02: agents pointed at `tools/catalog.py`.
  - F-03: vibe-code controls and packs.
  - F-08: finding and severity model.
  - F-15: wording.

## Verification state

- **Tests:** 125 passing on Python 3.10.12, WSL (2026-12-09).
- **Compatibility:**
  - The real 2.1.0 triage ledger converts with `ledger.py upgrade` to a valid schema 3.0 ledger (71 profile rows plus 4 reviewed outside the profile).
  - Other 2.x ledgers are refused, with a pointer to the converter.
  - Before the schema change, the generated baseline template was byte-identical to the hand-made one.
- **Agent kits:** tested as files only (install, settings merge, frontmatter) in a throwaway home folder. Not yet run in either agent ([A-017](ASSUMPTIONS.md#a-017)).
- **Hunt packs:**
  - Every pattern compiles under `grep -E` and matches its invented examples (tested).
  - Eight multi-step hunts run end to end on invented repositories.
  - The WordPress, JS/TS, and Shopify packs also ran read-only on one owner-designated repository, with GNU grep 3.7 in a clean bash. The LLM, Rust/Tauri, and Python packs ran only on invented code.
  - The designated repository was not modified, and nothing from it is in this repository.
- **First real review (2026-12-09):** vibe triage with both stacks on the owner-designated repository.
  - The ledger is valid: 24 PASS, 4 FAIL, 10 NOT_APPLICABLE, 33 BLOCKED. Most BLOCKED controls need local tests that require a WordPress test install.
  - After the 2.1.1 fixes, JS-18 there went from 19 false alarms to none, and WP-19 lists only real WordPress, WooCommerce, and PHP functions.
- **INSTRUCTIONS.md walkthrough (2026-12-09):** pointer, copy, check, both kits, ledger init/next/progress/validate/report, fingerprint, and upgrade ran on WSL in a throwaway repository and home folder.
- **Platforms:** WSL/Linux ✓; macOS ✗ (not tested; see [A-012](ASSUMPTIONS.md#a-012), [A-014](ASSUMPTIONS.md#a-014)).
- **Benchmark corpus:** none (planned for v3.1.0, [R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)).

## Recent changes

- **[3.0.0] (2026-12-09):** restructure and central install, generated catalog views, evidence modes, ledger schema 3 with the P0+P1 gate and V5, the 2.x converter, and Claude Code and Codex kits.
- **[2.2.0] (2026-12-09):** Shopify, LLM, Rust/Tauri, and Python hunt packs and stacks; LOGIC-08 in the vibe core with WP-20 and JS-20; version-aware profile membership.
- **[2.1.1] (2026-12-09):** JS-18 and WP-19 hunt fixes, "Choosing controls" guidance, three hunt tests.
- **[2.1.0] (2026-12-09):** vibe-code release. See [CHANGELOG.md](CHANGELOG.md).
- **[2.0.1] (2026-12-08):** license, line endings, .gitignore, maintainer instructions, validator crash fixes, test suite, project docs.
- **[2.0.0] (2026-11-18):** initial unified catalog. Tagged retroactively on 2026-12-08.

---
*This file is a snapshot and is overwritten at the end of each session or release. History lives in [CHANGELOG.md](CHANGELOG.md).*
