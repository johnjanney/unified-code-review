# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Validate evidence-ledger structure. This is not an application security scanner.

Usage: python3 validate_results.py LEDGER.json

Exit codes:
  0  ledger structure valid
  1  format or evidence errors found
  2  ledger could not be validated (missing/unreadable file, invalid JSON,
     top level not a JSON object, or unusable controls.json)
"""
import json
from pathlib import Path
import sys

REQUIRED_KIND = {'C': 'SOURCE_REVIEW', 'T': 'LOCAL_TEST', 'R': 'LOCAL_RUNTIME',
                 'E': 'PROVIDED_EXTERNAL', 'H': 'HUMAN_DECISION'}


def validate(catalog, report):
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
    if len(ids) != len(set(ids)):
        errors.append('duplicate result IDs')
    if set(ids) != set(controls):
        errors.append('result IDs do not match catalog')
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
            for mode in c['modes']:
                if REQUIRED_KIND[mode] not in kinds:
                    errors.append(cid + ': missing evidence kind ' + REQUIRED_KIND[mode])
            for e in ev:
                if e.get('kind') not in catalog['evidence_levels'] or not e.get('reference') or not e.get('summary'):
                    errors.append(cid + ': incomplete evidence object')
                if e.get('kind') in ('LOCAL_TEST', 'LOCAL_RUNTIME') and not e.get('observed_result'):
                    errors.append(cid + ': executed evidence needs observed_result')
                if e.get('kind') == 'PROVIDED_EXTERNAL' and (not e.get('captured_at') or not e.get('target')):
                    errors.append(cid + ': external evidence needs date and target')
    local = [r for r in rows if r.get('id') in controls
             and not any(m in controls[r['id']]['modes'] for m in ('E', 'H'))]
    local_complete = all(r.get('status') in ('PASS', 'NOT_APPLICABLE') for r in local) and bool(local)
    # v2.0 behavior is preserved for iterable values; values that cannot be
    # iterated at all (null, numbers, booleans) used to crash and are now an error.
    try:
        findings = list(report.get('findings', []))
    except TypeError:
        errors.append('findings must be an array')
        findings = None
    unresolved = findings is None or any(
        f.get('status') not in ('FIXED', 'DISPROVED') for f in findings if isinstance(f, dict))
    if report.get('local_decision') == 'LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE' and (not local_complete or unresolved):
        errors.append('local decision claims completion with unresolved local work or findings')
    ext = [r for r in rows if r.get('id') in controls and 'E' in controls[r['id']]['modes']]
    if report.get('external_decision') == 'EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE' and any(
            r.get('status') not in ('PASS', 'NOT_APPLICABLE') for r in ext):
        errors.append('external decision claims completion with unresolved external work')
    return errors


def main(argv):
    if len(argv) != 2:
        print('Usage: python3 validate_results.py LEDGER.json')
        return 2
    here = Path(__file__).resolve().parent
    try:
        cat = json.loads((here / 'controls.json').read_text(encoding='utf-8'))
        if not isinstance(cat, dict) or not isinstance(cat.get('checks'), list):
            raise ValueError('controls.json is not a valid catalog')
        report = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    except (OSError, ValueError, RecursionError) as exc:
        print('Ledger could not be validated: ' + str(exc))
        return 2
    if not isinstance(report, dict):
        print('Ledger could not be validated: top level must be a JSON object')
        return 2
    errors = validate(cat, report)
    if errors:
        print('Ledger format/evidence errors:\n' + '\n'.join(errors))
        return 1
    print('Ledger structure valid. This does not verify evidence or assess application code.')
    print('Recorded local decision: ' + str(report.get('local_decision')))
    print('Recorded external decision: ' + str(report.get('external_decision')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
