# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Create, track, and report on an evidence ledger (R-09).

Commands:
  init     create a ledger for a repository, optionally for a profile and stacks
  progress show counts by status, open P0 controls, and findings
  next     print the next batch of unfinished controls, in profile order
  report   render the Markdown report (templates/REPORT-TEMPLATE.md structure)
  upgrade  convert a 2.x ledger to schema 3, keeping its results and findings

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
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

FW = Path(__file__).resolve().parent.parent  # the framework/ folder
FILES = {'controls.json': FW / 'catalog' / 'controls.json',
         'profiles.json': FW / 'catalog' / 'profiles.json'}
STATUSES = ('PASS', 'FAIL', 'NOT_APPLICABLE', 'BLOCKED', 'NOT_TESTED')
DONE = ('PASS', 'NOT_APPLICABLE')
SEVERITY_ORDER = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3, 'INFO': 4}
NOT_ESTABLISHED = 'Not established by available evidence.'
LEDGER_SCHEMA = '3.0'



_spec = importlib.util.spec_from_file_location('validate_results', Path(__file__).resolve().parent / 'validate_results.py')
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)
mode_sets, is_local, modes_text = V.mode_sets, V.is_local, V.modes_text
version_tuple = V.parse_version


def here(path):
    """How to call a framework file from the current directory, for hints."""
    path = os.path.abspath(path)
    cwd = os.getcwd()
    if path == cwd or path.startswith(cwd + os.sep):
        return os.path.relpath(path)
    home = os.path.expanduser('~')
    if path.startswith(home + os.sep):
        return '~' + path[len(home):]
    return path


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


def profile_ids(profiles, name, stacks, version=None, catalog=None):
    """Profile members in review order; with a version, only those required by then (D-032)."""
    profile = profiles['profiles'].get(name)
    if profile is None:
        raise SystemExit(f'unknown profile {name!r}; available: ' + ', '.join(profiles['profiles']))
    for stack in stacks:
        if stack not in profile['stacks']:
            raise SystemExit(f'unknown stack {stack!r} for profile {name!r}; available: '
                             + (', '.join(profile['stacks']) or 'none'))
    return V.profile_controls(profiles, catalog or load('controls.json'), name, list(stacks), version)


def blank_ledger(profile='baseline', stacks=()):
    """A new, untested ledger for a profile (also used by tools/build.py for the templates)."""
    catalog = load('controls.json')
    ids = profile_ids(load('profiles.json'), profile, list(stacks), catalog=catalog)
    scope = {
        'repository': None, 'commit': None, 'assessed_version': None, 'working_tree_fingerprint': None,
        'profile': profile, 'stacks': list(stacks), 'started_at': None, 'finished_at': None,
        'files_reviewed': [], 'exclusions': [], 'available_execution': [],
    }
    return {
        'schema_version': LEDGER_SCHEMA,
        'framework_version': catalog['framework_version'],
        'catalog_version': catalog['schema_version'],
        'scope': scope,
        'local_decision': 'LOCAL_REVIEW_INCOMPLETE',
        'external_decision': 'EXTERNAL_EVIDENCE_INCOMPLETE',
        'limitations': ['No repository assessment has run.',
                        'No additional assessment tools or services are used.'],
        'findings': [],
        'results': [new_row(cid) for cid in ids],
    }


def new_row(cid):
    return {'id': cid, 'status': 'NOT_TESTED', 'evidence': [], 'finding_ids': [],
            'reason': None, 'reviewed_version': None}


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
    if findings_only(load('profiles.json'), ledger):
        print(f'Profile {args.profile}: record findings, each naming the controls it fails; '
              f'look controls up with `python3 {here(FW / "tools" / "catalog.py")} --category CAT`.')
    elif args.profile:
        print(f'Profile {args.profile}: next, run `python3 {here(Path(__file__))} next {out}`.')
    return 0


