# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Print just the controls a review needs, in a compact form (R-08).

Reading all of controls.json costs about 100k tokens. This prints roughly
30-60 tokens per control, plus each category's method once.

Examples:
  python3 tools/catalog.py --list
  python3 tools/catalog.py --profile vibe --stack wordpress --stack js-ts
  python3 tools/catalog.py --category AUTHZ --category SESSION
  python3 tools/catalog.py --id AUTHZ-02 --id GEN-01          # full detail
  python3 tools/catalog.py --profile vibe --format ids
  python3 tools/catalog.py --all
"""
import argparse
import json
import os
from pathlib import Path
import sys

FW = Path(__file__).resolve().parent.parent  # the framework/ folder
FILES = {'controls.json': FW / 'catalog' / 'controls.json',
         'profiles.json': FW / 'catalog' / 'profiles.json',
         'assessment-template.json': FW / 'templates' / 'assessment-template.json'}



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

def load(name):
    return json.loads((FILES.get(name, FW / name)).read_text(encoding='utf-8'))


def profile_ids(profiles, name, stacks, catalog=None):
    profile = profiles['profiles'].get(name)
    if profile is None:
        raise SystemExit(f"unknown profile {name!r}; try --list")
    for stack in stacks:
        if stack not in profile['stacks']:
            raise SystemExit(f"unknown stack {stack!r} for profile {name!r}; try --list")
    if profile.get('all_controls'):
        ids = [c['id'] for c in (catalog or load('controls.json'))['checks']]
    else:
        ids = list(profile['core'])
    for stack in stacks:
        for cid in profile['stacks'][stack]['add']:
            if cid not in ids:
                ids.append(cid)
    return ids


def select(catalog, profiles, args):
    checks = catalog['checks']
    by_id = {c['id']: c for c in checks}
    if args.id:
        unknown = [i for i in args.id if i not in by_id]
        if unknown:
            raise SystemExit('unknown control IDs: ' + ', '.join(unknown))
        return [by_id[i] for i in args.id]
    if args.profile:
        chosen = [by_id[i] for i in profile_ids(profiles, args.profile, args.stack or [], catalog)]
    elif args.category:
        known = {c['id'] for c in catalog['categories']}
        unknown = [c for c in args.category if c not in known]
        if unknown:
            raise SystemExit('unknown categories: ' + ', '.join(unknown))
        order = {c['id']: i for i, c in enumerate(catalog['categories'])}
        chosen = sorted((c for c in checks if c['category'] in args.category),
                        key=lambda c: (order[c['category']], c['id'].rsplit('-', 1)[0], int(c['id'].rsplit('-', 1)[1])))
    elif args.all:
        order = {c['id']: i for i, c in enumerate(catalog['categories'])}
        chosen = sorted(checks, key=lambda c: (order[c['category']], int(c['id'].rsplit('-', 1)[1])))
    else:
        raise SystemExit('choose --profile, --category, --id, --all, or --list (see --help)')
    if args.priority:
        chosen = [c for c in chosen if c['priority'] in args.priority]
    return chosen


def compact(catalog, chosen, header):
    cats = {c['id']: c for c in catalog['categories']}
    lines = [f'# {header}: {len(chosen)} controls',
             '# Modes: C source review, T local test, R local runtime, E supplied external evidence, H human decision.',
             '# PASS needs evidence for every listed mode, and for one mode in parentheses. Format: ID [priority; modes] requirement', '']
    for c in chosen:
        lines.append(f"{c['id']} [{c['priority']}; {modes_text(c)}] {c['requirement']}")
    lines += ['', '# Method by category']
    seen = []
    for c in chosen:
        if c['category'] not in seen:
            seen.append(c['category'])
    for cat in seen:
        lines.append(f"{cat}: {cats[cat]['agent_method']}")
    return '\n'.join(lines)


def detail(catalog, c):
    src = catalog['sources']
    keys = ('category', 'priority', 'modes', 'requirement', 'agent_method', 'required_evidence',
            'coverage_limit', 'added_in')
    out = [f"## {c['id']}"]
    for k in keys:
        if k in c:
            v = ', '.join(c[k]) if isinstance(c[k], list) else c[k]
            out.append(f'- {k}: {v}')
    out.append('- sources: ' + '; '.join(f"{s} {src[s]['title']} <{src[s]['url']}>" for s in c['source_ids'] if s in src))
    return '\n'.join(out)


def listing(catalog, profiles):
    out = ['Profiles:']
    for name, p in profiles['profiles'].items():
        size = (f"all {len(catalog['checks'])} controls" if p.get('all_controls') else
                'no control list; findings name their controls' if p.get('findings_only') else
                f"{len(p['core'])} core controls")
        out.append(f"  {name}: {p['title']} ({size})")
        for s, info in p['stacks'].items():
            added = '' if p.get('findings_only') else f"+{len(info['add'])} controls; "
            out.append(f"    --stack {s}: {info['title']} ({added}pack {info['hunt_pack']})")
    out.append('Categories:')
    counts = {}
    for c in catalog['checks']:
        counts[c['category']] = counts.get(c['category'], 0) + 1
    for c in catalog['categories']:
        out.append(f"  {c['id']}: {c['title']} ({counts.get(c['id'], 0)})")
    return '\n'.join(out)


def findings_only_guide(catalog, profiles, name, stacks):
    """What a findings-only profile (light, D-053) prints instead of a control list:
    a short index of its index profile's controls, for naming each finding's controls."""
    by_id = {c['id']: c for c in catalog['checks']}
    index = profiles['profiles'][name].get('index')
    ids = profile_ids(profiles, index, stacks, catalog) if index in profiles['profiles'] else []
    lines = [f'# profile {name}: no control list (findings only, D-053). Name the controls each finding fails.',
             f'# Index: the {len(ids)} controls of profile {index}' + (' + ' + ', '.join(stacks) if stacks else '')
             + ' (requirements shortened). Any catalog control may be named; for others or',
             '# for full text use --category CAT or --id ID. Absence of a finding is not a PASS.', '']
    for cid in ids:
        req = by_id[cid]['requirement']
        lines.append(f"{cid} {req if len(req) <= 90 else req[:87].rstrip() + '...'}")
    lines += ['', '# Other categories: ' + ', '.join(c['id'] for c in catalog['categories'])]
    return '\n'.join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Print selected controls from controls.json compactly.')
    ap.add_argument('--profile')
    ap.add_argument('--stack', action='append', help='stack add-on for the profile (repeatable)')
    ap.add_argument('--category', action='append', help='category ID such as AUTHZ (repeatable)')
    ap.add_argument('--id', action='append', help='control ID for full detail (repeatable)')
    ap.add_argument('--priority', action='append', choices=['P0', 'P1', 'P2'])
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--list', action='store_true', help='list profiles, stacks, and categories')
    ap.add_argument('--format', choices=['compact', 'ids', 'json'], default='compact')
    args = ap.parse_args(argv)
    catalog, profiles = load('controls.json'), load('profiles.json')
    if args.list:
        print(listing(catalog, profiles))
        return 0
    chosen = select(catalog, profiles, args)
    profile = profiles['profiles'].get(args.profile) if args.profile else None
    if profile and profile.get('findings_only') and args.format == 'compact' and not args.id:
        print(findings_only_guide(catalog, profiles, args.profile, args.stack or []))
        return 0
    if args.id and args.format == 'compact':
        print('\n\n'.join(detail(catalog, c) for c in chosen))
    elif args.format == 'ids':
        print('\n'.join(c['id'] for c in chosen))
    elif args.format == 'json':
        print(json.dumps(chosen, indent=2))
    else:
        if args.profile:
            header = f"profile {args.profile}" + (' + ' + ', '.join(args.stack) if args.stack else '')
        elif args.category:
            header = 'categories ' + ', '.join(args.category)
        else:
            header = 'all controls'
        print(compact(catalog, chosen, header))
    return 0


if __name__ == '__main__':
    try:
        code = main()
        sys.stdout.flush()
    except BrokenPipeError:  # output piped into head or similar
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 0
    sys.exit(code)
