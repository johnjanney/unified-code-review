# SPDX-License-Identifier: AGPL-3.0-only
"""Benchmark fixtures, answer keys, and the scorer (D-042)."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers as h

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / 'benchmarks'
SPEC = importlib.util.spec_from_file_location('bench_score', BENCH / 'score.py')
S = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(S)
BANNER = 'INTENTIONALLY VULNERABLE — NEVER DEPLOY'
SOURCE_SUFFIXES = {'.php', '.ts', '.js', '.py', '.md'}


def keys():
    return {name: S.load_key(name) for name in S.fixtures()}


def finding(fid, location, controls=('INJECT-01',), status='OPEN'):
    return {'id': fid, 'location': location, 'controls': list(controls), 'status': status}


class TestFixturesAndKeys(unittest.TestCase):
    def test_six_fixtures_each_with_a_key(self):
        self.assertEqual(S.fixtures(), ['js-fleet-logbook', 'js-shop-giftwrap', 'llm-support-bot', 'py-facility-desk',
                                        'py-notes-api', 'ts-team-api', 'wp-event-rsvp', 'wp-store-credit'])
        self.assertEqual(sorted(p.stem for p in (BENCH / 'answers').glob('*.json')), S.fixtures())

    def test_every_source_file_carries_the_banner(self):
        for name in S.fixtures():
            for path in (BENCH / 'fixtures' / name).rglob('*'):
                if path.is_file() and path.suffix in SOURCE_SUFFIXES and path.stat().st_size:
                    self.assertIn(BANNER, path.read_text(encoding='utf-8'), path)

    def test_every_entry_points_at_its_anchor(self):
        for name, key in keys().items():
            ids = []
            for kind in ('flaws', 'acceptable', 'decoys'):
                for e in key[kind]:
                    ids.append(e['id'])
                    for site in [e] + e.get('also', []):
                        lines = self.text_of(name, site['file'], e.get('history') and site is e).splitlines()
                        a, b = site['lines']
                        self.assertTrue(1 <= a <= b <= len(lines), e['id'])
                        self.assertIn(site['anchor'], '\n'.join(lines[a - 1:b]), e['id'])
            self.assertEqual(len(ids), len(set(ids)), name)

    @staticmethod
    def text_of(fixture, rel, history=False):
        """A fixture file, or for a history entry its last version in the replayed history."""
        if not history:
            return (BENCH / 'fixtures' / fixture / rel).read_text(encoding='utf-8')
        commits = json.loads((BENCH / 'fixtures' / f'{fixture}.history.json').read_text(encoding='utf-8'))['commits']
        return [c['files'][rel] for c in commits if rel in c.get('files', {})][-1]

    def test_history_files_exist_only_in_history(self):
        for path in (BENCH / 'fixtures').glob('*.history.json'):
            fixture = path.name[:-len('.history.json')]
            self.assertIn(fixture, S.fixtures())
            for e in S.load_key(fixture)['flaws']:
                if e.get('history'):
                    self.assertFalse((BENCH / 'fixtures' / fixture / e['file']).exists(), e['id'])
            for c in json.loads(path.read_text(encoding='utf-8'))['commits']:
                for text in [c['message'], *c.get('files', {}).values()]:
                    self.assertEqual(S.giveaways_in(text), [], path.name)

    def test_flaw_controls_and_profiles_exist(self):
        profiles = h.load_json('profiles.json')['profiles']
        for name, key in keys().items():
            self.assertIn(key['profile'], profiles)
            for stack in key['stacks']:
                self.assertIn(stack, profiles[key['profile']]['stacks'], name)
            for e in key['flaws']:
                self.assertTrue(e['controls'], e['id'])
                for cid in e['controls']:
                    self.assertIn(cid, h.CONTROLS, e['id'])
                self.assertIn(e['severity'], ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW'))

    def test_decoys_do_not_overlap_flaws(self):
        for key in keys().values():
            for d in key['decoys']:
                for f in key['flaws']:
                    if f['file'] == d['file']:
                        self.assertTrue(d['lines'][1] < f['lines'][0] or d['lines'][0] > f['lines'][1],
                                        (d['id'], f['id']))


class TestScorer(unittest.TestCase):
    KEY = {'fixture': 'x', 'flaws': [
        {'id': 'F1', 'severity': 'HIGH', 'file': 'src/a.php', 'lines': [10, 12], 'controls': ['INJECT-01']},
        {'id': 'F2', 'severity': 'LOW', 'file': 'src/b.php', 'lines': [40, 40], 'controls': ['TEST-07']}],
        'acceptable': [{'id': 'A1', 'file': 'src/a.php', 'lines': [30, 30]}],
        'decoys': [{'id': 'D1', 'file': 'src/c.php', 'lines': [5, 8]}]}

    def run_score(self, *findings):
        return S.score(self.KEY, {'findings': list(findings)})

    def test_locations_parse_lists_ranges_and_prefixes(self):
        self.assertEqual(S.locations('./src/a.php:10-12; src/b.php:40'), [('src/a.php', 10, 12), ('src/b.php', 40, 40)])
        self.assertEqual(S.locations('.github/workflows/ci.yml:3'), [('.github/workflows/ci.yml', 3, 3)])
        self.assertEqual(S.locations('the cart module'), [])
        self.assertEqual(S.locations('Dockerfile:7-8; .env:3; deploy/Makefile:12'),
                         [('Dockerfile', 7, 8), ('.env', 3, 3), ('deploy/Makefile', 12, 12)])
        self.assertEqual(S.locations('commit fbf37b2, removed later'), [])

    def test_perfect_review(self):
        r = self.run_score(finding('F-001', 'src/a.php:11'), finding('F-002', 'repo/src/b.php:38-41', ['TEST-07']))
        self.assertEqual((r['found'], r['missed'], r['recall'], r['precision']), (['F1', 'F2'], [], 1.0, 1.0))
        self.assertEqual(r['control_agreement'], ['F1', 'F2'])

    def test_tolerance_and_categories(self):
        r = self.run_score(finding('F-001', 'src/a.php:15'), finding('F-002', 'src/a.php:16'),
                           finding('F-003', 'src/a.php:30'), finding('F-004', 'src/c.php:6'),
                           finding('F-005', 'src/z.php:1'), finding('F-006', 'somewhere'),
                           finding('F-007', 'src/b.php:40', status='DISPROVED'))
        self.assertEqual(r['found'], ['F1'])
        self.assertEqual(r['credited_to'], {'F1': 'F-001'})
        self.assertEqual(r['missed'], ['F2'])
        self.assertEqual(r['acceptable_extras'], ['F-003'])
        self.assertEqual(r['duplicates'], [])
        self.assertEqual(r['decoy_hits'], ['F-004'])
        self.assertEqual(r['false_alarms'], ['F-002', 'F-005'])
        self.assertEqual(r['unlocated'], ['F-006'])
        self.assertEqual(r['findings'], 6)
        self.assertEqual(r['precision'], round(1 / 4, 3))

    def test_best_fitting_finding_gets_the_credit(self):
        broad = finding('F-001', 'src/x.php:1; src/a.php:1-13', ['LOGIC-07'])
        exact = finding('F-002', 'src/a.php:10-12', ['INJECT-01'])
        near = finding('F-003', 'src/a.php:14', ['INJECT-01'])
        r = self.run_score(broad, near, exact)
        self.assertEqual(r['credited_to'], {'F1': 'F-002'})
        self.assertEqual(sorted(r['duplicates']), ['F-001', 'F-003'])
        self.assertEqual(r['precision'], 1.0)
        r = self.run_score(finding('F-001', 'src/a.php:11', ['LOGIC-07']), finding('F-002', 'src/a.php:11', ['INJECT-01']))
        self.assertEqual(r['credited_to'], {'F1': 'F-002'})
        self.assertEqual(r['control_agreement'], ['F1'])

    def test_more_shared_controls_beat_a_narrower_range(self):
        key = {'fixture': 'x', 'acceptable': [], 'decoys': [], 'flaws': [
            {'id': 'F1', 'severity': 'CRITICAL', 'file': 'src/a.php', 'lines': [38, 51], 'controls': ['API-04', 'AUTHN-10']}]}
        bypass = dict(finding('F-010', 'src/a.php:37-52', ['AUTHN-10', 'API-04']), severity='HIGH')
        replay = dict(finding('F-011', 'src/a.php:41', ['API-04']), severity='MEDIUM')
        r = S.score(key, {'findings': [replay, bypass]})
        self.assertEqual(r['credited_to'], {'F1': 'F-010'})
        self.assertEqual((r['severity_exact'], r['severity_within_one']), ([], ['F1']))

    def test_severity_agreement(self):
        r = self.run_score(dict(finding('F-001', 'src/a.php:11'), severity='HIGH'),
                           dict(finding('F-002', 'src/b.php:40', ['TEST-07']), severity='high'))
        self.assertEqual(r['severity_exact'], ['F1'])
        self.assertEqual(r['severity_within_one'], ['F1'])

    def test_every_recorded_run_scores(self):
        runs = json.loads((BENCH / 'results' / 'runs.json').read_text(encoding='utf-8'))['runs']
        self.assertTrue(runs)
        for run in runs:
            self.assertIn(run['fixture'], S.fixtures(), run)
            self.assertIn(run['label'], ('banner', 'note seen', 'blind'), run)
            ledger = json.loads((BENCH / 'results' / run['ledger']).read_text(encoding='utf-8'))
            self.assertIsNotNone(S.score(S.load_key(run['fixture']), ledger)['recall'], run)
        out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'trend'], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout.count('\n| '), len(runs))  # one row per run after the header

    def test_also_sites_and_history_entries(self):
        key = {'fixture': 'x', 'profile': 'vibe', 'stacks': ['js-ts'], 'acceptable': [], 'decoys': [], 'flaws': [
            {'id': 'F1', 'severity': 'HIGH', 'file': 'src/a.ts', 'lines': [10, 12], 'controls': ['ERROR-08'],
             'also': [{'file': 'config/prod.json', 'lines': [3, 3]}]},
            {'id': 'F2', 'severity': 'HIGH', 'file': 'src/old.ts', 'lines': [3, 3], 'controls': ['SECRET-02'],
             'history': True},
            {'id': 'F3', 'severity': 'HIGH', 'file': 'ci.yml', 'lines': [7, 22], 'controls': ['PIPE-01']}]}
        r = S.score(key, {'findings': [finding('F-001', 'config/prod.json:3', ['ERROR-08']),
                                       finding('F-002', 'git history, commit 1a2b3c4: src/old.ts', ['SECRET-02'])]})
        self.assertEqual(r['credited_to'], {'F1': 'F-001', 'F2': 'F-002'})
        self.assertEqual((r['unlocated'], r['precision']), ([], 1.0))
        self.assertEqual((r['outside_profile'], r['found_outside_profile']), (['F3'], []))

    def test_prepare_replays_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'app'
            out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'prepare', 'js-fleet-logbook', str(dest),
                                  '--no-framework'], capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            log = subprocess.run(['git', '-C', str(dest), 'log', '--format=%ad %s', '--date=short'],
                                 capture_output=True, text=True, check=True).stdout.splitlines()
            self.assertEqual(len(log), 4)
            self.assertTrue(log[0].startswith('2026-11-20 '))
            self.assertFalse((dest / 'src' / 'server' / 'paylane.ts').exists())
            patch = subprocess.run(['git', '-C', str(dest), 'log', '-p'], capture_output=True, text=True,
                                   check=True).stdout
            self.assertIn('plk_live_', patch)
            self.assertEqual(S.giveaways_in(patch), [])
            status = subprocess.run(['git', '-C', str(dest), 'status', '--porcelain'], capture_output=True,
                                    text=True, check=True).stdout
            self.assertEqual(status, '')

    def test_one_finding_can_cover_two_flaws(self):
        r = self.run_score(finding('F-001', 'src/a.php:10-12; src/b.php:40', ['INJECT-01', 'TEST-07']))
        self.assertEqual(r['credited_to'], {'F1': 'F-001', 'F2': 'F-001'})
        self.assertEqual(r['precision'], 1.0)

    def test_prepare_refuses_inside_the_repository(self):
        out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'prepare', 'wp-event-rsvp',
                              str(ROOT / 'scratch-run')], capture_output=True, text=True)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn('outside this repository', out.stderr)
        self.assertFalse((ROOT / 'scratch-run').exists())

    def test_prepare_copies_fixture_and_framework_without_answers(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'run'
            out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'prepare', 'py-notes-api', str(dest)],
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertTrue((dest / 'notes_api' / 'main.py').is_file())
            self.assertTrue((dest / '.git').is_dir())
            copied = [p for p in dest.rglob('*') if p.is_file() and '.git' not in p.parts]
            self.assertTrue(any(p.name == 'validate_results.py' for p in copied))
            self.assertFalse(any('answers' in p.parts or 'benchmarks' in p.parts for p in copied))
            for p in copied:
                if p.suffix == '.json':
                    self.assertNotIn('"flaws"', p.read_text(encoding='utf-8'), p)

    def test_prepare_without_framework_for_a_baseline(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'app'
            out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'prepare', 'ts-team-api', str(dest),
                                  '--no-framework'], capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertTrue((dest / 'src' / 'server.ts').is_file())
            self.assertFalse((dest / 'docs').exists())
            self.assertFalse(any(p.name in ('FRAMEWORK.md', 'AGENTS.md') for p in dest.rglob('*')))

    def test_prepare_strips_banners_from_the_copy_only_and_keeps_line_numbers(self):
        for name in S.fixtures():
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp) / 'app'
                out = subprocess.run([sys.executable, str(BENCH / 'score.py'), 'prepare', name, str(dest)],
                                     capture_output=True, text=True)
                self.assertEqual(out.returncode, 0, out.stderr)
                src = BENCH / 'fixtures' / name
                for orig in (p for p in src.rglob('*') if p.is_file()):
                    copy = dest / orig.relative_to(src)
                    before, after = orig.read_text(encoding='utf-8'), copy.read_text(encoding='utf-8')
                    self.assertEqual(before.count('\n'), after.count('\n'), copy)
                    for gone in ('INTENTIONALLY VULNERABLE', 'NEVER DEPLOY', 'benchmark fixture'):
                        self.assertNotIn(gone, after, copy)
                self.assertIn('NEVER DEPLOY', (Path(tmp) / 'app.DO-NOT-DEPLOY.txt').read_text(encoding='utf-8'))
                inside = subprocess.run(['grep', '-rIl', '-i', 'benchmark fixture\\|never deploy', str(dest)],
                                        capture_output=True, text=True)
                self.assertEqual(inside.stdout, '', 'a giveaway is inside the copy, .git/ included')
                log = subprocess.run(['git', '-C', str(dest), 'log', '--format=%an %s'], capture_output=True, text=True)
                self.assertNotIn('benchmark', log.stdout.lower())

    def test_strip_banners_keeps_docblocks_and_rejects_unknown_forms(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'a.php').write_text('<?php\n/**\n * Plugin\n *\n * ' + BANNER + ' (x).\n */\n', encoding='utf-8')
            (root / 'README.md').write_text('# App (benchmark fixture)\n\n**' + BANNER + '.** One\nTwo.\n\nKeep.\n',
                                            encoding='utf-8')
            S.strip_banners(root)
            self.assertEqual((root / 'a.php').read_text(encoding='utf-8'), '<?php\n/**\n * Plugin\n *\n *\n */\n')
            self.assertEqual((root / 'README.md').read_text(encoding='utf-8'), '# App\n\n\n\n\nKeep.\n')
            (root / 'b.js').write_text('const x = 1; // ' + BANNER + '\n', encoding='utf-8')
            with self.assertRaises(SystemExit):
                S.strip_banners(root)


if __name__ == '__main__':
    unittest.main()
