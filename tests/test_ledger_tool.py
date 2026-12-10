# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Tests for tools/ledger.py (R-09) and the templates (R-07)."""
import contextlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

_spec = importlib.util.spec_from_file_location('ledger_tool', h.FW / 'tools' / 'ledger.py')
ledger_tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ledger_tool)
V = h.load_validator()
PROFILES = h.load_json('profiles.json')


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = ledger_tool.main([str(a) for a in argv])
    return code, out.getvalue()


class LedgerToolCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.path = self.dir / 'ledger.json'

    def tearDown(self):
        self.tmp.cleanup()

    def init(self, *extra):
        code, out = run('init', '--out', self.path, *extra)
        self.assertEqual(code, 0)
        return json.loads(self.path.read_text())

    def save(self, ledger):
        self.path.write_text(json.dumps(ledger))


class TestInit(LedgerToolCase):
    def test_plain_init_is_a_valid_ledger(self):
        ledger = self.init()
        self.assertEqual(ledger['framework_version'], h.CATALOG['framework_version'])
        self.assertEqual(V.validate(h.CATALOG, ledger, PROFILES), [])
        self.assertEqual(ledger['scope']['profile'], h.TEMPLATE['scope']['profile'])

    def test_profile_init_records_profile_and_stacks(self):
        ledger = self.init('--profile', 'vibe', '--stack', 'wordpress')
        self.assertEqual(ledger['scope']['profile'], 'vibe')
        self.assertEqual(ledger['scope']['stacks'], ['wordpress'])

    def test_repo_commit_read_without_changes(self):
        repo = self.dir / 'repo'
        repo.mkdir()
        git = ['git', '-C', str(repo), '-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
        if subprocess.run(git + ['init', '-q'], capture_output=True).returncode != 0:
            self.skipTest('git not available')
        (repo / 'a.txt').write_text('a')
        subprocess.run(git + ['add', '.'], check=True)
        subprocess.run(git + ['commit', '-qm', 'x'], check=True)
        head = subprocess.run(git + ['rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        ledger = self.init('--repo', repo)
        self.assertEqual(ledger['scope']['commit'], head)
        self.assertEqual(ledger['scope']['assessed_version'], head)
        self.assertEqual(ledger['scope']['repository'], 'repo')

    def test_refuses_overwrite_and_bad_names(self):
        self.init()
        with self.assertRaises(SystemExit):
            run('init', '--out', self.path)
        for extra in (['--profile', 'nope'], ['--profile', 'vibe', '--stack', 'cobol'], ['--stack', 'wordpress']):
            with self.assertRaises(SystemExit):
                run('init', '--out', self.dir / 'other.json', *extra)


class TestProgressAndNext(LedgerToolCase):
    def test_next_follows_profile_order_and_skips_done(self):
        ledger = self.init('--profile', 'vibe')
        core = PROFILES['profiles']['vibe']['core']
        _, out = run('next', self.path, '--batch', '2')
        self.assertEqual(re.findall(r'^([A-Z]+-\d+) ', out, flags=re.M), core[:2])
        h.row(ledger, core[0])['status'] = 'NOT_APPLICABLE'
        self.save(ledger)
        _, out = run('next', self.path, '--batch', '2')
        self.assertEqual(re.findall(r'^([A-Z]+-\d+) ', out, flags=re.M), core[1:3])
        _, out = run('progress', self.path)
        joined = PROFILES['profiles']['vibe'].get('joined', {})
        current = tuple(int(x) for x in h.CATALOG['framework_version'].split('.'))
        members = [c for c in core if tuple(int(x) for x in joined.get(c, '0.0.0').split('.')) <= current]
        self.assertIn(f'1/{len(members)} controls done', out)

    def test_profile_members_follow_the_ledger_version(self):
        """A member that joined the profile later is not asked of older ledgers (D-032)."""
        ledger = self.init('--profile', 'vibe')
        ledger['framework_version'] = '2.1.0'
        self.save(ledger)
        _, out = run('next', self.path, '--batch', '200')
        self.assertNotIn('LOGIC-08', re.findall(r'^([A-Z]+-\d+) ', out, flags=re.M))
        ledger['framework_version'] = '2.2.0'
        self.save(ledger)
        _, out = run('next', self.path, '--batch', '200')
        self.assertIn('LOGIC-08', re.findall(r'^([A-Z]+-\d+) ', out, flags=re.M))

    def test_next_priority_filter(self):
        self.init()
        _, out = run('next', self.path, '--batch', '5', '--priority', 'P0')
        ids = re.findall(r'^([A-Z]+-\d+) ', out, flags=re.M)
        self.assertEqual(len(ids), 5)
        self.assertTrue(all(h.CONTROLS[i]['priority'] == 'P0' for i in ids))

    def test_bad_ledger_is_an_error_not_a_traceback(self):
        self.path.write_text('[1, 2]')
        with self.assertRaises(SystemExit):
            run('progress', self.path)


class TestReport(LedgerToolCase):
    def test_report_sections_and_findings(self):
        ledger = self.init('--profile', 'vibe', '--stack', 'wordpress')
        ledger['findings'] = [
            {'id': 'F-002', 'title': 'Low thing', 'severity': 'LOW', 'confidence': 'LIKELY', 'status': 'OPEN',
             'controls': ['ERROR-01'], 'location': 'a.php:1', 'severity_rationale': 'r'},
            {'id': 'F-001', 'title': 'Order | total from request', 'severity': 'HIGH', 'confidence': 'CONFIRMED',
             'status': 'OPEN', 'controls': ['LOGIC-02'], 'location': 'b.php:2', 'severity_rationale': 'r'},
        ]
        h.row(ledger, 'LOGIC-02').update(status='FAIL', reason='See F-001', finding_ids=['F-001'])
        self.save(ledger)
        _, text = run('report', self.path)
        headings = re.findall(r'^## (.+)$', text, flags=re.M)
        template = (h.FW / 'templates' / 'REPORT-TEMPLATE.md').read_text()
        self.assertEqual(headings, re.findall(r'^## (\d\..+)$', template, flags=re.M))
        self.assertLess(text.index('| F-001 |'), text.index('| F-002 |'))
        self.assertIn('Order \\| total from request', text)
        self.assertIn('| LOGIC-02 | FAIL | See F-001 | F-001 |', text)
        self.assertIn('Not established by available evidence.', text)

    def test_report_to_file(self):
        self.init()
        out = self.dir / 'r' / 'REPORT.md'
        code, _ = run('report', self.path, '--out', out)
        self.assertEqual(code, 0)
        self.assertTrue(out.read_text().startswith('# Code review:'))


class TestLightProfile(LedgerToolCase):
    """The findings-only light profile (D-053)."""

    def light(self):
        ledger = self.init('--profile', 'light', '--stack', 'python')
        ledger['findings'] = [
            {'id': 'F-001', 'title': 'Download not scoped', 'severity': 'HIGH', 'confidence': 'LIKELY',
             'status': 'OPEN', 'controls': ['AUTHZ-02', 'FILES-07'], 'location': 'a.py:3', 'severity_rationale': 'r'},
            {'id': 'F-002', 'title': 'Disproved lead', 'severity': 'LOW', 'confidence': 'POSSIBLE',
             'status': 'DISPROVED', 'resolution': 'guarded', 'controls': ['INJECT-01'], 'location': 'b.py:9',
             'severity_rationale': 'r'},
        ]
        self.save(ledger)
        return ledger

    def test_init_has_no_rows_and_validates(self):
        ledger = self.light()
        self.assertEqual(ledger['results'], [])
        self.assertEqual(ledger['scope']['stacks'], ['python'])
        self.assertEqual(V.validate(h.CATALOG, ledger, PROFILES), [])

    def test_never_completes(self):
        ledger = self.light()
        ledger['findings'] = ledger['findings'][1:]
        ledger['local_decision'] = 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE'
        errors = V.validate(h.CATALOG, ledger, PROFILES)
        self.assertTrue(any('no completion claim' in e for e in errors), errors)

    def test_progress_next_and_report(self):
        self.light()
        _, out = run('progress', self.path)
        self.assertIn('findings only', out)
        self.assertIn('Controls named by findings: 2 (AUTHZ-02, FILES-07)', out)
        _, out = run('next', self.path)
        self.assertIn('no control list', out)
        _, text = run('report', self.path)
        headings = re.findall(r'^## (.+)$', text, flags=re.M)
        template = (h.FW / 'templates' / 'REPORT-TEMPLATE.md').read_text()
        self.assertEqual(headings, re.findall(r'^## (\d\..+)$', template, flags=re.M))
        self.assertIn('This is a light review', text)
        coverage = text[text.index('## 5.'):text.index('## 6.')]
        self.assertIn('| FILES-07 |', coverage)
        self.assertNotIn('INJECT-01', coverage)
        self.assertNotIn('block completion', text)

    def test_catalog_tool_prints_a_lookup_guide(self):
        spec = importlib.util.spec_from_file_location('catalog_tool', h.FW / 'tools' / 'catalog.py')
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(tool.main(['--profile', 'light', '--stack', 'python']), 0)
        text = out.getvalue()
        self.assertIn('no control list', text)
        self.assertIn('\nAUTHZ-02 ', text)
        self.assertIn('\nINJECT-03 ', text)  # a python stack control
        self.assertLess(len(text), 8000)

    def test_import_findings_checks_then_copies(self):
        self.light()
        good = self.dir / 'findings.json'
        good.write_text(json.dumps({'findings': json.loads(self.path.read_text())['findings'][:1]}))
        bad = self.dir / 'bad.json'
        bad.write_text(json.dumps([{'id': 'F-9', 'controls': ['NOPE-01']}]))
        code, out = run('import-findings', self.path, bad)
        self.assertEqual(code, 1)
        self.assertIn('unknown control IDs NOPE-01', out)
        self.assertEqual(len(json.loads(self.path.read_text())['findings']), 2)
        code, out = run('import-findings', self.path, good)
        self.assertEqual(code, 0)
        ledger = json.loads(self.path.read_text())
        self.assertEqual([f['id'] for f in ledger['findings']], ['F-001'])
        self.assertEqual(V.validate(h.CATALOG, ledger, PROFILES), [])

    def test_light_procedure_commands_exist(self):
        text = (h.FW / 'LIGHT.md').read_text(encoding='utf-8')
        for needed in ('--profile light', 'import-findings', 'validate_results.py', 'report', 'hunt-packs/',
                       'Correctness', 'findings-2.json', 'has not seen your findings'):
            self.assertIn(needed, text)

    def test_light_stacks_match_vibe_hunt_packs(self):
        light, vibe = PROFILES['profiles']['light'], PROFILES['profiles']['vibe']
        self.assertEqual({k: v['hunt_pack'] for k, v in light['stacks'].items()},
                         {k: v['hunt_pack'] for k, v in vibe['stacks'].items()})
        self.assertEqual(light['core'], [])
        self.assertTrue(all(v['add'] == [] for v in light['stacks'].values()))


class TestTemplates(unittest.TestCase):
    def test_finding_example_passes_v4(self):
        text = (h.FW / 'templates' / 'FINDING-TEMPLATE.md').read_text()
        example = json.loads(re.search(r'```json\n(.*?)```', text, flags=re.S).group(1))
        ledger = h.template()
        ledger['framework_version'] = '2.1.0'
        ledger['findings'] = [example]
        catalog = dict(h.CATALOG, framework_version='2.1.0')
        self.assertEqual(V.validate(catalog, ledger), [])

    def test_template_value_lists_match_catalog(self):
        text = (h.FW / 'templates' / 'FINDING-TEMPLATE.md').read_text()
        for key in ('severities', 'confidence_levels', 'finding_statuses'):
            for value in h.CATALOG[key]:
                self.assertIn(f'`{value}`', text, value)



def v2_ledger(profile='baseline', stacks=None, framework='2.1.1'):
    """A completed 2.x-style ledger: every catalog control as a row, all PASS with v2 evidence."""
    old_modes = {'TYPES-01': ['C'], 'CRYPTO-07': ['R'], 'BROWSER-08': ['R'], 'SECRET-07': ['C'],
                 'AUTHN-04': ['T'], 'SURFACE-09': ['T'], 'INTEL-01': ['E'], 'INTEL-05': ['C', 'E']}
    rows = []
    for c in h.CATALOG['checks']:
        modes = old_modes.get(c['id'], h.all_modes(c))
        ev = [{'kind': h.MODE_KIND[m], 'reference': 'a.py:1', 'summary': 's', 'observed_result': 'ok',
               'captured_at': '2026-12-01', 'target': 'staging'} for m in modes]
        rows.append({'id': c['id'], 'status': 'PASS', 'evidence': ev, 'finding_ids': [],
                     'reason': None, 'reviewed_version': 'abc123'})
    scope = {'repository': 'example', 'commit': 'abc123', 'assessed_version': 'abc123', 'profile': profile}
    if stacks is not None:
        scope['stacks'] = stacks
    return {'schema_version': '2.0', 'framework_version': framework, 'scope': scope,
            'local_decision': 'LOCAL_REVIEW_COMPLETE_WITHIN_SCOPE' if profile == 'baseline'
            else 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE',
            'external_decision': 'EXTERNAL_EVIDENCE_INCOMPLETE', 'limitations': ['old note'],
            'findings': [], 'results': rows}


class TestUpgrade(unittest.TestCase):
    def upgrade(self, old):
        return ledger_tool.upgrade_ledger(old, h.CATALOG, PROFILES, today='2026-12-09')

    def test_baseline_ledger_resets_passes_whose_modes_changed(self):
        new, notes = self.upgrade(v2_ledger())
        self.assertEqual(V.validate(h.CATALOG, new, PROFILES), [])
        self.assertEqual((new['schema_version'], new['catalog_version'], new['framework_version']),
                         ('3.0', h.CATALOG['schema_version'], '2.1.1'))
        reset = {r['id'] for r in new['results'] if r['status'] == 'NOT_TESTED'}
        # TYPES-01 (now T), CRYPTO-07 and BROWSER-08 (now E), SECRET-07 (needs E or H), AUTHN-04 (needs H).
        self.assertEqual(reset, {'TYPES-01', 'CRYPTO-07', 'BROWSER-08', 'SECRET-07', 'AUTHN-04'})
        self.assertIn('evidence modes changed', next(r for r in new['results'] if r['id'] == 'TYPES-01')['reason'])
        # TYPES-01 is a P1 local control, so the completion claim no longer holds.
        self.assertEqual(new['local_decision'], 'LOCAL_REVIEW_INCOMPLETE')
        self.assertEqual(new['limitations'][0], 'old note')
        self.assertTrue(new['limitations'][-1].startswith('Converted on 2026-12-09 from ledger schema 2.0 (framework 2.1.1)'))
        self.assertTrue(any('withdrawn' in n for n in notes))

    def test_vibe_ledger_keeps_its_profile_and_completion(self):
        old = v2_ledger('vibe', ['wordpress'])
        new, notes = self.upgrade(old)
        ids = [r['id'] for r in new['results']]
        expected = V.profile_controls(PROFILES, h.CATALOG, 'vibe', ['wordpress'], (2, 1, 1))
        self.assertEqual(ids[:len(expected)], expected)
        self.assertNotIn('LOGIC-08', expected)  # joined in 2.2.0; a 2.1.1 review did not need it
        self.assertEqual(new['local_decision'], 'LOCAL_REVIEW_COMPLETE_WITHIN_PROFILE')
        self.assertEqual(V.validate(h.CATALOG, new, PROFILES), [])

    def test_missing_profile_rows_are_added_and_untested_extras_dropped(self):
        old = v2_ledger('vibe', [], framework='2.2.0')
        old['results'] = [r for r in old['results'] if r['id'] != 'LOGIC-08']
        for r in old['results']:
            if r['id'] == 'MAINT-01':
                r.update(status='NOT_TESTED', evidence=[])
        new, notes = self.upgrade(old)
        ids = {r['id'] for r in new['results']}
        self.assertIn('LOGIC-08', ids)
        self.assertNotIn('MAINT-01', ids)
        self.assertIn('IAC-01', ids)  # a reviewed result outside the profile is kept
        self.assertEqual(new['local_decision'], 'LOCAL_REVIEW_INCOMPLETE')
        self.assertTrue(any('LOGIC-08' in n for n in notes))

    def test_unknown_profile_becomes_baseline_and_v3_input_is_refused(self):
        new, notes = self.upgrade(v2_ledger('custom'))
        self.assertEqual(new['scope']['profile'], 'baseline')
        self.assertTrue(any("'custom'" in n for n in notes))
        with self.assertRaises(SystemExit):
            self.upgrade(new)

    def test_command_reports_hand_fixes(self):
        old = v2_ledger()
        next(r for r in old['results'] if r['id'] == 'LOGIC-02').update(status='FAIL', reason='bad', evidence=[])
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp) / 'old.json', Path(tmp) / 'new.json'
            src.write_text(json.dumps(old))
            code, out = run('upgrade', src, '--out', dst)
            self.assertEqual(code, 1)
            self.assertIn('LOGIC-02: FAIL needs at least one linked finding', out)
            self.assertTrue(dst.is_file())

if __name__ == '__main__':
    unittest.main()
