# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Create, track, and report on an evidence ledger (R-09).

Commands:
  init     create a ledger for a repository, optionally for a profile and stacks
  progress show counts by status, open P0 controls, and findings
  next     print the next batch of unfinished controls, in profile order
  report   render the Markdown report (templates/REPORT-TEMPLATE.md structure)

Examples:
  python3 tools/ledger.py init --repo ../my-app --profile vibe --stack wordpress --out review-output/ledger.json
  python3 tools/ledger.py progress review-output/ledger.json
  python3 tools/ledger.py next review-output/ledger.json --batch 10
  python3 tools/ledger.py report review-output/ledger.json --out review-output/REPORT.md

The tool never runs code from the reviewed repository. `init --repo` reads the commit and
branch with `git rev-parse` only, with repository hooks and fsmonitor disabled.
"""
import argparse
import collections
import copy
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys

FW = Path(__file__).resolve().parent.parent  # the framework/ folder
FILES = {'controls.json': FW / 'catalog' / 'controls.json',
         'profiles.json': FW / 'catalog' / 'profiles.json',
         'assessment-template.json': FW / 'templates' / 'assessment-template.json'}
STATUSES = ('PASS', 'FAIL', 'NOT_APPLICABLE', 'BLOCKED', 'NOT_TESTED')
DONE = ('PASS', 'NOT_APPLICABLE')
SEVERITY_ORDER = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3, 'INFO': 4}
NOT_ESTABLISHED = 'Not established by available evidence.'



LOCAL_MODES = frozenset('CTR')


def mode_sets(check):
    """(all, any) evidence modes of a control (R-13): every 'all' mode, plus one 'any' mode if listed."""
    modes = check.get('modes')
    if isinstance(modes, dict):
        return list(modes.get('all') or []), list(modes.get('any') or [])
    return list(modes or []), []


def is_local(check):
    """True when local evidence (code, tests, runtime) can satisfy the control."""
    req, alt = mode_sets(check)
    return set(req) <= LOCAL_MODES and (not alt or bool(set(alt) & LOCAL_MODES))


def modes_text(check):
    req, alt = mode_sets(check)
    return ','.join(req + (['(' + ' or '.join(alt) + ')'] if alt else []))

def here(path):
    """How to call a framework file from the current directory, for hints."""
    try:
        return os.path.relpath(path)
    except ValueError:  # different drive on Windows
        return str(path)


def load(name):
    return json.loads((FILES.get(name, FW / name)).read_text(encoding='utf-8'))


def read_ledger(path):
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise SystemExit(f'cannot read ledger {path}: {exc}')
    if not isinstance(data, dict) or not isinstance(data.get('results'), list):
        raise SystemExit(f'{path} is not a ledger (no results array)')
    return data


def version_tuple(value):
    """(major, minor, patch) for 'X.Y' or 'X.Y.Z'; None otherwise."""
    parts = value.split('.') if isinstance(value, str) else []
    if len(parts) not in (2, 3) or not all(p.isdigit() for p in parts):
        return None
    return tuple(int(p) for p in parts) + ((0,) if len(parts) == 2 else ())


def profile_ids(profiles, name, stacks, version=None):
    """Profile members in review order; with a version, only those that had joined by then (D-032)."""
    profile = profiles['profiles'].get(name)
    if profile is None:
        raise SystemExit(f'unknown profile {name!r}; available: ' + ', '.join(profiles['profiles']))
    ids = list(profile['core'])
    for stack in stacks:
        if stack not in profile['stacks']:
            raise SystemExit(f'unknown stack {stack!r} for profile {name!r}; available: '
                             + ', '.join(profile['stacks']))
        ids += [c for c in profile['stacks'][stack]['add'] if c not in ids]
    joined = profile.get('joined', {})
    if version is not None:
        ids = [c for c in ids if (version_tuple(joined.get(c)) or (0, 0, 0)) <= version]
    return ids


def blank_ledger(profile='baseline', stacks=()):
    """A new, untested ledger for a profile (also used by tools/build.py for the templates)."""
    catalog = load('controls.json')
    scope = {
        'repository': None, 'commit': None, 'assessed_version': None, 'working_tree_fingerprint': None,
        'profile': profile, 'started_at': None, 'finished_at': None,
        'files_reviewed': [], 'exclusions': [], 'available_execution': [],
    }
    if profile != 'baseline' or stacks:
        profile_ids(load('profiles.json'), profile, list(stacks))  # validates names
        scope['stacks'] = list(stacks)
    return {
        'schema_version': '2.0',
        'framework_version': catalog['framework_version'],
        'scope': scope,
        'local_decision': 'LOCAL_REVIEW_INCOMPLETE',
        'external_decision': 'EXTERNAL_EVIDENCE_INCOMPLETE',
        'limitations': ['No repository assessment has run.',
                        'No additional assessment tools or services are used.'],
        'findings': [],
        'results': [{'id': c['id'], 'status': 'NOT_TESTED', 'evidence': [], 'finding_ids': [],
                     'reason': None, 'reviewed_version': None} for c in catalog['checks']],
    }


def git_facts(repo):
    """Commit and branch via rev-parse only; hooks and fsmonitor disabled."""
    base = ['git', '-c', 'core.hooksPath=/dev/null', '-c', 'core.fsmonitor=false', '-C', str(repo)]
    facts = {}
    for key, args in (('commit', ['rev-parse', 'HEAD']), ('branch', ['rev-parse', '--abbrev-ref', 'HEAD'])):
        try:
            run = subprocess.run(base + args, capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return {}
        if run.returncode == 0:
            facts[key] = run.stdout.strip()
    return facts


def cmd_init(args):
    if args.stack and not args.profile:
        raise SystemExit('--stack needs --profile')
    ledger = blank_ledger(args.profile or 'baseline', args.stack or [])
    scope = ledger['scope']
    if args.repo:
        repo = Path(args.repo).resolve()
        if not repo.is_dir():
            raise SystemExit(f'not a directory: {repo}')
        scope['repository'] = repo.name
        facts = git_facts(repo)
        if facts.get('commit'):
            scope['commit'] = facts['commit']
            scope['assessed_version'] = facts['commit']
        if facts.get('branch'):
            scope['branch'] = facts['branch']
    scope['started_at'] = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    out = Path(args.out)
    if out.exists() and not args.force:
        raise SystemExit(f'{out} exists; use --force to overwrite')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(ledger, indent=2) + '\n', encoding='utf-8')
    print(f'Created {out} ({len(ledger["results"])} control rows, framework {ledger["framework_version"]}).')
    if args.profile:
        print(f'Profile {args.profile}: next, run `python3 {here(Path(__file__))} next {out}`.')
    return 0


def selection(ledger, catalog, profiles):
    """Ordered control IDs the ledger is working through: the profile's, or all."""
    scope = ledger.get('scope') if isinstance(ledger.get('scope'), dict) else {}
    present = {r.get('id') for r in ledger['results'] if isinstance(r, dict)}
    if scope.get('profile') in profiles['profiles']:
        version = version_tuple(ledger.get('framework_version', '2.0.0')) or (2, 0, 0)
        ids = profile_ids(profiles, scope['profile'], scope.get('stacks') or [], version)
    else:  # full-catalog profiles described in FRAMEWORK.md (baseline, change, ...)
        ids = [c['id'] for c in catalog['checks']]
    return [i for i in ids if i in present]


