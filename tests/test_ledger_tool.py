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

_spec = importlib.util.spec_from_file_location('ledger_tool', h.ROOT / 'tools' / 'ledger.py')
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
        template = (h.ROOT / 'templates' / 'REPORT-TEMPLATE.md').read_text()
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


class TestTemplates(unittest.TestCase):
    def test_finding_example_passes_v4(self):
        text = (h.ROOT / 'templates' / 'FINDING-TEMPLATE.md').read_text()
        example = json.loads(re.search(r'```json\n(.*?)```', text, flags=re.S).group(1))
        ledger = h.template()
        ledger['framework_version'] = '2.1.0'
        ledger['findings'] = [example]
        catalog = dict(h.CATALOG, framework_version='2.1.0')
        self.assertEqual(V.validate(catalog, ledger), [])

    def test_template_value_lists_match_catalog(self):
        text = (h.ROOT / 'templates' / 'FINDING-TEMPLATE.md').read_text()
        for key in ('severities', 'confidence_levels', 'finding_statuses'):
            for value in h.CATALOG[key]:
                self.assertIn(f'`{value}`', text, value)


if __name__ == '__main__':
    unittest.main()
