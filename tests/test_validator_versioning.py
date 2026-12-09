# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Tests for version-aware validation (D-026), decision values (V3),
finding structure (V4, D-025) and profile completion (D-024)."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

V = h.load_validator()


def catalog_with_new_control():
    """The real catalog plus one synthetic control added in 9.1.0."""
    cat = copy.deepcopy(h.CATALOG)
    new = copy.deepcopy(h.CONTROLS['SCOPE-01'])
    new.update(id='SCOPE-99', added_in='9.1.0', requirement='Synthetic control for tests.')
    cat['checks'].append(new)
    cat['framework_version'] = '9.1.0'
    return cat


CAT21 = copy.deepcopy(h.CATALOG)
CAT21['framework_version'] = '2.1.0'  # catalog as released in 2.1.0


def good_finding(**overrides):
    f = {'id': 'F-001', 'title': 'Order total taken from request', 'status': 'OPEN',
         'severity': 'HIGH', 'severity_rationale': 'Any customer can underpay.',
         'confidence': 'LIKELY', 'controls': ['LOGIC-02'], 'location': 'src/cart.php:40-52'}
    f.update(overrides)
    return f


def v21(ledger):
    ledger['framework_version'] = '2.1.0'
    return ledger


class TestVersionAwareRows(unittest.TestCase):
    def test_old_ledger_need_not_list_newer_controls(self):
        ledger = h.template()
        ledger['framework_version'] = '9.0.0'
        self.assertEqual(V.validate(catalog_with_new_control(), ledger), [])

    def test_missing_version_means_2_0_0(self):
        ledger = h.template()
        del ledger['framework_version']
        self.assertEqual(V.validate(catalog_with_new_control(), ledger), [])

    def test_ledger_at_new_version_must_list_new_control(self):
        ledger = h.template()
        ledger['framework_version'] = '9.1.0'
        errors = V.validate(catalog_with_new_control(), ledger)
        self.assertIn('result IDs do not match catalog', errors)
        self.assertIn('missing result rows: 1 (first: SCOPE-99)', errors)

    def test_newer_rows_may_be_present_in_older_ledger(self):
        ledger = h.template()
        ledger['framework_version'] = '9.0.0'
        ledger['results'].append({'id': 'SCOPE-99', 'status': 'NOT_TESTED', 'evidence': [],
                                  'finding_ids': [], 'reason': None, 'reviewed_version': None})
        self.assertEqual(V.validate(catalog_with_new_control(), ledger), [])

    def test_unknown_ids_still_rejected(self):
        ledger = h.template()
        ledger['results'][0]['id'] = 'NOPE-01'
        errors = V.validate(h.CATALOG, ledger)
        self.assertIn('result IDs do not match catalog', errors)
        self.assertIn('unknown result IDs: NOPE-01', errors)

    def test_bad_and_future_versions(self):
        ledger = h.template()
        ledger['framework_version'] = 'two'
        self.assertIn('framework_version must look like MAJOR.MINOR.PATCH', V.validate(h.CATALOG, ledger))
        ledger['framework_version'] = '99.0.0'
        self.assertTrue(any('is newer than this catalog' in e for e in V.validate(h.CATALOG, ledger)))

    def test_parse_version(self):
        self.assertEqual(V.parse_version('2.0'), (2, 0, 0))
        self.assertEqual(V.parse_version('2.1.3'), (2, 1, 3))
        for bad in ('2', '2.x', 'v2.1.0', None, 2.1):
            self.assertIsNone(V.parse_version(bad))


class TestDecisionValues(unittest.TestCase):
    def test_invalid_or_missing_decisions(self):
        for field, label in (('local_decision', 'local_decision must be one of'),
                             ('external_decision', 'external_decision must be one of')):
            for bad in ('WHATEVER', None, 3):
                ledger = h.template()
                ledger[field] = bad
                self.assertTrue(any(e.startswith(label) for e in V.validate(h.CATALOG, ledger)), (field, bad))


class TestFindingStructure(unittest.TestCase):
    def test_v20_ledgers_keep_free_form_findings(self):
        ledger = h.template()
        ledger['framework_version'] = '2.0.1'
        ledger['findings'] = [{'status': 'OPEN'}, 'note']
        self.assertEqual(V.validate(CAT21, ledger), [])

    def test_good_findings_pass(self):
        ledger = v21(h.template())
        ledger['findings'] = [
            good_finding(),
            good_finding(id='F-002', status='FIXED', retest='Regression test test_cart_total passes.'),
            good_finding(id='F-003', status='DISPROVED', resolution='Price recomputed server-side in hook X.'),
            good_finding(id='F-004', status='ACCEPTED_RISK', resolution='Low-value store.',
                         risk_owner='Owner', risk_expires='2027-03-01'),
        ]
        self.assertEqual(V.validate(CAT21, ledger), [])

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
            ledger = v21(h.template())
            ledger['findings'] = [good_finding(**override)]
            self.assertIn(message, V.validate(CAT21, ledger), override)

    def test_duplicates_and_non_objects(self):
        ledger = v21(h.template())
        ledger['findings'] = [good_finding(), good_finding(), 'x']
        errors = V.validate(CAT21, ledger)
        self.assertIn('F-001: duplicate finding id', errors)
        self.assertIn('finding #3: must be an object', errors)

    def test_findings_must_be_list_from_2_1(self):
        ledger = v21(h.template())
        ledger['findings'] = {'F-001': good_finding()}
        self.assertIn('findings must be an array', V.validate(CAT21, ledger))

    def test_accepted_risk_does_not_resolve(self):
        ledger = v21(h.passing_ledger())
        ledger['findings'] = [good_finding(status='ACCEPTED_RISK', resolution='r', risk_owner='o',
                                           risk_expires='2027-01-01')]
        self.assertIn('local decision claims completion with unresolved local work or findings',
                      V.validate(CAT21, ledger))