def rows_by_id(ledger):
    return {r['id']: r for r in ledger['results'] if isinstance(r, dict) and isinstance(r.get('id'), str)}


def counts(rows, ids):
    c = collections.Counter(rows[i].get('status', 'NOT_TESTED') for i in ids)
    return {s: c.get(s, 0) for s in STATUSES}


def findings_of(ledger):
    f = ledger.get('findings', [])
    return [x for x in f if isinstance(x, dict)] if isinstance(f, list) else []


def cmd_progress(args):
    catalog, profiles = load('controls.json'), load('profiles.json')
    ledger = read_ledger(args.ledger)
    controls = {c['id']: c for c in catalog['checks']}
    rows = rows_by_id(ledger)
    ids = selection(ledger, catalog, profiles)
    scope = ledger.get('scope', {})
    scoped = scope.get('profile') in profiles['profiles']
    label = f"profile {scope['profile']}" if scoped else f"full catalog (profile {scope.get('profile')})"
    c = counts(rows, ids)
    done = c['PASS'] + c['NOT_APPLICABLE']
    print(f'{label}: {done}/{len(ids)} controls done (PASS or NOT_APPLICABLE)')
    print('  ' + ', '.join(f'{s} {n}' for s, n in c.items()))
    open_p0 = [i for i in ids if controls[i]['priority'] == 'P0' and rows[i].get('status') not in DONE]
    print(f'  P0 not done: {len(open_p0)}' + (f' ({", ".join(open_p0[:12])}{" ..." if len(open_p0) > 12 else ""})' if open_p0 else ''))
    fs = findings_of(ledger)
    if fs:
        by = collections.Counter((f.get('severity', '?'), f.get('status', '?')) for f in fs)
        print(f'Findings: {len(fs)}; ' + ', '.join(f'{sev} {st} {n}' for (sev, st), n in
                                                    sorted(by.items(), key=lambda k: SEVERITY_ORDER.get(k[0][0], 9))))
    else:
        print('Findings: none recorded')
    return 0


