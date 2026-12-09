# Project Brief
Last updated: 2026-12-08 · Framework version: 2.0.0 (tag pending)

## Purpose of this document
This document preserves the original intent and requirements that the framework was built from, so later changes can be checked against them.

## Original brief (v2.0)
Not established by available evidence. The prompt or brief that produced framework v2.0 (created 2026-11-18) is not present in the repository as of commit d468486. The owner has been asked to supply it — see [Q-11](OPENQUESTIONS.md#q-11). When supplied, paste it here verbatim with its date and source; do not edit it afterward.

## Owner goal statement (2026-12-08)
> The repo is a code review framework that guides AI to perform a comprehensive code review to identify security vulnerabilities and other issues, plus quality-assurance checks. The goal is to run these checks on a MacBook or a PC with WSL without needing third-party code-review service subscriptions. The main focus is helping AI identify security vulnerabilities and other security issues in AI-developed code ("vibe code"); that is the priority and main concern. Quality-assurance checks are included. The owner is open to adding other checks, such as code performance.

*Note: This goal statement is recorded faithfully from the owner's request during the Claude Code session of 2026-12-08 and serves as the working brief until the original is supplied ([A-010](ASSUMPTIONS.md#a-010)).*

## Requirements derived from the brief

| ID | Requirement | Source | Priority |
| --- | --- | --- | --- |
| PB-01 | Prioritize identifying security vulnerabilities and security issues in AI-developed ("vibe") code | Owner goal statement 2026-12-08 | Primary |
| PB-02 | Run locally on a MacBook (macOS) or a PC with WSL | Owner goal statement 2026-12-08 | Required |
| PB-03 | No dependency on paid third-party code-review service subscriptions | Owner goal statement 2026-12-08 | Required |
| PB-04 | Include quality-assurance checks | Owner goal statement 2026-12-08 | Secondary |
| PB-05 | Remain open to additional check types, e.g. code performance | Owner goal statement 2026-12-08 | Optional |
| PB-06 | Guide an AI agent to perform a comprehensive review (the framework instructs the agent; it is not itself a scanner) | Owner goal statement 2026-12-08 | Required |

## Project management requirements (2026-12-08)
To establish proper project governance and documentation, the owner requested the creation of nine core project documents within the `docs/` directory. Each document has a specific purpose:

| ID | Document | Purpose |
| --- | --- | --- |
| PM-01 | [CHANGELOG.md](CHANGELOG.md) | Record a readable history of notable changes organized by release using Keep a Changelog conventions. |
| PM-02 | [VERSIONING.md](VERSIONING.md) | Define how versions are numbered using SemVer 2.0.0, what constitutes a breaking change, and how releases are tagged. |
| PM-03 | [DECISIONS.md](DECISIONS.md) | Maintain an append-only log of significant design and policy decisions made for the framework with their reasoning. |
| PM-04 | [OPENQUESTIONS.md](OPENQUESTIONS.md) | Track pending questions that gate feature work and record owner decisions. |
| PM-05 | [INSTRUCTIONS.md](INSTRUCTIONS.md) | Provide a clear, step-by-step user guide for running reviews on macOS and WSL/Linux. |
| PM-06 | [PROJECTBRIEF.md](PROJECTBRIEF.md) | Preserve the original intent, goal statements, and derived requirements of the framework. |
| PM-07 | [ARCHITECTURE.md](ARCHITECTURE.md) | Explain framework components, structure, data flow, boundaries, and change impact guidelines. |
| PM-08 | [ASSUMPTIONS.md](ASSUMPTIONS.md) | Record assumptions made by coding agents when specifications lacked explicit answers for owner confirmation. |
| PM-09 | [STATUS.md](STATUS.md) | Provide a one-page snapshot of the current project state, metrics, active work, and verification status. |

## Later amendments
None yet.