def selection(ledger, catalog, profiles):
    """Ordered control IDs the ledger is working through: its profile's controls."""
    scope = ledger.get('scope') if isinstance(ledger.get('scope'), dict) else {}
    present = {r.get('id') for r in ledger['results'] if isinstance(r, dict)}
    version = version_tuple(ledger.get('framework_version')) or version_tuple(catalog['framework_version'])
    ids = V.profile_controls(profiles, catalog, scope.get('profile'), scope.get('stacks') or [], version)
    if ids is None:
        raise SystemExit(f"ledger scope.profile {scope.get('profile')!r} is not a profile in catalog/profiles.json")
    return [i for i in ids if i in present]


def findings_only(profiles, ledger):
    """True for a ledger whose profile lists no controls (light, D-053)."""
    scope = ledger.get('scope') if isinstance(ledger.get('scope'), dict) else {}
    profile = profiles['profiles'].get(scope.get('profile'))
    return bool(isinstance(profile, dict) and profile.get('findings_only'))


def failed_controls(ledger):
    """Control IDs named by findings that are not DISPROVED, in first-seen order, with their finding IDs."""
    named = {}
    for f in findings_of(ledger):
        if f.get('status') == 'DISPROVED':
            continue
        for cid in f.get('controls') or []:
            if isinstance(cid, str):
                named.setdefault(cid, []).append(str(f.get('id')))
    return named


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
    label = f"profile {scope.get('profile')}" + (f" (stacks: {', '.join(scope.get('stacks') or [])})" if scope.get('stacks') else '')
    if findings_only(profiles, ledger):
        named = failed_controls(ledger)
        print(f'{label}: findings only; no completion decision. Controls named by findings: {len(named)}'
              + (f' ({", ".join(list(named)[:12])}{" ..." if len(named) > 12 else ""})' if named else ''))
        print_findings_summary(ledger)
        return 0
    c = counts(rows, ids)
    done = c['PASS'] + c['NOT_APPLICABLE']
    print(f'{label}: {done}/{len(ids)} controls done (PASS or NOT_APPLICABLE)')
    print('  ' + ', '.join(f'{s} {n}' for s, n in c.items()))
    priorities = V.gate_priorities(profiles['profiles'].get(scope.get('profile')))
    gate = [i for i in ids if controls[i]['priority'] in priorities and V.is_local(controls[i])
            and rows[i].get('status') not in DONE]
    print(f"  {'/'.join(priorities)} local controls blocking completion: {len(gate)}"
          + (f' ({", ".join(gate[:12])}{" ..." if len(gate) > 12 else ""})' if gate else ''))
    print_findings_summary(ledger)
    return 0


def print_findings_summary(ledger):
    fs = findings_of(ledger)
    if fs:
        by = collections.Counter((f.get('severity', '?'), f.get('status', '?')) for f in fs)
        print(f'Findings: {len(fs)}; ' + ', '.join(f'{sev} {st} {n}' for (sev, st), n in
                                                    sorted(by.items(), key=lambda k: SEVERITY_ORDER.get(k[0][0], 9))))
    else:
        print('Findings: none recorded')


