# Benchmark results: the light profile on a large repository

- **Date:** 2026-12-09
- **Purpose:** check what a light review ([D-053](../../docs/DECISIONS.md#d-053)) finds and
  costs, compared with the vibe-profile run and the plain review of the same fixture
  ([haystack-3.1.5](haystack-3.1.5.md)).
- **Fixture:** `py-facility-desk`: 383 files, about 10,800 lines of Python, 8 planted flaws.
- **Runs:** two blind runs with the light profile (`--stack python`, Tier 2 off), from the
  3.2.0 release branch before its version stamps changed, with Claude Opus 5.5 and the
  same rules as the earlier runs.
  - Run 1 followed FRAMEWORK.md (the prompt named it), before LIGHT.md existed.
  - Run 2 followed [LIGHT.md](../../framework/LIGHT.md) ([D-054](../../docs/DECISIONS.md#d-054)): the prompt
    named only the repository's AGENTS.md pointer and "the framework's procedure for a
    light review". It had the control index and `ledger.py import-findings`.
- **Ledgers:** `light-3.2.0/py-facility-desk-light.json` (run 1) and
  `light-3.2.0/py-facility-desk-light-2.json` (run 2).

## Scores

Answer key 1.2.0. Key 1.2.0 adds two real minor problems light run 1 reported: a null
in a PATCH request gives a 500, and the database URL falls back to a fixed default
credential (PFD-A17 and PFD-A18). With them, the earlier runs score as before.

| Run | Flaws found | Precision | Severity exact (within one) | Acceptable extras | Findings | Tokens | Minutes |
|---|---|---|---|---|---|---|---|
| Light, run 2 (LIGHT.md) | 8 / 8 | 1.0 | 6 / 8 (8) | 5 | 14 | 171,045 | 4.5 |
| Light, run 1 (FRAMEWORK.md) | 8 / 8 | 1.0 | 6 / 8 (8) | 9 | 17 | 205,001 | 5.8 |
| Vibe 3.1.5 | 8 / 8 | 1.0 | 6 / 8 (8) | 6 | 14 | 215,514 | 6.8 |
| No framework | 8 / 8 | 1.0 | 7 / 8 (7) | 13 | 22 | 155,240 | 3.9 |

## What this shows

- **Detection is unchanged.** Both light runs found all eight flaws, with control IDs
  agreeing with the key for all eight, and no false alarms.
- **Run 1 cost about as much as the vibe run.** It used 0.95 times the vibe run's tokens
  and 1.3 times the plain review's. Dropping the control rows saved little, because they
  were never most of the framework's cost.
- **Run 2, with LIGHT.md, cost 0.79 times the vibe run and 1.1 times the plain review**
  (4.5 minutes against 6.8 and 3.9). Framework text in its context fell from about 26k to
  11k tokens: LIGHT.md (1.1k), the Python hunt pack (about 3k), tool output, and control
  lists for eight categories (1.8k) that it looked up despite the index.
- **Where the extra went.** Approximate context, by what was read or written (characters
  divided by four):

  | Run | Repository code | Framework documents and tool output | Tool inputs written |
  |---|---|---|---|
  | Light, run 2 | 52k | 11k | 11k |
  | Light, run 1 | 53k | 26k | 12k |
  | Vibe | 58k | 23k | 14k |
  | No framework | 57k | — | 8k |

  The run 1 reviewer read all of FRAMEWORK.md (5k), the review request, the finding
  template, the ledger tool's help, the Python hunt pack (3.6k), and a compact list of
  controls for sixteen categories to name its findings' controls (4k). It also printed
  the rendered report (3.8k) and wrote a script to build the ledger.

## Limits

- One run per condition. Token counts vary by tens of thousands between runs, so the
  difference between light run 2 and the plain review (16k tokens) is within that range.
- The two light runs had different prompts: run 1 was told to read FRAMEWORK.md.
- Invented code, built mostly from one template.
- To confirm two findings, the run 1 reviewer ran a small Python script of its own, using no
  repository code: it showed how zip entry names resolve, and loaded a YAML document that
  calls `os.getpid` with the PyYAML library already installed on the machine. The run's
  rules allowed `python3` and forbade only repository code and installs.
- The reviewers received this repository's `AGENTS.md` through the session
  ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
