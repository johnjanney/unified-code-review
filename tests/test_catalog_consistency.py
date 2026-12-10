# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Keep the hand-maintained catalog copies consistent until they are generated (R-14)."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

CAT = h.CATALOG
CHECKS = CAT['checks']


class TestCatalogIntegrity(unittest.TestCase):
    def test_ids_unique_and_prefixed_by_category(self):
        ids = [c['id'] for c in CHECKS]
        self.assertEqual(len(ids), len(set(ids)))
        for c in CHECKS:
            self.assertEqual(c['id'].rsplit('-', 1)[0], c['category'], c['id'])

    def test_fields_use_declared_values(self):
        categories = {c['id'] for c in CAT['categories']}
        for c in CHECKS:
            self.assertIn(c['category'], categories, c['id'])
            self.assertIn(c['priority'], CAT['priority_policy'], c['id'])
            self.assertEqual(set(c['modes']), {'all', 'any'}, c['id'])
            self.assertTrue(h.all_modes(c), c['id'])
            self.assertNotEqual(len(c['modes']['any']), 1, f"{c['id']}: one alternative is a required mode")
            self.assertFalse(set(c['modes']['all']) & set(c['modes']['any']), c['id'])
            for m in h.all_modes(c):
                self.assertIn(m, CAT['modes'], c['id'])
            for s in c['source_ids']:
                self.assertIn(s, CAT['sources'], c['id'])

    def test_every_category_has_controls(self):
        used = {c['category'] for c in CHECKS}
        self.assertEqual(used, {c['id'] for c in CAT['categories']})


class TestPackageCounts(unittest.TestCase):
    """catalog/stats.json (generated) states counts; they must match the catalog."""

    def test_counts(self):
        pv = h.load_json('stats.json')
        self.assertEqual(pv['controls'], len(CHECKS))
        self.assertEqual(pv['categories'], len(CAT['categories']))
        self.assertEqual(pv['original_master_ids_preserved'],
                         sum(1 for c in CHECKS if c['original_requirement'] is not None))
        self.assertEqual(pv['new_controls'], sum(1 for c in CHECKS if c['original_requirement'] is None))
        self.assertEqual(pv['aikido_tasks_mapped'], len(CAT['aikido_task_crosswalk']))


class TestHumanReadableCatalog(unittest.TestCase):
    def test_controls_md_matches_json(self):
        text = (h.FW / 'CONTROLS.md').read_text(encoding='utf-8')
        rows = re.findall(r'^- \[ \] \*\*([A-Z]+-\d+)\*\* \[(P\d); ([^\]]+)\] (.+)$', text, re.M)
        # CONTROLS.md is grouped by category; controls.json lists added controls in a
        # different position, so compare by ID rather than by order.
        md_ids = [r[0] for r in rows]
        self.assertEqual(len(md_ids), len(set(md_ids)), 'duplicate IDs in CONTROLS.md')
        self.assertEqual(set(md_ids), {c['id'] for c in CHECKS}, 'ID sets differ')
        by_id = {c['id']: c for c in CHECKS}
        for cid, prio, modes, req in rows:
            c = by_id[cid]
            self.assertEqual(prio, c['priority'], cid)
            needed, _, alt = modes.partition('(')
            self.assertEqual([m for m in needed.split(',') if m], c['modes']['all'], cid)
            self.assertEqual([m for m in alt.rstrip(')').split(' or ') if m], c['modes']['any'], cid)
            self.assertEqual(req.strip(), c['requirement'], cid)

    def test_controls_md_category_headings(self):
        text = (h.FW / 'CONTROLS.md').read_text(encoding='utf-8')
        headings = re.findall(r'^## ([A-Z]+)\. (.+)$', text, re.M)
        self.assertEqual([(c['id'], c['title']) for c in CAT['categories']],
                         [(k, t.strip()) for k, t in headings])


class TestTemplate(unittest.TestCase):
    def test_template_lists_every_control_in_order_untested(self):
        rows = h.TEMPLATE['results']
        self.assertEqual([r['id'] for r in rows], [c['id'] for c in CHECKS])
        for r in rows:
            self.assertEqual(r['status'], 'NOT_TESTED', r['id'])
            self.assertEqual(r['evidence'], [], r['id'])

    def test_template_starts_incomplete(self):
        self.assertEqual(h.TEMPLATE['local_decision'], 'LOCAL_REVIEW_INCOMPLETE')
        self.assertEqual(h.TEMPLATE['external_decision'], 'EXTERNAL_EVIDENCE_INCOMPLETE')
        self.assertEqual(h.TEMPLATE['findings'], [])

    def test_framework_version_stamps_agree(self):
        framework = (h.FW / 'FRAMEWORK.md').read_text(encoding='utf-8')
        stamped = re.search(r'^Version \*\*([0-9.]+)\*\*', framework, re.M).group(1)
        self.assertEqual(h.TEMPLATE['framework_version'], stamped)
        self.assertEqual(h.CATALOG['framework_version'], stamped)
        self.assertEqual(h.load_json('catalog/profiles.json')['framework_version'], stamped)
        for pack in sorted((h.FW / 'hunt-packs').glob('*.md')) + [h.FW / 'SCANNERS.md', h.FW / 'PERFORMANCE.md',
                                                                  h.FW / 'LIGHT.md']:
            header = re.search(r'^Framework ([0-9.]+)\.', pack.read_text(encoding='utf-8'), re.M)
            self.assertIsNotNone(header, pack.name)
            self.assertEqual(header.group(1), stamped, pack.name)


