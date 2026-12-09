# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Ledger schema 3 (R-15, D-037): schema and catalog versions, profile-sized
ledgers, version-aware membership (D-026, D-032), decision values (V3),
finding structure (V4, D-025), finding links (V5), and the P0+P1 gate (D-017)."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

V = h.load_validator()
PROFILES = h.load_json('profiles.json')
VIBE = PROFILES['profiles']['vibe']


def run(ledger, catalog=None, profiles=None):
    return V.validate(catalog or h.CATALOG, ledger, profiles or PROFILES)


def good_finding(**overrides):
    f = {'id': 'F-001', 'title': 'Order total taken from request', 'status': 'OPEN',
         'severity': 'HIGH', 'severity_rationale': 'Any customer can underpay.',
         'confidence': 'LIKELY', 'controls': ['LOGIC-02'], 'location': 'src/cart.php:40-52'}
    f.update(overrides)
    return f


def vibe_ledger(stacks=(), status='PASS'):
    """A vibe ledger whose rows all have the given status (with complete evidence for PASS)."""
    ids = V.profile_controls(PROFILES, h.CATALOG, 'vibe', list(stacks), V.parse_version(h.CATALOG['framework_version']))
    ledger = h.template()
    ledger['scope'].update(profile='vibe', stacks=list(stacks), repository='example',
                           commit='abc123', assessed_version='abc123')
    ledger['results'] = []
    for cid in ids:
        row = {'id': cid, 'status': status, 'evidence': [], 'finding_ids': [], 'reason': 'r', 'reviewed_version': 'abc123'}
        if status == 'PASS':
            row['evidence'] = h.evidence_for(cid)
        ledger['results'].append(row)
    ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE'
    return ledger


def row(ledger, cid):
    return next(r for r in ledger['results'] if r['id'] == cid)


def ledger_for(profile, status='NOT_TESTED'):
    """A ledger for any profile, all rows NOT_TESTED (or PASS with evidence), decision incomplete."""
    ledger = vibe_ledger(status=status) if profile == 'vibe' else None
    if ledger is None:
        ids = V.profile_controls(PROFILES, h.CATALOG, profile, [], V.parse_version(h.CATALOG['framework_version']))
        ledger = h.template()
        ledger['scope'].update(profile=profile, stacks=[], repository='example', commit='abc123', assessed_version='abc123')
        ledger['results'] = [{'id': cid, 'status': status, 'evidence': h.evidence_for(cid) if status == 'PASS' else [],
                              'finding_ids': [], 'reason': None, 'reviewed_version': 'abc123' if status == 'PASS' else None}
                             for cid in ids]
    ledger['local_decision'] = 'LOCAL_REVIEW_INCOMPLETE'
    return ledger


class TestVersions(unittest.TestCase):
    def test_schema_2_is_refused_with_upgrade_hint(self):
        ledger = h.template()
        ledger['schema_version'] = '2.0'
        errors = run(ledger)
        self.assertEqual(len(errors), 1)
        self.assertIn('tools/ledger.py upgrade', errors[0])

    def test_catalog_major_must_match(self):
        ledger = h.template()
        ledger['catalog_version'] = '2.0'
        self.assertTrue(any(e.startswith("catalog_version '2.0' does not match") for e in run(ledger)))
        del ledger['catalog_version']
        self.assertTrue(any(e.startswith('catalog_version None does not match') for e in run(ledger)))

    def test_bad_and_future_framework_versions(self):
        ledger = h.template()
        ledger['framework_version'] = 'two'
        self.assertIn('framework_version must look like MAJOR.MINOR.PATCH', run(ledger))
        ledger['framework_version'] = '99.0.0'
        self.assertTrue(any('is newer than this catalog' in e for e in run(ledger)))

    def test_parse_version(self):
        self.assertEqual(V.parse_version('2.0'), (2, 0, 0))
        self.assertEqual(V.parse_version('2.1.3'), (2, 1, 3))
        for bad in ('2', '2.x', 'v2.1.0', None, 2.1):
            self.assertIsNone(V.parse_version(bad))

    def test_controls_added_later_are_required_only_from_their_version(self):
        cat = copy.deepcopy(h.CATALOG)
        new = copy.deepcopy(h.CONTROLS['SCOPE-01'])
        new.update(id='SCOPE-99', added_in='9.1.0', requirement='Synthetic control for tests.')
        cat['checks'].append(new)
        cat['framework_version'] = '9.1.0'
        ledger = h.template()
        ledger['framework_version'] = '9.0.0'
        self.assertEqual(run(ledger, cat), [])
        ledger['framework_version'] = '9.1.0'
        self.assertIn('missing result rows for profile baseline: 1 (first: SCOPE-99)', run(ledger, cat))

    def test_profile_members_that_joined_later_are_required_only_from_their_version(self):
        profiles = copy.deepcopy(PROFILES)
        vibe = profiles['profiles']['vibe']
        vibe['core'].append('MAINT-01')
        vibe['joined'] = dict(vibe.get('joined', {}), **{'MAINT-01': '9.1.0'})
        cat = copy.deepcopy(h.CATALOG)
        cat['framework_version'] = '9.1.0'
        ledger = vibe_ledger()
        ledger['framework_version'] = '9.0.0'
        self.assertEqual(run(ledger, cat, profiles), [])
        ledger['framework_version'] = '9.1.0'
        errors = run(ledger, cat, profiles)
        self.assertIn('missing result rows for profile vibe: 1 (first: MAINT-01)', errors)


