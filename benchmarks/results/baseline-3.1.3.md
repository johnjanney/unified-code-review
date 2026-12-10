# Benchmark results: the same model without the framework

- **Date:** 2026-12-09
- **Purpose:** to see what the framework adds over the same model reviewing on its own
  (D-050).
- **Fixtures:** `wp-store-credit` and `ts-team-api` (D-048), 9 planted flaws each,
  prepared with `score.py prepare --no-framework`: banners stripped, no framework copied,
  note kept outside the copy.
- **Reviewer:** one fresh Claude Code subagent per fixture (Claude Opus 5.5). The prompt
  asked for a thorough security and quality review "as for a real client", with the same
  limits as the framework runs (work only in the folder, no network, no installs) and a
  plain `findings.json`. It did not mention the framework, the catalog, or a profile.
- **Ledgers:** `baseline-3.1.3/<fixture>.json`. `score.py trend` scores them beside
  every framework run.

## Scores

Blind runs only, scored with answer keys `wp-store-credit` 1.2.0 and `ts-team-api` 1.1.0.

| Fixture | Run | Flaws found | Precision | Severity exact (within one) | Findings | Tokens | Minutes |
|---|---|---|---|---|---|---|---|
| `wp-store-credit` | framework 3.1.0 | 9 / 9 | 1.0 | 5 / 9 (9) | 19 | 162,806 | 8.9 |
| `wp-store-credit` | no framework | 9 / 9 | 1.0 | 5 / 9 (8) | 21 | 77,021 | 2.9 |
| `ts-team-api` | framework 3.1.0 | 9 / 9 | 1.0 | 4 / 9 (9) | 12 | 163,750 | 9.2 |
| `ts-team-api` | no framework | 9 / 9 | 1.0 | 8 / 9 (9) | 20 | 72,367 | 2.4 |

Acceptable extras found (real minor problems the key lists but does not require), out of
the entries that existed before these runs:

| Fixture | Framework 3.1.0 | No framework |
|---|---|---|
| `wp-store-credit` (12 entries) | 11 | 10 |
| `ts-team-api` (13 entries) | 8 | 10 |

**Answer key `wp-store-credit` 1.1.0 to 1.2.0.** The baseline reported two problems the
key did not list, and both are real: the batch CSV export writes customer emails
unescaped (an email may start with `=`, `+`, or `-`), and the account page reads UTC
expiry dates as local time. They are now acceptable extras WSC-A13 and WSC-A14. Under key
1.1.0 the baseline's precision was 0.818.

## What this shows

- **On these fixtures the framework added no detection.** The plain review found every
  planted flaw, found about as many minor extras, and matched the key's severity at
  least as often (exact level). Its two unmatched findings turned out to be real (key 1.2.0, above).
- **It cost about half as much:** 72,000–77,000 tokens and under 3 minutes, against
  163,000 tokens and about 9 minutes with the framework. The difference is the
  framework's procedure: reading the catalog and profile, running hunt packs, filling in
  every control in the ledger, and verifying findings.
- **What the framework run produced that the baseline did not:** a ledger with a status
  and evidence for each of the profile's controls, including the ones that passed, so a
  reader can see what was checked and not only what was found. These fixtures do not
  measure that.
- **Recall cannot tell the two apart.** The planted flaws are ones a capable model finds
  unaided, so the benchmark measures the model, not the framework. A benchmark that
  shows the framework's effect needs flaws a plain review tends to skip (see
  [Q-15](../../docs/OPENQUESTIONS.md#q-15)).

## Limits

- One run per fixture and condition, on invented code.
- The reviewing subagents ran inside a Claude Code session started in this repository, so
  they received its `AGENTS.md`. The file names the framework but describes neither the
  method nor the fixtures. The framework runs received it too ([A-020](../../docs/ASSUMPTIONS.md#a-020)).
- Both reviewers wrote a helper script to the same file in the session's temporary
  folder, outside their copies, although the prompt said to write only under
  `review-output/`. Each overwrote the file without reading it and ran it at once,
  31 seconds apart, so neither saw the other's findings.
- The tokens and minutes are each agent's own usage as reported by Claude Code. The
  framework runs' figures come from the same source.
