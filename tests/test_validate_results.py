# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Tests for validate_results.py: every rule, every exit code, and robustness."""
import copy
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

V = h.load_validator()


def run(ledger):
    return V.validate(h.CATALOG, ledger)


class TestValidLedgers(unittest.TestCase):
    def test_shipped_template_is_valid(self):
        self.assertEqual(run(h.template()), [])

    def test_fully_passing_ledger_is_valid(self):
        self.assertEqual(run(h.passing_ledger()), [])

    def test_resolved_findings_allow_local_completion(self):
        ledger = h.passing_ledger()
        base = {'title': 't', 'location': 'a.py:1', 'severity': 'HIGH', 'severity_rationale': 'r',
                'confidence': 'CONFIRMED', 'controls': ['LOGIC-02']}
        ledger['findings'] = [dict(base, id='F1', status='FIXED', retest='Test passes.'),
                              dict(base, id='F2', status='DISPROVED', resolution='Server recomputes it.')]
        self.assertEqual(run(ledger), [])

    def test_external_and_human_controls_do_not_block_local_completion(self):
        ledger = h.passing_ledger()
        for r in ledger['results']:
            if not h.is_local(h.CONTROLS[r['id']]):
                r.update(status='NOT_TESTED', evidence=[])
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_INCOMPLETE'
        self.assertEqual(run(ledger), [])



class TestAlternativeModes(unittest.TestCase):
    """R-13: "all" modes are each required; one "any" mode is enough."""

    def ledger_with(self, cid, kinds):
        ledger = h.passing_ledger()
        row = next(r for r in ledger['results'] if r['id'] == cid)
        row['evidence'] = [e for e in h.evidence_for(cid) if e['kind'] in kinds]
        return ledger

    def test_one_alternative_is_enough(self):
        self.assertEqual(h.CONTROLS['SURFACE-09']['modes'], {'all': [], 'any': ['T', 'E']})
        self.assertEqual(run(self.ledger_with('SURFACE-09', {'LOCAL_TEST'})), [])
        self.assertEqual(run(self.ledger_with('SURFACE-09', {'PROVIDED_EXTERNAL'})), [])

    def test_missing_every_alternative_is_reported(self):
        errors = run(self.ledger_with('SURFACE-09', set()))
        self.assertIn('SURFACE-09: missing evidence kind, one of LOCAL_TEST, PROVIDED_EXTERNAL', errors)

    def test_required_mode_plus_alternative(self):
        errors = run(self.ledger_with('SECRET-07', {'SOURCE_REVIEW'}))
        self.assertIn('SECRET-07: missing evidence kind, one of PROVIDED_EXTERNAL, HUMAN_DECISION', errors)
        self.assertEqual(run(self.ledger_with('SECRET-07', {'SOURCE_REVIEW', 'HUMAN_DECISION'})), [])


