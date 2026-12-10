# Changelog
Last updated: 2026-12-10 · Framework version: 3.1.0 (see [VERSIONING.md](VERSIONING.md))

All notable changes to this framework are documented here.
Format: [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) · Versioning: SemVer 2.0.0 (see [VERSIONING.md](VERSIONING.md))

## [Unreleased]

PATCH: an owner answer recorded in the documentation, and repository CI. No controls, profiles, schemas, or framework tools changed.

### Added
- [REVIEW-FIXES-PLAN.md](REVIEW-FIXES-PLAN.md): the plan for fixing six findings from a light review of this repository (`install.py` kit settings and copy, the benchmark scorer, report rendering, INTEL wording). Not started.
- `.github/workflows/codeql.yml` and `.github/codeql/codeql-config.yml`: CodeQL scans the repository on GitHub but skips `benchmarks/fixtures/`, whose 19 alerts were the planted flaws and nearby code ([D-060](DECISIONS.md#d-060)). It checks Python and the workflow files; there is no JavaScript or TypeScript outside the fixtures ([D-061](DECISIONS.md#d-061)).
- `.github/workflows/tests.yml`: the test suite and `build.py --check` on Python 3.8 and the newest 3.x ([A-012](ASSUMPTIONS.md#a-012) confirmed).

### Changed
- INSTRUCTIONS.md: the prerequisites state Python 3.8 or later ([A-012](ASSUMPTIONS.md#a-012)).
- SCANNERS.md: semgrep's community rules may be used for the reviewer's own local use, never bundled or committed ([Q-17](OPENQUESTIONS.md#q-17) answered with option A, [D-059](DECISIONS.md#d-059); INTEL-05 and the controls semgrep hits feed).

## [3.2.4] - 2026-12-10

PATCH: corrections found by the first real use of the Tier 2 tools and the performance profile. No controls, profiles, or schemas changed; the version stamps moved to 3.2.4.

### Added
- Benchmark results [tier2-perf-3.2.3](../benchmarks/results/tier2-perf-3.2.3.md): Tier 2 tools and the performance profile run on this repository at v3.2.3. The offline tools pointed at 12 of 68 planted fixture flaws. INTEL-01 passed on triaged advisory output; the performance ledger fails PERF-01 and PERF-08 on the assessed commit (both fixed below).
- [Q-17](OPENQUESTIONS.md#q-17): whether Tier 2 may use semgrep's community rules, which are not open source.

### Changed
- SCANNERS.md: the osv-scanner command passes `--no-resolve`, because by default osv-scanner 2.x resolves transitive dependencies through deps.dev and reports guessed versions ([D-058](DECISIONS.md#d-058); INTEL-01, DEP-01). Repository `osv-scanner.toml` files are listed with the other scanner settings that can hide results, with the `--config` override; `--call-analysis=rust` is forbidden.
- SCANNERS.md: semgrep ships no rules, and its built-in ignore list skips `tests/` and `vendor/` folders when a repository has none; how to scan skipped files (DEP-03, DEP-05, TEST-03). Replace the ledger's default "no additional tools" limitation when Tier 2 runs. Rule 4 gives the measured tool coverage.
- PERFORMANCE.md: GNU `time -v` reports elapsed time to 1/100 s; time short commands with the runtime's clock (PERF-06).

### Fixed
- `validate_results.py` built the set of result IDs once per required control. It is now built once: 30,500 rows validate in 24 ms instead of 230 ms (PERF-01).
- INSTRUCTIONS.md overstated a light review's saving ("about half the cost"); it now gives the measured ratios (PERF-08).

## [3.2.3] - 2026-12-09

PATCH: benchmark results only. No controls, profiles, schemas, tools, or review procedures changed; only the version stamps moved to 3.2.3.

### Added
- Benchmark results [second-pass-3.2.2](../benchmarks/results/second-pass-3.2.2.md): a two-pass light review of an owner-cleared real repository (not named). It found 28 issues, including 17 of a plain review's 19, at 2.6 times the plain review's tokens ([D-057](DECISIONS.md#d-057)).

## [3.2.2] - 2026-12-09

PATCH: an optional second pass for light reviews, and results from a second real repository. No controls, profiles, schemas, or tools changed.

### Changed
- LIGHT.md step 3 briefly became the plain-review request ([D-056](DECISIONS.md#d-056)). Re-runs found fewer issues with it, so it is back to the security and correctness steps ([D-057](DECISIONS.md#d-057)). Results: [real-3.2.1](../benchmarks/results/real-3.2.1.md).

### Added
- LIGHT.md step 6: an optional second pass. A second reviewer that has not seen the first one's findings reviews the code again, and the first checks and merges its findings. The `ucr-review` skill runs it with the argument `second-pass` ([D-057](DECISIONS.md#d-057)).
- Benchmark results [real-3.2.1](../benchmarks/results/real-3.2.1.md): a light and a plain review of a second real repository the owner cleared (not named). The light review found 8 issues and the plain review 14, with 5 shared, at 1.05 times the plain review's tokens. On both real repositories the plain review found more, each review found something the other missed, and a light review cost 1.05 to 1.15 times a plain one.

## [3.2.1] - 2026-12-09

PATCH: light reviews look for correctness defects too, plus benchmark results. No controls, profiles, schemas, or tools changed.

### Added
- Benchmark results [variance-3.2.0](../benchmarks/results/variance-3.2.0.md). Repeat light and plain runs on `py-facility-desk` all found 8 of 8: light reviews used 1.05 to 1.27 times a plain review's tokens, and two runs of the same review differed by up to 26,500 tokens. On a real repository the owner cleared (not named), a light and a plain review found no CRITICAL or HIGH issues. The light review found the same security and configuration issues as the plain review, but far fewer correctness defects (9 findings against 19). Answer key `py-facility-desk` 1.3.0 adds four real minor problems the repeat runs reported.

### Changed
- LIGHT.md step 3 asks for correctness as well as security: read the main features as a user would, and check consistent state, multi-item edits, partial failures, restarts, unusual input, and lost work ([D-055](DECISIONS.md#d-055)). FRAMEWORK.md's description of light review says the same. On the real repository, a re-run found 12 of the plain review's 19 findings (before: 6) at 1.15 times its tokens.

## [3.2.0] - 2026-12-09

MINOR: a light review is the default ([D-053](DECISIONS.md#d-053), [D-054](DECISIONS.md#d-054)). No control changed; every earlier ledger still validates.

### Added
- Light review, the new default ([D-053](DECISIONS.md#d-053), answering [Q-16](OPENQUESTIONS.md#q-16) with option C). Profile `light` (`"findings_only": true`): the reviewer reviews the code directly, uses the stack's hunt pack for leads, and records each defect as a finding that names the controls it fails. The ledger needs no control rows. A light review never completes (local decision `LOCAL_REVIEW_INCOMPLETE`), and the absence of a finding is not a PASS. No control changed.
- `ledger.py init`, `next`, `progress`, and `report` handle findings-only profiles. The validator rejects a completion decision for one with its own message.
- `framework/LIGHT.md`: a light review's whole procedure on one page; the pointer, the skill, FRAMEWORK.md, and REVIEW-REQUEST.md send light reviews there ([D-054](DECISIONS.md#d-054)).
- `catalog.py --profile light --stack S` prints a one-line index of the vibe profile's controls for those stacks; `ledger.py import-findings LEDGER FILE` checks a findings file and copies it into the ledger (D-054).
- Profiles schema: optional `findings_only` and `index`, and `LOCAL_REVIEW_INCOMPLETE` as a profile `decision` for such a profile (backward compatible).

### Changed
- The `ucr-review` skill runs a light review when no profile is named, rather than asking. FRAMEWORK.md, REVIEW-REQUEST.md, INSTRUCTIONS.md, and the README present light first; vibe and baseline remain for an auditable control-by-control record. Classified MINOR, confirmed by the owner ([A-021](ASSUMPTIONS.md#a-021)).
- README: control count corrected to 305.
- Benchmark: two blind light runs on `py-facility-desk` ([results/light-3.2.0.md](../benchmarks/results/light-3.2.0.md)) each found 8 of 8 with no false alarms. The first, which read FRAMEWORK.md, used 0.95 times the vibe run's tokens; the second, with LIGHT.md, used 0.79 times (1.1 times a plain review). Answer key 1.2.0 adds two real minor problems the first run reported.

## [3.1.6] - 2026-12-09

PATCH: maintainer benchmark fixture and results. No controls, profiles, schemas, or review procedures changed; only the version stamps moved to 3.1.6.

### Added
- Benchmark fixture `py-facility-desk` (D-052, Q-16 option B): a FastAPI service with 45 domains, 383 files, and about 10,800 lines, too large to read in full. It has 8 flaws among uniform template code, three of which need reading across files (AUTHZ-02, AUTHZ-03, FILES-07, FILES-01, FILES-04, INJECT-03, INJECT-01, AUTHZ-06, INPUT-02, AUTHZ-04, PARSE-01, CRYPTO-03, CRYPTO-02, SSRF-01, SSRF-02, LOGIC-03, LOGIC-02). Answer key 1.1.0.
- Results: [benchmarks/results/haystack-3.1.5.md](../benchmarks/results/haystack-3.1.5.md). The framework run and the plain review both found 8 of 8 with no false alarms. The plain review found more minor problems and used 0.7 times the tokens. This was the Python hunt pack's first run on code of realistic size; it surfaced the unsafe YAML load and the SHA-1 reset token.

## [3.1.5] - 2026-12-09

PATCH: maintainer benchmark fixture, tooling, and results. No controls, profiles, schemas, or review procedures changed; only the version stamps moved to 3.1.5.

### Added
- Benchmark fixture `js-fleet-logbook` (D-051, Q-15 option A): 11 flaws mostly outside the application code (git history, the client bundle, the Dockerfile, a vendored install script, a typosquat, the lockfile, logs, production configuration, an always-passing test, and CI). It covers SECRET-02, SECRET-04, DATA-02, SECRET-10, DEP-03, DEP-04, DEP-05, ERROR-02, ERROR-08, ERROR-01, SESSION-01, and TEST-03, plus DEP-06 and PIPE-01 outside the vibe profile. `score.py prepare` replays a fixture's git history from `FIXTURE.history.json`. Answer keys may list more places for a flaw (`also`) and history-only files (`history`). The scorer reports flaws outside the profile separately, and `trend` shows them in their own column.
- Results: [benchmarks/results/skipped-3.1.4.md](../benchmarks/results/skipped-3.1.4.md). Both the framework run and the plain review found 11 of 11 with no false alarms; the plain review used half the tokens. Open question Q-16 asks what the framework is for, given this.

### Fixed
- Benchmark scoring: locations in files with no extension (`Dockerfile:7`) or dotfiles (`.env:3`) were not parsed. Earlier scores are unchanged.

## [3.1.4] - 2026-12-09

PATCH: maintainer benchmark tooling and results. No controls, profiles, schemas, or review procedures changed; only the version stamps moved to 3.1.4.

### Added
- Benchmark baseline runs without the framework (D-050): `score.py prepare --no-framework`, the run index `benchmarks/results/runs.json` with each reviewer's tokens and minutes, and `score.py trend`, which rescores every recorded run into one table. First baseline results: [benchmarks/results/baseline-3.1.3.md](../benchmarks/results/baseline-3.1.3.md). The same model without the framework found all 9 flaws in both larger fixtures, with no false alarms, at about half the cost. Open question Q-15 asks what the benchmark should test next.

### Changed
- Benchmark scoring (D-050): each flaw is credited to the finding sharing the most control IDs with the key among the nearest ones, not to the narrowest. The scorer also reports severity agreement. `wp-store-credit` answer key 1.2.0 adds acceptable extras WSC-A13 (CSV export) and WSC-A14 (expiry time zone), both found by the baseline run. Recorded assumption A-020.

## [3.1.3] - 2026-12-09

PATCH: hunt-pack pattern fixes. No controls, profiles, or schemas changed; only the version stamps moved to 3.1.3.

### Fixed
- Hunt packs, after read-only runs on two owner-designated repositories (a Tauri app, and a WordPress plugin that calls LLM APIs; A-016 partly confirmed):
  - Every pack's `hunt` function now skips `review-output/`. The Setup sections note that `grep` ignores `.gitignore`, so other output folders need `--exclude-dir`; leftover review evidence had flooded the results.
  - LLM-02 gains a second search for raw-HTML sinks in front-end files. Model output usually reaches the page in a different file from the model call.
  - LLM-04 now finds PHP prompt building (`.` concatenation, `"{$value}"`, `sprintf(`) and PHP heredoc templates.
  - LLM-05 skips files that only create embeddings; they had been reported as missing an output-token limit.
  - RT-03 flags whole-user-folder file scopes such as `$DOCUMENT/**`. It also explains that files picked with the dialog plugin are added to the scope until the app restarts.

## [3.1.2] - 2026-12-09

PATCH: kit settings and documentation corrected after headless runs. No controls, profiles, or schemas changed; only the version stamps moved to 3.1.2.

### Fixed
- Agent kits, after headless runs on WSL (D-049; A-017 partly confirmed):
  - The Claude Code kit's documentation no longer says that the sandbox limits Bash writes to `review-output/`. It blocks writes outside the repository; inside the repository, the per-command approval prompt keeps writes in `review-output/`. The settings are unchanged, and only their `$comment` text was corrected.
  - The Codex profile now makes `/tmp` and `$TMPDIR` read-only (`exclude_slash_tmp`, `exclude_tmpdir_env_var`).
  - The review skill runs repository commands with `TMPDIR` under `review-output/tmp`, and checks `git status` for stray files before finishing.
  - README, INSTRUCTIONS, and ARCHITECTURE wording is updated to match.

## [3.1.1] - 2026-12-09

PATCH: new benchmark test cases and a scorer change. No controls, profile membership, or schemas changed; only the version stamps moved to 3.1.1.

### Added
- Two larger benchmark fixtures, each with an answer key (D-048):
  - `wp-store-credit`: a WooCommerce store-credit extension with 9 flaws, 12 acceptable extras, and 4 decoys (key 1.1.0). Its key covers CRYPTO-03, AUTHZ-02, LOGIC-02, CONCUR-02, LOGIC-04, INPUT-01, DATA-05, API-04, AUTHN-10, BROWSER-09, PRIVACY-03, PERF-05, and INJECT-01.
  - `ts-team-api`: a multi-tenant Express API with 9 flaws, 13 acceptable extras, and 3 decoys (key 1.1.0). Its key covers AUTHZ-02, AUTHZ-03, AUTHZ-04, AUTHZ-06, PERF-05, BROWSER-09, LOGIC-03, AUTHN-08, CONCUR-02, LOGIC-04, INPUT-02, INPUT-03, SSRF-03, SSRF-04, DATA-05, PRIVACY-01, PRIVACY-03, and API-04.
- Tests: banner stripping keeps line numbers and leaves no giveaway in any fixture copy.
- Results for the two new fixtures in `benchmarks/results/v3.1.0-hard.md`, with the ledgers. Both blind runs found 9 of 9 planted flaws, with no false alarms. Both answer keys are now at 1.1.0: three decoys were wrong, and the reviewers were right. One of them, the `safeRedirect` helper (BROWSER-10), turned out to be a real open redirect that was never planted.

### Changed
- `benchmarks/score.py prepare` removes the never-deploy banners from the copy it makes outside the repository, keeping every line number. It writes a DO-NOT-DEPLOY note beside the copy, outside the folder the reviewer works in, and commits the copy as an ordinary "Initial import". Files in the repository keep their banners. This supersedes D-047's banner point (D-048), and A-019 is partly addressed.

## [3.1.0] - 2026-12-09
MINOR: everything is additive. Ledgers made with 3.0.0 still validate; the new PERF controls are required only in ledgers stamped 3.1.0 or later, and they are P2, so they block completion only in the opt-in performance profile.

### Fixed
- Docs: the Claude Code kit was described as blocking all network access. Its sandbox pre-approves no hosts and asks before any other connection; a hard block is possible only in user-level settings ([D-044](DECISIONS.md#d-044)). Kit README, INSTRUCTIONS, ARCHITECTURE, README, and SCANNERS.md corrected.

### Added
- Docs: owner decisions for the rest of v3.1.0: scanner tier ([D-039](DECISIONS.md#d-039)), kit advisory opt-in ([D-040](DECISIONS.md#d-040)), account-based WordPress vulnerability databases ([D-041](DECISIONS.md#d-041), answers Q-13), benchmark corpus ([D-042](DECISIONS.md#d-042)), and performance ([D-043](DECISIONS.md#d-043), answers Q-05); assumption A-018 (confirmed by the owner).
- Tier 2 scanner pack ([R-20](PROJECT-UPDATE-BRIEF.md#r-20--optional-local-open-source-scanner-tier-v310-only-if-approved-q-01), [D-039](DECISIONS.md#d-039)): `framework/SCANNERS.md` lists optional free tools (gitleaks, semgrep CE with local rules, bandit, PHPCS with the WordPress standards) and advisory lookups (osv-scanner, `npm audit`, `composer audit`, and `pip-audit` for trusted repositories only), with guards against installing anything, running repository-supplied tools, and repository settings that redirect lookups. New mode `L` and evidence kind `LOCAL_TOOL` (requires `tool`, `command`, `captured_at`, `observed_result`). INTEL-01 now accepts a triaged advisory lookup as an alternative to supplied records (modes `(E or L)`), and INTEL-05 likewise (`C,(E or L)`); earlier PASS results stay valid, and `L` is not a local mode, so the completion gate is unchanged. FRAMEWORK.md, REVIEW-REQUEST.md, the pointer, and the review skill describe Tier 2.
- Benchmark ([R-18](PROJECT-UPDATE-BRIEF.md#r-18--benchmark-corpus-v310), [D-042](DECISIONS.md#d-042), [D-047](DECISIONS.md#d-047)): `benchmarks/` with four deliberately vulnerable sample apps (WordPress plugin, Shopify-style JS/TS app, Python API, LLM support assistant; 31 planted flaws, 15 acceptable extras, 12 decoys), answer keys kept apart from the code, and `benchmarks/score.py` to prepare review copies outside the repository and score ledgers by finding location, crediting each planted flaw to the best-fitting finding. Not part of the installable framework. First results (`benchmarks/results/v3.1.0.md`): fresh reviewers following the vibe profile found all 31 planted flaws with no decoys reported; precision 1.0 under answer key 1.1.0 (0.78–1.0 under 1.0.0, whose three gaps the reviews exposed).
- Hunt packs: LLM-03 now finds OpenAI-style `tool_calls` and tools passed as a variable; LLM-04 adds a search for multi-line prompt templates and checks for secrets inserted into prompts (feeds AI-08); LLM-06 also finds logged request bodies, questions, and chat history; JS-05 finds `exec`/`prepare` calls and query text taken from request or tool arguments. All four gaps were found by the benchmark run.
- Performance ([R-17](PROJECT-UPDATE-BRIEF.md#r-17--expand-performance-coverage-v310--f-11), [D-043](DECISIONS.md#d-043), [D-046](DECISIONS.md#d-046)): controls PERF-09 (N+1 queries and missing indexes), PERF-10 (blocking work on event loops and UI threads), PERF-11 (bundle and asset weight), PERF-12 (re-renders and long lists), PERF-13 (startup and cold start), PERF-14 (memory growth), and PERF-15 (cost hot paths), all P2 with `added_in` 3.1.0 (catalog now 305 controls). New opt-in `performance` profile with all fifteen PERF controls and the measurement procedure in `framework/PERFORMANCE.md`. Profiles may set `gate` (the priorities that block completion; default P0 and P1); `performance` gates all three. profiles.json and its schema gain `gate`.
- Scanner pack: the free WPScan CLI, without a token, against a local WordPress test site only, for enumerating plugins, usernames, and backup folders ([D-045](DECISIONS.md#d-045), superseding D-041). No WPScan API or Wordfence Intelligence support; third-party WordPress plugin and theme advisories remain a recorded gap.
- `install.py kit claude REPO --advisories` ([D-040](DECISIONS.md#d-040), [D-044](DECISIONS.md#d-044)) pre-approves only the hosts the Tier 2 advisory lookups use and denies npm publish and account commands. The kit's settings merge now unions every list, so an existing `allowedDomains` keeps its entries.
- `install.py kit claude --no-settings` installs only the `/ucr-review` skill and `ucr-finding-verifier` agent, without the review-only repository settings (which apply to every Claude Code session in that repository). Planned for 3.1.0.

## [3.0.0] - 2026-12-09
### Changed
- **BREAKING:** repository restructured ([R-16](PROJECT-UPDATE-BRIEF.md#r-16--restructure-the-repository-v300--f-10), [D-035](DECISIONS.md#d-035)). Everything a review uses is under `framework/`: `catalog/` (controls.json, profiles.json, stats.json, formerly package-validation.json), `hunt-packs/`, `templates/` (now with assessment-template.json), `tools/` (now with validate_results.py), and `integrations/POINTER.md`, which replaces AGENTS.append.md and CLAUDE.append.md. Research moved to `reference/` (AIKIDO-CROSSWALK.md, SOURCES.md, the former `references/`).
- **BREAKING:** ledger schema 3.0 ([R-15](PROJECT-UPDATE-BRIEF.md#r-15--ledger-schema-v3-v300--f-01-f-06-v6-f-08), [D-037](DECISIONS.md#d-037)): ledgers record `catalog_version` and hold rows for their profile's controls only; profiles.json (schema 2.0) defines `baseline`, `change`, `release`, and `incident` as full-catalog profiles; completion needs every P0 and P1 local control PASS or NOT_APPLICABLE and no OPEN CRITICAL or HIGH finding ([D-017](DECISIONS.md#d-017)); P2 no longer blocks. V5: every FAIL links an existing finding. Catalog `schema_version` 3.0.
- Agent kits ([R-10](PROJECT-UPDATE-BRIEF.md#r-10--enforcement-kits-for-claude-code-and-codex-v300--f-04), [D-038](DECISIONS.md#d-038)): `install.py kit claude REPO` installs a `/ucr-review` skill, a read-only `ucr-finding-verifier` agent, and review-only sandboxed settings; `install.py kit codex` installs a `ucr-review` skill and a network-off `ucr-review` profile. Shared sources `integrations/REVIEW-SKILL.md` and `integrations/VERIFIER-PROMPT.md`.
- `tools/ledger.py upgrade` converts 2.x ledgers to schema 3, keeping their results, findings, and original framework version. JSON Schema documents in `framework/schemas/`.
- **BREAKING:** evidence modes are `{"all": [...], "any": [...]}` on every control ([R-13](PROJECT-UPDATE-BRIEF.md#r-13--fix-the-evidence-mode-model-v300--f-07), [D-036](DECISIONS.md#d-036)); PASS needs every `all` mode plus one `any` mode. Corrected modes: TYPES-01 (T), CRYPTO-07 (E), BROWSER-08 (E), SECRET-07 (C,(E or H)), AUTHN-04 (T,H), SURFACE-09 ((T or E)).
- **BREAKING:** catalog views are generated ([R-14](PROJECT-UPDATE-BRIEF.md#r-14--single-source-of-truth-plus-generated-views-v300--f-09)). `framework/tools/build.py` writes CONTROLS.md, `templates/assessment-template.json`, the new `templates/assessment-template-vibe.json`, and `catalog/stats.json` from controls.json; `--check` reports stale files. CONTROLS.md's introduction and the INTEL/SURFACE notes now live in controls.json (`catalog_intro`, category `note`). stats.json drops its historical, non-derivable fields and adds counts by priority and by `added_in`. New test `tests/test_generated_in_sync.py`.
- **BREAKING:** install is a central copy per machine at `~/tools/unified-code-review` ([D-016](DECISIONS.md#d-016)); new `framework/tools/install.py` (`pointer`, `copy`, `check`) writes a marker-delimited pointer into AGENTS.md and CLAUDE.md or makes a self-contained copy.
- Docs: owner accepted the v3.0.0 scope (R-10, R-13–R-16, V5, a 2.x-to-v3 ledger converter); D-034 recorded.

### Fixed
- `ledger.py progress` lists the P0 and P1 local controls that block completion under the 3.0 gate (it listed only P0), and tool hints show framework paths as `~/...` or absolute instead of long `../../` chains when the framework is outside the current folder.

### Documentation
- INSTRUCTIONS.md, ARCHITECTURE.md, and VERSIONING.md rewritten for the 3.0.0 layout, install, kits, ledger schema 3, and the P0+P1 gate; FRAMEWORK.md, REVIEW-REQUEST.md, and the finding and report templates describe the new gate and V5. New assumption [A-017](ASSUMPTIONS.md#a-017) (kits untested in the agents themselves).

## [2.2.0] - 2026-12-09
### Added
- Hunt packs `hunt-packs/shopify.md` (SH-01–SH-11), `hunt-packs/llm.md` (LLM-01–LLM-10), `hunt-packs/rust-tauri.md` (RT-01–RT-12), and `hunt-packs/python.md` (PY-01–PY-13) ([D-018](DECISIONS.md#d-018)).
- Vibe profile stacks `shopify` (+6), `llm` (+9), `rust-tauri` (+9), and `python` (+11) ([D-033](DECISIONS.md#d-033)). Added controls: PRIVACY-03, PRIVACY-04, PRIVACY-05, CONCUR-08, LOGIC-04, SECRET-06; AI-01, AI-02, AI-03, AI-04, AI-07, AI-09, AI-11, INPUT-03, RESILIENCE-01; MEMORY-01, MEMORY-02, MEMORY-04, MEMORY-06, INJECT-05, CRYPTO-06, FILES-02, DATA-07, DEP-06; INJECT-03, CRYPTO-02, PARSE-07, SESSION-01, SESSION-02, SSRF-02, FILES-04, DEP-07.
- LOGIC-08 (failures must not appear as successful operations) joins the vibe core profile after LOGIC-07, which now has 56 core controls ([D-032](DECISIONS.md#d-032)).
- Hunts WP-20 (writes, requests, and emails whose result is thrown away) and JS-20 (swallowed errors and `fetch` without a status check), both feeding LOGIC-08.
- `profiles.json` schema 1.1: an optional `joined` map per profile gives the framework version in which a member joined.
- Tests (102 in total): version-aware profile membership in the validator and `tools/ledger.py`, the `joined` map, and WP-20, JS-20, SH-01, SH-03, LLM-05, RT-12, PY-07, and PY-13 run end to end on invented repositories.

### Changed
- Validator and `tools/ledger.py`: profile members are required only from the version they joined, so ledgers made with earlier versions, including completed 2.1.x profile reviews, stay valid.
- Docs: owner answered Q-14 (add LOGIC-08 to the vibe profile in v2.2.0); D-032 recorded. ARCHITECTURE.md and INSTRUCTIONS.md describe the `joined` map and the 56-control core.
- Docs: FRAMEWORK.md, INSTRUCTIONS.md, and ARCHITECTURE.md list the six stacks and their packs; D-033 and A-016 recorded. Version stamps 2.2.0.
- Pack tests recognize any `hunt_<name>` helper as a search command.

## [2.1.1] - 2026-12-09
### Fixed
- Hunt JS-18 (feeds GEN-02, DEP-04) now runs from the repository root: each file's imports are checked against every `package.json` from its folder up to the root, so repositories with several apps and workspace parents no longer produce false alarms or `No such file` errors. Node built-ins are skipped with or without the `node:` prefix, and files outside every package are reported as such.
- Hunt WP-19 (feeds GEN-02, GEN-05) now lists only plain function calls: it skips method and static calls, names that are only the end of a longer name, the names in function definitions, and functions the repository defines itself. It now needs bash or zsh (`<( )`).
- Both problems were found by the first real vibe-code triage, which ran on the owner-designated repository ([D-030](DECISIONS.md#d-030)).

### Added
- `templates/FINDING-TEMPLATE.md`: "Choosing controls", covering how to link controls outside the profile and pairs that are easy to confuse (LOGIC-07 vs LOGIC-08, LOGIC-02, LOGIC-04, GEN-01, AUTHN-10).
- Tests (92 in total): JS-18 and WP-19 run end to end in bash on small invented repositories. They fail on the 2.1.0 versions of both hunts. The example test now checks each hunt's main search, not helper functions defined before it.

### Changed
- VERSIONING.md: fixes to a hunt's search that don't change which controls it feeds are PATCH ([D-031](DECISIONS.md#d-031)).
- Docs: D-031, A-015, Q-14; STATUS.md updated.

## [2.1.0] - 2026-12-09
### Added
- 11 controls for failure modes common in AI-generated code, each with `"added_in": "2.1.0"`: AUTHN-09 (attempt throttling), AUTHN-10 (production-reachable auth bypasses, P0), CRYPTO-09 (constant-time comparison), BROWSER-10 (open redirects), SECRET-10 (secrets and source maps in release artifacts), API-09 (rate limits), and the new GEN category "AI-generated code hazards": GEN-01 (disabled security controls, P0), GEN-02 (invented APIs, modules, config keys), GEN-03 (weakened tests), GEN-04 (duplicate security helpers), GEN-05 (deprecated APIs). The catalog now has 298 controls in 36 categories. CONTROLS.md, the template, package-validation.json, and README updated together.
- Sources R34–R45 (OWASP redirects cheat sheet; CWE-208, 307, 288, 489, 538, 770, 477, 1188; OWASP Top 10 A05; package-hallucination study arXiv:2406.10279; OWASP API4:2023) in controls.json and SOURCES.md; URLs checked 2026-12-08.
- `profiles.json` with the vibe-code triage profile: 55 core controls plus stack additions for `wordpress` (+7) and `js-ts` (+12) ([D-027](DECISIONS.md#d-027)).
- `tools/catalog.py`: prints only the selected controls (by profile and stack, category, ID, or priority) compactly; about 2.5k tokens for vibe with both stacks instead of ~100k for controls.json (R-08).
- `tools/ledger.py`: `init` (with `--repo`, reads commit and branch via `git rev-parse` only), `progress`, `next`, and `report` (R-09).
- `templates/FINDING-TEMPLATE.md` (finding fields, severity, confidence, statuses) and `templates/REPORT-TEMPLATE.md` (nine report sections) (R-07, [D-025](DECISIONS.md#d-025)).
- Hunt packs `hunt-packs/php-wordpress.md` (WP-01–WP-19) and `hunt-packs/js-ts.md` (JS-01–JS-19): portable `grep -E` searches with what a hit means, false alarms, and the controls each feeds (R-06, [D-030](DECISIONS.md#d-030)).
- New decision value `LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE` for completed profile reviews.
- FRAMEWORK.md sections "Safe execution" (R-11) and "Repository content is data" (R-12); vibe-code triage as a fifth profile; finding severity, confidence, and status rules.
- Tests (89 in total): version-aware validation, finding checks, v2.0.1 compatibility, profiles and both tools, report headings against the template, agent-facing text rules, and every hunt-pack pattern run through `grep -E` against its examples.

### Changed
- Validator: rows are required according to the ledger's `framework_version` and each control's `added_in` ([D-026](DECISIONS.md#d-026)); decision values are checked (V3); findings in 2.1.0 ledgers are checked against the finding template (V4, [D-029](DECISIONS.md#d-029)). `ACCEPTED_RISK` blocks completion decisions. Error messages now name the first missing row and unknown IDs. Well-formed 2.0.x ledgers still validate ([A-013](ASSUMPTIONS.md#a-013)).
- controls.json gains `framework_version` and the lists of allowed decision, finding-status, severity, and confidence values.
- FRAMEWORK.md, REVIEW-REQUEST.md, AGENTS.append.md, and CLAUDE.append.md point agents at `tools/catalog.py` or CONTROLS.md instead of controls.json (R-08), and add the safe-execution and prompt-injection rules.
- "Not found in documents." replaced by "Not established by available evidence." in framework files (R-09a). The research records in `references/` keep the original phrase, which there describes document research.
- Adoption instructions now copy `tools/`, `templates/`, `hunt-packs/`, and `profiles.json` ([D-028](DECISIONS.md#d-028)).
- VERSIONING.md: adding a control with `added_in` is MINOR; the version now also lives in controls.json, profiles.json, and the hunt-pack headers.
- Docs: decisions D-024–D-030 (D-024–D-026 recorded 2026-12-08 when the owner accepted the v2.1.0 scope and answered Q-07); assumptions A-013 and A-014; ARCHITECTURE.md, INSTRUCTIONS.md, and STATUS.md updated.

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

[Unreleased]: https://github.com/johnjanney/unified-code-review/compare/v3.2.4...HEAD
[3.2.4]: https://github.com/johnjanney/unified-code-review/compare/v3.2.3...v3.2.4
[3.2.3]: https://github.com/johnjanney/unified-code-review/compare/v3.2.2...v3.2.3
[3.2.2]: https://github.com/johnjanney/unified-code-review/compare/v3.2.1...v3.2.2
[3.2.1]: https://github.com/johnjanney/unified-code-review/compare/v3.2.0...v3.2.1
[3.2.0]: https://github.com/johnjanney/unified-code-review/compare/v3.1.6...v3.2.0
[3.1.6]: https://github.com/johnjanney/unified-code-review/compare/v3.1.5...v3.1.6
[3.1.5]: https://github.com/johnjanney/unified-code-review/compare/v3.1.4...v3.1.5
[3.1.4]: https://github.com/johnjanney/unified-code-review/compare/v3.1.3...v3.1.4
[3.1.3]: https://github.com/johnjanney/unified-code-review/compare/v3.1.2...v3.1.3
[3.1.2]: https://github.com/johnjanney/unified-code-review/compare/v3.1.1...v3.1.2
[3.1.1]: https://github.com/johnjanney/unified-code-review/compare/v3.1.0...v3.1.1
[3.1.0]: https://github.com/johnjanney/unified-code-review/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/johnjanney/unified-code-review/compare/v2.2.0...v3.0.0
[2.2.0]: https://github.com/johnjanney/unified-code-review/compare/v2.1.1...v2.2.0
[2.1.1]: https://github.com/johnjanney/unified-code-review/compare/v2.1.0...v2.1.1
[2.1.0]: https://github.com/johnjanney/unified-code-review/compare/v2.0.1...v2.1.0
[2.0.1]: https://github.com/johnjanney/unified-code-review/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/johnjanney/unified-code-review/releases/tag/v2.0.0

## Maintenance rules
- Every pull request or commit that changes framework behavior adds a line under `[Unreleased]`, in the right subsection.
- Catalog changes list the control IDs affected. "Added AUTHN-09" is useful; "updated controls" isn't.
- Changes that alter how ledgers validate go under **Changed** and are marked **BREAKING** when they're breaking.
- On release, rename `[Unreleased]` to the version and date, and add a fresh `[Unreleased]`.
- Starting with v3.1.0, each release entry records the benchmark recall and false-positive counts (R-18).
- Group repo hygiene and docs work under **Changed** or **Fixed**; don't omit it.
