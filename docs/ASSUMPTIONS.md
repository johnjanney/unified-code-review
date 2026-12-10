# Assumptions
Last updated: 2026-12-10 · Framework version: 3.2.4

This file records every place where the coding agent proceeded on an assumption because the specification didn't answer the question. That way the owner can confirm or overturn each one. The agent adds an entry *at the moment* it makes an assumption, not afterward.

## Entry template

```markdown
## A-001 — <assumption>
- Date: YYYY-MM-DD · Made by: <agent/session> · Status: Unconfirmed | Confirmed | Invalidated
- Gap: <what the spec didn't say>
- Assumption: <what was assumed>
- Basis: <evidence that made it reasonable>
- Impact if wrong: <what would need to change>
- Resolve via: Q-0xx · Resolution: <date, outcome, linked D-xxx>
```

## Log

<a id="a-001"></a>
## A-001 — Solo user workflow
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: The framework instructions do not state whether reviews are performed by individual developers, teams, or automated CI systems.
- Assumption: The primary users are solo developers or small teams reviewing their own or AI-generated code. There's no team workflow, CI integration, or multi-reviewer sign-off.
- Basis: Owner's goal statement in [PROJECT-UPDATE-BRIEF.md](PROJECT-UPDATE-BRIEF.md) mentions a MacBook or PC with WSL and no subscriptions, implying local individual execution.
- Impact if wrong: Multi-user features, concurrency controls, and CI integrations would need to be designed.
- Resolve via: Owner confirmation · Resolution: _Pending_