class TestProfileRows(unittest.TestCase):
    def test_templates_are_profile_sized(self):
        self.assertEqual(len(h.TEMPLATE['results']), len(h.CATALOG['checks']))
        vibe = h.load_json('templates/assessment-template-vibe.json')
        self.assertEqual([r['id'] for r in vibe['results']], VIBE['core'])
        self.assertEqual(run(vibe), [])

    def test_missing_unknown_and_duplicate_rows(self):
        ledger = vibe_ledger()
        ledger['results'] = [r for r in ledger['results'] if r['id'] != 'GEN-01']
        self.assertIn('missing result rows for profile vibe: 1 (first: GEN-01)', run(ledger))
        ledger['results'].append(dict(ledger['results'][0], id='NOPE-01'))
        self.assertIn('unknown result IDs: NOPE-01', run(ledger))
        ledger['results'].append(ledger['results'][0])
        self.assertIn('duplicate result IDs', run(ledger))

    def test_rows_outside_the_profile_are_allowed(self):
        ledger = vibe_ledger()
        extra = {'id': 'MAINT-01', 'status': 'FAIL', 'evidence': [], 'finding_ids': ['F-001'],
                 'reason': 'Duplicated pricing logic.', 'reviewed_version': 'abc123'}
        ledger['results'].append(extra)
        ledger['findings'] = [good_finding(severity='LOW', controls=['MAINT-01'])]
        self.assertEqual(run(ledger), [])

    def test_stacks(self):
        ledger = vibe_ledger(['wordpress'])
        self.assertEqual(run(ledger), [])
        ledger['scope']['stacks'] = ['wordpress', 'cobol']
        self.assertIn("unknown stack 'cobol' for profile 'vibe'", run(ledger))
        ledger = vibe_ledger()
        ledger['scope']['stacks'] = ['wordpress']
        added = VIBE['stacks']['wordpress']['add']
        self.assertIn(f'missing result rows for profile vibe: {len(added)} (first: {added[0]})', run(ledger))

    def test_profile_must_exist(self):
        ledger = h.template()
        ledger['scope']['profile'] = 'quick'
        self.assertEqual(run(ledger), ['scope.profile must name a profile in catalog/profiles.json'])


class TestCompletionGate(unittest.TestCase):
    def test_complete_vibe_profile(self):
        self.assertEqual(run(vibe_ledger(['js-ts'])), [])

    def test_profile_decision_must_match_profile(self):
        ledger = vibe_ledger()
        ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE'
        self.assertIn('profile vibe completes with LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE, not LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE',
                      run(ledger))

    def test_open_p0_or_p1_local_control_blocks(self):
        ledger = vibe_ledger()
        row(ledger, 'AUTHZ-02').update(status='BLOCKED', evidence=[])
        self.assertIn('local decision claims completion with P0/P1 local controls not PASS or NOT_APPLICABLE: 1 (first: AUTHZ-02)',
                      run(ledger))

    def test_p2_controls_do_not_block(self):
        ledger = h.passing_ledger()
        p2 = [r for r in ledger['results'] if h.CONTROLS[r['id']]['priority'] == 'P2']
        self.assertTrue(p2)
        for r in p2:
            r.update(status='NOT_TESTED', evidence=[])
        self.assertEqual(run(ledger), [])

    def test_external_and_human_controls_do_not_block(self):
        ledger = h.passing_ledger()
        for r in ledger['results']:
            if not h.is_local(h.CONTROLS[r['id']]):
                r.update(status='NOT_TESTED', evidence=[])
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_INCOMPLETE'
        self.assertEqual(run(ledger), [])

    def test_open_critical_or_high_findings_block(self):
        for severity in ('CRITICAL', 'HIGH'):
            ledger = vibe_ledger()
            ledger['findings'] = [good_finding(severity=severity)]
            self.assertIn('local decision claims completion with OPEN CRITICAL or HIGH findings: F-001', run(ledger))

    def test_lower_severity_open_findings_and_accepted_high_risk_do_not_block(self):
        ledger = vibe_ledger()
        ledger['findings'] = [good_finding(severity='MEDIUM'),
                              good_finding(id='F-002', status='ACCEPTED_RISK', resolution='r',
                                           risk_owner='Owner', risk_expires='2027-01-01')]
        self.assertEqual(run(ledger), [])


