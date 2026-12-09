# Status

Last updated: 2026-12-08 · Current version: v2.0.1 (annotated tag on `main`) · Branch: `main`

## Summary

- v2.0.1 is a PATCH release: AGPL-3.0 license, LF line endings, `.gitignore`, maintainer instructions, validator crash fixes, and the first test suite (37 tests).
- The catalog itself is unchanged since v2.0.0 (287 controls). It has still never been run against a real repository.
- The roadmap-blocking questions Q-01–Q-04 and the license question Q-10 are answered ([D-015](DECISIONS.md#d-015)–[D-019](DECISIONS.md#d-019)).
- Next: v2.1.0, the vibe-code release ([PROJECT-UPDATE-BRIEF.md](PROJECT-UPDATE-BRIEF.md), §5 step 3).

## Current release contents

- **Controls:** 287 across 35 categories (264 original master IDs + 23 new). Priorities: P0 37 · P1 230 · P2 20.
- **Mappings:** 178 Aikido tasks in `AIKIDO-CROSSWALK.md`.
- **Profiles:** 4, described in prose in FRAMEWORK.md (baseline, change, release, incident/high-risk). No machine-readable subsets yet.
- **Hunt packs:** 0. Planned per [D-018](DECISIONS.md#d-018): PHP + WordPress/WooCommerce first.
- **Tools:** 1 (`validate_results.py`).
- **Tests:** 37 (`python3 -m unittest discover -s tests`).
- **Schemas:** catalog 2.0, ledger 2.0, framework 2.0.1.

## In progress

- v2.1.0 scope accepted by the owner on 2026-12-08 ([D-024](DECISIONS.md#d-024)–[D-026](DECISIONS.md#d-026)); implementation not yet started (branch `feat/v2.1.0`).

## Next up (ordered): v2.1.0

1. Vibe-code triage profile, WordPress-aware ([R-04](PROJECT-UPDATE-BRIEF.md#r-04--add-a-vibe-code-triage-profile-v210--f-01-f-02)), checked against WordPress failure modes ([D-018](DECISIONS.md#d-018)).
2. New vibe-code controls with `added_in` version-aware validation ([D-026](DECISIONS.md#d-026)) ([R-05](PROJECT-UPDATE-BRIEF.md#r-05--new-controls-for-vibe-code-failure-modes-v210--f-03)).
3. Hunt packs, first PHP + WordPress/WooCommerce, then JS/TS ([R-06](PROJECT-UPDATE-BRIEF.md#r-06--stack-hunt-packs-v210--f-03), [D-018](DECISIONS.md#d-018)).
4. Report and finding templates with the 5-level severity scale ([D-025](DECISIONS.md#d-025)) ([R-07](PROJECT-UPDATE-BRIEF.md#r-07--report-finding-and-severity-model-v210-templates-v300-schema--f-08)), catalog query tool ([R-08](PROJECT-UPDATE-BRIEF.md#r-08--stop-telling-agents-to-read-controlsjson-v210--f-02)), ledger helper ([R-09](PROJECT-UPDATE-BRIEF.md#r-09--ledger-helper-v210--f-01)), wording fix ([R-09a](PROJECT-UPDATE-BRIEF.md#r-09a--wording-fix-v210--f-15)).
5. Safe-execution protocol ([R-11](PROJECT-UPDATE-BRIEF.md#r-11--safe-execution-protocol-for-untrusted-repositories-v210--f-05)) and reviewer prompt-injection defense ([R-12](PROJECT-UPDATE-BRIEF.md#r-12--defend-the-reviewer-against-prompt-injection-v210--f-03-f-04)).
6. Validator checks deferred from v2.0.1: decision values (V3) and findings structure (V4) ([D-020](DECISIONS.md#d-020)).

All of the above were accepted on 2026-12-08 ([D-024](DECISIONS.md#d-024)). Packs for Shopify, LLM APIs, Rust + Tauri, and Python follow in v2.2.0.

## Blocked

- Account-based WordPress vulnerability databases within Tier 2 ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01)) → [Q-13](OPENQUESTIONS.md#q-13).
- Performance profile and protocol ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11)) → [Q-05](OPENQUESTIONS.md#q-05).
- Backlog areas ([R-21](PROJECT-UPDATE-BRIEF.md#r-21--other-check-areas-to-consider-backlog-prioritize-via-q-06)) → [Q-06](OPENQUESTIONS.md#q-06).
- Original v2.0 brief text → [Q-11](OPENQUESTIONS.md#q-11).

## Known issues

- **Validator:** V1 and V2 fixed in v2.0.1. Open: V3 decision values unchecked; V4 findings contents unchecked; V5 `finding_ids` not cross-checked (v3.0.0); V6 ledger must list all 287 controls (v3.0.0). V7: tests now exist, but `package-validation.json` `validator_checks_passed` remains unreproducible. V8: fingerprint recipe documented in INSTRUCTIONS.md.
- **F-01:** full reviews rarely reach "complete" (gate fix decided in [D-017](DECISIONS.md#d-017), ships in v3.0.0).
- **F-02:** controls.json is about 416 KB (about 100k tokens); agents should read CONTROLS.md.
- **F-03:** vibe-code failure modes missing (v2.1.0).
- **F-07:** evidence-mode mismatches (v3.0.0).
- **F-09:** three hand-maintained catalog copies. Tests now catch drift; generating them is planned (R-14).
- Resolved in v2.0.1: F-12 (CRLF), F-13 (no .gitignore), F-14 (no LICENSE).

## Verification state

- **Tests:** 37 passing on Python 3.10.12, WSL (2026-12-08). The crash-fix tests fail against the v2.0.0 validator, as intended; all rule tests pass against it.
- **Validator behavior:** unchanged from v2.0.0 for every ledger v2.0.0 could process (differential fuzzing: 18,000 mutated ledgers, 0 mismatches, 0 crashes).
- **Platforms:** WSL/Linux ✓ (tests, validator, Linux fingerprint command); macOS ✗ (not tested; see [A-012](ASSUMPTIONS.md#a-012)). The full INSTRUCTIONS.md walkthrough has not been run on either platform.
- **Benchmark corpus:** none (planned for v3.1.0, [R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310)).

## Recent changes

- **[2.0.1] (2026-12-08):** license, line endings, .gitignore, maintainer instructions, validator crash fixes, test suite, project docs. See [CHANGELOG.md](CHANGELOG.md).
- **[2.0.0] (2026-11-18):** initial unified catalog. Tagged retroactively on 2026-12-08.

---
*This file is a snapshot and is overwritten at the end of each session or release. History lives in [CHANGELOG.md](CHANGELOG.md).*
