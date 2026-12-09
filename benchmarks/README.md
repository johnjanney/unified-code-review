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

`python3 benchmarks/score.py list` prints the current counts.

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
   python3 benchmarks/score.py prepare py-notes-api /tmp/ucr-bench/py-notes-api
   ```

   This copies the fixture, commits it to a new git repository, and copies the framework
   from this working tree into it (`install.py copy`).
2. Review each copy in a fresh agent session that works only inside that folder, with
   the profile and stacks `prepare` prints, Tier 2 scanners off, and no hints about what
   is planted. Write the ledger to `review-output/run-1/assessment-results.json`.
3. Score each ledger:

   ```sh
   python3 benchmarks/score.py score py-notes-api /tmp/ucr-bench/py-notes-api/review-output/run-1/assessment-results.json
   ```

4. Record the results in `results/` (one file per release, with the model and date, plus
   the ledgers in `results/<version>/`) and summarize them in the CHANGELOG entry for the
   release. If a review finding shows the answer key is wrong or incomplete, raise the
   key's `answer_key_version` and report the scores under both versions.

Results so far: [results/v3.1.0.md](results/v3.1.0.md).

## How scoring works

A finding's `location` (`path:line` or `path:start-end`, several separated by `; `) is
compared with the key, allowing 3 lines either way.

- Each planted flaw is credited to the **one** finding that fits it best: nearest lines,
  then agreeing control IDs, then the narrowest range. One finding may cover several flaws.
- Every other finding is an **acceptable extra** or a **duplicate** of a credited flaw (both
  neutral), a **decoy hit** or a **false alarm** (both penalized), or, if it has no line
  number at all (a repository-wide finding such as "no tests"), **unlocated** (neutral).
- Findings marked `DISPROVED` are ignored.
- **Recall** is planted flaws found over planted flaws. **Precision** is credited findings
  over credited findings, decoy hits, and false alarms. Control IDs are compared
  (`control_agreement`) but do not change either number.

## Limits

- The fixtures are small and carry a "never deploy" banner, so reviewers know they are
  deliberately vulnerable. That may raise both recall and false alarms compared with real
  code (assumption A-019).
- One run per fixture per release is a sample of one; agent reviews vary between runs.
- A finding is matched by location, not by its explanation; a correct location with a
  wrong explanation still counts.
