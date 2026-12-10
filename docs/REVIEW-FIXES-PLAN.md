# Review fixes plan
Last updated: 2026-12-10 · Framework version: 3.2.4 · Status: Not started

## 1. Summary

- **Source:** a light review of this repository on 2026-12-10 (`/ucr-review`, stack `python`). Its output, `review-output/2026-12-10-light/`, is not in git, so this page holds everything needed to do the fixes.
- **Findings:** 6: three MEDIUM (F-001 to F-003), two LOW (F-004, F-005), one INFO (F-006). Five were confirmed by running the code on scratch copies; F-002 was not tested in a live Claude Code session.
- **Approach:** one topic branch, one test per fix, released as PATCH 3.2.5 together with the 7 commits already unreleased since v3.2.4 (the Q-17 answer [D-059](DECISIONS.md#d-059), the CodeQL workflow [D-060](DECISIONS.md#d-060) and [D-061](DECISIONS.md#d-061), the Tests workflow, and the Python 3.8 minimum [A-012](ASSUMPTIONS.md#a-012)).
- **Owner choice:** one, for F-001 (section 2).

## 2. Owner decision needed

How `install.py kit claude` handles existing settings that conflict with the kit's safety settings (F-001):

- **A — Override (recommended):** the kit's values win for the four safety settings, and the install prints each value it replaced. A single command always ends in a safe state.
- **B — Refuse:** the install stops and names the conflicting setting; the user fixes the file and runs it again.

## 3. Findings and fixes

### F-001 — The kit keeps settings that turn the sandbox off or skip approvals

- **Severity:** MEDIUM · **Confidence:** CONFIRMED
- **Location:** `framework/tools/install.py:182-195` (`merge_settings`: "existing scalar values win"); `framework/tools/install.py:235-248`.
- **What the review saw:** a `.claude/settings.local.json` holding `defaultMode: bypassPermissions`, `allow: ["Bash"]`, `sandbox.enabled: false`, and `sandbox.failIfUnavailable: false` kept all four values after `install.py kit claude REPO`. The tool printed only "updated". The file can be the user's own or one the reviewed repository commits.
- **Fix (option A):** the kit's values always win for `permissions.defaultMode`, `sandbox.enabled`, `sandbox.failIfUnavailable`, and `sandbox.autoAllowBashIfSandboxed`. Print each replaced value, for example `sandbox.enabled: false -> true`. Warn about, but do not remove, existing allow rules that pre-approve Bash or edits broadly, such as `Bash` or `Edit`.
- **Test:** the case above ends with the sandbox on, and both replacements are reported.
- **Records:** D-062 (to be added). The kit README and INSTRUCTIONS.md stop saying "your own settings are kept" and name the settings the kit overrides.

### F-002 — No warning that the reviewed repository's own agent settings still apply

- **Severity:** MEDIUM · **Confidence:** LIKELY
- **Location:** `framework/integrations/claude-code/README.md`; `docs/INSTRUCTIONS.md:80-88`. For comparison, `framework/integrations/codex/README.md:23` already warns about a repository's `.codex/config.toml`.
- **What the review saw:** once Claude Code trusts a folder, the repository's own `.claude/settings.json`, `.claude/settings.local.json`, hooks, agents, commands, and `.mcp.json` apply. An allow rule for Bash removes the per-command approval that the kit README says keeps writes in `review-output/`, and a hook can run a command. Neither document mentions this, and `install.py` does not look for these files. Not tested in a live Claude Code session.
- **Fix:** add a short "before you open an untrusted repository" note to the kit README and INSTRUCTIONS.md: check `.claude/` and `.mcp.json` before accepting the trust prompt. `install.py kit claude` lists any repository-supplied allow rules, hooks, and MCP servers it finds.
- **Test:** a repository with a hook in `.claude/settings.json` and a `.mcp.json` gets both listed.

### F-003 — `install.py copy --dest . --replace` can delete the whole repository

- **Severity:** MEDIUM · **Confidence:** CONFIRMED
- **Location:** `framework/tools/install.py:119-128`. The guard allows `dest == repo`, and the only check before `shutil.rmtree` is that `dest/FRAMEWORK.md` exists.
- **What the review saw:** on a scratch repository with `src/app.py`, a root `FRAMEWORK.md`, and a `.git` folder, the command printed "Copied framework 3.2.4", and `src/app.py` and `.git` were gone.
- **Fix:** refuse when the destination is the repository root. `--replace` deletes only a folder that holds a `VERSION.json` from an earlier copy and no `.git`.
- **Test:** `--dest .` and `--dest ./` are refused and the scratch repository is untouched; `--replace` still works on a real earlier copy.
- **Side effect:** a copy made before `VERSION.json` existed (before v3.0.0) must be deleted by hand before replacing it. The error message says so.

### F-004 — The benchmark scorer can credit one finding for several planted flaws

- **Severity:** LOW · **Confidence:** CONFIRMED
- **Location:** `benchmarks/score.py:125-135`; `benchmarks/score.py:94-113`.
- **What the review saw:** one finding located `notes_api/main.py:1-200; notes_api/db.py:1-60; notes_api/auth.py:1-60` scored `py-notes-api` at 10 of 11 flaws, precision 1.0. Of the 18 recorded runs, one is affected: in the `skipped-3.1.4` baseline, F-005 is credited for JFL-F02 and JFL-F11, though F-003 describes JFL-F11. Its recall is unchanged.
- **Fix:** each finding is credited for at most one flaw. Assign best fit first; a flaw whose best finding is already taken goes to the next-best unused finding, or is missed if there is none.
- **Test:** the whole-file finding scores 1 flaw. A second test rescores every recorded run.
- **Check before committing:** rescore all 18 runs. The only expected change is JFL-F11 in the `skipped-3.1.4` baseline moving to F-003, with recall unchanged. If any published number changes, stop and report it before continuing.
- **Records:** D-063 (to be added), updating the crediting rule in [D-050](DECISIONS.md#d-050).

### F-005 — Finding text can forge sections of the rendered report

- **Severity:** LOW · **Confidence:** CONFIRMED
- **Location:** `framework/tools/ledger.py:331-345`. The findings table uses `md_escape`; the detail lines (`### id: title` and `- **key**: value`) do not.
- **What the review saw:** a ledger that validates, with a finding title containing a forged `## 1. Decision (verified)` heading claiming `LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE` and another field containing a forged `## 9. Limitations`, rendered both headings in the report.
- **Fix:** escape every finding field in the detail section the same way (line breaks become spaces).
- **Test:** that ledger renders without a second `## 1. Decision` heading.

### F-006 — INTEL guidance still forbids lookups, and the mode legend omits L

- **Severity:** INFO · **Confidence:** CONFIRMED
- **Location:** `framework/catalog/controls.json:419-420` (INTEL category); `framework/tools/catalog.py:103` (legend).
- **What the review saw:** the INTEL category's `agent_method` says "do not query an external assessment service" and its `required_evidence` says "otherwise BLOCKED". `catalog.py` and `ledger.py next` print this after INTEL-01 and INTEL-05, whose own methods allow a Tier 2 advisory lookup ([D-015](DECISIONS.md#d-015), [D-039](DECISIONS.md#d-039), SCANNERS.md). The compact legend lists modes C, T, R, E, and H but not L, while INTEL-01 shows `(E or L)`.
- **Fix:** the INTEL category text allows the Tier 2 advisory lookups in SCANNERS.md and a triaged lookup as evidence. The SURFACE category stays as it is (no scanners apply). The legend gains "L local tool (Tier 2)". Rebuild `CONTROLS.md` with `build.py`. Wording only: no control's meaning, modes, or ID changes.
- **Test:** `build.py --check` passes, and the catalog consistency tests pass.

## 4. Order of work

1. Record the owner's F-001 choice. Create a topic branch from `main`.
2. Fix F-003, then F-001 and F-002 (all in `install.py`), each with its test.
3. Fix F-005 and F-006, then run `python3 framework/tools/build.py` to regenerate `CONTROLS.md`.
4. Fix F-004. Rescore all 18 recorded runs and compare with the published results; stop and report if any number changes.
5. Add D-062 and D-063 to DECISIONS.md. Update the kit README and INSTRUCTIONS.md (F-001, F-002).
6. Add CHANGELOG `[Unreleased]` entries: Fixed F-001, F-003, F-004, F-005; Changed F-002, F-006. Classify as PATCH under VERSIONING.md. Update STATUS.md.
7. Before each commit, run `python3 -m unittest discover -s tests` and `python3 framework/tools/build.py --check`; both must pass.
8. Draft documentation text through the worker, as the owner's CLAUDE.md requires, and check it before applying.
9. Stop at local commits for the owner's review.
10. When the owner approves, release 3.2.5 as a separate step: version stamps, CHANGELOG section, fast-forward `main`, and an annotated tag (VERSIONING.md section 5).
11. Push only with the owner's approval. The "Main" ruleset blocks pushes to `main`, so it is switched off for the push and back on afterwards.

## 5. Checklist

- [ ] Owner chooses the F-001 approach (A recommended)
- [ ] F-003: refuse `dest == repo`; `--replace` needs `VERSION.json` and no `.git`; test
- [ ] F-001: kit overrides the four safety settings and reports them; warns about broad allow rules; test
- [ ] F-002: untrusted-repository note in the kit README and INSTRUCTIONS.md; `install.py` lists repository allow rules, hooks, and MCP servers; test
- [ ] F-005: escape finding fields in the report's detail section; test
- [ ] F-006: INTEL category text and legend; rebuild `CONTROLS.md`
- [ ] F-004: one flaw per finding; tests; 18 runs rescored with no published number changed
- [ ] D-062 and D-063 recorded
- [ ] CHANGELOG and STATUS.md updated
- [ ] Tests and `build.py --check` pass
- [ ] Local commits reviewed by the owner
- [ ] Release 3.2.5 tagged (owner approval)
- [ ] Pushed with the ruleset switched off and on (owner approval)

## 6. Not covered by the review

- `benchmarks/fixtures/` (deliberately vulnerable sample apps) and `benchmarks/results/`.
- The untracked `unified-code-review/` copy of the repository.
- Whether the catalog and hunt-pack text is accurate.
- The review was done by the agent that maintains this repository, so it is not independent.
- `/sandbox` is not available over Remote Control, so that part of the interactive kit checks (STATUS item 2) still needs a local session.