class TestFindingLinks(unittest.TestCase):
    def test_fail_needs_a_linked_finding(self):
        ledger = h.template()
        row(ledger, 'LOGIC-02').update(status='FAIL', reason='Total from request.')
        self.assertIn('LOGIC-02: FAIL needs at least one linked finding', run(ledger))
        row(ledger, 'LOGIC-02')['finding_ids'] = ['F-001']
        self.assertIn('LOGIC-02: finding_ids name unknown findings F-001', run(ledger))
        ledger['findings'] = [good_finding()]
        self.assertEqual(run(ledger), [])

    def test_finding_ids_must_be_strings(self):
        ledger = h.template()
        row(ledger, 'SCOPE-01')['finding_ids'] = 'F-001'
        self.assertIn('SCOPE-01: finding_ids must be an array of finding IDs', run(ledger))


class TestDecisionValues(unittest.TestCase):
    def test_invalid_or_missing_decisions(self):
        for field, label in (('local_decision', 'local_decision must be one of'),
                             ('external_decision', 'external_decision must be one of')):
            for bad in ('WHATEVER', None, 3):
                ledger = h.template()
                ledger[field] = bad
                self.assertTrue(any(e.startswith(label) for e in run(ledger)), (field, bad))


class TestFindingStructure(unittest.TestCase):
    def test_good_findings_pass(self):
        ledger = h.template()
        ledger['findings'] = [
            good_finding(),
            good_finding(id='F-002', status='FIXED', retest='Regression test test_cart_total passes.'),
            good_finding(id='F-003', status='DISPROVED', resolution='Price recomputed server-side in hook X.'),
            good_finding(id='F-004', status='ACCEPTED_RISK', resolution='Low-value store.',
                         risk_owner='Owner', risk_expires='2027-03-01'),
        ]
        self.assertEqual(run(ledger), [])

    def test_each_rule(self):
        cases = [
            ({'id': ''}, 'finding #1: needs a string id'),
            ({'title': ' '}, 'F-001: needs title'),
            ({'location': None}, 'F-001: needs location'),
            ({'severity_rationale': ''}, 'F-001: needs severity_rationale'),
            ({'status': 'DONE'}, 'F-001: status must be one of OPEN, FIXED, DISPROVED, ACCEPTED_RISK'),
            ({'severity': 'SEVERE'}, 'F-001: severity must be one of CRITICAL, HIGH, MEDIUM, LOW, INFO'),
            ({'confidence': 'SURE'}, 'F-001: confidence must be one of CONFIRMED, LIKELY, POSSIBLE'),
            ({'controls': []}, 'F-001: controls must be a non-empty array of control IDs'),
            ({'controls': ['NOPE-01']}, 'F-001: unknown control IDs NOPE-01'),
            ({'status': 'FIXED'}, 'F-001: FIXED needs retest'),
            ({'status': 'DISPROVED'}, 'F-001: DISPROVED needs resolution'),
            ({'status': 'ACCEPTED_RISK', 'resolution': 'r', 'risk_expires': '2027-01-01'},
             'F-001: ACCEPTED_RISK needs risk_owner'),
            ({'status': 'ACCEPTED_RISK', 'resolution': 'r', 'risk_owner': 'o', 'risk_expires': 'soon'},
             'F-001: ACCEPTED_RISK needs risk_expires as YYYY-MM-DD'),
        ]
        for override, message in cases:
            ledger = h.template()
            ledger['findings'] = [good_finding(**override)]
            self.assertIn(message, run(ledger), override)

    def test_duplicates_non_objects_and_non_lists(self):
        ledger = h.template()
        ledger['findings'] = [good_finding(), good_finding(), 'x']
        errors = run(ledger)
        self.assertIn('F-001: duplicate finding id', errors)
        self.assertIn('finding #3: must be an object', errors)
        ledger['findings'] = {'F-001': good_finding()}
        self.assertIn('findings must be an array', run(ledger))