class TestLocalToolEvidence(unittest.TestCase):
    """D-039: LOCAL_TOOL (mode L) is an alternative to supplied evidence for dependency advisories."""

    def ledger_with(self, cid, kinds):
        return TestAlternativeModes.ledger_with(self, cid, kinds)

    def test_dependency_advisory_controls_accept_a_tool_lookup(self):
        self.assertEqual(h.CONTROLS['INTEL-01']['modes'], {'all': [], 'any': ['E', 'L']})
        self.assertEqual(h.CONTROLS['INTEL-05']['modes'], {'all': ['C'], 'any': ['E', 'L']})
        self.assertEqual(run(self.ledger_with('INTEL-01', {'LOCAL_TOOL'})), [])
        self.assertEqual(run(self.ledger_with('INTEL-05', {'SOURCE_REVIEW', 'LOCAL_TOOL'})), [])

    def test_earlier_supplied_evidence_still_passes(self):
        self.assertEqual(run(self.ledger_with('INTEL-01', {'PROVIDED_EXTERNAL'})), [])
        self.assertEqual(run(self.ledger_with('INTEL-05', {'SOURCE_REVIEW', 'PROVIDED_EXTERNAL'})), [])

    def test_a_tool_lookup_never_replaces_code_review(self):
        errors = run(self.ledger_with('INTEL-05', {'LOCAL_TOOL'}))
        self.assertIn('INTEL-05: missing evidence kind SOURCE_REVIEW', errors)

    def test_a_clean_scan_alone_does_not_pass_other_controls(self):
        errors = run(self.ledger_with('SECRET-01', {'LOCAL_TOOL'}))
        self.assertIn('SECRET-01: missing evidence kind SOURCE_REVIEW', errors)
        self.assertEqual([c['id'] for c in h.CATALOG['checks'] if 'L' in h.all_modes(c)], ['INTEL-01', 'INTEL-05'])

    def test_tool_evidence_needs_its_fields(self):
        for field in ('tool', 'command', 'captured_at', 'observed_result'):
            ledger = self.ledger_with('INTEL-01', {'LOCAL_TOOL'})
            row = next(r for r in ledger['results'] if r['id'] == 'INTEL-01')
            row['evidence'][0][field] = ' '
            self.assertIn('INTEL-01: tool evidence needs tool, command, captured_at, and observed_result',
                          run(ledger), field)

    def test_tool_modes_are_not_local_so_the_gate_is_unchanged(self):
        self.assertFalse(h.is_local(h.CONTROLS['INTEL-01']))
        self.assertFalse(h.is_local(h.CONTROLS['INTEL-05']))
        ledger = h.passing_ledger()
        row = next(r for r in ledger['results'] if r['id'] == 'INTEL-01')
        row.update(status='NOT_TESTED', evidence=[], reviewed_version=None)
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_INCOMPLETE'
        self.assertEqual(run(ledger), [])

    def test_advisory_controls_still_count_as_external_work(self):
        ledger = h.passing_ledger()
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE'
        self.assertEqual(run(ledger), [])
        row = next(r for r in ledger['results'] if r['id'] == 'INTEL-01')
        row.update(status='NOT_TESTED', evidence=[], reviewed_version=None)
        self.assertIn('external decision claims completion with unresolved external work', run(ledger))

    def test_controls_a_human_can_settle_are_not_external_work(self):
        ledger = h.passing_ledger()
        ledger['external_decision'] = 'EXTERNAL_EVIDENCE_COMPLETE_WITHIN_SCOPE'
        row = next(r for r in ledger['results'] if r['id'] == 'SECRET-07')
        row.update(status='NOT_TESTED', evidence=[], reviewed_version=None)
        self.assertNotIn('external decision claims completion with unresolved external work', run(ledger))

class TestResultRules(unittest.TestCase):
    def test_results_must_be_array(self):
        ledger = h.template()
        ledger['results'] = {}
        self.assertEqual(run(ledger), ['results must be an array'])

    def test_each_result_must_be_object(self):
        ledger = h.template()
        ledger['results'][0] = 'SCOPE-01'
        self.assertEqual(run(ledger), ['each result must be an object'])

    def test_each_result_needs_string_id(self):
        ledger = h.template()
        ledger['results'][0]['id'] = 7
        self.assertEqual(run(ledger), ['each result needs a string id'])

    def test_duplicate_ids(self):
        ledger = h.template()
        ledger['results'].append(copy.deepcopy(ledger['results'][0]))
        self.assertIn('duplicate result IDs', run(ledger))

    def test_missing_and_unknown_ids(self):
        ledger = h.template()
        ledger['results'].pop(0)
        self.assertIn('missing result rows for profile baseline: 1 (first: SCOPE-01)', run(ledger))
        ledger = h.template()
        ledger['results'][0]['id'] = 'NOPE-01'
        self.assertIn('unknown result IDs: NOPE-01', run(ledger))

    def test_invalid_status(self):
        ledger = h.template()
        h.row(ledger, 'SCOPE-01')['status'] = 'DONE'
        self.assertIn('SCOPE-01: invalid status', run(ledger))

    def test_reason_required_for_fail_na_blocked_only(self):
        for status in ('FAIL', 'NOT_APPLICABLE', 'BLOCKED'):
            ledger = h.template()
            h.row(ledger, 'SCOPE-01')['status'] = status
            self.assertIn('SCOPE-01: result requires a reason', run(ledger), status)
            h.row(ledger, 'SCOPE-01')['reason'] = 'why'
            self.assertNotIn('SCOPE-01: result requires a reason', run(ledger), status)
        ledger = h.template()  # NOT_TESTED needs no reason
        self.assertEqual(run(ledger), [])

    def test_evidence_must_be_array_of_objects(self):
        for bad in ({}, 'x', ['x']):
            ledger = h.template()
            h.row(ledger, 'SCOPE-01')['evidence'] = bad
            self.assertIn('SCOPE-01: evidence must be an array of objects', run(ledger))


