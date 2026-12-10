# Unified agent-led code review

A framework that guides an AI coding agent (Claude Code or Codex) through a security and quality review of a repository, on your own machine, with no review-service subscription. It unifies Aikido and 12 other researched platforms into **305 controls across 36 categories**. A light review, the default, records the defects found and the controls they fail; a vibe-code triage profile and the full-catalog profiles give an auditable control-by-control record.

## Layout

- [framework/](framework/) is the only folder a review uses: [FRAMEWORK.md](framework/FRAMEWORK.md) (start here), the [review request](framework/REVIEW-REQUEST.md), the [control catalog](framework/CONTROLS.md) and its [machine-readable source](framework/catalog/controls.json), [profiles](framework/catalog/profiles.json), [hunt packs](framework/hunt-packs/), [templates](framework/templates/), [tools](framework/tools/), [format schemas](framework/schemas/), and the [agent integrations](framework/integrations/): the instruction pointer and the Claude Code and Codex kits.
- [reference/](reference/) holds the research the catalog came from: the [Aikido task mappings](reference/AIKIDO-CROSSWALK.md), the [source register](reference/SOURCES.md), and earlier research. It is never installed into target repositories.
- [tests/](tests/) is the standard-library test suite; [docs/](docs/) is project management for this repository.

## Install

One central copy per machine, at the same path on macOS and WSL, at a release tag:

```bash
git clone https://github.com/johnjanney/unified-code-review ~/tools/unified-code-review
git -C ~/tools/unified-code-review switch --detach vX.Y.Z
python3 ~/tools/unified-code-review/framework/tools/install.py pointer /path/to/your/repo
```

`pointer` adds a short block to the repository's AGENTS.md (and CLAUDE.md, if it has one) that tells the agent where the framework is. `install.py copy` puts a self-contained copy in the repository instead. Optional kits make the agent enforce most of the review rules (no package installs, no pre-approved network access, no writes outside the repository): `install.py kit claude /path/to/your/repo` for Claude Code (then `/ucr-review` for a light review, or `/ucr-review vibe wordpress js-ts`) or `install.py kit codex` (then `codex --profile ucr-review`). See [INSTRUCTIONS.md](docs/INSTRUCTIONS.md) for a full walkthrough.

The tools need only Python 3 (standard library). The validator checks a results ledger's structure, required evidence fields, and unsupported completion claims:

```bash
python3 ~/tools/unified-code-review/framework/tools/validate_results.py review-output/assessment-results.json
```

It does not scan application code or establish evidence truth. A valid blank ledger is an incomplete assessment.

Agent-led review can reproduce many review objectives. It cannot fully reproduce proprietary engines, current intelligence feeds, provider validation, remote monitoring, or runtime protection. Those limits are explicit.

## Project documentation

Project-management documents for this framework repository are in [docs/](docs/). Start with [STATUS.md](docs/STATUS.md), [INSTRUCTIONS.md](docs/INSTRUCTIONS.md), and [CHANGELOG.md](docs/CHANGELOG.md). The [project update brief](docs/PROJECT-UPDATE-BRIEF.md) holds the current review and roadmap. Do not copy docs/ into target repositories.

## License

Copyright (C) 2026 John Janney

This framework is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, version 3 (AGPL-3.0-only). It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [LICENSE](LICENSE) for the full terms.
