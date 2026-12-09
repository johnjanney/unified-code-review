# Review report template

Framework 2.1.0. `python3 tools/ledger.py report LEDGER.json` fills in this structure from
the ledger. When writing a report by hand, keep the section order and headings so reports
from different reviews can be compared. Fill every section; write "None." rather than
deleting one.

---

# Code review: {repository} at {commit}

## 1. Decision

| | |
|---|---|
| Local decision | `{local_decision}` |
| External decision | `{external_decision}` |
| Framework version | {framework_version} |
| Profile | {profile} (stacks: {stacks}) |

One paragraph: what the decision means for this repository. A profile decision
(`LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE`) covers only the profile's controls; say so.
Neither decision means the code is free of vulnerabilities.

## 2. Scope

- Repository, branch, commit, and working-tree fingerprint.
- Files and directories reviewed; exclusions and why.
- Review period (`started_at` to `finished_at`).

## 3. Execution facilities and isolation

What the reviewer could run (tests, local server, browser) and what was not available.
Which isolation was used for any executed code (cleaned environment, container, separate
user or WSL distribution), and confirmation that no install or lifecycle scripts were run.

## 4. Findings by severity

A table of all findings, most severe first:

| ID | Severity | Confidence | Status | Title | Location | Controls |
|---|---|---|---|---|---|---|

Then one subsection per finding that is not `DISPROVED`, using the fields in
[FINDING-TEMPLATE.md](FINDING-TEMPLATE.md): title, severity and rationale, confidence,
location, input path, preconditions, expected, actual, impact, evidence, proposed fix,
retest, and status.

## 5. Control coverage

Counts by status (PASS, FAIL, NOT_APPLICABLE, BLOCKED, NOT_TESTED) for the profile, and
for the whole ledger when it has rows outside the profile, and the P0 and P1 local controls
that are not PASS or NOT_APPLICABLE (they block completion).

## 6. Unresolved candidates

Leads from hunt packs or reading that were neither confirmed nor disproved, with the
control each one feeds and what would settle it.

## 7. External evidence gaps

Controls that need evidence from outside the repository (mode E): deployed settings,
provider dashboards, production headers. List what evidence would close each one.

## 8. Human decisions needed

Controls that need a person's decision (mode H), and accepted risks with their owner and
expiry date.

## 9. Limitations

What this review could not establish: missing history, missing dependency source,
untestable paths, time limits. Use the wording "Not established by available evidence."
for facts the review could not confirm.
