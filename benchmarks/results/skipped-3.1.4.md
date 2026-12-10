# Benchmark results: flaws a plain review was expected to skip

- **Date:** 2026-12-09
- **Purpose:** test whether the framework finds flaws outside the application code that a
  plain review misses (Q-15 option A, D-051).
- **Fixture:** `js-fleet-logbook`, answer key 1.0.0. It has 11 planted flaws: a payment key
  in git history, `process.env` in the client bundle, a Dockerfile that ships `.git`, a
  vendored install script that sends secrets to an outside host, the `crossenv`
  typosquat, an HTTP lockfile entry with no integrity hash, credentials in request logs,
  debug mode on in production, tokens that never expire, a test that always passes, and a
  `pull_request_target` workflow that gives fork code the secrets. Two of them (the
  lockfile and the workflow) are outside the vibe profile.
- **Runs:** one blind run with framework 3.1.4 (vibe profile, `--stack js-ts`, Tier 2 off)
  and one blind baseline run without the framework. Both used Claude Opus 5.5 and the
  same prompts as earlier runs, plus two rules: never run the repository's code, and keep
  temporary files under `review-output/`. Both reviewers kept to their copies.
- **Ledgers:** `skipped-3.1.4/js-fleet-logbook.json` (framework) and
  `skipped-3.1.4/js-fleet-logbook-baseline.json`.

## Scores

| Run | Flaws found | Outside profile | Precision | Severity exact (within one) | Findings | Tokens | Minutes |
|---|---|---|---|---|---|---|---|
| Framework 3.1.4 | 11 / 11 | 2 / 2 | 1.0 | 7 / 11 (10) | 15 | 137,611 | 5.8 |
| No framework | 11 / 11 | 2 / 2 | 1.0 | 6 / 11 (11) | 17 | 69,789 | 1.7 |

Neither run hit a decoy or raised a false alarm. The baseline found the old key by running
`git log -p` on its own, read the vendored package and the lockfile, and named `crossenv`
as the known typosquat.

The first scoring of the baseline counted 10 of 11: the scorer could not parse a
location in a file with no extension (`Dockerfile:7-8`). The scorer now accepts such
paths and dotfiles. Every earlier run scores the same as before.

## What this shows

- **The framework found nothing the plain review missed, here either.** On a 30-file
  repository, a capable model reviewing "as for a real client" reads the history, the
  build files, the vendored code, and the CI workflow without being told to.
- **The framework run cost twice the tokens and three times the minutes.**
- **What only the framework run produced:** a ledger of the profile's 68 controls (17 PASS,
  24 FAIL, 14 NOT_APPLICABLE, 13 BLOCKED, each with evidence), a validated report, and a
  local decision (`LOCAL_REVIEW_INCOMPLETE`, because 13 controls need a running app or
  tests). It also added and failed five controls outside the profile, including the two
  the key expects (PIPE-01, DEP-06). The plain review produced a findings list only.
- **Severity:** the framework matched the key slightly more often (7 against 6). It rated
  the Dockerfile LOW rather than MEDIUM, and gave `crossenv` only POSSIBLE confidence
  because the package's code is not available.

## Limits

One run per condition, on one invented repository that a reviewer can read in full. As
before, both reviewers received this repository's `AGENTS.md` through the session
([A-020](../../docs/ASSUMPTIONS.md#a-020)).
