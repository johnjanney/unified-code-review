# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Shared fixtures for the standard-library test suite."""
import copy
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FW = ROOT / 'framework'
FILES = {'controls.json': FW / 'catalog' / 'controls.json',
         'profiles.json': FW / 'catalog' / 'profiles.json',
         'stats.json': FW / 'catalog' / 'stats.json',
         'assessment-template.json': FW / 'templates' / 'assessment-template.json'}
MODE_KIND = {'C': 'SOURCE_REVIEW', 'T': 'LOCAL_TEST', 'R': 'LOCAL_RUNTIME',
             'E': 'PROVIDED_EXTERNAL', 'H': 'HUMAN_DECISION', 'L': 'LOCAL_TOOL'}


def load_json(name):
    return json.loads((FILES.get(name, FW / name)).read_text(encoding='utf-8'))


def load_validator():
    spec = importlib.util.spec_from_file_location('validate_results', FW / 'tools' / 'validate_results.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CATALOG = load_json('controls.json')
TEMPLATE = load_json('assessment-template.json')
CONTROLS = {c['id']: c for c in CATALOG['checks']}


def template():
    return copy.deepcopy(TEMPLATE)


def evidence_for(control_id):
    return [{'kind': MODE_KIND[m], 'reference': 'app/x.py:10-20', 'summary': 'checked',
             'observed_result': 'exit 0', 'captured_at': '2026-12-08', 'target': 'staging',
             'tool': 'osv-scanner 2.0.0', 'command': 'osv-scanner scan source -r .'}
            for m in all_modes(CONTROLS[control_id])]


def all_modes(check):
    """Every mode a control names, required or alternative (R-13)."""
    return list(check['modes']['all']) + list(check['modes']['any'])


def is_local(check):
    local = set('CTR')
    req, alt = set(check['modes']['all']), set(check['modes']['any'])
    return req <= local and (not alt or bool(alt & local))


def passing_ledger():
    """A ledger in which every control passes with complete evidence."""
    ledger = template()
    ledger['scope'].update(repository='example', commit='abc123', assessed_version='abc123')
    for row in ledger['results']:
        row.update(status='PASS', reviewed_version='abc123', evidence=evidence_for(row['id']))
    ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE'
    ledger['external_decision'] = 'EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE'
    return ledger


def row(ledger, control_id):
    return next(r for r in ledger['results'] if r['id'] == control_id)