PROFILES = {'profiles': {'mini': {'core': ['SCOPE-01', 'AUTHZ-02'],
                                  'stacks': {'web': {'add': ['BROWSER-01']}}}}}


class TestProfileDecision(unittest.TestCase):
    def ledger(self, stacks):
        ledger = h.template()
        ledger['scope'].update(profile='mini', stacks=stacks, commit='a', assessed_version='a')
        for cid in ('SCOPE-01', 'AUTHZ-02', 'BROWSER-01'):
            h.row(ledger, cid).update(status='PASS', reviewed_version='a', evidence=h.evidence_for(cid))
        ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE'
        return ledger

    def test_complete_profile(self):
        self.assertEqual(V.validate(h.CATALOG, self.ledger(['web']), PROFILES), [])

    def test_open_profile_control(self):
        ledger = self.ledger(['web'])
        h.row(ledger, 'BROWSER-01').update(status='NOT_TESTED', evidence=[])
        self.assertIn('local decision claims profile completion with unresolved profile work or findings',
                      V.validate(h.CATALOG, ledger, PROFILES))

    def test_stack_controls_only_required_when_stack_selected(self):
        ledger = self.ledger([])
        h.row(ledger, 'BROWSER-01').update(status='NOT_TESTED', evidence=[])
        self.assertEqual(V.validate(h.CATALOG, ledger, PROFILES), [])

    def test_unknown_profile_or_stack(self):
        ledger = self.ledger(['web', 'cobol'])
        self.assertIn("unknown stack 'cobol' for profile 'mini'", V.validate(h.CATALOG, ledger, PROFILES))
        ledger['scope']['profile'] = 'nope'
        self.assertIn('profile completion needs scope.profile naming a profile in profiles.json',
                      V.validate(h.CATALOG, ledger, PROFILES))
        self.assertIn('profile completion needs scope.profile naming a profile in profiles.json',
                      V.validate(h.CATALOG, self.ledger(['web']), None))

    def test_member_joined_later_is_required_only_from_its_version(self):
        profiles = {'profiles': {'mini': {'core': ['SCOPE-01', 'AUTHZ-02', 'LOGIC-08'],
                                          'joined': {'LOGIC-08': '2.2.0'},
                                          'stacks': {'web': {'add': ['BROWSER-01']}}}}}
        catalog = dict(h.CATALOG, framework_version='2.2.0')
        old = self.ledger(['web'])
        old['framework_version'] = '2.1.1'
        self.assertEqual(V.validate(catalog, old, profiles), [])
        new = self.ledger(['web'])
        new['framework_version'] = '2.2.0'
        self.assertIn('local decision claims profile completion with unresolved profile work or findings',
                      V.validate(catalog, new, profiles))
        h.row(new, 'LOGIC-08').update(status='PASS', reviewed_version='a', evidence=h.evidence_for('LOGIC-08'))
        self.assertEqual(V.validate(catalog, new, profiles), [])

    def test_open_finding_blocks_profile(self):
        ledger = self.ledger(['web'])
        ledger['findings'] = [{'status': 'OPEN'}]
        self.assertIn('local decision claims profile completion with unresolved profile work or findings',
                      V.validate(h.CATALOG, ledger, PROFILES))


class TestV20Compatibility(unittest.TestCase):
    """VERSIONING: no well-formed v2.0.x ledger may be rejected by a MINOR release."""
    @staticmethod
    def as_v201(ledger):
        ledger['framework_version'] = '2.0.1'
        ledger['results'] = [r for r in ledger['results'] if 'added_in' not in h.CONTROLS[r['id']]]
        return ledger

    def test_v201_template_still_valid(self):
        self.assertEqual(V.validate(h.CATALOG, self.as_v201(h.template())), [])

    def test_v201_completed_ledger_still_valid(self):
        self.assertEqual(V.validate(h.CATALOG, self.as_v201(h.passing_ledger())), [])

    def test_two_part_version_accepted(self):
        ledger = self.as_v201(h.template())
        ledger['framework_version'] = '2.0'
        self.assertEqual(V.validate(h.CATALOG, ledger), [])


if __name__ == '__main__':
    unittest.main()
