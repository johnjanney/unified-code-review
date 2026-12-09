# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Validate evidence-ledger structure. This is not an application security scanner.

Usage: python3 tools/validate_results.py LEDGER.json

Exit codes:
  0  ledger structure valid
  1  format or evidence errors found
  2  ledger could not be validated (missing/unreadable file, invalid JSON,
     top level not a JSON object, or unusable controls.json)

Version awareness (D-026): a ledger must contain a row for every control that
existed in the framework version it records (`framework_version`; missing means
2.0.0). Controls added later (`added_in`) may be present but are not required.
Finding structure (V4) is checked for ledgers from framework 2.1.0 onward.
"""
import datetime
import json
import re
from pathlib import Path
import sys

REQUIRED_KIND = {'C': 'SOURCE_REVIEW', 'T': 'LOCAL_TEST', 'R': 'LOCAL_RUNTIME',
                 'E': 'PROVIDED_EXTERNAL', 'H': 'HUMAN_DECISION'}
RESOLVED_FINDING = ('FIXED', 'DISPROVED')
FINDING_SCHEMA_FROM = (2, 1, 0)
_VERSION = re.compile(r'(\d+)\.(\d+)(?:\.(\d+))?')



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

def parse_version(value):
    """Return (major, minor, patch) for 'X.Y' or 'X.Y.Z', else None."""
    if not isinstance(value, str):
        return None
    m = _VERSION.fullmatch(value)
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)


def profile_controls(profiles, name, stacks, version=None):
    """Ordered control IDs for a profile plus the given stacks, or None if unknown.

    With a version tuple, members that joined the profile in a later framework
    version (profile "joined" map, D-032) are left out, so older ledgers keep
    the profile they were made with."""
    if not isinstance(profiles, dict):
        return None
    profile = profiles.get('profiles', {}).get(name)
    if not isinstance(profile, dict):
        return None
    ids = list(profile.get('core', []))
    for stack in stacks:
        for cid in profile.get('stacks', {}).get(stack, {}).get('add', []):
            if cid not in ids:
                ids.append(cid)
    joined = profile.get('joined', {})
    if version is not None and isinstance(joined, dict):
        ids = [cid for cid in ids if (parse_version(joined.get(cid)) or (0, 0, 0)) <= version]
    return ids


def _check_findings(catalog, controls, findings, errors):
    seen = set()
    for index, f in enumerate(findings):
        if not isinstance(f, dict):
            errors.append(f'finding #{index + 1}: must be an object')
            continue
        fid = f.get('id')
        label = fid if isinstance(fid, str) and fid else f'finding #{index + 1}'
        if not isinstance(fid, str) or not fid:
            errors.append(f'{label}: needs a string id')
        elif fid in seen:
            errors.append(f'{label}: duplicate finding id')
        else:
            seen.add(fid)
        for field in ('title', 'location', 'severity_rationale'):
            if not isinstance(f.get(field), str) or not f.get(field).strip():
                errors.append(f'{label}: needs {field}')
        if f.get('status') not in catalog['finding_statuses']:
            errors.append(f'{label}: status must be one of ' + ', '.join(catalog['finding_statuses']))
        if f.get('severity') not in catalog['severities']:
            errors.append(f'{label}: severity must be one of ' + ', '.join(catalog['severities']))
        if f.get('confidence') not in catalog['confidence_levels']:
            errors.append(f'{label}: confidence must be one of ' + ', '.join(catalog['confidence_levels']))
        linked = f.get('controls')
        if not isinstance(linked, list) or not linked or not all(isinstance(c, str) for c in linked):
            errors.append(f'{label}: controls must be a non-empty array of control IDs')
        else:
            unknown = [c for c in linked if c not in controls]
            if unknown:
                errors.append(f'{label}: unknown control IDs ' + ', '.join(unknown))
        status = f.get('status')
        if status == 'FIXED' and not (isinstance(f.get('retest'), str) and f['retest'].strip()):
            errors.append(f'{label}: FIXED needs retest')
        if status in ('DISPROVED', 'ACCEPTED_RISK') and not (
                isinstance(f.get('resolution'), str) and f['resolution'].strip()):
            errors.append(f'{label}: {status} needs resolution')
        if status == 'ACCEPTED_RISK':
            if not (isinstance(f.get('risk_owner'), str) and f['risk_owner'].strip()):
                errors.append(f'{label}: ACCEPTED_RISK needs risk_owner')
            try:
                datetime.date.fromisoformat(f.get('risk_expires'))
            except (TypeError, ValueError):
                errors.append(f'{label}: ACCEPTED_RISK needs risk_expires as YYYY-MM-DD')


def validate(catalog, report, profiles=None):
    if not isinstance(report, dict):
        return ['ledger must be a JSON object']
    errors = []
    controls = {c['id']: c for c in catalog['checks']}
    rows = report.get('results', [])
    if not isinstance(rows, list):
        return ['results must be an array']
    if any(not isinstance(r, dict) for r in rows):
        return ['each result must be an object']
    ids = [r.get('id') for r in rows]
    if any(not isinstance(i, str) for i in ids):
        return ['each result needs a string id']

    catalog_version = parse_version(catalog.get('framework_version', '2.0.0')) or (2, 0, 0)
    raw_version = report.get('framework_version')
    ledger_version = (2, 0, 0) if raw_version is None else parse_version(raw_version)
    if ledger_version is None:
        errors.append('framework_version must look like MAJOR.MINOR.PATCH')
        ledger_version = (2, 0, 0)
    elif ledger_version > catalog_version:
        errors.append('ledger framework_version %s is newer than this catalog (%s); validate it with a matching framework release'
                      % (raw_version, catalog.get('framework_version')))
    required = {cid for cid, c in controls.items()
                if (parse_version(c.get('added_in', '2.0.0')) or (2, 0, 0)) <= ledger_version}

    if len(ids) != len(set(ids)):
        errors.append('duplicate result IDs')
    unknown = sorted(set(ids) - set(controls))
    missing = [cid for cid in controls if cid in required and cid not in set(ids)]
    if unknown or missing:
        errors.append('result IDs do not match catalog')
        if missing:
            errors.append('missing result rows: %d (first: %s)' % (len(missing), missing[0]))
        if unknown:
            errors.append('unknown result IDs: ' + ', '.join(unknown[:5]))

    scope = report.get('scope', {})
    scope_ok = isinstance(scope, dict)
    for r in rows:
        cid = r['id']
        c = controls.get(cid)
        if not c:
            continue
        status = r.get('status')
        if status not in catalog['statuses']:
            errors.append(cid + ': invalid status')
        if status in ('NOT_APPLICABLE', 'BLOCKED', 'FAIL') and not r.get('reason'):
            errors.append(cid + ': result requires a reason')
        ev = r.get('evidence', [])
        if not isinstance(ev, list) or any(not isinstance(e, dict) for e in ev):
            errors.append(cid + ': evidence must be an array of objects')
            continue
        if status == 'PASS':
            if not r.get('reviewed_version'):
                errors.append(cid + ': PASS needs recorded version and scope commit')
            elif not scope_ok:
                if 'scope must be an object' not in errors:
                    errors.append('scope must be an object')
            elif not scope.get('commit') or not scope.get('assessed_version'):
                errors.append(cid + ': PASS needs recorded version and scope commit')
            elif r.get('reviewed_version') != scope.get('assessed_version'):
                errors.append(cid + ': evidence version differs from assessed version')
            # Only hashable string kinds can satisfy a mode; anything else is
            # reported below as an incomplete evidence object.
            kinds = {k for k in (e.get('kind') for e in ev) if isinstance(k, str)}
            req, alt = mode_sets(c)
            for mode in req:
                if REQUIRED_KIND[mode] not in kinds:
                    errors.append(cid + ': missing evidence kind ' + REQUIRED_KIND[mode])
            if alt and not any(REQUIRED_KIND[m] in kinds for m in alt):
                errors.append(cid + ': missing evidence kind, one of ' + ', '.join(REQUIRED_KIND[m] for m in alt))
            for e in ev:
                if e.get('kind') not in catalog['evidence_levels'] or not e.get('reference') or not e.get('summary'):
                    errors.append(cid + ': incomplete evidence object')
                if e.get('kind') in ('LOCAL_TEST', 'LOCAL_RUNTIME') and not e.get('observed_result'):
                    errors.append(cid + ': executed evidence needs observed_result')
                if e.get('kind') == 'PROVIDED_EXTERNAL' and (not e.get('captured_at') or not e.get('target')):
                    errors.append(cid + ': external evidence needs date and target')

    # Findings: iterable values keep their v2.0 meaning; non-iterables are errors.
    try:
        findings = list(report.get('findings', []))
    except TypeError:
        errors.append('findings must be an array')
        findings = None
    if findings is not None and ledger_version >= FINDING_SCHEMA_FROM:
        if not isinstance(report.get('findings', []), list):
            errors.append('findings must be an array')
        _check_findings(catalog, controls, findings, errors)
    unresolved = findings is None or any(
        f.get('status') not in RESOLVED_FINDING for f in findings if isinstance(f, dict))

    # Decisions (V3).
    decisions = catalog.get('decisions', {})
    local_decision = report.get('local_decision')
    external_decision = report.get('external_decision')
    if local_decision not in decisions.get('local', []):
        errors.append('local_decision must be one of ' + ', '.join(decisions.get('local', [])))
    if external_decision not in decisions.get('external', []):
        errors.append('external_decision must be one of ' + ', '.join(decisions.get('external', [])))

    by_id = {r['id']: r for r in rows}
    local = [r for r in rows if r['id'] in controls and is_local(controls[r['id']])]
    local_complete = all(r.get('status') in ('PASS', 'NOT_APPLICABLE') for r in local) and bool(local)
    if local_decision == 'LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE' and (not local_complete or unresolved):
        errors.append('local decision claims completion with unresolved local work or findings')
    if local_decision == 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE':
        name = scope.get('profile') if scope_ok else None
        stacks = scope.get('stacks', []) if scope_ok else []
        if not isinstance(stacks, list) or not all(isinstance(s, str) for s in stacks):
            errors.append('scope.stacks must be an array of stack names')
            stacks = []
        known_stacks = {}
        if isinstance(profiles, dict) and isinstance(name, str):
            known_stacks = profiles.get('profiles', {}).get(name, {}).get('stacks', {})
        wanted = profile_controls(profiles, name, [s for s in stacks if s in known_stacks], ledger_version)
        if wanted is None:
            errors.append('profile completion needs scope.profile naming a profile in profiles.json')
        else:
            for s in stacks:
                if s not in known_stacks:
                    errors.append(f'unknown stack {s!r} for profile {name!r}')
            open_work = [cid for cid in wanted
                         if by_id.get(cid, {}).get('status') not in ('PASS', 'NOT_APPLICABLE')]
            if open_work or unresolved:
                errors.append('local decision claims profile completion with unresolved profile work or findings')

    ext = [r for r in rows if r['id'] in controls and 'E' in mode_sets(controls[r['id']])[0]]
    if external_decision == 'EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE' and any(
            r.get('status') not in ('PASS', 'NOT_APPLICABLE') for r in ext):
        errors.append('external decision claims completion with unresolved external work')
    return errors


def load_profiles(here):
    path = here.parent / 'catalog' / 'profiles.json'
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding='utf-8'))


def main(argv):
    if len(argv) != 2:
        print('Usage: python3 tools/validate_results.py LEDGER.json')
        return 2
    here = Path(__file__).resolve().parent
    try:
        cat = json.loads((here.parent / 'catalog' / 'controls.json').read_text(encoding='utf-8'))
        if not isinstance(cat, dict) or not isinstance(cat.get('checks'), list):
            raise ValueError('controls.json is not a valid catalog')
        profiles = load_profiles(here)
        report = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    except (OSError, ValueError, RecursionError) as exc:
        print('Ledger could not be validated: ' + str(exc))
        return 2
    if not isinstance(report, dict):
        print('Ledger could not be validated: top level must be a JSON object')
        return 2
    errors = validate(cat, report, profiles)
    if errors:
        print('Ledger format/evidence errors:\n' + '\n'.join(errors))
        return 1
    print('Ledger structure valid. This does not verify evidence or assess application code.')
    print('Recorded local decision: ' + str(report.get('local_decision')))
    print('Recorded external decision: ' + str(report.get('external_decision')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
