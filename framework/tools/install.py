# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Connect a repository to the review framework (D-016, R-16).

The usual setup is one central clone per machine, at the same path on macOS
and WSL, checked out at a release tag:

  git clone https://github.com/johnjanney/unified-code-review ~/tools/unified-code-review
  git -C ~/tools/unified-code-review switch --detach v3.0.0

Then, for each repository to review:

  python3 ~/tools/unified-code-review/framework/tools/install.py pointer REPO
      Add (or update) the short framework pointer in REPO/AGENTS.md, and in
      REPO/CLAUDE.md when that file exists (--claude creates it).
  python3 ~/tools/unified-code-review/framework/tools/install.py copy REPO
      Copy this framework version into REPO/docs/code-assurance/ (--dest to
      change) and point the instruction files at the copy, for a repository
      that must be self-contained.
  python3 ~/tools/unified-code-review/framework/tools/install.py kit claude REPO
  python3 ~/tools/unified-code-review/framework/tools/install.py kit claude --no-settings
  python3 ~/tools/unified-code-review/framework/tools/install.py kit claude REPO --advisories
  python3 ~/tools/unified-code-review/framework/tools/install.py kit codex
      Install the review kit for Claude Code (a /ucr-review skill and a verifier
      agent in ~/.claude, review-only settings in REPO/.claude/settings.local.json)
      or Codex (a ucr-review skill in ~/.agents/skills, a ucr-review profile in
      ~/.codex). --no-settings installs only the Claude Code skill and agent;
      the review settings apply to every session in REPO, so add them just
      before a review. --advisories also lets the Tier 2 advisory lookups in
      SCANNERS.md reach public vulnerability databases. See
      framework/integrations/*/README.md.
  python3 ~/tools/unified-code-review/framework/tools/install.py check [REPO]
      Show this framework's version and, for REPO, which framework its
      pointer names.

The pointer sits between marker comments, so running pointer again replaces
it and never touches the rest of the file. Nothing else in REPO is changed.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

FW = Path(__file__).resolve().parent.parent  # the framework/ folder
CENTRAL = '~/tools/unified-code-review/framework'
START = '<!-- unified-code-review: start (managed by install.py; edit outside these markers) -->'
END = '<!-- unified-code-review: end -->'
SKIP = shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store', '*:Zone.Identifier')


def version():
    return json.loads((FW / 'catalog' / 'controls.json').read_text(encoding='utf-8'))['framework_version']


def git_describe():
    try:
        run = subprocess.run(['git', '-C', str(FW), 'describe', '--tags', '--always', '--dirty'],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return run.stdout.strip() or None


def display_path(path):
    """The framework path as written into instruction files: ~ for the home folder."""
    path = Path(path).expanduser().resolve()
    home = Path.home().resolve()
    try:
        return '~/' + path.relative_to(home).as_posix()
    except ValueError:
        return path.as_posix()


def pointer_block(framework_path):
    text = (FW / 'integrations' / 'POINTER.md').read_text(encoding='utf-8')
    return f'{START}\n{text.replace("{FRAMEWORK}", framework_path).rstrip()}\n{END}\n'


def write_pointer(file, block):
    """Insert or replace the managed block. Returns 'added', 'updated', or 'unchanged'."""
    old = file.read_text(encoding='utf-8') if file.exists() else ''
    if START in old and END in old:
        head, rest = old.split(START, 1)
        _, tail = rest.split(END, 1)
        new = head + block.rstrip('\n') + tail
        state = 'updated'
    elif START in old or END in old:
        raise SystemExit(f'{file}: only one of the framework markers is present; fix the file by hand.')
    else:
        new = old + ('\n' if old and not old.endswith('\n') else '') + ('\n' if old else '') + block
        state = 'added'
    if new == old:
        return 'unchanged'
    file.write_text(new, encoding='utf-8')
    return state


def cmd_pointer(args, framework_path=None):
    repo = Path(args.repo).expanduser().resolve()
    if not repo.is_dir():
        raise SystemExit(f'{repo} is not a folder.')
    framework_path = framework_path or args.framework or display_path(FW)
    block = pointer_block(framework_path)
    targets = [repo / 'AGENTS.md']
    if (repo / 'CLAUDE.md').exists() or args.claude:
        targets.append(repo / 'CLAUDE.md')
    for file in targets:
        print(f'{file.name}: pointer {write_pointer(file, block)} (framework: {framework_path})')
    return 0


def cmd_copy(args):
    repo = Path(args.repo).expanduser().resolve()
    if not repo.is_dir():
        raise SystemExit(f'{repo} is not a folder.')
    dest = (repo / args.dest).resolve()
    if repo != dest and repo not in dest.parents:
        raise SystemExit('--dest must be inside the repository.')
    if dest.exists():
        if not args.replace:
            raise SystemExit(f'{dest} exists. Use --replace to overwrite it with framework {version()}.')
        if not (dest / 'FRAMEWORK.md').is_file():
            raise SystemExit(f'{dest} exists and is not a framework copy; not replacing it.')
        shutil.rmtree(dest)
    shutil.copytree(FW, dest, ignore=SKIP)
    stamp = {'framework_version': version(), 'source': git_describe() or 'unknown'}
    (dest / 'VERSION.json').write_text(json.dumps(stamp, indent=2) + '\n', encoding='utf-8')
    print(f'Copied framework {stamp["framework_version"]} ({stamp["source"]}) to {dest}')
    rel = dest.relative_to(repo).as_posix()
    return cmd_pointer(args, framework_path=rel)


def cmd_check(args):
    print(f'framework {version()} at {FW} (git: {git_describe() or "not a git checkout"})')
    if args.repo:
        repo = Path(args.repo).expanduser().resolve()
        for name in ('AGENTS.md', 'CLAUDE.md'):
            file = repo / name
            if not file.exists():
                continue
            text = file.read_text(encoding='utf-8')
            if START not in text:
                print(f'{name}: no framework pointer')
                continue
            named = next((line.split('`')[1].rsplit('/FRAMEWORK.md', 1)[0]
                          for line in text.split(START, 1)[1].splitlines()
                          if 'FRAMEWORK.md`' in line), '?')
            print(f'{name}: pointer names {named}')
            stamp = repo / named / 'VERSION.json'
            if not named.startswith(('~', '/')) and stamp.is_file():
                print(f'  copy at {named}: {json.loads(stamp.read_text(encoding="utf-8"))}')
    return 0


CLAUDE_SKILL_HEAD = """---
name: ucr-review
description: Run a unified code review (security and quality) of this repository with the unified-code-review framework. Use only when the user asks for it.
argument-hint: "[profile] [stacks...]"
disable-model-invocation: true
---

"""
CLAUDE_AGENT_HEAD = """---
name: ucr-finding-verifier
description: Independently checks one claimed defect in the repository from the code alone, without seeing the reviewer's conclusion. Use when the ucr-review skill asks for a second opinion.
tools: Read, Grep, Glob
permissionMode: plan
---

"""
CODEX_SKILL_HEAD = """---
name: ucr-review
description: Run a unified code review (security and quality) of this repository with the unified-code-review framework. Use only when the user asks for a ucr-review.
---

"""


def merge_settings(old, new):
    """Union lists, merge objects, and add missing keys; existing scalar values win."""
    merged = dict(old)
    for key, value in new.items():
        if key.startswith('$'):
            continue
        current = merged.get(key)
        if isinstance(value, list) and isinstance(current, list):
            merged[key] = current + [v for v in value if v not in current]
        elif isinstance(value, dict) and isinstance(current, dict):
            merged[key] = merge_settings(current, value)
        elif key not in merged:
            merged[key] = value
    return merged


def write_file(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    old = path.read_text(encoding='utf-8') if path.exists() else None
    path.write_text(text, encoding='utf-8')
    return 'unchanged' if old == text else ('updated' if old is not None else 'added')


def cmd_kit(args):
    home = Path(args.home).expanduser() if args.home else Path.home()
    integ = FW / 'integrations'
    skill = integ.joinpath('REVIEW-SKILL.md').read_text(encoding='utf-8')
    verifier = integ.joinpath('VERIFIER-PROMPT.md').read_text(encoding='utf-8')
    if args.agent == 'codex' and (args.no_settings or args.advisories):
        raise SystemExit('--no-settings and --advisories apply only to kit claude')
    if args.no_settings and args.advisories:
        raise SystemExit('--advisories adds to the repository settings; it cannot be used with --no-settings')
    if args.agent == 'claude':
        if args.no_settings and args.repo:
            raise SystemExit('kit claude --no-settings takes no repository')
        if not args.no_settings and not args.repo:
            raise SystemExit('kit claude needs the repository (install.py kit claude REPO), '
                             'or --no-settings to install only the skill and agent')
        repo = None
        if args.repo:
            repo = Path(args.repo).expanduser().resolve()
            if not repo.is_dir():
                raise SystemExit(f'{repo} is not a folder.')
        done = [
            (home / '.claude' / 'skills' / 'ucr-review' / 'SKILL.md', CLAUDE_SKILL_HEAD + skill),
            (home / '.claude' / 'agents' / 'ucr-finding-verifier.md', CLAUDE_AGENT_HEAD + verifier),
        ]
        for path, text in done:
            print(f'{path}: {write_file(path, text)}')
        if repo is None:
            print('Review settings: skipped (--no-settings). Add them to a repository just before reviewing it '
                  'with: install.py kit claude REPO')
            return 0
        settings_path = repo / '.claude' / 'settings.local.json'
        try:
            old = json.loads(settings_path.read_text(encoding='utf-8')) if settings_path.exists() else {}
        except ValueError as exc:
            raise SystemExit(f'{settings_path} is not valid JSON ({exc}); fix it first.')
        merged = merge_settings(old, json.loads((integ / 'claude-code' / 'settings.review.json').read_text(encoding='utf-8')))
        if args.advisories:
            merged = merge_settings(merged, json.loads(
                (integ / 'claude-code' / 'settings.advisories.json').read_text(encoding='utf-8')))
        print(f"{settings_path}: {write_file(settings_path, json.dumps(merged, indent=2) + chr(10))}")
        if args.advisories:
            print('Advisory lookups: allowed to ' + ', '.join(merged['sandbox']['network']['allowedDomains'])
                  + ' (SCANNERS.md). Remove them from the file when the review is done.')
        print('Next: in the repository, run `claude`, check /permissions and /sandbox, then /ucr-review PROFILE [STACKS].')
    else:
        done = [
            (home / '.agents' / 'skills' / 'ucr-review' / 'SKILL.md', CODEX_SKILL_HEAD + skill),
            (home / '.codex' / 'ucr-review.config.toml',
             (integ / 'codex' / 'ucr-review.config.toml').read_text(encoding='utf-8')),
        ]
        for path, text in done:
            print(f'{path}: {write_file(path, text)}')
        print('Next: in the repository, run `codex --profile ucr-review` and ask for the ucr-review skill.')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Connect a repository to the review framework.')
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('pointer', help='add or update the framework pointer in AGENTS.md / CLAUDE.md')
    p.add_argument('repo')
    p.add_argument('--framework', help=f'framework path to name (default: this framework, e.g. {CENTRAL})')
    p.add_argument('--claude', action='store_true', help='also create CLAUDE.md if it does not exist')
    p.set_defaults(func=cmd_pointer)
    c = sub.add_parser('copy', help='copy this framework version into the repository')
    c.add_argument('repo')
    c.add_argument('--dest', default='docs/code-assurance')
    c.add_argument('--replace', action='store_true', help='replace an earlier framework copy at --dest')
    c.add_argument('--claude', action='store_true', help='also create CLAUDE.md if it does not exist')
    c.add_argument('--framework', help=argparse.SUPPRESS)
    c.set_defaults(func=cmd_copy)
    g = sub.add_parser('kit', help='install the Claude Code or Codex review kit')
    g.add_argument('agent', choices=['claude', 'codex'])
    g.add_argument('repo', nargs='?', help='repository for the Claude Code settings')
    g.add_argument('--no-settings', action='store_true',
                   help='kit claude: install only the skill and agent, not the review settings')
    g.add_argument('--advisories', action='store_true',
                   help='kit claude: also let Tier 2 advisory lookups reach public vulnerability databases (D-040)')
    g.add_argument('--home', help=argparse.SUPPRESS)
    g.set_defaults(func=cmd_kit)
    k = sub.add_parser('check', help='show versions')
    k.add_argument('repo', nargs='?')
    k.set_defaults(func=cmd_check)
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
