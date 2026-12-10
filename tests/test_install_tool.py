# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Tests for framework/tools/install.py (R-16, D-016)."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

_spec = importlib.util.spec_from_file_location('install_tool', h.FW / 'tools' / 'install.py')
install = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(install)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = install.main(list(argv))
    return code, out.getvalue()


class TestPointer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_adds_block_after_existing_text_and_names_the_framework(self):
        (self.repo / 'AGENTS.md').write_text('# Project rules\n\nUse tabs.\n', encoding='utf-8')
        code, out = run('pointer', str(self.repo), '--framework', '~/tools/unified-code-review/framework')
        self.assertEqual(code, 0)
        text = (self.repo / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('# Project rules\n\nUse tabs.\n\n' + install.START))
        self.assertIn('`~/tools/unified-code-review/framework/FRAMEWORK.md`', text)
        self.assertNotIn('{FRAMEWORK}', text)
        self.assertIn('AGENTS.md: pointer added', out)
        self.assertFalse((self.repo / 'CLAUDE.md').exists())

    def test_rerun_replaces_only_the_block(self):
        (self.repo / 'AGENTS.md').write_text('before\n', encoding='utf-8')
        (self.repo / 'CLAUDE.md').write_text('@AGENTS.md\n', encoding='utf-8')
        run('pointer', str(self.repo), '--framework', '/old/framework')
        with (self.repo / 'AGENTS.md').open('a', encoding='utf-8') as fh:
            fh.write('after\n')
        _, out = run('pointer', str(self.repo), '--framework', '/new/framework')
        text = (self.repo / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertEqual(text.count(install.START), 1)
        self.assertNotIn('/old/framework', text)
        self.assertIn('/new/framework/FRAMEWORK.md', text)
        self.assertTrue(text.startswith('before\n') and text.endswith('after\n'))
        self.assertIn('CLAUDE.md: pointer updated', out)
        _, out = run('pointer', str(self.repo), '--framework', '/new/framework')
        self.assertIn('AGENTS.md: pointer unchanged', out)

    def test_refuses_a_file_with_one_marker(self):
        (self.repo / 'AGENTS.md').write_text(install.START + '\nhalf a block\n', encoding='utf-8')
        with self.assertRaises(SystemExit):
            run('pointer', str(self.repo))

    def test_copy_check_and_replace(self):
        code, out = run('copy', str(self.repo))
        self.assertEqual(code, 0)
        dest = self.repo / 'docs' / 'code-assurance'
        for rel in ('FRAMEWORK.md', 'catalog/controls.json', 'tools/ledger.py', 'hunt-packs/js-ts.md'):
            self.assertTrue((dest / rel).is_file(), rel)
        self.assertFalse(list(dest.rglob('__pycache__')))
        stamp = json.loads((dest / 'VERSION.json').read_text(encoding='utf-8'))
        self.assertEqual(stamp['framework_version'], h.CATALOG['framework_version'])
        self.assertIn('`docs/code-assurance/FRAMEWORK.md`', (self.repo / 'AGENTS.md').read_text(encoding='utf-8'))
        with self.assertRaises(SystemExit):
            run('copy', str(self.repo))
        code, _ = run('copy', str(self.repo), '--replace')
        self.assertEqual(code, 0)
        _, out = run('check', str(self.repo))
        self.assertIn('AGENTS.md: pointer names docs/code-assurance', out)
        self.assertIn('copy at docs/code-assurance', out)

    def test_copy_refuses_to_replace_a_folder_that_is_not_a_framework_copy(self):
        (self.repo / 'docs' / 'code-assurance').mkdir(parents=True)
        (self.repo / 'docs' / 'code-assurance' / 'notes.md').write_text('mine\n', encoding='utf-8')
        with self.assertRaises(SystemExit):
            run('copy', str(self.repo), '--replace')
        self.assertTrue((self.repo / 'docs' / 'code-assurance' / 'notes.md').is_file())

    def test_copy_destination_must_stay_inside_the_repository(self):
        with self.assertRaises(SystemExit):
            run('copy', str(self.repo), '--dest', '../elsewhere')



class TestKits(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / 'home'
        self.repo = Path(self.tmp.name) / 'repo'
        self.repo.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def frontmatter(self, path):
        text = path.read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\n'))
        head = text.split('---\n')[1]
        return dict(line.split(': ', 1) for line in head.strip().splitlines())

    def test_claude_kit(self):
        settings = self.repo / '.claude' / 'settings.local.json'
        settings.parent.mkdir()
        settings.write_text(json.dumps({'permissions': {'allow': ['Bash(make test)'], 'deny': ['WebFetch']},
                                        'model': 'mine'}), encoding='utf-8')
        code, out = run('kit', 'claude', str(self.repo), '--home', str(self.home))
        self.assertEqual(code, 0)
        skill = self.home / '.claude' / 'skills' / 'ucr-review' / 'SKILL.md'
        agent = self.home / '.claude' / 'agents' / 'ucr-finding-verifier.md'
        self.assertEqual(self.frontmatter(skill)['name'], 'ucr-review')
        self.assertEqual(self.frontmatter(skill)['disable-model-invocation'], 'true')
        self.assertIn('review-output/', skill.read_text(encoding='utf-8'))
        meta = self.frontmatter(agent)
        self.assertEqual((meta['name'], meta['tools']), ('ucr-finding-verifier', 'Read, Grep, Glob'))
        merged = json.loads(settings.read_text(encoding='utf-8'))
        self.assertEqual(merged['model'], 'mine')
        self.assertEqual(merged['permissions']['allow'][0], 'Bash(make test)')
        self.assertIn('Edit(review-output/**)', merged['permissions']['allow'])
        self.assertEqual(merged['permissions']['deny'].count('WebFetch'), 1)
        for rule in ('WebSearch', 'Bash(curl *)', 'Bash(npm install *)', 'Bash(pip install *)', 'Bash(git push *)'):
            self.assertIn(rule, merged['permissions']['deny'])
        self.assertTrue(merged['sandbox']['enabled'])
        self.assertEqual(merged['sandbox']['network']['allowedDomains'], [])
        self.assertNotIn('$comment', merged)
        _, out = run('kit', 'claude', str(self.repo), '--home', str(self.home))
        self.assertIn('settings.local.json: unchanged', out)

    def test_claude_kit_refuses_broken_settings_and_needs_a_repo(self):
        (self.repo / '.claude').mkdir()
        (self.repo / '.claude' / 'settings.local.json').write_text('{not json', encoding='utf-8')
        with self.assertRaises(SystemExit):
            run('kit', 'claude', str(self.repo), '--home', str(self.home))
        with self.assertRaises(SystemExit):
            run('kit', 'claude', '--home', str(self.home))

    def test_claude_kit_no_settings(self):
        code, out = run('kit', 'claude', '--no-settings', '--home', str(self.home))
        self.assertEqual(code, 0)
        self.assertTrue((self.home / '.claude' / 'skills' / 'ucr-review' / 'SKILL.md').exists())
        self.assertTrue((self.home / '.claude' / 'agents' / 'ucr-finding-verifier.md').exists())
        self.assertIn('skipped (--no-settings)', out)
        self.assertFalse((self.repo / '.claude').exists())
        self.assertFalse(any(self.home.rglob('settings*.json')))
        with self.assertRaises(SystemExit):
            run('kit', 'claude', str(self.repo), '--no-settings', '--home', str(self.home))
        with self.assertRaises(SystemExit):
            run('kit', 'codex', '--no-settings', '--home', str(self.home))
        self.assertFalse((self.repo / '.claude').exists())

    def test_claude_kit_advisories(self):
        settings = self.repo / '.claude' / 'settings.local.json'
        settings.parent.mkdir()
        settings.write_text(json.dumps({'sandbox': {'network': {'allowedDomains': ['example.internal']}}}),
                            encoding='utf-8')
        code, out = run('kit', 'claude', str(self.repo), '--advisories', '--home', str(self.home))
        self.assertEqual(code, 0)
        merged = json.loads(settings.read_text(encoding='utf-8'))
        domains = merged['sandbox']['network']['allowedDomains']
        self.assertEqual(domains[0], 'example.internal')
        for host in ('api.osv.dev', 'registry.npmjs.org', 'packagist.org', 'pypi.org'):
            self.assertIn(host, domains)
        self.assertFalse(any(d.startswith('*') for d in domains))
        for rule in ('Bash(npm publish *)', 'Bash(npm login *)', 'Bash(npm token *)', 'Bash(curl *)'):
            self.assertIn(rule, merged['permissions']['deny'])
        self.assertIn('Remove them from the file', out)
        with self.assertRaises(SystemExit):
            run('kit', 'claude', '--no-settings', '--advisories', '--home', str(self.home))
        with self.assertRaises(SystemExit):
            run('kit', 'codex', '--advisories', '--home', str(self.home))

    def test_default_kit_preallows_no_hosts(self):
        run('kit', 'claude', str(self.repo), '--home', str(self.home))
        merged = json.loads((self.repo / '.claude' / 'settings.local.json').read_text(encoding='utf-8'))
        self.assertEqual(merged['sandbox']['network']['allowedDomains'], [])

    def test_codex_kit(self):
        code, _ = run('kit', 'codex', '--home', str(self.home))
        self.assertEqual(code, 0)
        skill = self.home / '.agents' / 'skills' / 'ucr-review' / 'SKILL.md'
        self.assertEqual(self.frontmatter(skill)['name'], 'ucr-review')
        profile = (self.home / '.codex' / 'ucr-review.config.toml').read_text(encoding='utf-8')
        self.assertIn('sandbox_mode = "workspace-write"', profile)
        self.assertIn('[sandbox_workspace_write]\nnetwork_access = false', profile)
        self.assertIn('exclude_slash_tmp = true', profile)
        self.assertIn('exclude_tmpdir_env_var = true', profile)
        self.assertNotIn('[profiles.', profile)

if __name__ == '__main__':
    unittest.main()