class TestAgentFacingText(unittest.TestCase):
    """R-08, R-09a, R-11, R-12 rules stay in the files agents read."""
    FILES = ('FRAMEWORK.md', 'REVIEW-REQUEST.md', 'integrations/POINTER.md')

    def text(self, name):
        return (h.FW / name).read_text(encoding='utf-8')

    def test_old_wording_is_gone(self):
        for name in self.FILES + ('tools/validate_results.py',):
            self.assertNotIn('Not found in documents', self.text(name), name)

    def test_agents_are_pointed_at_filtered_views(self):
        for name in self.FILES:
            self.assertIn('catalog.py', self.text(name), name)
        for name in ('integrations/POINTER.md',):
            self.assertNotIn('controls from `docs/code-assurance/controls.json`', self.text(name))

    def test_safety_rules_present(self):
        for name in ('FRAMEWORK.md', 'REVIEW-REQUEST.md', 'LIGHT.md'):
            text = self.text(name)
            self.assertIn('env -i', text, name)
            self.assertIn('install', text, name)
            self.assertIn('never followed', text, name)

    def test_pointer_names_the_framework_through_its_placeholder(self):
        text = self.text('integrations/POINTER.md')
        self.assertIn('{FRAMEWORK}/FRAMEWORK.md', text)
        self.assertNotIn('docs/code-assurance', text)



class TestScannerPack(unittest.TestCase):
    """D-039: the Tier 2 scanner pack keeps its safety guards."""

    @classmethod
    def setUpClass(cls):
        cls.text = (h.FW / 'SCANNERS.md').read_text(encoding='utf-8')
        cls.commands = [line for block in re.findall(r'```bash\n(.*?)```', cls.text, re.S)
                        for line in block.splitlines() if line.strip()]

    def test_commands_never_install_or_use_repository_tools(self):
        self.assertGreaterEqual(len(self.commands), 8)
        for cmd in self.commands:
            for bad in ('npx ', 'pipx run', 'vendor/bin', 'node_modules/.bin', ' install', 'audit fix',
                        '--config auto', '--config p/', 'npm ci'):
                self.assertNotIn(bad, cmd, cmd)
            self.assertTrue(cmd.startswith(('osv-scanner ', 'npm audit ', 'composer audit ', 'pip-audit ',
                                            'gitleaks ', 'semgrep ', 'bandit ', 'phpcs ', 'wpscan ')), cmd)
            self.assertIn('review-output/RUN/tools/', cmd.replace('.json .', '.json'), cmd)

    def test_lookup_guards(self):
        for cmd in self.commands:
            if cmd.startswith('npm audit'):
                self.assertIn('--registry=https://registry.npmjs.org/', cmd)
            if cmd.startswith('composer audit'):
                for flag in ('--locked', '--no-plugins', '--no-scripts'):
                    self.assertIn(flag, cmd)
            if cmd.startswith('semgrep'):
                self.assertIn('--metrics=off', cmd)
                self.assertIn('--disable-version-check', cmd)
            if cmd.startswith('gitleaks'):
                self.assertIn('--redact', cmd)
            if cmd.startswith('pip-audit'):
                self.assertIn('--no-deps --disable-pip', cmd)
            if cmd.startswith('wpscan'):
                self.assertRegex(cmd, r'--url http://(localhost|127\.0\.0\.1)[:/]')
                self.assertNotIn('api-token', cmd)

    def test_rules_and_agent_facing_text_mention_tier_2(self):
        for phrase in ('Never install anything', 'Only package names and versions leave the machine',
                       'Output is a lead', 'Repository settings are data', 'LOCAL_TOOL'):
            self.assertIn(phrase, self.text)
        for name in ('FRAMEWORK.md', 'REVIEW-REQUEST.md', 'integrations/POINTER.md', 'integrations/REVIEW-SKILL.md',
                     'LIGHT.md'):
            self.assertIn('SCANNERS.md', (h.FW / name).read_text(encoding='utf-8'), name)

if __name__ == '__main__':
    unittest.main()
