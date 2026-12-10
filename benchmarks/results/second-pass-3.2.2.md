# Benchmark results: a two-pass light review of real code

- **Date:** 2026-12-09
- **Purpose:** STATUS item 4 after 3.2.2. Measure a light review with its optional
  second pass ([D-057](../../docs/DECISIONS.md#d-057)) as one review, on the first real
  repository of [variance-3.2.0](variance-3.2.0.md) and [real-3.2.1](real-3.2.1.md).
- **Repository:** the owner-cleared repository of about 9,000 lines. Following the
  privacy rule in `AGENTS.md`, this page does not name it or describe its findings. The
  reviewer worked on a fresh clone, and the original was unchanged afterwards.
- **Run:** one blind light review, framework 3.2.2, told that the user asks for the second
  pass. The reviewer started the second reviewer as a subagent and passed on the run's
  rules. Neither ran repository code; both kept to the clone.

## Results

| Run | Findings (MEDIUM / LOW / INFO) | Plain review's 19 also found | Tokens | Minutes |
|---|---|---|---|---|
| Light, two passes (this page) | 28 (3 / 23 / 2) | 17 | 475,913 | 8.9 |
| Light, one pass, D-055 steps | 18 (1 / 16 / 1) | 12 | 210,905 | 6.7 |
| Light, one pass, plain request (D-056) | 12 (2 / 9 / 1) | 7 | 169,047 | 5.3 |
| Plain | 19 (6 / 12 / 1) | — | 183,642 | 6.3 |

- **The passes:** the first reviewer found 21 issues and the second 24. The first
  reviewer checked all 24 against the code and found them real. 17 matched its own,
  so it added their locations, and 7 were new. While checking, it corrected a wrong
  statement in one of its own findings.
- **Coverage:** the merged review found 17 of the plain review's 19 issues, and about 11
  more that the plain review did not report. The two it missed were also missed by
  both earlier light runs.
- **Severity:** where the passes disagreed, the first reviewer kept its own rating. The
  merged review rated three issues MEDIUM; the plain review rated six.
- **Cost:** 475,913 tokens in total (243,737 for the first reviewer, including the merge,
  and 232,176 for the second): 2.6 times the plain review and 2.3 times a one-pass light
  review. The reviewer started the second pass at the beginning, so the two ran side by
  side and the review took 8.9 minutes.

## What this shows

- On this repository, two passes found more than any single review so far: plain or
  light, with either wording.
- It costs about twice a one-pass review, which fits it being optional. Every second-pass
  finding the first reviewer checked was real.

## Limits

- One run on one repository, with no answer key. Matches with the plain review were
  judged by the maintainer from the finding descriptions.
- The reviewers received this repository's `AGENTS.md` through the session
  ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
