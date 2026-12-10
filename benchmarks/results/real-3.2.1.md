# Benchmark results: a light review of a second real repository

- **Date:** 2026-12-09
- **Purpose:** STATUS item 4 after 3.2.1. Compare a light review
  ([LIGHT.md](../../framework/LIGHT.md), with the correctness step of
  [D-055](../../docs/DECISIONS.md#d-055)) with a plain review on a second real repository,
  one with more attack surface than the first ([variance-3.2.0](variance-3.2.0.md)).
- **Repository:** a second repository the owner cleared for read-only reviews, about
  11,000 lines. Following the privacy rule in `AGENTS.md`, this page does not name it or
  describe its findings. Each reviewer worked on its own clone of the last commit, and the
  original was unchanged afterwards.
- **Runs:** one blind light run (framework 3.2.1, two stacks, Tier 2 off) and one blind
  plain run, with Claude Opus 5.5 and the prompts of the earlier runs. Neither ran
  repository code.

## Results

There is no answer key. The maintainer compared the two reviews' findings with each other
and spot-checked one disagreement against the code.

| Run | Findings (MEDIUM / LOW / INFO) | Tokens | Minutes | Repository code in context | Framework text in context |
|---|---|---|---|---|---|
| Light | 8 (1 / 7 / 0) | 266,482 | 7.5 | about 96k | about 16k |
| Plain | 14 (1 / 11 / 2) | 253,714 | 7.3 | about 107k | — |

Neither review reported anything at CRITICAL or HIGH. Both rated the same finding MEDIUM.

- **Overlap:** five of the light review's eight findings matched five of the plain
  review's fourteen.
- **Only in the light review:** three findings. One is an output-handling defect, and the
  spot check found it consistent with the code. The other two are a missing output limit
  and a network restriction that an administrator could bypass.
- **Only in the plain review:** nine findings, mostly about robustness and performance
  (memory use, interrupted rebuilds, paging). One is about credentials sent on redirects
  (not checked), and three are about documentation, CI, or the browser interface.
- **Cost:** the light review used 1.05 times the plain review's tokens.

## Across both real repositories

| Repository | Light findings | Plain findings | Shared | Light only | Plain only | Light tokens / plain |
|---|---|---|---|---|---|---|
| First ([variance-3.2.0](variance-3.2.0.md), after D-055) | 18 | 19 | 12 of plain's | 4 | 7 | 1.15 |
| Second (this page) | 8 | 14 | 5 | 3 | 9 | 1.05 |

- On real code, the plain review found more in both repositories, and each review found
  something the other missed.
- A light review cost 1.05 to 1.15 times a plain review. It is not cheaper. What it adds
  is the safety rules, findings mapped to controls, a validated ledger, and a report.
- The light reviews' extra findings suggest that a second review, with either method,
  would find more than repeating the same one. That was not tested.

## Limits

- One run per condition on each repository. Run-to-run variation on the fixture was up to
  26,500 tokens ([variance-3.2.0](variance-3.2.0.md)).
- No answer key. Most disagreements were not checked against the code.
- The reviewers received this repository's `AGENTS.md` through the session
  ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
