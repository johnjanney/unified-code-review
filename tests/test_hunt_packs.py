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

PACKS = sorted((h.FW / 'hunt-packs').glob('*.md'))
GREP = shutil.which('grep')
# Escapes that GNU grep accepts but POSIX ERE / BSD grep does not define.
NON_PORTABLE = re.compile(r'\\[sSwWbBdD<>`\'}]')
COMMAND = re.compile(r"(?:^|[|;(]\s*|\bdo\s+|\|\|\s*)(hunt_[a-z]+|hunt|grep)((?:\s+-[A-Za-z]+|\s+--[a-z-]+='[^']*')*)\s+'([^']*)'")
EXAMPLE = re.compile(r'^- (Hit|Not a hit|Matches \(the guard\)|Does not match): (`+) ?(.*?) ?\2$')


def sections(text):
    parts = re.split(r'^### ', text, flags=re.M)
    for part in parts[1:]:
        title, _, body = part.partition('\n')
        yield title.strip(), body


def commands(body):
    for block in re.findall(r'```sh\n(.*?)```', body, flags=re.S):
        for line in block.splitlines():
            for name, opts, pattern in COMMAND.findall(line):
                yield name, opts, pattern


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
        self.assertEqual(wanted, {str(p.relative_to(h.FW)) for p in PACKS})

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
                text = (h.FW / info['hunt_pack']).read_text(encoding='utf-8')
                fed = set(re.findall(r'[A-Z]+-\d+', ' '.join(re.findall(r'^Feeds: (.+)$', text, flags=re.M))))
                self.assertFalse(set(info['add']) - fed, f'{stack}: added controls no hunt feeds')

    def test_patterns_are_portable(self):
        for pack in PACKS:
            text = pack.read_text(encoding='utf-8')
            self.assertNotIn('grep -P', text)
            self.assertNotIn('--perl', text)
            for _, body in sections(text):
                for _, _, pattern in commands(body):
                    self.assertIsNone(NON_PORTABLE.search(pattern), f'{pack.name}: {pattern}')

    @unittest.skipUnless(GREP, 'grep not available')
    def test_patterns_compile_and_examples_behave(self):
        for pack in PACKS:
            for title, body in sections(pack.read_text(encoding='utf-8')):
                cmds = list(commands(body))
                self.assertTrue(cmds, f'{title}: no search command found')
                for _, _, pattern in cmds:
                    grep_matches(pattern, 'x')  # raises if grep rejects the pattern
                examples = [EXAMPLE.match(line) for line in body.splitlines()]
                examples = [m for m in examples if m]
                if not examples:
                    continue
                # The primary search is the first hunt/hunt_js call; helper
                # functions defined before it may run other greps first.
                _, opts, primary = next((c for c in cmds if c[0].startswith('hunt')), cmds[0])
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


    def test_secondary_searches_added_after_the_benchmark(self):
        """LLM-04 and JS-05 gained searches for forms the v3.1.0 benchmark showed they missed."""
        def cmds_of(pack, hid):
            body = dict(sections((h.FW / 'hunt-packs' / pack).read_text(encoding='utf-8')))
            title = next(k for k in body if k.startswith(hid + ' '))
            return [c[2] for c in commands(body[title]) if c[0].startswith('hunt')]
        templ = cmds_of('llm.md', 'LLM-04')[1]
        self.assertTrue(grep_matches(templ, 'const SYSTEM = `You are the support assistant.'))
        self.assertTrue(grep_matches(templ, 'PROMPT_TEMPLATE = f"""Answer as {name}'))
        self.assertFalse(grep_matches(templ, 'const SYSTEM_NAME = "support";'))
        php = cmds_of('llm.md', 'LLM-04')[0]
        self.assertTrue(grep_matches(php, "$system = 'You answer questions about ' . $site_name . '. Rules:';"))
        self.assertTrue(grep_matches(php, '$system_prompt = "Answer for {$post->post_title}.";'))
        self.assertTrue(grep_matches(php, "$system_prompt = sprintf( 'Answer as %s.', $persona );"))
        self.assertFalse(grep_matches(php, "$system = 'You classify support tickets. Reply with one word: '"))
        self.assertTrue(grep_matches(templ, '$prompt = <<<PROMPT'))
        sinks = cmds_of('llm.md', 'LLM-02')[0]
        self.assertTrue(grep_matches(sinks, "panel.innerHTML = payload.markup;"))
        self.assertFalse(grep_matches(sinks, 'panel.textContent = payload.answer;'))
        rt03 = cmds_of('rust-tauri.md', 'RT-03')[0]
        self.assertTrue(grep_matches(rt03, '"allow": [{ "path": "$DOCUMENT/**" }]'))
        self.assertFalse(grep_matches(rt03, '"allow": [{ "path": "$APPDATA/**" }]'))
        raw = cmds_of('js-ts.md', 'JS-05')[1]
        self.assertTrue(grep_matches(raw, 'return db.prepare(String(args.sql)).all();'))
        self.assertTrue(grep_matches(raw, 'await pool.query(req.body.sql);'))
        self.assertFalse(grep_matches(raw, 'db.prepare("SELECT id FROM orders WHERE id = ?").get(id);'))