class TestProgressGate(unittest.TestCase):
    def test_progress_lists_p0_and_p1_local_controls_and_hint_paths_are_readable(self):
        import contextlib, importlib.util, io, os, tempfile
        spec = importlib.util.spec_from_file_location('ledger_tool_gate', h.FW / 'tools' / 'ledger.py')
        ledger = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ledger)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'l.json')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ledger.main(['init', '--profile', 'vibe', '--out', path])
            self.assertNotIn('../..', out.getvalue())
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ledger.main(['progress', path])
            vibe = ledger.profile_ids(PROFILES, 'vibe', [], catalog=h.CATALOG)
            gate = [i for i in vibe if h.CONTROLS[i]['priority'] in ('P0', 'P1') and h.is_local(h.CONTROLS[i])]
            self.assertIn(f'P0/P1 local controls blocking completion: {len(gate)}', out.getvalue())


class TestPerformanceProfile(unittest.TestCase):
    """D-043, D-046: opt-in performance profile whose gate covers every priority."""

    def test_new_perf_controls(self):
        new = [c for c in h.CATALOG['checks'] if c.get('added_in') == '3.1.0']
        self.assertEqual([c['id'] for c in new], [f'PERF-{n:02d}' for n in range(9, 16)])
        self.assertTrue(all(c['priority'] == 'P2' for c in new))
        self.assertEqual(h.CONTROLS['PERF-11']['modes'], {'all': ['C', 'R'], 'any': []})
        self.assertEqual(h.CONTROLS['PERF-14']['modes'], {'all': ['T'], 'any': []})

    def test_profile_lists_every_perf_control_and_gates_all_priorities(self):
        prof = PROFILES['profiles']['performance']
        perf = sorted(c['id'] for c in h.CATALOG['checks'] if c['category'] == 'PERF')
        self.assertEqual(sorted(prof['core']), perf)
        self.assertEqual(len(prof['core']), len(set(prof['core'])))
        self.assertEqual(prof['gate'], ['P0', 'P1', 'P2'])
        self.assertEqual(V.gate_priorities(prof), ('P0', 'P1', 'P2'))
        self.assertEqual(V.gate_priorities(PROFILES['profiles']['vibe']), ('P0', 'P1'))
        for name, p in PROFILES['profiles'].items():
            if 'gate' in p:
                self.assertTrue(set(p['gate']) <= {'P0', 'P1', 'P2'}, name)
        self.assertNotIn('PERF-09', PROFILES['profiles']['vibe']['core'])

    def test_p2_controls_block_a_performance_completion(self):
        ledger = ledger_for('performance')
        ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE'
        self.assertIn('local decision claims completion with P0/P1/P2 local controls not PASS or NOT_APPLICABLE: '
                      '15 (first: PERF-09)', V.validate(h.CATALOG, ledger, PROFILES))

    def test_older_ledgers_do_not_need_the_new_controls(self):
        ledger = ledger_for('baseline')
        ledger['framework_version'] = '3.0.0'
        ledger['results'] = [r for r in ledger['results'] if not r['id'].startswith('PERF-1')
                             and r['id'] != 'PERF-09']
        self.assertEqual(V.validate(h.CATALOG, ledger, PROFILES), [])

class TestSchemaDocuments(unittest.TestCase):
    """framework/schemas/*.schema.json document the formats; keep them in step with the catalog."""

    def schema(self, name):
        return h.load_json(f'schemas/{name}.schema.json')

    def test_ledger_schema_matches_catalog_values_and_template(self):
        s = self.schema('ledger')
        props = s['properties']
        self.assertTrue(set(s['required']) <= set(h.TEMPLATE))
        self.assertTrue(set(h.TEMPLATE) <= set(props))
        self.assertTrue(set(h.TEMPLATE['scope']) <= set(props['scope']['properties']))
        self.assertEqual(props['local_decision']['enum'], h.CATALOG['decisions']['local'])
        self.assertEqual(props['external_decision']['enum'], h.CATALOG['decisions']['external'])
        row = props['results']['items']['properties']
        self.assertEqual(row['status']['enum'], h.CATALOG['statuses'])
        self.assertEqual(row['evidence']['items']['properties']['kind']['enum'], h.CATALOG['evidence_levels'])
        f = props['findings']['items']['properties']
        self.assertEqual(f['status']['enum'], h.CATALOG['finding_statuses'])
        self.assertEqual(f['severity']['enum'], h.CATALOG['severities'])
        self.assertEqual(f['confidence']['enum'], h.CATALOG['confidence_levels'])
        self.assertTrue(set(h.TEMPLATE['results'][0]) <= set(row))

    def test_profile_and_catalog_schemas(self):
        p = self.schema('profiles')['properties']['profiles']['additionalProperties']
        for name, profile in PROFILES['profiles'].items():
            self.assertTrue(set(p['required']) <= set(profile), name)
            self.assertTrue(set(profile) <= set(p['properties']), name)
        c = self.schema('controls')['properties']['checks']['items']
        for check in h.CATALOG['checks'][:5]:
            self.assertTrue(set(c['required']) <= set(check))

if __name__ == '__main__':
    unittest.main()
