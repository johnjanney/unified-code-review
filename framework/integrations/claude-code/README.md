# Claude Code kit

Installs with `python3 ~/tools/unified-code-review/framework/tools/install.py kit claude REPO`:

- `~/.claude/skills/ucr-review/SKILL.md`: the `/ucr-review` command (from
  [../REVIEW-SKILL.md](../REVIEW-SKILL.md)). Run it as `/ucr-review vibe wordpress js-ts`.
  It runs only when you type it.
- `~/.claude/agents/ucr-finding-verifier.md`: a read-only agent (Read, Grep, Glob) that
  checks one claim without seeing the reviewer's conclusion (from
  [../VERIFIER-PROMPT.md](../VERIFIER-PROMPT.md)).
- `REPO/.claude/settings.local.json`: the rules in [settings.review.json](settings.review.json),
  merged into any existing file. Claude Code keeps `settings.local.json` out of git.

The settings apply to every Claude Code session in REPO, not only reviews. To install just
the skill and agent, run `install.py kit claude --no-settings`, and add the settings to a
repository right before you review it with `install.py kit claude REPO`. Afterwards, remove
the kit's rules from `REPO/.claude/settings.local.json` if you develop in that repository.

What the settings do:

- Deny WebFetch, WebSearch, network commands, package installs, `sudo`, and git commands
  that reach a remote.
- Allow edits under `review-output/` without asking; other edits still ask.
- Turn on the sandbox: no network host is pre-approved, and Bash cannot write outside the
  repository (except Claude Code's own temporary folder). Inside the repository the
  sandbox does not confine Bash to `review-output/`: `allowWrite` adds that folder, but
  the working directory stays writable, and a `denyWrite` rule on the repository would
  also block `review-output/`. What keeps Bash writes in `review-output/` is that the kit
  leaves auto-allow off (`autoAllowBashIfSandboxed`), so every Bash command asks first:
  read each one before approving it. A command that tries to connect anywhere stops and asks you first; deny it
  during a review. A hard block (`sandbox.network.strictAllowlist: true`) works only in your
  user-level `~/.claude/settings.json` or managed settings, not in a repository's settings
  file, so the kit cannot set it; add it there yourself if you want one (it affects every
  sandboxed session). `failIfUnavailable` stops Claude Code rather than run unsandboxed. On
  WSL the sandbox needs `bubblewrap` and `socat` installed; on macOS it is built in.

`--advisories` (`install.py kit claude REPO --advisories`) also pre-approves the hosts that
the Tier 2 advisory lookups in `SCANNERS.md` need (api.osv.dev, the OSV offline database
host, registry.npmjs.org, packagist.org, pypi.org) and denies npm commands that publish or
manage accounts. Only package names and versions go to those hosts. Remove the entries from
`settings.local.json` when the review is done. Tools that ignore the sandbox proxy
(`HTTPS_PROXY`) cannot connect even to an allowed host.

Limits: deny rules match command text, so `sh -c 'curl ...'` or `/usr/bin/curl` slips past
them; the sandbox is the real barrier for the network, and it asks before any connection to
a host that is not pre-approved. Checked on WSL with Claude Code 2.1.341 on 2026-12-09: the
settings load, `curl` is denied, a sandboxed network request is refused, and writes outside
the repository fail, while writes elsewhere in the repository succeed
([D-049](../../../docs/DECISIONS.md#d-049)). These settings guide and restrict the agent;
they are not a security boundary against a hostile repository on their own. Check them
with `/permissions` and `/sandbox` after installing. Syntax checked against the Claude
Code documentation (permissions, sandboxing, skills, subagents) on 2026-12-09.
