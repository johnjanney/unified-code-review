# Instructions
Last updated: 2026-12-08 · Framework version: 2.0.0 (tag pending)

## 1. What this is and isn't

This framework guides an AI coding agent (such as Claude Code or Codex) through a systematic, evidence-based local security and quality review of a software repository. 

**What it is:** A structured procedure, control catalog, and ledger schema designed to enforce rigor, require explicit evidence for every passing control, and prevent AI reviewers from rubber-stamping insecure code.

**What it is not:** A vulnerability scanner, an automated CI plugin, a vendor-equivalent static analysis tool, or a guarantee that a repository is free of security flaws. Passing a control means the available evidence satisfies that specific requirement under the stated scope; it is never a certification of absolute security.

---

## 2. Prerequisites by platform

To run a review, your machine needs a standard command-line environment, Python 3, and `git`.

### macOS
- **Prerequisites installation:** Run the following command in Terminal to install the Xcode Command Line Tools (which provides `git` and `python3`):
  ```bash
  xcode-select --install
  ```
- **Verification:**
  ```bash
  python3 --version
  git --version
  ```

### WSL (Windows Subsystem for Linux)
- **Requirements:** Ubuntu or Debian via WSL 2.
- **Prerequisites installation:** Ensure python3 and git are installed:
  ```bash
  sudo apt update && sudo apt install -y python3 git
  ```
- **Important Performance & Compatibility Rule:** Always run your repository checkouts, shell commands, and reviews inside the native Linux filesystem (`~/projects/...`), **never** across the Windows mount point (`/mnt/c/...`). Operating across `/mnt/c` causes severe performance degradation and permission anomalies.
- **Verification:**
  ```bash
  python3 --version
  git --version
  ```

### AI Agent
- An active installation of an agent with file-system read/write and shell execution capabilities, such as Claude Code or OpenAI Codex.

---

## 3. Installation

The framework files must be copied into your target repository so that your coding agent can read them alongside your source code.

### Files to Install
Copy the following files into your target repository. Do **not** copy the framework's own `docs/` folder (which contains project-management documentation for the framework repository itself; see [DECISIONS.md](DECISIONS.md#d-010)):
- `README.md`
- `FRAMEWORK.md`
- `CONTROLS.md`
- `controls.json`
- `assessment-template.json`
- `validate_results.py`
- `REVIEW-REQUEST.md`
- `AGENTS.append.md`
- `CLAUDE.append.md`
- *(Optional background references: `AIKIDO-CROSSWALK.md`, `SOURCES.md`, `references/`)*

### Installation Procedure (Current Model)
Assuming you have a local clone of the framework at `~/tools/unified-code-review`, run these commands from the root of your target repository:

```bash
# 1. Create the destination folder
mkdir -p docs/code-assurance

# 2. Copy the framework files
cp ~/tools/unified-code-review/README.md docs/code-assurance/
cp ~/tools/unified-code-review/FRAMEWORK.md docs/code-assurance/
cp ~/tools/unified-code-review/CONTROLS.md docs/code-assurance/
cp ~/tools/unified-code-review/controls.json docs/code-assurance/
cp ~/tools/unified-code-review/assessment-template.json docs/code-assurance/
cp ~/tools/unified-code-review/validate_results.py docs/code-assurance/
cp ~/tools/unified-code-review/REVIEW-REQUEST.md docs/code-assurance/
cp ~/tools/unified-code-review/AGENTS.append.md docs/code-assurance/
cp ~/tools/unified-code-review/CLAUDE.append.md docs/code-assurance/
```

### Merging Agent Instruction Pointers
Do **not** overwrite your target repository's existing agent instruction files (`AGENTS.md` or `CLAUDE.md`). Instead, append the pointer instructions so your agent discovers the framework during a session.

