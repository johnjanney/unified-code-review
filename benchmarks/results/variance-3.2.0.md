# Benchmark results: repeat runs, and a light review of real code

- **Date:** 2026-12-09
- **Purpose:** STATUS item 4 after 3.2.0. How much do token counts vary between runs of
  the same review? And how does a light review compare with a plain review on a real
  repository?
- **Framework:** 3.2.0, light profile, following [LIGHT.md](../../framework/LIGHT.md).
  All runs were blind, used Claude Opus 5.5, kept Tier 2 off, and ran no repository code.
  The prompts were those of the second light run and the earlier plain runs
  ([light-3.2.0](light-3.2.0.md)).

## Repeat runs on `py-facility-desk`

Answer key 1.3.0, which adds four real minor problems the repeat runs reported (PFD-A19
to PFD-A22) and one more site for PFD-A12. Every earlier run scores as before.

| Run | Flaws found | Precision | Severity exact | Acceptable extras | Findings | Tokens | Minutes |
|---|---|---|---|---|---|---|---|
| Light, run 2 ([light-3.2.0](light-3.2.0.md)) | 8 / 8 | 1.0 | 6 / 8 | 5 | 14 | 171,045 | 4.5 |
| Light, run 3 (this page) | 8 / 8 | 1.0 | 6 / 8 | 10 | 18 | 197,592 | 5.6 |
| Plain, run 1 ([haystack-3.1.5](haystack-3.1.5.md)) | 8 / 8 | 1.0 | 7 / 8 | 13 | 22 | 155,240 | 3.9 |
| Plain, run 2 (this page) | 8 / 8 | 1.0 | 8 / 8 | 14 | 23 | 163,638 | 4.0 |

- **Variation:** the two light runs differ by 26,500 tokens, the two plain runs by 8,400.
- **Light against plain:** across these runs, a light review used 1.05 to 1.27 times a
  plain review's tokens. Every run found all eight flaws.
- **One location error:** light run 3 cited lines 71–80 of a 42-line file for one of
  its extras. It was matched through its other location.

## A real repository

The owner cleared a real application repository of about 9,000 lines for read-only
reviews. Following the privacy rule in `AGENTS.md`, this page does not name it or
describe its findings. Each reviewer worked on its own clone, and the original was
unchanged afterwards. There is no answer key: the maintainer compared the two reviews'
findings with each other and spot-checked the disagreements against the code.

| Run | Findings (MEDIUM / LOW / INFO) | Tokens | Minutes | Repository code in context | Framework text in context |
|---|---|---|---|---|---|
| Light | 9 (0 / 9 / 0) | 159,934 | 4.8 | about 40k | about 13k |
| Plain | 19 (6 / 12 / 1) | 183,642 | 6.3 | about 65k | — |

Neither review reported anything at CRITICAL or HIGH.

- **Overlap:** eight of the light review's nine findings were also among the plain
  review's findings. The plain review merged two pairs of them into single findings, so
  together they make up six of its 19.
- **Only in the light review:** one correctness defect in how a saved state is tracked.
  The spot check confirmed it.
- **Only in the plain review:** thirteen findings. Most are correctness and robustness
  defects in editing, undo, export, and autosave rather than security defects. The spot
  check confirmed the two it covered. The plain review rated one shared finding MEDIUM
  that the light review rated LOW.
- **Cost:** the light review was cheaper here (0.87 times), but it read much less of the
  code. LIGHT.md's third step lists security trace points: identity, permissions, input,
  queries, files, network, money, and secrets. On an application with little attack
  surface, the light reviewer stopped after those, while the plain reviewer went on to
  look for functional bugs.

## What this shows

- On the invented fixture, light reviews cost a little more than plain reviews, by less
  than the variation between two runs of the same review.
- On real code, the light review found the security and configuration issues the plain
  review found, but far fewer of its correctness defects. A light review as LIGHT.md
  describes it is a security-first review, while a plain request for "security and
  quality problems" also gets a correctness review.

## Limits

- Two runs per condition on one fixture, and one run per condition on one real
  repository.
- No answer key for the real repository. Only some of the disagreements were checked
  against the code.
- The reviewers received this repository's `AGENTS.md` through the session
  ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