def cmd_next(args):
    catalog, profiles = load('controls.json'), load('profiles.json')
    ledger = read_ledger(args.ledger)
    if findings_only(profiles, ledger):
        print('This profile has no control list (findings only, D-053): record each finding with the '
              f'controls it fails. Look controls up with `python3 {here(FW / "tools" / "catalog.py")} --category CAT`.')
        return 0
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
    out.append(f"| Framework version | {ledger.get('framework_version') or NOT_ESTABLISHED} |")
    profile = profiles['profiles'].get(scope.get('profile'), {})
    scoped = not profile.get('all_controls')
    coverage = 'full catalog' if not scoped else f"stacks: {', '.join(scope.get('stacks') or []) or 'none'}"
    out.append(f"| Profile | {scope.get('profile') or NOT_ESTABLISHED} ({coverage}) |")
    out.append('')
    light = findings_only(profiles, ledger)
    if light:
        out.append('This is a light review: it records the defects found and the controls they fail. It did not '
                   'review controls one by one and makes no completion claim; the absence of a finding is not a PASS. '
                   'Run the vibe or baseline profile for an auditable control-by-control record.')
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
    if light:
        named = failed_controls(ledger)
        if named:
            out.append('Controls named by findings (other controls were not reviewed one by one):')
            out.append('')
            out.append('| Control | Requirement | Findings |')
            out.append('|---|---|---|')
            for cid, fids in named.items():
                req = controls[cid]['requirement'] if cid in controls else NOT_ESTABLISHED
                out.append(f'| {cid} | {md_escape(req)} | {md_escape(", ".join(fids))} |')
        else:
            out.append('No findings name a control. Controls were not reviewed one by one.')
    sets = [] if light else [('Profile', ids)]
    if len(all_ids) != len(ids):
        sets.append(('Ledger rows' if light else 'Whole ledger (with controls outside the profile)', all_ids))
    if sets:
        if light:
            out.append('')
        out.append('| Selection | ' + ' | '.join(STATUSES) + ' | Total |')
        out.append('|---|' + '---|' * (len(STATUSES) + 1))
    for name, sel in sets:
        c = counts(rows, sel)
        out.append(f'| {name} | ' + ' | '.join(str(c[s]) for s in STATUSES) + f' | {len(sel)} |')
    if not light:
        priorities = V.gate_priorities(profiles['profiles'].get(scope.get('profile')))
        gate = [i for i in ids if controls[i]['priority'] in priorities and is_local(controls[i])
                and rows[i].get('status') not in DONE]
        out.append('')
        out.append(f"{'/'.join(priorities)} local controls not PASS or NOT_APPLICABLE (they block completion): {len(gate)}"
                   + (f" ({', '.join(gate[:20])}{' ...' if len(gate) > 20 else ''})" if gate else '') + '.')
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


