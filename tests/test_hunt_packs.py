# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""Hunt packs (R-06): every pattern is portable ERE, compiles in grep -E,
matches its example hit, misses its example non-hit, and feeds real controls."""
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

PACKS = sorted((h.ROOT / 'hunt-packs').glob('*.md'))
GREP = shutil.which('grep')
# Escapes that GNU grep accepts but POSIX ERE / BSD grep does not define.
NON_PORTABLE = re.compile(r'\\[sSwWbBdD<>`\'}]')
COMMAND = re.compile(r"(?:^|[|;(]\s*|\bdo\s+|\|\|\s*)(?:hunt|hunt_js|grep)((?:\s+-[A-Za-z]+|\s+--[a-z-]+='[^']*')*)\s+'([^']*)'")
EXAMPLE = re.compile(r'^- (Hit|Not a hit|Matches \(the guard\)|Does not match): (`+) ?(.*?) ?\2$')


def sections(text):
    parts = re.split(r'^### ', text, flags=re.M)
    for part in parts[1:]:
        title, _, body = part.partition('\n')
        yield title.strip(), body


def commands(body):
    for block in re.findall(r'```sh\n(.*?)```', body, flags=re.S):
        for line in block.splitlines():
            for opts, pattern in COMMAND.findall(line):
                yield opts, pattern


def grep_matches(pattern, text, ignore_case=False):
    args = [GREP, '-E'] + (['-i'] if ignore_case else []) + ['-e', pattern]
    run = subprocess.run(args, input=text + '\n', capture_output=True, text=True)
    if run.returncode == 2:
        raise AssertionError(f'grep rejected {pattern!r}: {run.stderr.strip()}')
    return run.returncode == 0


class TestHuntPacks(unittest.TestCase):
    def test_packs_exist_for_every_profile_stack(self):
        profiles = h.load_json('profiles.json')
        wanted = {info['hunt_pack'] for p in profiles['profiles'].values() for info in p['stacks'].values()}
        self.assertEqual(wanted, {str(p.relative_to(h.ROOT)) for p in PACKS})

    def test_hunt_ids_unique_and_feed_real_controls(self):
        seen = set()
        for pack in PACKS:
            for title, body in sections(pack.read_text(encoding='utf-8')):
                hid = title.split()[0]
                self.assertNotIn(hid, seen)
                seen.add(hid)
                feeds = re.search(r'^Feeds: (.+)$', body, flags=re.M)
                self.assertIsNotNone(feeds, hid)
                for cid in feeds.group(1).split(', '):
                    self.assertIn(cid, h.CONTROLS, f'{hid} feeds unknown {cid}')

    def test_stack_controls_are_fed_by_their_pack(self):
        """Each control a stack adds to the profile is fed by at least one hunt in its pack."""
        profiles = h.load_json('profiles.json')
        for p in profiles['profiles'].values():
            for stack, info in p['stacks'].items():
                text = (h.ROOT / info['hunt_pack']).read_text(encoding='utf-8')
                fed = set(re.findall(r'[A-Z]+-\d+', ' '.join(re.findall(r'^Feeds: (.+)$', text, flags=re.M))))
                self.assertFalse(set(info['add']) - fed, f'{stack}: added controls no hunt feeds')

    def test_patterns_are_portable(self):
        for pack in PACKS:
            text = pack.read_text(encoding='utf-8')
            self.assertNotIn('grep -P', text)
            self.assertNotIn('--perl', text)
            for _, body in sections(text):
                for _, pattern in commands(body):
                    self.assertIsNone(NON_PORTABLE.search(pattern), f'{pack.name}: {pattern}')

    @unittest.skipUnless(GREP, 'grep not available')
    def test_patterns_compile_and_examples_behave(self):
        for pack in PACKS:
            for title, body in sections(pack.read_text(encoding='utf-8')):
                cmds = list(commands(body))
                self.assertTrue(cmds, f'{title}: no search command found')
                for opts, pattern in cmds:
                    grep_matches(pattern, 'x')  # raises if grep rejects the pattern
                examples = [EXAMPLE.match(line) for line in body.splitlines()]
                examples = [m for m in examples if m]
                if not examples:
                    continue
                opts, primary = cmds[0]
                icase = bool(re.search(r'(^|\s)-[A-Za-z]*i', opts))
                for m in examples:
                    expected = m.group(1) in ('Hit', 'Matches (the guard)')
                    self.assertEqual(grep_matches(primary, m.group(3), icase), expected,
                                     f'{pack.name} {title}: {m.group(1)} example {m.group(3)!r}')

    def test_every_hunt_with_a_primary_search_has_examples(self):
        exempt = {'WP-18'}  # archive listing: no single-line example applies
        for pack in PACKS:
            for title, body in sections(pack.read_text(encoding='utf-8')):
                if title.split()[0] in exempt:
                    continue
                kinds = {m.group(1) for m in map(EXAMPLE.match, body.splitlines()) if m}
                self.assertTrue(kinds & {'Hit', 'Matches (the guard)'}, title)
                self.assertTrue(kinds & {'Not a hit', 'Does not match'}, title)


if __name__ == '__main__':
    unittest.main()
