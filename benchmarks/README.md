# Benchmark: deliberately vulnerable sample apps

**Everything under `fixtures/` is INTENTIONALLY VULNERABLE. Never deploy, install, or run it.**
The apps were written for this repository (D-042); nothing was downloaded, their
dependencies were never installed, and they call no real services.

The benchmark measures how much a review that follows the framework finds (recall), and
how much noise it reports (false alarms, decoy hits), so releases can be compared.
`benchmarks/` is not part of the installable framework; `install.py copy` never copies it.

## Contents

| Fixture | Stack (profile `vibe`) | Planted flaws | Acceptable extras | Decoys |
|---|---|---|---|---|
| `wp-event-rsvp` | `--stack wordpress` | 5 | 5 | 3 |
| `js-shop-giftwrap` | `--stack js-ts --stack shopify` | 7 | 4 | 3 |
| `py-notes-api` | `--stack python` | 11 | 3 | 3 |
| `llm-support-bot` | `--stack llm --stack js-ts` | 8 | 3 | 3 |
| `wp-store-credit` | `--stack wordpress` | 9 | 14 | 4 |
| `ts-team-api` | `--stack js-ts` | 9 | 13 | 3 |
| `js-fleet-logbook` | `--stack js-ts` | 11 | 8 | 5 |
| `py-facility-desk` | `--stack python` | 8 | 6 | 5 |

`python3 benchmarks/score.py list` prints the current counts. The first four fixtures are
small. `wp-store-credit` (a WooCommerce extension) and `ts-team-api` (a multi-tenant
Express API) are larger, and their flaws are subtler: some are split across files, and
others need the reviewer to follow a workflow or a cache key (D-048).

`js-fleet-logbook` (an Express and Vite app) tests what a plain review tends to skip
(D-051). Most of its flaws sit outside the application code: a secret in git history, the
build, the Dockerfile, a vendored package's install script, a typosquatted dependency,
the lockfile, the logs, production configuration, a test that always passes, and the CI
workflow. Two of the 11 (the lockfile and the CI workflow) fall under controls outside the
vibe profile, and the scorer reports them separately.

`py-facility-desk` (a FastAPI service with 45 domains, 383 files, and about 10,800 lines)
is too large to read in full (D-052). Its 8 flaws sit in otherwise ordinary files among
uniform template code, and three of them need reading across files rather than a search.

A fixture with a `FIXTURE.history.json` file beside it has that git history replayed by
`prepare` before its own files are committed, so the copy has realistic commits. A key
entry marked `"history": true` names a file that exists only in that history; a finding
that names the file matches it even without a line number. An entry may also list more
places in `"also"` when a flaw spans files.

- **Planted flaws** are the defects a review should report. Each has a file, a line range,
  a severity, and the controls it falls under.
- **Acceptable extras** are true but minor or secondary issues. Reporting one is neither
  credited nor penalized.
- **Decoys** are code that looks risky but is safe (an allowlisted `ORDER BY`, a correct
  HMAC check). Reporting one counts against the review.

The answer keys live in `answers/`, apart from the code, and each entry carries an
`anchor` (text that must appear in its line range); `tests/test_benchmarks.py` fails if a
key drifts from its fixture.

## Running a measurement

1. Prepare each fixture **outside this repository**, so the reviewer cannot reach the
   answer keys:

   ```sh
   python3 benchmarks/score.py prepare py-notes-api /tmp/review/notes-api
   ```

   This copies the fixture and removes its never-deploy banners from the copy, keeping
   every line number. It then commits the copy to a new git repository, writes a
   DO-NOT-DEPLOY note beside the folder (`<folder>.DO-NOT-DEPLOY.txt`, not inside it:
   reviewers read `.git/` too), and copies the framework from this
   working tree into it (`install.py copy`). Give the folder a neutral name. The copy is
   unlabeled vulnerable code, so delete it and the note once the results are recorded (D-048).
2. Review each copy in a fresh agent session that works only inside that folder, with
   the profile and stacks `prepare` prints, Tier 2 scanners off, and no hints about what
   is planted. Write the ledger to `review-output/run-1/assessment-results.json`.
3. Score each ledger:

   ```sh
   python3 benchmarks/score.py score py-notes-api /tmp/ucr-bench/py-notes-api/review-output/run-1/assessment-results.json
   ```

4. Record the results in `results/` (one file per release, with the model and date, plus
   the ledgers in `results/<version>/`), add each run to `results/runs.json` with the
   reviewer's token count and minutes, and summarize them in the CHANGELOG entry for the
   release. If a review finding shows the answer key is wrong or incomplete, raise the
   key's `answer_key_version` and report the scores under both versions.

Results so far: [results/v3.1.0.md](results/v3.1.0.md) and, for the two larger
fixtures, [results/v3.1.0-hard.md](results/v3.1.0-hard.md); the same fixtures reviewed without the
framework, [results/baseline-3.1.3.md](results/baseline-3.1.3.md); and the fixture built around what a
plain review tends to skip, [results/skipped-3.1.4.md](results/skipped-3.1.4.md); and the fixture too large to read
in full, [results/haystack-3.1.5.md](results/haystack-3.1.5.md); and the light profile on that fixture,
[results/light-3.2.0.md](results/light-3.2.0.md); and repeat runs plus a real repository,
[results/variance-3.2.0.md](results/variance-3.2.0.md); and a second real repository,
[results/real-3.2.1.md](results/real-3.2.1.md); and a two-pass light review,
[results/second-pass-3.2.2.md](results/second-pass-3.2.2.md).

## Baseline runs without the framework

To see what the framework adds, review the same fixture with the same model but no
framework (D-050):

```sh
python3 benchmarks/score.py prepare ts-team-api /tmp/review/team-api --no-framework
```

Give the reviewer the same rules (work only in the folder, no network, no installs), ask
for security and quality problems, and have it write `review-output/findings.json` as
`{"findings": [{"id", "title", "severity", "confidence", "location", "description",
"fix"}]}`. It has no catalog, so control agreement is not meaningful for these runs.
Record them in `results/runs.json` with `"framework": "none"`.

## Comparing runs

`python3 benchmarks/score.py trend` rescores every run in `results/runs.json` with the
current answer keys and scorer, and prints one Markdown table: flaws found, precision,
control and severity agreement, findings, tokens, and minutes. Use it to compare releases,
and framework runs with baseline runs.

## How scoring works

A finding's `location` (`path:line` or `path:start-end`, several separated by `; `) is
compared with the key, allowing 3 lines either way.

- Each planted flaw is credited to the **one** finding that fits it best: nearest lines,
  then the most control IDs shared with the key, then the narrowest range (D-050). One
  finding may cover several flaws.
- Every other finding is an **acceptable extra** or a **duplicate** of a credited flaw (both
  neutral), a **decoy hit** or a **false alarm** (both penalized), or, if it has no line
  number at all (a repository-wide finding such as "no tests"), **unlocated** (neutral).
- Findings marked `DISPROVED` are ignored.
- **Recall** is planted flaws found over planted flaws. **Precision** is credited findings
  over credited findings, decoy hits, and false alarms. Control IDs (`control_agreement`)
  and severity (`severity_exact`, `severity_within_one`) are compared, but they change
  neither number.

## Limits

- The fixtures are invented, and most are small. The copies a reviewer sees have no
  banner since D-048; the v3.1.0 runs had one, so the two sets of scores are not directly
  comparable (assumption A-019).
- One run per fixture per release is a sample of one; agent reviews vary between runs.
- A finding is matched by location, not by its explanation; a correct location with a
  wrong explanation still counts.