def cmd_next(args):
    catalog, profiles = load('controls.json'), load('profiles.json')
    ledger = read_ledger(args.ledger)
    controls = {c['id']: c for c in catalog['checks']}
    rows = rows_by_id(ledger)
    todo = [i for i in selection(ledger, catalog, profiles) if rows[i].get('status', 'NOT_TESTED') == 'NOT_TESTED']
    if args.priority:
        todo = [i for i in todo if controls[i]['priority'] in args.priority]
    batch = todo[:args.batch]
    if not batch:
        print(f'No NOT_TESTED controls left in this selection. Run `python3 {here(Path(__file__))} progress` and `report`.')
        return 0
    cats = {c['id']: c for c in catalog['categories']}
    print(f'# Next {len(batch)} of {len(todo)} NOT_TESTED controls. Format: ID [priority; modes] requirement')
    for i in batch:
        c = controls[i]
        print(f"{i} [{c['priority']}; {modes_text(c)}] {c['requirement']}")
    print('\n# Method by category')
    for cat in dict.fromkeys(controls[i]['category'] for i in batch):
        print(f"{cat}: {cats[cat]['agent_method']}")
    return 0


def md_escape(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')


def render_report(ledger, catalog, profiles):
    controls = {c['id']: c for c in catalog['checks']}
    rows = rows_by_id(ledger)
    scope = ledger.get('scope') if isinstance(ledger.get('scope'), dict) else {}
    ids = selection(ledger, catalog, profiles)
    all_ids = [i for i in rows if i in controls]
    fs = sorted(findings_of(ledger), key=lambda f: (SEVERITY_ORDER.get(f.get('severity'), 9), str(f.get('id'))))
    v = lambda key: scope.get(key) or NOT_ESTABLISHED  # noqa: E731
    out = []
    out.append(f"# Code review: {v('repository')} at {v('commit')}")
    out.append('')
    out.append('## 1. Decision')
    out.append('')
    out.append('| | |\n|---|---|')
    out.append(f"| Local decision | `{ledger.get('local_decision')}` |")
    out.append(f"| External decision | `{ledger.get('external_decision')}` |")
    out.append(f"| Framework version | {ledger.get('framework_version', '2.0.0')} |")
    scoped = scope.get('profile') in profiles['profiles']
    if scoped:
        out.append(f"| Profile | {scope['profile']} (stacks: {', '.join(scope.get('stacks') or []) or 'none'}) |")
    else:
        out.append(f"| Profile | {scope.get('profile') or NOT_ESTABLISHED} (full catalog) |")
    out.append('')
    if ledger.get('local_decision') == 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE':
        out.append('This decision covers only the controls in the named profile, not the full catalog.')
    out.append('Neither decision means the code is free of vulnerabilities.')
    out.append('')
    out.append('## 2. Scope')
    out.append('')
    for key in ('repository', 'branch', 'commit', 'working_tree_fingerprint', 'started_at', 'finished_at'):
        out.append(f'- {key}: {v(key)}')
    for key in ('files_reviewed', 'exclusions'):
        val = scope.get(key)
        out.append(f'- {key}: ' + (', '.join(map(str, val)) if isinstance(val, list) and val else
                                   (str(val) if val else NOT_ESTABLISHED)))
    out.append('')
    out.append('## 3. Execution facilities and isolation')
    out.append('')
    facilities = scope.get('available_execution')
    if isinstance(facilities, dict) and facilities:
        out += [f'- {k}: {facilities[k]}' for k in facilities]
    elif isinstance(facilities, list) and facilities:
        out += [f'- {x}' for x in facilities]
    else:
        out.append(f'- {NOT_ESTABLISHED}')
    out.append('')
    out.append('## 4. Findings by severity')
    out.append('')
    if fs:
        out.append('| ID | Severity | Confidence | Status | Title | Location | Controls |')
        out.append('|---|---|---|---|---|---|---|')
        for f in fs:
            out.append('| ' + ' | '.join(md_escape(f.get(k, '')) for k in ('id', 'severity', 'confidence', 'status', 'title', 'location'))
                       + ' | ' + md_escape(', '.join(f.get('controls') or [])) + ' |')
        for f in fs:
            if f.get('status') == 'DISPROVED':
                continue
            out.append('')
            out.append(f"### {f.get('id')}: {f.get('title')}")
            out.append('')
            for key in ('severity', 'severity_rationale', 'confidence', 'status', 'location', 'cwe', 'input_path',
                        'preconditions', 'expected', 'actual', 'impact', 'proposed_fix', 'retest', 'resolution',
                        'risk_owner', 'risk_expires'):
                if f.get(key):
                    val = ', '.join(f[key]) if isinstance(f[key], list) else f[key]
                    out.append(f'- **{key}**: {val}')
            for e in f.get('evidence') or []:
                if isinstance(e, dict):
                    out.append(f"- **evidence** ({e.get('kind')}): {e.get('reference')}: {e.get('summary')}")
    else:
        out.append('None recorded.')
    out.append('')
    out.append('## 5. Control coverage')
    out.append('')
    out.append('| Selection | ' + ' | '.join(STATUSES) + ' | Total |')
    out.append('|---|' + '---|' * (len(STATUSES) + 1))
    sets = [('Profile' if scoped else 'Whole ledger', ids)]
    if scoped:
        sets.append(('Whole ledger', all_ids))
    for name, sel in sets:
        c = counts(rows, sel)
        out.append(f'| {name} | ' + ' | '.join(str(c[s]) for s in STATUSES) + f' | {len(sel)} |')
    open_p0 = [i for i in ids if controls[i]['priority'] == 'P0' and rows[i].get('status') not in DONE]
    out.append('')
    out.append('P0 controls not PASS or NOT_APPLICABLE: ' + (', '.join(open_p0) if open_p0 else 'none') + '.')
    failing = [i for i in all_ids if rows[i].get('status') in ('FAIL', 'BLOCKED')]
    if failing:
        out.append('')
        out.append('| Control | Status | Reason | Findings |')
        out.append('|---|---|---|---|')
        for i in failing:
            r = rows[i]
            out.append(f"| {i} | {r.get('status')} | {md_escape(r.get('reason') or '')} | "
                       f"{md_escape(', '.join(r.get('finding_ids') or []))} |")
    out.append('')
    out.append('## 6. Unresolved candidates')
    out.append('')
    possible = [f for f in fs if f.get('status') == 'OPEN' and f.get('confidence') == 'POSSIBLE']
    out += [f"- {f.get('id')}: {f.get('title')} ({', '.join(f.get('controls') or [])})" for f in possible] or ['None recorded.']
    out.append('')
    out.append('## 7. External evidence gaps')
    out.append('')
    ext = [i for i in all_ids if 'E' in sum(mode_sets(controls[i]), []) and rows[i].get('status') not in DONE]
    out += [f"- {i} [{rows[i].get('status')}]: {controls[i]['requirement']}" for i in ext] or ['None.']
    out.append('')
    out.append('## 8. Human decisions needed')
    out.append('')
    hum = [i for i in all_ids if 'H' in sum(mode_sets(controls[i]), []) and rows[i].get('status') not in DONE]
    out += [f"- {i} [{rows[i].get('status')}]: {controls[i]['requirement']}" for i in hum]
    accepted = [f for f in fs if f.get('status') == 'ACCEPTED_RISK']
    out += [f"- Accepted risk {f.get('id')}: owner {f.get('risk_owner')}, review by {f.get('risk_expires')}" for f in accepted]
    if not hum and not accepted:
        out.append('None.')
    out.append('')
    out.append('## 9. Limitations')
    out.append('')
    limits = ledger.get('limitations')
    if isinstance(limits, list) and limits:
        out += [f'- {x}' for x in limits]
    elif isinstance(limits, str) and limits:
        out.append(limits)
    else:
        out.append(f'- {NOT_ESTABLISHED}')
    not_tested = counts(rows, ids)['NOT_TESTED']
    if not_tested:
        out.append(f'- {not_tested} selected controls were not tested.')
    return '\n'.join(out) + '\n'


def cmd_report(args):
    catalog, profiles = load('controls.json'), load('profiles.json')
    ledger = read_ledger(args.ledger)
    text = render_report(ledger, catalog, profiles)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding='utf-8')
        print(f'Wrote {args.out}. Validate the ledger too: python3 {here(FW / "tools" / "validate_results.py")} {args.ledger}')
    else:
        sys.stdout.write(text)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Create, track, and report on an evidence ledger.')
    sub = ap.add_subparsers(dest='command', required=True)
    p = sub.add_parser('init', help='create a ledger')
    p.add_argument('--out', required=True)
    p.add_argument('--repo', help='repository under review (reads commit and branch only)')
    p.add_argument('--profile')
    p.add_argument('--stack', action='append')
    p.add_argument('--force', action='store_true')
    p.set_defaults(func=cmd_init)
    p = sub.add_parser('progress', help='counts by status and open P0 controls')
    p.add_argument('ledger')
    p.set_defaults(func=cmd_progress)
    p = sub.add_parser('next', help='next unfinished controls')
    p.add_argument('ledger')
    p.add_argument('--batch', type=int, default=10)
    p.add_argument('--priority', action='append', choices=['P0', 'P1', 'P2'])
    p.set_defaults(func=cmd_next)
    p = sub.add_parser('report', help='render the Markdown report')
    p.add_argument('ledger')
    p.add_argument('--out')
    p.set_defaults(func=cmd_report)
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == '__main__':
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    sys.exit(code)