Inspect the append files first, then merge them:
```bash
# Inspect the append file
cat docs/code-assurance/AGENTS.append.md

# Append to your repository's AGENTS.md (create if missing)
cat docs/code-assurance/AGENTS.append.md >> AGENTS.md
```
*(Repeat similarly for `CLAUDE.md` using `CLAUDE.append.md` if your repo uses Claude Code).*

> *Note: A central-clone referencing model to avoid copying files into every target repository is under consideration (Planned: Q-02).*

---

## 4. Optional enforcement kit

To prevent your coding agent from executing unapproved network calls, installing untrusted dependencies, or writing outside the review directory during a review, you can configure workspace permissions.

> **Planned (R-10):** ready-made permission profiles for Claude Code and Codex. None ships in v2.0.

Until then, use your agent's own controls by hand:
- **Claude Code:** keep permission prompts on and deny any package install (`npm`/`pip`/`brew install`…), network command (`curl`, `wget`), web fetch, or `git push` during a review. You can add deny rules to the target repo's `.claude/settings.json`; check the current Claude Code permissions documentation for syntax.
- **Codex:** run in a read-only or workspace-write sandbox with network access disabled; check the current Codex documentation for flags.

---

## 5. Choose a review profile

The framework currently supports four review profiles (defined in `FRAMEWORK.md`). Select the profile that matches your review scenario:

1. **Baseline** (`baseline`)
   - **Use when:** Reviewing a whole repository for the first time, or re-establishing a full picture.
   - **Scope (FRAMEWORK.md):** All applicable local controls in the full repository; external-evidence and human controls inventoried and left visibly unresolved. Work in file or service batches with a saved ledger.
2. **Change** (`change`)
   - **Use when:** Reviewing a diff, pull request, or feature branch.
   - **Scope:** The diff, new files, callers, tests, shared helpers, configuration, and affected security boundaries. Reuse old evidence only after verifying its commit/file identity; unchanged files don't automatically prove unchanged behavior.
3. **Release** (`release`)
   - **Use when:** Deciding whether a specific build can ship.
   - **Scope:** A baseline, or a justified current baseline plus a change review; verify the selected artifact and critical workflows. Local review can be complete while release assurance is still incomplete.
4. **Incident / High-Risk** (`incident`)
   - **Use when:** Responding to an incident or reviewing a high-risk change.
   - **Scope:** Reassess affected credentials, access policies, dependencies, parsers, payment logic, migrations, and agent tool permissions. Don't rotate credentials or change external systems without existing authorization.

*(Planned: A streamlined "vibe" triage profile optimized for fast AI-written app evaluation — R-04).*

---

## 6. Run a review

1. **Create the output directory:**
   ```bash
   OUT="review-output/$(date +%Y-%m-%d)-baseline"   # use your profile name
   mkdir -p "$OUT"
   ```
2. **Initialize the ledger:**
   Copy the assessment template into your output folder as your active ledger:
   ```bash
   cp docs/code-assurance/assessment-template.json "$OUT/assessment-results.json"
   ```
3. **Configure the ledger scope:**
   Open `assessment-results.json` and fill out the `scope` block: `repository`, `commit` (`git rev-parse HEAD`), `assessed_version`, `working_tree_fingerprint` (section 12), `profile`, `started_at`, and `available_execution`. The agent fills `files_reviewed`, `exclusions`, and `finished_at`. Every PASS result must set `reviewed_version` equal to `scope.assessed_version` (using the commit hash for both is simplest).
   > *Note under v2.0:* The validator requires every catalog ID (all 287 controls) to be present in the ledger rows. For controls outside your immediate profile or scope, record their status as `NOT_TESTED` with an explicit reason.
4. **Start your AI Agent:**
   Open your terminal in the target repository root and start your coding agent (e.g., `claude`).
5. **Issue the review request:**
   Provide the agent with the contents of `docs/code-assurance/REVIEW-REQUEST.md`, adjusting parameters for your chosen profile.
