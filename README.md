# Unified agent-led code review

Start with [FRAMEWORK.md](FRAMEWORK.md). This package unifies Aikido and the other 12 researched platforms into **287 controls across 35 categories**, with no added third-party assessment products required.

- [Control catalog](CONTROLS.md) and [machine-readable controls](controls.json).
- [All 178 Aikido task mappings](AIKIDO-CROSSWALK.md).
- [Review request](REVIEW-REQUEST.md).
- [Codex instruction pointer](AGENTS.append.md) and [Claude Code instruction pointer](CLAUDE.append.md).
- [Assessment template](assessment-template.json).
- [Source register](SOURCES.md) and earlier research in references/.

Copy the folder to an approved repository location such as docs/code-assurance/ and merge the short pointers into existing project instructions. Do not replace existing instruction files. Nothing has been installed or activated in your application repositories.

Use the installed Python standard library, if available, to validate a result ledger:

```text
python docs/code-assurance/validate_results.py PATH_TO_ASSESSMENT_RESULTS.json
```

The validator checks record structure, required evidence fields, and unsupported completion claims. It does not scan application code, establish evidence truth, or enforce agent behavior. A valid blank template remains an incomplete assessment.

Agent-led review can reproduce many review objectives. It cannot fully reproduce proprietary engines, current intelligence feeds, provider validation, remote monitoring, or runtime protection. Those limits are explicit. No repository was assessed during creation of the framework.

## Project documentation

Project-management documents for this framework repository are in [docs/](docs/). Start with [STATUS.md](docs/STATUS.md), [INSTRUCTIONS.md](docs/INSTRUCTIONS.md), and [CHANGELOG.md](docs/CHANGELOG.md). The [project update brief](docs/PROJECT-UPDATE-BRIEF.md) holds the current review and roadmap. Do not copy docs/ into target repositories.

## License

Copyright (C) 2026 John Janney

This framework is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, version 3 (AGPL-3.0-only). It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [LICENSE](LICENSE) for the full terms.
