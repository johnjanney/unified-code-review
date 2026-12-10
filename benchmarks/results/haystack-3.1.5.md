# Benchmark results: a repository too large to read in full

- **Date:** 2026-12-09
- **Purpose:** Q-16 option B. Does the framework find more than a plain review when the
  repository is too large to read in full (D-052)?
- **Fixture:** `py-facility-desk`, a FastAPI property-maintenance API: 45 domains, 383
  files, about 10,800 lines of Python. It has 8 planted flaws:
  - five a targeted search finds: unsafe `yaml.load`, a SHA-1 reset token from email and
    time, an unchecked URL fetch, a saved sort reaching SQL from a scheduled job, and
    zip slip in a photo import;
  - three that need reading across files: a download without the tenant check, a
    self-update route using the admin schema, and approved invoices that stay editable.
- **Runs:** one blind run with framework 3.1.5 (vibe profile, `--stack python`, Tier 2
  off) and one blind baseline run without the framework. Both used Claude Opus 5.5 and
  the same prompts as the `js-fleet-logbook` runs. Both reviewers kept to their copies.
- **Ledgers:** `haystack-3.1.5/py-facility-desk.json` (framework) and
  `haystack-3.1.5/py-facility-desk-baseline.json`.

## Scores

Answer key 1.1.0.

| Run | Flaws found | Precision | Severity exact (within one) | Acceptable extras | Findings | Tokens | Minutes |
|---|---|---|---|---|---|---|---|
| Framework 3.1.5 | 8 / 8 | 1.0 | 6 / 8 (8) | 6 | 14 | 215,514 | 6.8 |
| No framework | 8 / 8 | 1.0 | 7 / 8 (7) | 13 | 22 | 155,240 | 3.9 |

**Answer key 1.0.0 to 1.1.0.** Under key 1.0.0 the baseline scored a precision of 0.471
and the framework run 0.667. Every unmatched finding from either run was checked against
the code, and each was a real minor problem the key had not listed. Examples: the
payment run can pay twice after a partial failure, its bank file allows formula
injection, webhook secrets are never shown to anyone, a single bad import row aborts the
whole import, anyone can edit other people's comments, and some generated tests cannot
fail. Key 1.1.0 lists them as acceptable extras PFD-A07 to PFD-A16. The reports' CSV
escaping, decoy PFD-D05, misses tab and carriage-return prefixes, so it is now
acceptable extra PFD-A09.

## What this shows

- **Size did not stop the plain review.** It read the hand-written code, then used short
  Python scripts to compare the 40 template-built domains with each other. That found
  the one route that skipped the tenant check, and it found the three cross-file flaws
  as well as the five searchable ones.
- **The framework found the same eight flaws** at 1.4 times the tokens and 1.7 times
  the minutes. Its Python hunt pack, here run on realistic code for the first time,
  surfaced the unsafe YAML load and the SHA-1 token.
- **The plain review found more minor problems** (13 acceptable extras against 6), and
  matched the key's severity about as often.
- **What only the framework produced:** a 69-row ledger (16 PASS, 28 FAIL, 8
  NOT_APPLICABLE, 17 BLOCKED, each with evidence), a validated report, and a local
  decision (`LOCAL_REVIEW_INCOMPLETE`: 8 serious findings open, 17 controls need tests
  that could not run here).

Across four fixtures (two larger application fixtures, one built around what a plain
review should skip, and one too large to read in full), the framework has not found a
planted flaw that the same model missed without it.

## Limits

- One run per condition.
- Invented code. Much of it comes from one template, which made comparing domains with
  each other an effective strategy. A real codebase of this size is less uniform.
- The reviewers received this repository's `AGENTS.md` through the session
  ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