6. **Context Management Tip:**
   Instruct your agent to read `docs/code-assurance/CONTROLS.md` instead of loading the entire `controls.json` file (~416 KB, ~100k tokens) into working memory. Have the agent process controls in category batches.
7. **Batching and Resuming:**
   Instruct the agent to save the ledger JSON file after each category batch. If context is lost or the session terminates, you can resume by instructing the agent to load the existing ledger and continue testing remaining `NOT_TESTED` controls.

---

## 7. Safe execution protocol for untrusted repositories

When reviewing code written by third parties or generated by AI tools, running the code or its build scripts can compromise your host environment. Follow these safety rules (Recommended practice: R-11):

1. **Never run install or lifecycle scripts blindly:** Package managers like `npm`, `pip`, or `cargo` execute arbitrary code during installation (via `postinstall` hooks). Inspect `package.json`, `setup.py`, or `Makefile` before running any install commands.
2. **Scrub your environment:** Run test suites or build commands in a cleaned environment so your local API keys, AWS credentials, and SSH keys do not leak into untrusted repository code:
   ```bash
   env -i HOME="$HOME" PATH="$PATH" LANG=C.UTF-8 <test-command>
   ```
3. **Use isolation:** Prefer running tests inside an isolated context if available (such as a disposable WSL container or a separate unprivileged OS user).
4. **Never use production secrets:** Ensure tests never point at production databases, live API endpoints, or real production `.env` secrets.
5. **Record execution facility:** Document the isolation method used within the ledger's evidence block.

---

## 8. Validate results

After the review session completes, validate your ledger to ensure it complies with the schema and rules.

Run the validator script:
```bash
python3 docs/code-assurance/validate_results.py review-output/<your-review-folder>/assessment-results.json
```

### Exit Codes
- **`0`** — Ledger structure is valid.
- **`1`** — Validation errors found (missing evidence, malformed fields, incomplete review claims).
- **`2`** — File unreadable, missing, or invalid JSON syntax.

> *Known Issue (V1):* Supplying a top-level JSON array instead of a JSON object will cause a Python traceback and exit code 1 rather than a clean formatted error message. The validator also does not yet check decision values or the contents of `findings` (V3, V4).

### What the Validator Checks
The validator checks **structural correctness only**, never truth. It verifies that required fields are present, IDs match the catalog, and decisions are logically consistent with result states.

### Common Validation Errors
- *"result IDs do not match catalog"* — Your ledger is missing controls or contains unknown IDs. All 287 must be present.
- *"PASS needs recorded version and scope commit"* — A PASS result lacks `reviewed_version`, or `scope.commit` / `scope.assessed_version` is empty.
- *"evidence version differs from assessed version"* — `reviewed_version` doesn't equal `scope.assessed_version`.
- *"missing evidence kind X"* — A PASS control lacks the evidence kind required by one of its modes.
- *"result requires a reason"* — A `FAIL`, `NOT_APPLICABLE`, or `BLOCKED` result has no `reason`.
- *"Local decision claims completion with unresolved local work or findings"* — You marked the review complete while required controls remain un-tested or open findings exist.

*(Note on finding statuses: The validator recognizes `FIXED` and `DISPROVED` as resolved states; any other active status counts as unresolved).*

---

## 9. Read the results

Review the generated report and ledger outputs to understand your security posture:

- **Decision Values:**
  - `LOCAL_REVIEW_INCOMPLETE` — At least one applicable local control lacks required evidence, is blocked, or failed. Expect this result on most v2.0 reviews, because every applicable control (including P2 quality controls) must PASS or be justified NOT_APPLICABLE.
  - `LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE` — All applicable local controls passed or have justified NOT_APPLICABLE results, and no unresolved material finding remains.
  - `EXTERNAL_EVIDENCE_INCOMPLETE` / `EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE` — Whether controls that need user-supplied external evidence (mode E) are resolved. Reported separately from the local decision.
