# Status

Last updated: 2026-12-10 · Current version: v3.2.4 (annotated tag on `main`) · Branch: `main` (unreleased)

## Summary

- v3.1.0 (MINOR) delivers the rest of the v3 plan:
  - Optional Tier 2 scanner pack `framework/SCANNERS.md` with `LOCAL_TOOL` evidence (mode L; INTEL-01 and INTEL-05 accept triaged advisory lookups) ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01), [D-039](DECISIONS.md#d-039)).
  - WPScan CLI guidance for local test sites only ([D-045](DECISIONS.md#d-045)).
  - Claude kit `--advisories` and `--no-settings` ([D-040](DECISIONS.md#d-040), [D-044](DECISIONS.md#d-044)) and corrected network wording.
  - Performance controls PERF-09–PERF-15 and the opt-in `performance` profile with `framework/PERFORMANCE.md` and per-profile `gate` ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11), [D-043](DECISIONS.md#d-043), [D-046](DECISIONS.md#d-046)).
  - Benchmark of four deliberately vulnerable sample apps with answer keys and `benchmarks/score.py` ([R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310), [D-042](DECISIONS.md#d-042), [D-047](DECISIONS.md#d-047)).
  - Four hunt-pack fixes the benchmark exposed (LLM-03, LLM-04, LLM-06, JS-05).
- v3.1.1 (PATCH): two larger benchmark fixtures, `wp-store-credit` and `ts-team-api`, and review copies without the banner ([D-048](DECISIONS.md#d-048)). Results are in `benchmarks/results/v3.1.0-hard.md`.
- v3.1.2 (PATCH): the agent kits were run headless on WSL. Their write limits are corrected: the Codex profile makes `/tmp` read-only, and the Claude Code documentation now describes what its sandbox actually enforces ([D-049](DECISIONS.md#d-049)).
- v3.1.3 (PATCH): the LLM and Rust/Tauri hunt packs were calibrated on real code. Four pattern gaps are fixed, and every pack now skips `review-output/` ([A-016](ASSUMPTIONS.md#a-016)).
- v3.1.4 (PATCH): benchmark baselines and better scoring. A plain review found every planted flaw at about half the cost, so the benchmark's next direction waits on Q-15.
- v3.1.5 (PATCH): a fixture built around flaws a plain review may skip gave the same parity, so the benchmark's direction waits on Q-16.
- v3.1.6 (PATCH): a fixture too large to read in full also showed parity.
- v3.2.0 (MINOR): a light review is the default ([D-053](DECISIONS.md#d-053), [D-054](DECISIONS.md#d-054), answering [Q-16](OPENQUESTIONS.md#q-16) with option C). The new `light` profile records findings and the controls they fail, with no control rows and no completion claim; its whole procedure is the one-page `framework/LIGHT.md`. On `py-facility-desk` it found 8 of 8 at 0.79 times the vibe run's tokens (1.1 times a plain review).
- v3.2.1 (PATCH): light reviews look for correctness defects too ([D-055](DECISIONS.md#d-055)). Repeat runs and a real repository put a light review's cost at about a plain review's, plus about 11k tokens of framework text.
- v3.2.2 (PATCH): an optional second pass for light reviews (`/ucr-review light second-pass`); LIGHT.md keeps the security and correctness steps after a plain-wording trial found less ([D-056](DECISIONS.md#d-056), [D-057](DECISIONS.md#d-057)).
- v3.2.3 (PATCH): a two-pass light review of real code found 28 issues, including 17 of a plain review's 19, at 2.6 times its tokens.
- v3.2.4 (PATCH): the first real use of the Tier 2 tools and the performance profile, on this repository ([tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md)). The offline tools pointed at 12 of 68 planted fixture flaws. Fixes: osv-scanner `--no-resolve` ([D-058](DECISIONS.md#d-058)) and other SCANNERS.md corrections, a PERFORMANCE.md timing note, a validator loop (PERF-01), and a cost claim in INSTRUCTIONS.md (PERF-08).
- Unreleased (PATCH): [Q-17](OPENQUESTIONS.md#q-17) answered with option A: semgrep's community rules may be used locally, never bundled ([D-059](DECISIONS.md#d-059)). A CodeQL workflow (Python and workflows) skips the benchmark fixtures ([D-060](DECISIONS.md#d-060), [D-061](DECISIONS.md#d-061)).
- CodeQL runs from the workflow (default setup off) and found nothing in framework code. The 19 fixture alerts are closed (10 fixed by the path filter, 9 dismissed as used in tests, naming answer-key entries), and the 75 Dependabot alerts on fixture manifests are dismissed as not used (2026-12-10). New advisories on fixture manifests will open new Dependabot alerts.
- Python 3.8 is confirmed as the minimum ([A-012](ASSUMPTIONS.md#a-012)); a Tests workflow runs the suite on 3.8 and the newest 3.x.
- Next: the macOS check, which the owner will run later on their Mac.

## Current release contents

- **Controls:** 305 across 36 categories (287 original, 11 added in 2.1.0, 7 added in 3.1.0). Priorities: P0 39 · P1 238 · P2 28.
- **Mappings:** 178 Aikido tasks in `reference/AIKIDO-CROSSWALK.md`.
- **Profiles:** 7, all in `framework/catalog/profiles.json`. Light, the default, lists no controls (findings only) and indexes the vibe controls for its stacks. Baseline, change, release, and incident cover all 305 controls; vibe has 56 core controls plus six stacks (`wordpress` +7, `js-ts` +12, `shopify` +6, `llm` +9, `rust-tauri` +9, `python` +11); performance is opt-in, covers all 15 PERF controls, and gates P0–P2.
- **Hunt packs:** 6, in `framework/hunt-packs/`: `php-wordpress.md` (WP-01–WP-20), `js-ts.md` (JS-01–JS-20), `shopify.md` (SH-01–SH-11), `llm.md` (LLM-01–LLM-10), `rust-tauri.md` (RT-01–RT-12), `python.md` (PY-01–PY-13).
- **Templates:** 4 in `framework/templates/`: `FINDING-TEMPLATE.md`, `REPORT-TEMPLATE.md`, and two generated ledger templates.
- **Tools:** 5 in `framework/tools/`: `validate_results.py`, `catalog.py`, `ledger.py`, `build.py`, `install.py`; plus `benchmarks/score.py` (maintainer-only).
- **Framework documents:** `FRAMEWORK.md`, `LIGHT.md`, `REVIEW-REQUEST.md`, `CONTROLS.md` (generated), `SCANNERS.md`, `PERFORMANCE.md`.
- **Agent kits:** 2 (Claude Code, Codex) in `framework/integrations/`.
- **Tests:** 174 (`python3 -m unittest discover -s tests`).
- **Schemas:** catalog 3.0, ledger 3.0, profiles 2.0 (optional `gate`, `findings_only`, and `index` fields added), framework 3.2.4. JSON Schema documents are in `framework/schemas/`.

## In progress

- None.

## Next up (ordered)

1. **Review fixes (owner starts):** a light review on 2026-12-10 found 6 issues in the framework's own tools (3 MEDIUM, 2 LOW, 1 INFO). [REVIEW-FIXES-PLAN.md](REVIEW-FIXES-PLAN.md) has the findings, fixes, tests, and order of work; the owner chooses how F-001 handles conflicting settings. Planned as PATCH 3.2.5.
2. **macOS check (owner, later on their Mac):** run the tests, hunts, and install on a Mac ([A-014](ASSUMPTIONS.md#a-014), [A-015](ASSUMPTIONS.md#a-015)). The Python 3.8 floor is confirmed ([A-012](ASSUMPTIONS.md#a-012)).
3. **Interactive kit checks:** the owner opens `/permissions` and `/sandbox` in Claude Code, types `/ucr-review`, and runs an interactive `codex --profile ucr-review` session, on WSL and macOS. The headless WSL runs are done ([A-017](ASSUMPTIONS.md#a-017), [D-049](DECISIONS.md#d-049)).
4. **Python pack calibration:** the LLM and Rust/Tauri packs were run on owner-designated repositories and fixed. The Python pack waits for the owner to name a Python repository ([A-016](ASSUMPTIONS.md#a-016)).
5. **Second pass measured:** on one real repository, a two-pass light review found 28 issues, including 17 of a plain review's 19, at 2.6 times its tokens ([second-pass-3.2.2](../benchmarks/results/second-pass-3.2.2.md)). The interactive check of `/ucr-review light second-pass` is part of item 3.
6. **Rest of Tier 2 and the performance profile:** both ran on this repository on 2026-12-10 ([tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md)). Still to do: Tier 2 on an owner-cleared repository with its own lockfiles; PHPCS/WPCS and WPScan, never run; the performance profile on an application with a database or frontend.

## Blocked

- Backlog areas ([R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)) → [Q-06](OPENQUESTIONS.md#q-06).
- Original v2.0 brief text → [Q-11](OPENQUESTIONS.md#q-11).

## Known issues

- **Agent kits:**
  - In Codex, limiting writes to `review-output/` is an instruction in the skill, not a sandbox rule.
  - In Claude Code, deny rules match command text and can be evaded; the sandbox is the real barrier ([D-038](DECISIONS.md#d-038)).
- **Benchmark:** scores are indicative only. All six fixtures scored 100% recall, including the two larger ones reviewed blind, so recall cannot yet show differences between releases ([A-019](ASSUMPTIONS.md#a-019)).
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

- **Tests:** 174 passing on Python 3.10.12, WSL, and on Python 3.8.20 in Docker (2026-12-10); hunt-pack tests use GNU grep 3.7. Not yet run on macOS.
- **Tier 2 tools (2026-12-10, WSL on aarch64):** gitleaks 8.30.1, bandit 1.9.4, semgrep 1.189.0 with local community rules, osv-scanner 2.7.1, npm audit, and pip-audit 2.10.1 ran on this repository. They are installed at user level, outside any repository. PHPCS/WPCS and WPScan are not installed.
- **Compatibility:**
  - The real 2.1.0 triage ledger converts with `ledger.py upgrade` to a valid schema 3.0 ledger (71 profile rows plus 4 reviewed outside the profile).
  - Other 2.x ledgers are refused, with a pointer to the converter.
  - Before the schema change, the generated baseline template was byte-identical to the hand-made one.
  - 3.0.0 ledgers validate unchanged under 3.1.0 (PERF-09–PERF-15 are required only from 3.1.0).
- **Agent kits:** tested as files (install, settings merge, frontmatter) in a throwaway home folder, including `--no-settings` and `--advisories`. Both kits were also run headless on WSL (Claude Code 2.1.341, Codex 0.170.0) in a throwaway repository, on 2026-12-09:
  - The settings load, the network is blocked, and writes outside the repository fail.
  - Writes inside the repository are allowed in both agents.
  - In Codex, `/tmp` is now read-only.
  - The interactive screens are not yet checked ([D-049](DECISIONS.md#d-049)).
- **Hunt packs:**
  - Every pattern compiles under `grep -E` and matches its invented examples (tested).
  - Eight multi-step hunts run end to end on invented repositories.
  - The WordPress, JS/TS, and Shopify packs also ran read-only on one owner-designated repository, with GNU grep 3.7 in a clean bash.
  - The LLM and Rust/Tauri packs ran read-only on two more owner-designated repositories on 2026-12-09, and four pattern gaps were fixed. The Python pack has run only on invented code.
  - The designated repository was not modified, and nothing from it is in this repository.
  - The four widened searches (LLM-03, LLM-04, LLM-06, JS-05) add no new hits on the designated repository.
- **First real review (2026-12-09):** vibe triage with both stacks on the owner-designated repository.
  - The ledger is valid: 24 PASS, 4 FAIL, 10 NOT_APPLICABLE, 33 BLOCKED. Most BLOCKED controls need local tests that require a WordPress test install.
  - After the 2.1.1 fixes, JS-18 there went from 19 false alarms to none, and WP-19 lists only real WordPress, WooCommerce, and PHP functions.
- **INSTRUCTIONS.md walkthrough (2026-12-09, v3.1.0):** pointer, copy, check, `kit claude --no-settings`, `kit claude --advisories`, `kit codex`, catalog and ledger init/next/progress/validate/report for the performance and vibe profiles, fingerprint, and `benchmarks/score.py list` ran on WSL in a throwaway repository and home folder.
- **Platforms:** WSL/Linux ✓; macOS ✗ (not tested; see [A-012](ASSUMPTIONS.md#a-012), [A-014](ASSUMPTIONS.md#a-014)).
- **Benchmark:** first run recorded in `benchmarks/results/v3.1.0.md`: fresh reviewers found 31 of 31 planted flaws and reported no decoys; precision 1.0 under answer key 1.1.0.
  - Larger fixtures (`benchmarks/results/v3.1.0-hard.md`): the blind runs found 9 of 9 flaws in each. Precision was 1.0 under key 1.1.0 (0.818 and 1.0 under key 1.0.0), with no false alarms. Three decoys were wrong and are fixed in key 1.1.0; one was a real open redirect that was never planted.

## Recent changes

- **[3.1.6] (2026-12-09):** benchmark fixture `py-facility-desk`, too large to read in full ([D-052](DECISIONS.md#d-052)). Framework and plain review both found 8 of 8; the plain review found more minor issues at 0.7 times the tokens. The owner chooses Q-16 option A, C, or D.

- **[3.1.5] (2026-12-09):** benchmark fixture `js-fleet-logbook` for flaws a plain review may skip, git-history replay in `prepare`, and a scorer fix for Dockerfile and dotfile locations ([D-051](DECISIONS.md#d-051)). Framework and plain review both found 11 of 11; the plain review cost half. [Q-16](OPENQUESTIONS.md#q-16) asks what the framework is for.

- **[3.1.4] (2026-12-09):** benchmark baseline runs without the framework, `score.py trend`, severity scoring, control-weighted credit ([D-050](DECISIONS.md#d-050)). The plain review matched the framework on both larger fixtures at about half the cost; what to test next is [Q-15](OPENQUESTIONS.md#q-15).

- **[3.1.3] (2026-12-09):** hunt-pack calibration on real code: LLM-02, LLM-04, LLM-05, RT-03, and `review-output/` skipped by every pack ([A-016](ASSUMPTIONS.md#a-016)).

- **[3.1.2] (2026-12-09):** the kit write-limit corrections and the Codex `/tmp` exclusion ([D-049](DECISIONS.md#d-049)).

- **[3.1.1] (2026-12-09):** larger benchmark fixtures, banner-free review copies, and their results ([D-048](DECISIONS.md#d-048)).

- **[3.1.0] (2026-12-09):** Tier 2 scanner pack and `LOCAL_TOOL` evidence, kit `--advisories` and `--no-settings`, performance controls and opt-in profile, benchmark and first measurement, four hunt-pack fixes.
- **[3.0.0] (2026-12-09):** restructure and central install, generated catalog views, evidence modes, ledger schema 3 with the P0+P1 gate and V5, the 2.x converter, and Claude Code and Codex kits.
- **[2.2.0] (2026-12-09):** Shopify, LLM, Rust/Tauri, and Python hunt packs and stacks; LOGIC-08 in the vibe core with WP-20 and JS-20; version-aware profile membership.
- **[2.1.1] (2026-12-09):** JS-18 and WP-19 hunt fixes, "Choosing controls" guidance, three hunt tests.
- **[2.1.0] (2026-12-09):** vibe-code release. See [CHANGELOG.md](CHANGELOG.md).
- **[2.0.1] (2026-12-08):** license, line endings, .gitignore, maintainer instructions, validator crash fixes, test suite, project docs.
- **[2.0.0] (2026-11-18):** initial unified catalog. Tagged retroactively on 2026-12-08.

---
*This file is a snapshot and is overwritten at the end of each session or release. History lives in [CHANGELOG.md](CHANGELOG.md).*
