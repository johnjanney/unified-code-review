# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Tests for profiles.json and catalog.py (R-04, R-08)."""
import contextlib
import importlib.util
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

PROFILES = h.load_json('profiles.json')
_spec = importlib.util.spec_from_file_location('catalog_tool', h.ROOT / 'tools' / 'catalog.py')
catalog_tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(catalog_tool)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = catalog_tool.main(list(argv))
    return code, out.getvalue()


class TestProfiles(unittest.TestCase):
    def test_versions_match_catalog(self):
        self.assertEqual(PROFILES['framework_version'], h.CATALOG['framework_version'])

    def test_profile_controls_exist_and_are_local(self):
        for name, profile in PROFILES['profiles'].items():
            lists = {'core': profile['core']}
            lists.update({f'stack {s}': info['add'] for s, info in profile['stacks'].items()})
            for label, ids in lists.items():
                self.assertEqual(len(ids), len(set(ids)), f'{name} {label} has duplicates')
                for cid in ids:
                    self.assertIn(cid, h.CONTROLS, f'{name} {label}: {cid}')
                    self.assertFalse(set(h.CONTROLS[cid]['modes']) & {'E', 'H'},
                                     f'{name} {label}: {cid} needs external or human evidence')
            for s, info in profile['stacks'].items():
                self.assertFalse(set(info['add']) & set(profile['core']), f'{name} stack {s} repeats core controls')
                self.assertTrue((h.ROOT / info['hunt_pack']).is_file(), info['hunt_pack'])

    def test_joined_members_belong_to_the_profile_and_name_a_later_version(self):
        """D-032: "joined" lists members added after the profile's first release (2.1.0)."""
        current = tuple(int(x) for x in h.CATALOG['framework_version'].split('.'))
        for name, profile in PROFILES['profiles'].items():
            members = set(profile['core']) | {c for s in profile['stacks'].values() for c in s['add']}
            for cid, version in profile.get('joined', {}).items():
                self.assertIn(cid, members, f'{name}: joined {cid} is not a member')
                parts = tuple(int(x) for x in version.split('.'))
                self.assertGreater(parts, (2, 1, 0), f'{name}: {cid}')
                self.assertLessEqual(parts, max(current, (2, 2, 0)), f'{name}: {cid} joins in an unknown future version')

    def test_profile_decision_is_catalog_value(self):
        for profile in PROFILES['profiles'].values():
            self.assertIn(profile['decision'], h.CATALOG['decisions']['local'])

    def test_vibe_profile_covers_every_p0_source_control(self):
        """Every local P0 control in the core categories of AI-code failures is in the profile."""
        core = set(PROFILES['profiles']['vibe']['core'])
        for cid in ('AUTHN-10', 'GEN-01', 'SECRET-01', 'AUTHZ-01', 'INJECT-01'):
            self.assertIn(cid, core)


class TestCatalogTool(unittest.TestCase):
    def test_profile_listing_matches_validator_selection(self):
        validator = h.load_validator()
        code, out = run('--profile', 'vibe', '--stack', 'wordpress', '--stack', 'js-ts', '--format', 'ids')
        self.assertEqual(code, 0)
        self.assertEqual(out.split(), validator.profile_controls(PROFILES, 'vibe', ['wordpress', 'js-ts']))

    def test_compact_output_is_small(self):
        _, out = run('--profile', 'vibe', '--stack', 'wordpress', '--stack', 'js-ts')
        self.assertLess(len(out), 20000)
        self.assertIn('GEN-01 [P0; C]', out)
        self.assertIn('# Method by category', out)

    def test_all_and_category(self):
        _, out = run('--all', '--format', 'ids')
        self.assertEqual(sorted(out.split()), sorted(h.CONTROLS))
        _, out = run('--category', 'GEN', '--format', 'ids')
        self.assertEqual(out.split(), ['GEN-01', 'GEN-02', 'GEN-03', 'GEN-04', 'GEN-05'])
        _, out = run('--category', 'AUTHZ', '--priority', 'P0', '--format', 'ids')
        self.assertTrue(out.split())
        self.assertTrue(all(h.CONTROLS[i]['priority'] == 'P0' for i in out.split()))

    def test_detail_and_list(self):
        _, out = run('--id', 'CRYPTO-09')
        self.assertIn('added_in: 2.1.0', out)
        self.assertIn('https://cwe.mitre.org/data/definitions/208.html', out)
        _, out = run('--list')
        self.assertIn('--stack wordpress', out)

    def test_bad_arguments_exit_nonzero(self):
        for argv in (['--profile', 'nope'], ['--profile', 'vibe', '--stack', 'cobol'],
                     ['--id', 'NOPE-01'], ['--category', 'NOPE'], []):
            with self.assertRaises(SystemExit) as ctx:
                run(*argv)
            self.assertNotIn(ctx.exception.code, (0, None), argv)


if __name__ == '__main__':
    unittest.main()