def cmd_import_findings(args):
    """Replace the ledger's findings with those in a JSON file and check them (D-053)."""
    catalog = load('controls.json')
    ledger = read_ledger(args.ledger)
    try:
        data = json.loads(Path(args.file).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise SystemExit(f'cannot read findings from {args.file}: {exc}')
    findings = data.get('findings') if isinstance(data, dict) else data
    if not isinstance(findings, list):
        raise SystemExit('the file must hold a JSON array of findings, or an object with a "findings" array')
    errors = []
    V._check_findings(catalog, {c['id']: c for c in catalog['checks']}, findings, errors)
    if errors:
        print('Not imported; fix these first:')
        print('\n'.join('  ' + e for e in errors))
        return 1
    ledger['findings'] = findings
    Path(args.ledger).write_text(json.dumps(ledger, indent=2) + '\n', encoding='utf-8')
    print(f'Imported {len(findings)} findings into {args.ledger}.')
    return 0


def upgrade_ledger(old, catalog, profiles, today=None):
    """Convert a 2.x ledger to schema 3 (D-037). Returns (ledger, notes)."""
    notes = []
    if not isinstance(old, dict) or not isinstance(old.get('results'), list):
        raise SystemExit('not a ledger (no results array)')
    schema = version_tuple(old.get('schema_version', '2.0'))
    if schema is None or schema[0] != 2:
        raise SystemExit(f"upgrade converts schema 2.x ledgers; this one is {old.get('schema_version')!r}")
    old_scope = old.get('scope') if isinstance(old.get('scope'), dict) else {}
    framework = old.get('framework_version') or '2.0.0'
    version = version_tuple(framework) or (2, 0, 0)
    name = old_scope.get('profile')
    if name not in profiles['profiles']:
        notes.append(f'scope.profile {name!r} is not a catalog profile; converted as baseline (full catalog).')
        name = 'baseline'
    known = profiles['profiles'][name]['stacks']
    stacks = [s for s in (old_scope.get('stacks') or []) if s in known]
    dropped = [s for s in (old_scope.get('stacks') or []) if s not in known]
    if dropped:
        notes.append('dropped stacks the profile does not have: ' + ', '.join(map(str, dropped)))
    ids = V.profile_controls(profiles, catalog, name, stacks, version)
    controls = {c['id']: c for c in catalog['checks']}
    old_rows = {r.get('id'): r for r in old['results'] if isinstance(r, dict)}
    results = [copy.deepcopy(old_rows[cid]) if cid in old_rows else new_row(cid) for cid in ids]
    added = [cid for cid in ids if cid not in old_rows]
    if added:
        notes.append('added NOT_TESTED rows for profile controls the old ledger lacked: ' + ', '.join(added))
    extra = [r for cid, r in old_rows.items() if cid in controls and cid not in ids
             and r.get('status', 'NOT_TESTED') != 'NOT_TESTED']
    results += copy.deepcopy(extra)
    reset = []
    for row in results:
        if row.get('status') != 'PASS':
            continue
        kinds = {e.get('kind') for e in row.get('evidence') or [] if isinstance(e, dict)}
        req, alt = mode_sets(controls[row['id']])
        if any(V.REQUIRED_KIND[m] not in kinds for m in req) or (alt and not any(V.REQUIRED_KIND[m] in kinds for m in alt)):
            row['status'] = 'NOT_TESTED'
            row['reason'] = f'Was PASS; evidence modes changed in framework 3.0.0 (D-036): now {modes_text(controls[row["id"]])}. Re-review.'
            reset.append(row['id'])
    if reset:
        notes.append('PASS results reset to NOT_TESTED because their evidence no longer meets the 3.0 modes: ' + ', '.join(reset))
    scope = dict(old_scope)
    scope['profile'], scope['stacks'] = name, stacks
    ledger = {
        'schema_version': LEDGER_SCHEMA,
        'framework_version': framework,
        'catalog_version': catalog['schema_version'],
        'scope': scope,
        'local_decision': old.get('local_decision', 'LOCAL_REVIEW_INCOMPLETE'),
        'external_decision': old.get('external_decision', 'EXTERNAL_EVIDENCE_INCOMPLETE'),
        'limitations': list(old.get('limitations') or []),
        'findings': copy.deepcopy(old.get('findings') or []),
        'results': results,
    }
    for key, value in old.items():  # keep any other top-level fields
        ledger.setdefault(key, copy.deepcopy(value))
    errors = V.validate(catalog, ledger, profiles)
    if ledger['local_decision'] != 'LOCAL_REVIEW_INCOMPLETE' and any('local decision' in e for e in errors):
        notes.append(f"local decision {ledger['local_decision']} withdrawn: the 3.0 completion rules are not met.")
        ledger['local_decision'] = 'LOCAL_REVIEW_INCOMPLETE'
    if ledger['external_decision'] != 'EXTERNAL_EVIDENCE_INCOMPLETE' and any('external decision' in e for e in errors):
        notes.append(f"external decision {ledger['external_decision']} withdrawn: external work is unresolved.")
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_INCOMPLETE'
    today = today or datetime.date.today().isoformat()
    ledger['limitations'].append(f"Converted on {today} from ledger schema {old.get('schema_version', '2.0')} "
                                 f"(framework {framework}) with tools/ledger.py upgrade."
                                 + (' ' + ' '.join(notes) if notes else ''))
    return ledger, notes


def cmd_upgrade(args):
    catalog, profiles = load('controls.json'), load('profiles.json')
    try:
        old = json.loads(Path(args.ledger).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise SystemExit(f'cannot read ledger {args.ledger}: {exc}')
    ledger, notes = upgrade_ledger(old, catalog, profiles)
    out = Path(args.out)
    if out.exists() and not args.force:
        raise SystemExit(f'{out} exists; use --force to overwrite')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(ledger, indent=2) + '\n', encoding='utf-8')
    print(f'Wrote {out} (schema {LEDGER_SCHEMA}, framework {ledger["framework_version"]}, {len(ledger["results"])} rows).')
    for note in notes:
        print('- ' + note)
    errors = V.validate(catalog, ledger, profiles)
    if errors:
        print('Fix these by hand, then validate:')
        for e in errors:
            print('  ' + e)
        return 1
    print('The converted ledger validates.')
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
    p = sub.add_parser('import-findings', help='replace the findings with those in a JSON file, after checking them')
    p.add_argument('ledger')
    p.add_argument('file')
    p.set_defaults(func=cmd_import_findings)
    p = sub.add_parser('upgrade', help='convert a 2.x ledger to schema 3')
    p.add_argument('ledger')
    p.add_argument('--out', required=True)
    p.add_argument('--force', action='store_true')
    p.set_defaults(func=cmd_upgrade)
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