BASH = shutil.which('bash')


def hunt_script(pack_name, hunt_id):
    """The pack's setup block plus the shell blocks of one hunt section."""
    text = (h.FW / 'hunt-packs' / pack_name).read_text(encoding='utf-8')
    setup = re.findall(r'```sh\n(.*?)```', text.split('\n### ', 1)[0], flags=re.S)
    body = next(b for title, b in sections(text) if title.split()[0] == hunt_id)
    return '\n'.join(setup + re.findall(r'```sh\n(.*?)```', body, flags=re.S))


def write_tree(root, files):
    for rel, content in files.items():
        path = Path(root) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')


@unittest.skipUnless(BASH and GREP, 'bash and grep needed')
class TestHuntRuns(unittest.TestCase):
    """Run hunts end to end on small invented repositories."""

    def run_hunt(self, pack_name, hunt_id, files):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            write_tree(tmp, files)
            run = subprocess.run([BASH, '--noprofile', '--norc', '-c', hunt_script(pack_name, hunt_id)],
                                 cwd=tmp, capture_output=True, text=True, timeout=60,
                                 env={'PATH': '/usr/bin:/bin', 'LANG': 'C'})
        self.assertEqual(run.stderr, '', hunt_id)
        return run.stdout.splitlines()

    def test_js18_checks_nearest_manifests_in_a_monorepo(self):
        out = self.run_hunt('js-ts.md', 'JS-18', {
            'package.json': '{"private": true, "devDependencies": {"typescript": "5.0.0"}}',
            'apps/web/package.json': '{"dependencies": {"react": "18.0.0", "@acme/ui": "1.0.0"}}',
            'apps/web/src/page.tsx': ('import React from "react";\n'
                                      'import { Button } from "@acme/ui/button";\n'
                                      'import { readFile } from "fs";\n'
                                      'import { createHash } from "node:crypto";\n'
                                      'import { Readable } from "stream";\n'
                                      'import ts from "typescript";\n'
                                      'import { local } from "./local";\n'
                                      'import { verifyToken } from "made-up-auth-kit/verify";\n'),
            'apps/api/package.json': '{"dependencies": {"express": "4.0.0"}}',
            'apps/api/server.js': 'import express from "express";\nimport React from "react";\n',
        })
        self.assertEqual(out, [
            'not declared: made-up-auth-kit (imported in ./apps/web/src/page.tsx)',
            'not declared: react (imported in ./apps/api/server.js)',
        ])

    def test_js18_reports_files_outside_any_package(self):
        out = self.run_hunt('js-ts.md', 'JS-18', {
            'scripts/build.mjs': 'import esbuild from "esbuild";\n',
            'app/package.json': '{"dependencies": {}}',
        })
        self.assertEqual(out, ['no package.json above: ./scripts/build.mjs'])

    def test_wp19_lists_only_plain_calls_to_undefined_functions(self):
        out = self.run_hunt('php-wordpress.md', 'WP-19', {
            'acme-plugin/acme-plugin.php': (
                '<?php\n'
                'function acme_missing_woocommerce_notice() {}\n'
                'function wp_acme_helper() { return 1; }\n'
                "add_action( 'admin_notices', 'acme_missing_woocommerce_notice' );\n"
                'acme_missing_woocommerce_notice();\n'
                'wp_acme_helper();\n'
                "$value = get_option( 'acme' );\n"
                "$header = $request->get_header( 'authorization' );\n"
                '$one = Acme_Registry::get_instance();\n'
                '$fee = wc_get_cart_fee_total_safe( $cart );\n'),
            'acme-plugin/tests/test-cache.php': (
                '<?php\nclass Test_Cache {\n'
                '    public function test_get_value_is_cached() { $this->assertTrue( is_cached() ); }\n}\n'),
        })
        names = sorted(line.split()[1] for line in out)
        self.assertEqual(names, ['add_action', 'get_option', 'is_cached', 'wc_get_cart_fee_total_safe'])


    def test_wp20_finds_discarded_results_only(self):
        out = self.run_hunt('php-wordpress.md', 'WP-20', {
            'acme/includes/class-acme-store.php': (
                '<?php\n'
                '$wpdb->insert( $table, $row, $formats );\n'
                '$ok = $wpdb->insert( $table, $row, $formats );\n'
                "if ( false === $wpdb->update( $table, $row, $where ) ) { return; }\n"
                "    $wpdb->query( 'COMMIT' );\n"
                "wp_mail( $to, $subject, $body );\n"
                "$sent = wp_mail( $to, $subject, $body );\n"
                "$this->logger->insert( $entry );\n"),
        })
        self.assertEqual([line.split(':', 2)[1] for line in out], ['2', '5', '6'])

    def test_js20_finds_swallowed_errors_and_unchecked_fetch(self):
        out = self.run_hunt('js-ts.md', 'JS-20', {
            'src/save.ts': ('try { await save(); } catch (err) {}\n'
                            'await notify().catch(() => null);\n'
                            'await audit().catch((e) => { log(e); throw e; });\n'
                            'try { run(); } catch (err) { report(err); throw err; }\n'),
            'src/client.ts': 'const res = await fetch(url);\nreturn res.json();\n',
            'src/checked.ts': 'const res = await fetch(url);\nif (!res.ok) throw new Error(String(res.status));\n',
        })
        self.assertEqual(sorted(out), sorted([
            './src/save.ts:1:try { await save(); } catch (err) {}',
            './src/save.ts:2:await notify().catch(() => null);',
            'fetch without a status check: ./src/client.ts',
        ]))

    # v2.2.0 packs: multi-step hunts, run on invented repositories.

    def test_sh01_sh03_find_unverified_webhooks_and_unauthenticated_routes(self):
        files = {
            'app/routes/webhooks.orders.tsx': ('export const action = async ({ request }) => {\n'
                                               '  const body = await request.json();\n};\n'),
            'app/routes/webhooks.app.uninstalled.tsx': ('export const action = async ({ request }) => {\n'
                                                        '  const { shop } = await authenticate.webhook(request);\n};\n'),
            'app/routes/app._index.tsx': ('export const loader = async ({ request }) => {\n'
                                          '  await authenticate.admin(request);\n};\n'),
            'app/routes/api.stats.tsx': 'export async function loader() { return json(await stats()); }\n',
            'app/routes/about.tsx': 'export default function About() { return null; }\n',
        }
        self.assertEqual(self.run_hunt('shopify.md', 'SH-01', files),
                         ['webhook handler without verification: ./app/routes/webhooks.orders.tsx'])
        self.assertEqual(sorted(self.run_hunt('shopify.md', 'SH-03', files)), [
            'route without a Shopify authenticate call: ./app/routes/api.stats.tsx',
            'route without a Shopify authenticate call: ./app/routes/webhooks.orders.tsx',
        ])

    def test_llm05_lists_model_calls_without_an_output_limit(self):
        out = self.run_hunt('llm.md', 'LLM-05', {
            'src/summary.ts': 'const r = await client.messages.create({ model, messages });\n',
            'src/chat.py': 'r = client.chat.completions.create(model=m, messages=msgs, max_tokens=500)\n',
            'src/agent.ts': 'for (let step = 0; step < 8; step++) { await step1(); }\n',
        })
        self.assertEqual(out, ['no output-token limit: ./src/summary.ts'])

    def test_llm05_skips_embedding_only_files(self):
        out = self.run_hunt('llm.md', 'LLM-05', {
            'inc/embeddings.php': "$r = wp_remote_post( 'https://api.openai.com/v1/embeddings', $args );\n",
            'inc/chat.php': "$r = wp_remote_post( 'https://api.openai.com/v1/chat/completions', $args );\n",
        })
        self.assertEqual(out, ['no output-token limit: ./inc/chat.php'])

    def test_hunts_skip_review_output(self):
        for pack, hid, files in (
            ('llm.md', 'LLM-05', {'review-output/run-1/x.ts': 'await client.messages.create({ model });\n'}),
            ('rust-tauri.md', 'RT-03', {'review-output/caps.json': '"permissions": ["fs:default"]\n'}),
        ):
            self.assertEqual(self.run_hunt(pack, hid, files), [], pack)

    def test_rt12_lists_crates_missing_from_cargo_toml(self):
        out = self.run_hunt('rust-tauri.md', 'RT-12', {
            'src-tauri/Cargo.toml': ('[package]\nname = "acme"\n\n[dependencies]\n'
                                     'serde_json = "1"\ntauri = { version = "2" }\n'
                                     'reqwest.workspace = true\n\n[dependencies.tokio]\nversion = "1"\n'),
            'src-tauri/src/main.rs': ('use std::fs;\nuse serde_json::Value;\nuse tauri::Manager;\n'
                                      'use reqwest::Client;\nuse tokio::fs as afs;\nuse crate::db;\n'
                                      'pub use made_up_keychain::Vault;\n'),
        })
        self.assertEqual(out, ['not in any Cargo.toml: made_up_keychain'])

    def test_py07_lists_route_files_without_an_auth_check(self):
        out = self.run_hunt('python.md', 'PY-07', {
            'api/admin.py': '@router.post("/admin/users/{uid}/delete")\ndef delete(uid: int):\n    pass\n',
            'api/me.py': ('@router.get("/me")\n'
                          'def me(user: User = Depends(get_current_user)):\n    return user\n'),
            'web/views.py': '@csrf_exempt\ndef hook(request):\n    pass\n',
        })
        self.assertEqual(sorted(out), [
            './web/views.py:1:@csrf_exempt',
            'routes with no visible auth check: ./api/admin.py',
        ])

    def test_py13_lists_imports_no_manifest_or_module_provides(self):
        out = self.run_hunt('python.md', 'PY-13', {
            'requirements.txt': 'Flask==3.0\npython-dateutil>=2.8\n',
            'pyproject.toml': '[project]\ndependencies = [\n  "requests>=2",\n]\n',
            'app/__init__.py': '',
            'app/main.py': ('import os\nimport flask\nfrom requests import get\n'
                            'from app import helpers\nfrom . import local\nimport made_up_sdk\n'),
            'app/helpers.py': 'import json\n',
            '.venv/lib/site-packages/made_up_sdk/__init__.py': '',
        })
        self.assertEqual(sorted(out), ['json', 'made_up_sdk', 'os'])


if __name__ == '__main__':
    unittest.main()