- **Control statuses:** PASS, FAIL, NOT_APPLICABLE, NOT_TESTED, BLOCKED.
- **Findings:** FRAMEWORK.md requires confirmed and suspected findings to be kept separate, with location, input path, preconditions, expected/actual behavior, impact, confidence, evidence, proposed fix, and retest. v2.0 defines no finding schema or severity scale; the validator only treats finding status `FIXED` or `DISPROVED` as resolved. (A structured finding model is planned: R-07, Q-07.)
- **"Complete within scope" does not mean secure:** A favorable review decision means no tested controls failed under the reviewed scope. It is not an assertion that vulnerabilities do not exist.
- **No Aggregate Score:** The framework deliberately avoids scoring (e.g., "85/100") because a single critical unmitigated vulnerability can compromise an application regardless of its aggregate metric.

---

## 10. Fix and retest

1. **Prioritize Findings:** Start with confirmed findings on P0 controls, then other confirmed findings by assessed impact (v2.0 has no formal severity scale; see Q-07).
2. **Implement Fixes:** Apply code corrections in your source repository.
3. **Require Regression Tests:** Write unit or integration tests demonstrating that the vulnerability is closed.
4. **Retest Controls:** Re-run the specific controls associated with the findings, update the ledger status from open to `FIXED`, and record the new evidence.

---

## 11. Optional independent verification

To guard against agent confirmation bias (where an agent is reluctant to fail its own code or misinterprets evidence), you can run an independent verification session:
- Start a separate Codex or Claude Code session on the same repository and saved findings.
- Ask it to challenge each finding and PASS result by inspecting the code and evidence itself. Model agreement is not proof.
- *(Planned: a dedicated verifier subagent definition, R-10.)*

---

## 12. Working-tree fingerprint recipe

To tie your review ledger to an exact, uncompromised repository state, compute your working-tree fingerprint before finalizing the review.

### Linux / WSL
```bash
{ git rev-parse HEAD; git status --porcelain=v1; git diff HEAD; } | sha256sum
```

### macOS
```bash
{ git rev-parse HEAD; git status --porcelain=v1; git diff HEAD; } | shasum -a 256
```
Record the resulting hash string in your ledger's `working_tree_fingerprint` field.

---

## 13. Troubleshooting

- **CRLF Line Ending Noisy Diffs:**
  If text files display line-ending warnings or git diffs are noisy across platforms, normalize line endings:
  - On Linux/WSL: `sed -i 's/\r$//' <file>`
  - On macOS: `sed -i '' 's/\r$//' <file>`
  *(Permanent normalization occurs once `.gitattributes` is adopted).*
- **Python 3 Missing:**
  Ensure Python 3 is installed (`python3 --version`). If unavailable, install via Xcode Command Line Tools (macOS) or `apt` (WSL).
- **Agent Tries to Install Packages:**
  If your reviewing agent attempts to run `npm install` or `pip install`, deny the tool execution immediately and restate the safe execution policy.
- **Context Exhaustion:**
  If your agent runs out of context window while processing controls, switch to category-by-category batching and instruct the agent to append results directly to the ledger file after each batch.

---

## 14. Updating the framework

1. Obtain the latest tagged release of the unified code review framework.
2. Review the `CHANGELOG.md` in the update package for any **BREAKING** changes or ledger schema updates.
3. Copy the updated framework files over your existing installation in `docs/code-assurance/`.
4. Verify that your existing ledgers validate successfully against the updated tools:
   ```bash
   python3 docs/code-assurance/validate_results.py review-output/.../assessment-results.json
   ```
   *(Note: A ledger records its version in `framework_version`, but the v2.0 validator does not compare it with the installed catalog. Validate old ledgers with the framework version that produced them.)*

---
*Rule: before each release, every command in this file must be run on WSL/Linux, and on macOS when possible. Tested platforms are recorded in [STATUS.md](STATUS.md). As of 2026-12-08 these instructions have not yet been verified end to end on either platform.*