class TestPassRules(unittest.TestCase):
    def test_pass_needs_versions(self):
        ledger = h.passing_ledger()
        h.row(ledger, 'SCOPE-01')['reviewed_version'] = None
        self.assertIn('SCOPE-01: PASS needs recorded version and scope commit', run(ledger))
        ledger = h.passing_ledger()
        ledger['scope']['commit'] = None
        self.assertIn('SCOPE-01: PASS needs recorded version and scope commit', run(ledger))

    def test_version_mismatch(self):
        ledger = h.passing_ledger()
        h.row(ledger, 'SCOPE-01')['reviewed_version'] = 'other'
        self.assertIn('SCOPE-01: evidence version differs from assessed version', run(ledger))

    def test_every_mode_needs_its_evidence_kind(self):
        for cid, kind in (('AUTHN-01', 'LOCAL_TEST'), ('AUTHN-01', 'SOURCE_REVIEW'),
                          ('IAC-07', 'PROVIDED_EXTERNAL'), ('UI-01', 'LOCAL_RUNTIME'),
                          ('PRIVACY-06', 'HUMAN_DECISION')):
            ledger = h.passing_ledger()
            r = h.row(ledger, cid)
            r['evidence'] = [e for e in r['evidence'] if e['kind'] != kind]
            self.assertIn(f'{cid}: missing evidence kind {kind}', run(ledger))

    def test_incomplete_evidence_object(self):
        for field in ('reference', 'summary'):
            ledger = h.passing_ledger()
            h.row(ledger, 'SCOPE-01')['evidence'][0][field] = ''
            self.assertIn('SCOPE-01: incomplete evidence object', run(ledger))
        ledger = h.passing_ledger()
        h.row(ledger, 'SCOPE-01')['evidence'].append({'kind': 'GUESS', 'reference': 'r', 'summary': 's'})
        self.assertIn('SCOPE-01: incomplete evidence object', run(ledger))

    def test_executed_evidence_needs_observed_result(self):
        ledger = h.passing_ledger()
        del h.row(ledger, 'AUTHN-01')['evidence'][1]['observed_result']
        self.assertIn('AUTHN-01: executed evidence needs observed_result', run(ledger))

    def test_external_evidence_needs_date_and_target(self):
        for field in ('captured_at', 'target'):
            ledger = h.passing_ledger()
            del h.row(ledger, 'IAC-07')['evidence'][0][field]
            self.assertIn('IAC-07: external evidence needs date and target', run(ledger))


class TestDecisionRules(unittest.TestCase):
    def test_local_completion_with_untested_local_control(self):
        ledger = h.passing_ledger()
        h.row(ledger, 'SCOPE-01').update(status='NOT_TESTED', evidence=[])
        self.assertIn('local decision claims completion with P0/P1 local controls not PASS or NOT_APPLICABLE: 1 (first: SCOPE-01)',
                      run(ledger))

    def test_local_completion_with_open_finding(self):
        ledger = h.passing_ledger()
        ledger['findings'] = [{'id': 'F1', 'status': 'OPEN', 'title': 't', 'location': 'a.py:1', 'severity': 'HIGH',
                               'severity_rationale': 'r', 'confidence': 'LIKELY', 'controls': ['LOGIC-02']}]
        self.assertIn('local decision claims completion with OPEN CRITICAL or HIGH findings: F1', run(ledger))

    def test_external_completion_with_unresolved_external_control(self):
        ledger = h.passing_ledger()
        h.row(ledger, 'IAC-07').update(status='BLOCKED', reason='no records', evidence=[])
        self.assertIn('external decision claims completion with unresolved external work', run(ledger))


