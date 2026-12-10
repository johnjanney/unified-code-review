# Codex kit

Installs with `python3 ~/tools/unified-code-review/framework/tools/install.py kit codex`:

- `~/.agents/skills/ucr-review/SKILL.md`: the review instructions (from
  [../REVIEW-SKILL.md](../REVIEW-SKILL.md)), available in every repository.
- `~/.codex/ucr-review.config.toml`: a profile with the workspace-write sandbox, network
  off, `/tmp` and `$TMPDIR` not writable, and approval on request
  ([ucr-review.config.toml](ucr-review.config.toml)).

Start a review from the repository root with `codex --profile ucr-review`, then ask for the
`ucr-review` skill with the profile and stacks, for example "use ucr-review: vibe python llm".
For the optional second opinion, start a separate session with the same profile and paste
[../VERIFIER-PROMPT.md](../VERIFIER-PROMPT.md) followed by the claim to check.

Limits: workspace-write lets Codex write anywhere in the repository; the skill tells it to
write only under `review-output/`, but that is an instruction, not a sandbox rule. Because
`/tmp` is not writable, a tool that needs a temporary folder uses `TMPDIR` (the skill sets
it to `review-output/tmp`) or falls back to the working directory; check `git status` after
a review for stray temporary files. `codex exec` (headless) runs with approval `never`
whatever the profile says. Checked on WSL with Codex 0.170.0 on 2026-12-09: no network
access, writes to `/tmp` refused, writes in the repository allowed ([D-049](../../../docs/DECISIONS.md#d-049)). Codex
loads a repository's own `.codex/config.toml` only for trusted projects, so do not mark an
untrusted repository as trusted. Syntax checked against the Codex documentation (config
reference, advanced configuration, skills, AGENTS.md) on 2026-12-09; profiles moved from
`[profiles.<name>]` tables to separate `~/.codex/<name>.config.toml` files in Codex 0.134.0.
