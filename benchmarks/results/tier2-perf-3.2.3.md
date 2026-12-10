# Benchmark results: first real use of Tier 2 tools and the performance profile

- **Date:** 2026-12-10
- **Purpose:** STATUS next step 5 after 3.2.3. Run the Tier 2 scanner pack
  ([D-039](../../docs/DECISIONS.md#d-039)) and the performance profile
  ([D-046](../../docs/DECISIONS.md#d-046)) on real code for the first time.
- **Repository:** this framework repository, chosen by the owner: a fresh clone at v3.2.3
  (commit d18b777). Its only manifests and lockfiles are in `benchmarks/fixtures/`, so the
  advisory tools ran on deliberately vulnerable sample applications that are never installed.
- **Run:** one reviewer (Claude Code, Opus 5.5). The scanners were installed at user level,
  outside any repository. Every tool ran in a cleaned environment (`env -i`). Package names
  and versions were the only data sent out. The run's files are in
  [tier2-perf-3.2.3/](tier2-perf-3.2.3/): the two ledgers
  ([Tier 2, light profile](tier2-perf-3.2.3/tier2-light-ledger.json),
  [performance](tier2-perf-3.2.3/performance-ledger.json)) and the measurements
  ([timings.json](tier2-perf-3.2.3/timings.json), [inproc.json](tier2-perf-3.2.3/inproc.json)).
  Raw tool output was not kept.
- **Machine:** Qualcomm aarch64, 12 CPUs, 15.7 GB RAM, WSL 2 (Ubuntu 22.04), Python 3.10.12.

## Tier 2

| Tool | Version | Scanned | Result | Triage |
|---|---|---|---|---|
| gitleaks `git`, `dir` | 8.30.1 | 63 commits; files on disk | No leaks | Clean scans are leads only (SECRET-01, SECRET-02 stay NOT_TESTED). On the replayed `js-fleet-logbook` history it found the planted key and redacted it. |
| bandit | 1.9.4 | All Python files | 325 hits, 269 of them `assert` (B101) | Every HIGH and MEDIUM hit is in the two Python fixtures. Hits in framework tools and tests are fixed-argument `git` and `grep` calls without a shell. |
| semgrep | 1.189.0 | Local community rules for Python, JS, TS, PHP | 50 hits; 73 files skipped | 3 hits in framework code, all false positives. The skipped files were every `tests/` and `vendor/` folder. |
| osv-scanner | 2.7.1 | 3 manifests | 7 vulnerable packages with `--no-resolve` | All in fixtures. The default run added 6 packages with guessed versions (below). |
| npm audit | npm 11 | `js-fleet-logbook` lockfile | vite (high), vitest (critical) | Same as osv-scanner. Fixture only. |
| pip-audit | 2.10.1 | 2 fixture `requirements.txt` | 22 advisories in 1 package; 40 in 4 | Same packages as osv-scanner `--no-resolve`. Fixture only. |

Not run: PHPCS with the WordPress Coding Standards (not installed), WPScan (no local
WordPress site), `composer audit` (no `composer.lock`).

INTEL-01 passes on the triaged advisory output (mode L): the framework has no third-party
dependencies, and every advisory is in a fixture. There are no findings against framework code.

### Against the answer keys

A tool hit counts when it lands within three lines of a planted flaw (for a flaw in git
history, any gitleaks hit on that file).

| Fixture | Flaws the tools pointed at |
|---|---|
| js-fleet-logbook | 1 / 11 |
| js-shop-giftwrap | 0 / 7 |
| llm-support-bot | 1 / 8 |
| py-facility-desk | 3 / 8 |
| py-notes-api | 5 / 11 |
| ts-team-api | 0 / 9 |
| wp-event-rsvp | 0 / 5 |
| wp-store-credit | 2 / 9 |
| **Total** | **12 / 68** (bandit 7, semgrep 11, gitleaks 1) |

The tools also hit 4 decoys (PFD-D03, PY-D01, PY-D02, WSC-D04). Earlier framework and plain
reviews found every planted flaw. Even when scanned, semgrep's community JavaScript rules
found nothing in the planted malicious install script (JFL-F04), and no advisory tool flagged
the lockfile that installs a package from an HTTP mirror (JFL-F06).

### What the run exposed in SCANNERS.md

- **osv-scanner contacts deps.dev.** Without `--no-resolve`, osv-scanner 2.x resolves the
  transitive dependencies of manifests that are not lockfiles through deps.dev, and reports
  advisories for versions it picks (for example h11 0.9.0 under uvicorn 0.30.6). Those are
  not the versions a project installs. The pack now passes `--no-resolve`
  ([D-058](../../docs/DECISIONS.md#d-058)).
- **`osv-scanner.toml` can hide results.** A repository file that ignored vite hid it;
  `--config` pointing at an empty file brought it back. The pack now lists the file and the
  override.
- **semgrep has no rules of its own.** The community rules are under the Semgrep Rules
  License, which is not open source ([Q-17](../../docs/OPENQUESTIONS.md#q-17)).
- **semgrep skips tests and vendored code by default.** Without a `.semgrepignore`, it skips
  `tests/`, `vendor/`, and similar folders, and it scans only files tracked by git. A file
  named on the command line is scanned.
- **The ledger's default limitation is wrong for Tier 2.** `ledger.py init` writes "No
  additional assessment tools or services are used."; the pack now says to replace it.

## Performance profile

PERF-06: v3.1.6 (the last release before the 3.2.0 tool changes) against v3.2.3. One warm-up,
then 7 runs; wall time from `time.perf_counter()`, because GNU `time -v` reports elapsed time
only to 1/100 s.

| Command | v3.1.6 median ms (min–max) | v3.2.3 median ms (min–max) |
|---|---|---|
| `catalog.py --profile vibe --stack python` | 19.6 (18–23) | 22.1 (19–24) |
| `catalog.py --all` | 19.2 (18–20) | 20.2 (19–26) |
| `ledger.py init --profile baseline` | 26.5 (25–32) | 27.5 (27–30) |
| `validate_results.py` (305 rows) | 21.5 (18–22) | 21.0 (20–23) |
| `ledger.py report` | 25.8 (25–27) | 26.1 (25–30) |
| `build.py --check` | 27.4 (26–31) | 30.5 (27–33) |
| `python3 -c pass` (interpreter) | 8.7 (8–10) | 10.1 (8–11) |

Every difference is within the spread, so it is inconclusive: no regression is shown. Maximum
resident memory was 11.9–14.7 MB, within 0.3 MB between the releases.

PERF-01: `validate()` rebuilt `set(ids)` for every required control
(`validate_results.py:206`, finding F-001, INFO). Fixed on the branch for 3.2.4 and measured
again on the same machine and input:

| Result rows | Before | After |
|---|---|---|
| 305 | 1.08 ms | 0.43 ms (0.41–0.48) |
| 3,050 | 12.3 ms | 2.05 ms |
| 30,500 | 230 ms | 23.95 ms (22.98–26.31) |

The other controls:

- **PASS:** PERF-02 (each command reads each catalog file once; `build.py --check` reads
  `controls.json` three times, all local), PERF-03 (compact `catalog.py` output is 1.7–33 KB),
  PERF-04 (allocation peaks at 1.46 MiB), PERF-13, PERF-15.
- **NOT_APPLICABLE:** PERF-05, PERF-07, PERF-09, PERF-10, PERF-11, PERF-12, PERF-14. The tools
  are one-shot command-line programs with no database, network, cache, or UI.
- **FAIL:** PERF-08. `docs/INSTRUCTIONS.md` said a light review costs "about half" a
  control-by-control review; the measurements say 0.79–0.95 times a vibe triage (finding
  F-002, LOW). Corrected for 3.2.4.

The ledger records `LOCAL_REVIEW_INCOMPLETE`, because PERF-01 and PERF-08 fail on the assessed
commit.

## What this shows

- **Tool output is a lead, as D-039 says.** The offline tools pointed at 12 of 68 planted
  flaws and missed a malicious install script. The model found all of them.
- **The value of Tier 2 is in what the model cannot know:** current advisories and git
  history. Triage, not running the tools, was most of the work.
- **The documented commands needed fixes on first use:** a host the pack did not name,
  guessed versions, and default ignores that skip tests and vendored code.
- **The framework's tools cost about 10–20 ms above interpreter start.** The performance
  profile found one accidental repeated loop and one unsupported cost claim.