<a id="a-002"></a>
## A-002 — Supported agent runtimes
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: The repository includes append files for both Claude Code and generic agents, but does not explicitly define which AI tools are formally supported.
- Assumption: The supported agents are Claude Code and Codex, and both stay in scope (refer to [OPENQUESTIONS.md](OPENQUESTIONS.md#q-12)).
- Basis: Existence of `CLAUDE.append.md`, `AGENTS.append.md`, and crosswalk references in the repository.
- Impact if wrong: Documentation and integration kits might target tools that are not actively maintained or tested.
- Resolve via: [Q-12](OPENQUESTIONS.md#q-12) · Resolution: _Pending_

<a id="a-003"></a>
## A-003 — Third-party tools versus third-party subscriptions
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Confirmed
- Gap: FRAMEWORK.md forbids third-party assessment products, but it is ambiguous whether local free/open-source scanner tools are permitted.
- Assumption: "No third-party subscription" is the real constraint. The stricter "no third-party tools" in v2.0 was a design choice and can be revisited (refer to [Q-01](OPENQUESTIONS.md#q-01)).
- Basis: Owner said "without needing to use third-party code-review service subscriptions" while FRAMEWORK.md says do not install or invoke additional assessment products.
- Impact if wrong: Tooling recommendations might violate core framework policies.
- Resolve via: [Q-01](OPENQUESTIONS.md#q-01) · Resolution: 2026-12-08 — confirmed by the Q-01 answer; see [D-015](DECISIONS.md#d-015).

<a id="a-004"></a>
## A-004 — Operating system scope
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: Shell snippets and instructions do not specify whether Windows native shell environments are supported without WSL.
- Assumption: Supported platforms are macOS and Linux/WSL; Windows without WSL is out of scope (refer to [Q-08](OPENQUESTIONS.md#q-08)).
- Basis: Mention of WSL and MacBook in the owner's goal statement and reliance on POSIX shell utilities.
- Impact if wrong: Windows users without WSL would encounter path, line-ending, and shell-script execution failures.
- Resolve via: [Q-08](OPENQUESTIONS.md#q-08) · Resolution: _Pending_

<a id="a-005"></a>
## A-005 — Target application stacks
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Invalidated
- Gap: The catalog is broad but does not prioritize specific web or backend frameworks commonly produced by vibe-coding tools.
- Assumption: Most reviewed repositories are web apps or APIs in JS/TS or Python, often with Supabase or Firebase back ends. This guided the priority of hunt packs and the vibe profile.
- Basis: The catalog explicitly names Supabase (DATA, SURFACE-07) and the Aikido research targets vibe-coded apps / Lovable.
- Impact if wrong: Hunt packs and vibe profiles might focus on the wrong stacks.
- Resolve via: [Q-04](OPENQUESTIONS.md#q-04) · Resolution: 2026-12-08 — invalidated. A survey of the owner's local projects found mostly WordPress/WooCommerce PHP plugins, plus Shopify apps, a Tauri app, and Python projects; none use Next.js, Supabase, Firebase, FastAPI, or Django. See [D-018](DECISIONS.md#d-018).

<a id="a-006"></a>
## A-006 — Line ending significance and Windows origins
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: Repository files use CRLF line endings and previously contained `Zone.Identifier` alternate data streams.
- Assumption: The CRLF line endings and Zone.Identifier files mean the v2.0 files were generated or downloaded on Windows. Line endings carry no meaning.
- Basis: `file` reports CRLF line terminators on all text files and commit `2cb524e` contained `*:Zone.Identifier` files.
- Impact if wrong: Normalizing line endings could disrupt custom local build pipelines.
- Resolve via: None needed · Resolution: _Pending_

<a id="a-007"></a>
## A-007 — Package validation artifact status
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: `package-validation.json` claims checks passed, but no script or test in the repo reads or generates it.
- Assumption: `package-validation.json` records how the v2.0 package was produced. It isn't a contract other tools depend on, so replacing it with a generated stats file is safe.
- Basis: `package-validation.json` contains static counts and no code reads it.
- Impact if wrong: Removing or replacing the file might break an undocumented verification process.
- Resolve via: Owner confirmation · Resolution: _Pending_

<a id="a-008"></a>
## A-008 — Restructure impact on release history
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: The proposed directory restructure moves files into a `framework/` subdirectory, breaking paths for anyone copying the root folder.
- Assumption: No v1.x tags or users depend on the current file paths, so the v3.0.0 restructure has no external migration burden beyond the owner's own repos.
- Basis: No git tags exist and git history has only two commits (`d468486` and its parent).
- Impact if wrong: Adopters relying on root-level paths would have broken setups after upgrading.
- Resolve via: [Q-02](OPENQUESTIONS.md#q-02) · Resolution: _Pending_

<a id="a-009"></a>
## A-009 — Documentation language and style
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: Project instructions do not specify formatting or tone guidelines for project management documentation.
- Assumption: Project documents are written in English, GitHub-flavored Markdown, for a single maintainer audience.
- Basis: Owner's requests and structural consistency with existing markdown files.
- Impact if wrong: Documentation style would be inconsistent with project expectations.
- Resolve via: Owner confirmation · Resolution: _Pending_

<a id="a-010"></a>
## A-010 — Substitute project brief validity
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), framework review session · Status: Unconfirmed
- Gap: The original prompt or brief that produced v2.0 is missing from the repository.
- Assumption: The owner's goal statement of 2026-12-08 (recorded in [PROJECTBRIEF.md](PROJECTBRIEF.md)) is an accurate substitute for the missing original v2.0 brief until the original is supplied.
- Basis: Provided directly in the review brief and confirmed by project context.
- Impact if wrong: Framework evolution might drift from the true initial intent.
- Resolve via: [Q-11](OPENQUESTIONS.md#q-11) · Resolution: _Pending_

<a id="a-011"></a>
## A-011 — The surveyed projects represent everything the owner builds
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), Q-04 walkthrough · Status: Unconfirmed
- Gap: The owner's stacks were inferred from a scan of manifests and plugin headers in the projects folder on the WSL machine only.
- Assumption: Projects on the owner's Mac, or planned future projects, use the same stacks.
- Basis: The scan covered every project folder on the WSL machine (2026-12-08).
- Impact if wrong: The hunt-pack order in [D-018](DECISIONS.md#d-018) might need adjusting.
- Resolve via: Owner confirmation · Resolution: _Pending_

<a id="a-012"></a>
## A-012 — Python 3.8 or later is enough for the tools and tests
- Date: 2026-12-08 · Made by: Claude Code (Opus 5.5), v2.0.1 work · Status: Confirmed
- Gap: No minimum Python version is specified.
- Assumption: The validator and tests need only Python 3.8+ standard library features. They avoid newer syntax such as `match` statements and `X | Y` type unions.
- Basis: The code was written for that range, and the tests pass on Python 3.10.12 (WSL). The python3 that macOS Command Line Tools provide is in that range.
- Impact if wrong: Users on older Pythons would get syntax errors. The fix is to state the minimum in INSTRUCTIONS.md or adjust the code.
- Resolve via: Run the test suite on the oldest Python in use (e.g. macOS's system python3) · Resolution: 2026-12-10 — confirmed: all 174 tests pass on Python 3.8.20 (Docker `python:3.8-slim` with git added; without git, 12 tests that replay fixture history fail). `.github/workflows/tests.yml` runs the suite on 3.8 and the newest 3.x. INSTRUCTIONS.md now states 3.8 or later. macOS's system python3 (3.9) is in range; running the suite on a Mac stays part of [A-014](#a-014)'s check.

<a id="a-013"></a>
## A-013 — Ledgers with invented decision values are not well-formed
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v2.1.0 work · Status: Unconfirmed
- Gap: VERSIONING.md allows stricter validation in a MINOR release only if no "previously valid well-formed ledger" is rejected, but doesn't define "well-formed".
- Assumption: A ledger is well-formed only if it uses the decision values FRAMEWORK.md defines and a valid `framework_version`. So the V3 decision-value check, which rejects other values, is MINOR.
- Basis: FRAMEWORK.md has always listed the decision values. Tests show the v2.0.1 template and a completed v2.0.1-style ledger still validate. In a fuzz run of about 10,000 mutated ledgers, every ledger that v2.0.1 accepted and 2.1.0 rejects had an invented decision value or an invalid or future `framework_version`.
- Impact if wrong: Someone's existing ledger with a custom decision value would stop validating in a MINOR release; v2.1.0 would have needed to be v3.0.0.
- Resolve via: Owner confirmation · Resolution: _Pending_

<a id="a-014"></a>
## A-014 — Hunt-pack commands work with macOS grep and zsh
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v2.1.0 work · Status: Unconfirmed
- Gap: The hunt packs must work on macOS and WSL, but they were run only on WSL (GNU grep 3.7, bash).
- Assumption: The commands behave the same with macOS's BSD grep and in zsh.
- Basis: Patterns use only POSIX extended regular expressions; a test rejects GNU-only escapes (`\s`, `\w`, `\b`, `\d` and similar) and `grep -P`. Options used (`-r -n -E -l -L -o -h -i -q -I`, `--include`, `--exclude-dir`) exist in both greps. The `hunt` helper is a shell function, which bash and zsh treat the same way.
- Impact if wrong: Some searches would fail or miss hits on macOS.
- Resolve via: Run each hunt pack on a Mac · Resolution: _Pending_

<a id="a-015"></a>
## A-015 — The v2.1.1 hunt commands work with macOS tools and zsh
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v2.1.1 work · Status: Unconfirmed
- Gap: The fixed JS-18 and WP-19 commands use `xargs -0`, `dirname`, `sed -E` with `\1`, and process substitution `<( )`, and were run only on WSL (GNU tools, bash).
- Assumption: macOS's BSD `xargs`, `sed`, and `grep -f`, and zsh, behave the same for these commands.
- Basis: `xargs -0`, `sed -E` back-references, and `grep -vxF -f` are in both GNU and BSD tools; bash and zsh both support `<( )`. Same basis as [A-014](#a-014) for the patterns.
- Impact if wrong: JS-18 or WP-19 would fail or list wrong names on a Mac.
- Resolve via: Run both hunts on a Mac, with [A-014](#a-014) · Resolution: _Pending_

<a id="a-016"></a>
## A-016 — The v2.2.0 packs find real problems without real-code calibration
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v2.2.0 work · Status: Unconfirmed
- Gap: The owner allowed hunt testing on one repository only. It contains a Shopify app but no LLM calls, Rust, or Python.
- Assumption: Patterns written from the frameworks' documented APIs and tested on invented code catch the intended problems with tolerable false alarms in real LLM, Rust/Tauri, and Python code. SDK and config names (Tauri capabilities, LLM SDK methods, Shopify app library helpers) are as of 2026-12.
- Basis: Every pattern matches its example hit and misses its example non-hit (tests); multi-step hunts ran end to end on invented repositories; the Shopify pack ran read-only on the allowed repository and found its compliance webhooks, public routes, and cart-transform pricing with one false alarm, now documented.
- Impact if wrong: A pack misses a common real-world form of a problem, or produces so many leads that reviewers skip it.
- Resolve via: The first real review of each stack; fix patterns as PATCH releases ([D-031](DECISIONS.md#d-031)). macOS behavior as in [A-014](#a-014) and [A-015](#a-015) · Resolution: 2026-12-09, partly confirmed. The owner cleared two more repositories for read-only runs: a Tauri app and a WordPress plugin that calls LLM APIs. The LLM and Rust/Tauri packs found the right places, with four gaps, fixed in the next PATCH (LLM-02, LLM-04, LLM-05, RT-03; see the CHANGELOG). Searches also picked up earlier review output, so every pack now skips `review-output/`. The Python pack is still uncalibrated: no Python repository has been named.

<a id="a-017"></a>
## A-017 — The agent kits' settings work as documented
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v3.0.0 work · Status: Unconfirmed
- Gap: The kits were written from the Claude Code and Codex documentation and tested only as files (install, merge, frontmatter); neither agent was run with them.
- Assumption: Claude Code accepts the merged `settings.local.json` (permissions, `defaultMode`, sandbox keys) and the skill and agent frontmatter; Codex accepts the profile file and skill. Some Codex details (sandbox keys, profile files, skill locations) came from summaries of the documentation pages rather than verbatim text.
- Basis: Each key was checked against the current documentation pages on 2026-12-09.
- Impact if wrong: A setting is ignored (a weaker restriction than intended) or an agent rejects the file.
- Resolve via: Install each kit on WSL and macOS, then check Claude Code's `/permissions` and `/sandbox` and a Codex session with the profile · Resolution: 2026-12-09, partly confirmed. On WSL, headless runs of both agents loaded the kits and blocked the network. Two write limits were weaker than documented, and both are corrected in [D-049](DECISIONS.md#d-049). The interactive screens and macOS are still unchecked.

<a id="a-018"></a>
## A-018 — Selecting both performance options means "both together"
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v3.1.0 planning · Status: Confirmed
- Gap: For [Q-05](OPENQUESTIONS.md#q-05) the owner selected both "opt-in profile" and "checks only", which were offered as alternatives.
- Assumption: The owner wants the code-reading performance controls in the catalog for everyone, plus an opt-in add-on with the measured controls and the measurement procedure ([D-043](DECISIONS.md#d-043)).
- Impact if wrong: Either the catalog gains controls the owner didn't want in every full review, or the opt-in add-on is unwanted.
- Resolve via: Owner confirmation · Resolution: Confirmed by the owner on 2026-12-09.

<a id="a-019"></a>
## A-019 — Benchmark scores are indicative, not representative of real code
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), v3.1.0 benchmark · Status: Open
- Gap: The brief does not say how closely benchmark results must reflect reviews of real repositories.
- Assumption: Benchmark results are used to compare framework releases with each other, not as a claim about how much a review finds in real code. Reviewers know the fixtures are deliberately vulnerable (every file carries a banner), the fixtures are small, and one run per release is a sample of one; any of these can raise or lower recall and false alarms compared with real code.
- Impact if wrong: If the owner wants an absolute measure, the fixtures would need to be larger, unlabeled in the reviewed copy, and run several times per release.
- Resolve via: Owner review of the first results ([D-047](DECISIONS.md#d-047)) · Resolution: 2026-12-09, partly addressed. The owner chose larger fixtures and review copies without the banner ([D-048](DECISIONS.md#d-048)). Scores stay indicative: one run per fixture, invented code. The first baseline runs ([D-050](DECISIONS.md#d-050)) found every flaw without the framework, so recall on these fixtures does not compare releases or measure the framework. A fixture built around what a plain review was expected to skip ([D-051](DECISIONS.md#d-051)) gave the same result: both conditions found 11 of 11. So did a fixture too large to read in full ([D-052](DECISIONS.md#d-052)): 8 of 8 each. See [Q-16](OPENQUESTIONS.md#q-16).

<a id="a-020"></a>
## A-020 — Benchmark reviewers are not steered by this repository's AGENTS.md
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), baseline benchmark runs · Status: Unconfirmed
- Gap: Benchmark reviews run as subagents of a Claude Code session started in this repository, so each reviewer receives this repository's `AGENTS.md` (through `CLAUDE.md`), baseline runs included.
- Assumption: This does not change what a reviewer finds. The file names the framework and its maintenance rules; it describes neither the review method nor the fixtures, and it tells readers outside this repository to ignore it.
- Basis: The baseline reviewers' transcripts mention the file only in the loaded instructions. Neither read any path outside its review copy. Both wrote a helper script to the same file in the session's temporary folder, which their environment suggests for temporary files. Each overwrote it without reading it and ran it in the same command, 31 seconds apart, so neither saw the other's findings.
- Impact if wrong: Baseline runs would not be a clean "no framework" condition.
- Resolve via: Run a baseline from a session started outside this repository · Resolution: _Pending_

<a id="a-021"></a>
## A-021 — Changing the default profile is a MINOR change
- Date: 2026-12-09 · Made by: Claude Code (Opus 5.5), light review ([D-053](DECISIONS.md#d-053)) · Status: Confirmed
- Gap: VERSIONING.md section 3 does not say how to classify a change to the profile a review runs when none is named.
- Assumption: It is MINOR. The API in section 3 (control IDs, evidence and status meanings, ledger format, tool interfaces, installation paths, the completion gate) is unchanged, and earlier ledgers still validate. Users who named a profile see no change. Users who ran `/ucr-review` with no profile used to be asked for one, and now get a light review.
- Impact if wrong: If the owner considers the default part of the contract, this release should be 4.0.0.
- Resolve via: Owner confirmation · Resolution: Confirmed by the owner on 2026-12-09: keep 3.2.0.
