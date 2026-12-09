# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 John Janney
"""R-14: generated files match what tools/build.py produces from controls.json."""
import contextlib
import importlib.util
import io
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import helpers as h  # noqa: E402

_spec = importlib.util.spec_from_file_location('build_tool', h.FW / 'tools' / 'build.py')
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


class TestGeneratedInSync(unittest.TestCase):
    def test_generated_files_are_current(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = build.main(['--check'])
        self.assertEqual(code, 0, 'generated files are stale; run python3 framework/tools/build.py\n' + out.getvalue())

    def test_generated_files_say_so(self):
        self.assertTrue((h.FW / 'CONTROLS.md').read_text(encoding='utf-8').startswith('<!-- GENERATED'))
        self.assertTrue(h.load_json('stats.json')['_generated'].startswith('GENERATED'))


if __name__ == '__main__':
    unittest.main()