class TestCrashFixes(unittest.TestCase):
    """Inputs that crashed the v2.0 validator now produce errors (V1, V2)."""

    def test_top_level_not_object(self):
        for bad in ([], 'x', 3, None):
            self.assertEqual(run(bad), ['ledger must be a JSON object'])

    def test_scope_not_object_with_pass(self):
        for bad in ('x', [], 5):
            ledger = h.passing_ledger()
            ledger['scope'] = bad
            errors = run(ledger)
            self.assertEqual(errors.count('scope must be an object'), 1)

    def test_scope_not_object_without_pass(self):
        ledger = h.template()
        ledger['scope'] = 'x'
        self.assertEqual(run(ledger), ['scope must be an object'])

    def test_non_iterable_findings(self):
        for bad in (None, 3, True):
            ledger = h.passing_ledger()
            ledger['findings'] = bad
            errors = run(ledger)
            self.assertIn('findings must be an array', errors)

    def test_unhashable_evidence_kind(self):
        ledger = h.passing_ledger()
        h.row(ledger, 'SCOPE-01')['evidence'][0]['kind'] = ['SOURCE_REVIEW']
        errors = run(ledger)
        self.assertIn('SCOPE-01: missing evidence kind SOURCE_REVIEW', errors)
        self.assertIn('SCOPE-01: incomplete evidence object', errors)

    def test_random_mutations_never_raise(self):
        values = [None, 0, 1, True, 'x', '', [], {}, [1], [{}], {'a': 1}, [{'kind': ['L']}],
                  'PASS', [{'status': 'OPEN'}]]
        rng = random.Random(20261208)
        bases = [h.template(), h.passing_ledger()]

        def paths(obj, prefix=()):
            yield prefix
            if isinstance(obj, dict):
                for k, v in obj.items():
                    yield from paths(v, prefix + (k,))
            elif isinstance(obj, list):
                items = list(enumerate(obj))
                for i, v in items[:3] + items[-2:]:
                    yield from paths(v, prefix + (i,))

        for _ in range(1500):
            ledger = copy.deepcopy(rng.choice(bases))
            for _ in range(rng.randint(1, 3)):
                p = rng.choice(list(paths(ledger)))
                if not p:
                    ledger = copy.deepcopy(rng.choice(values))
                    break
                target = ledger
                for k in p[:-1]:
                    target = target[k]
                target[p[-1]] = copy.deepcopy(rng.choice(values))
            try:
                result = run(ledger)
            except Exception as exc:  # pragma: no cover - failure path
                self.fail(f'validator raised {exc!r} for {json.dumps(ledger)[:300]}')
            self.assertIsInstance(result, list)


class TestCommandLine(unittest.TestCase):
    def cli(self, *args):
        proc = subprocess.run([sys.executable, str(h.FW / 'tools' / 'validate_results.py'), *args],
                              capture_output=True, text=True)
        self.assertNotIn('Traceback', proc.stdout + proc.stderr)
        return proc

    def write(self, directory, content):
        path = Path(directory) / 'ledger.json'
        path.write_text(content, encoding='utf-8')
        return str(path)

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.cli(str(h.FW / 'templates' / 'assessment-template.json')).returncode, 0)
            bad = h.template()
            bad['results'].pop(0)
            self.assertEqual(self.cli(self.write(d, json.dumps(bad))).returncode, 1)
            self.assertEqual(self.cli(self.write(d, '[]')).returncode, 2)
            self.assertEqual(self.cli(self.write(d, '{not json')).returncode, 2)
            self.assertEqual(self.cli(self.write(d, '[' * 100000)).returncode, 2)
            self.assertEqual(self.cli(str(Path(d) / 'missing.json')).returncode, 2)
            self.assertEqual(self.cli().returncode, 2)


if __name__ == '__main__':
    unittest.main()
