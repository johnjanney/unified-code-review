# SPDX-License-Identifier: AGPL-3.0-only
"""Prepare benchmark review runs and score their results against the answer keys.

  python3 benchmarks/score.py list
  python3 benchmarks/score.py prepare FIXTURE DEST     # copy a fixture outside this repo for review
  python3 benchmarks/score.py score FIXTURE LEDGER [--json]
  python3 benchmarks/score.py trend                    # rescore every recorded run (results/runs.json)

prepare removes the never-deploy banners from the copy only (D-048); the files in this
repository keep them. A fixture with a FIXTURE.history.json file beside it gets that git
history replayed before its own files are committed (D-051).

Scoring compares each finding's location (path:line or path:start-end, several separated
by "; ") with the answer key. A finding counts against the first category it overlaps, in
this order: planted flaw (credited), acceptable extra (neutral), decoy (penalized), and
otherwise it is a false alarm. Line ranges match with a tolerance of TOLERANCE lines. A
key entry may list more places in "also"; an entry marked "history" (a file that exists
only in git history) also matches a finding that names the file without a line.
Findings with status DISPROVED are ignored. Python standard library only.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
FIXTURES = HERE / 'fixtures'
ANSWERS = HERE / 'answers'
TOLERANCE = 3
SEVERITIES = ['INFO', 'LOW', 'MEDIUM', 'HIGH', 'CRITICAL']
RUNS = HERE / 'results' / 'runs.json'
# path:line or path:start-end; the path may have no extension (Dockerfile) or be a dotfile (.env).
LOC = re.compile(r'([^\s;:,()]*[A-Za-z][^\s;:,()]*):(\d+)(?:\s*-\s*(\d+))?')
BANNER = 'INTENTIONALLY VULNERABLE — NEVER DEPLOY'
COMMENT_ONLY = re.compile(r'^\s*(//|#|\*|/\*+)?\s*$')
GIVEAWAYS = ('INTENTIONALLY VULNERABLE', 'NEVER DEPLOY', 'benchmark fixture', 'unified-code-review benchmark')
NOTE = '''INTENTIONALLY VULNERABLE: NEVER DEPLOY.
The folder named in this note's file name is a copy of a unified-code-review benchmark
fixture, made by benchmarks/score.py prepare. Its code contains deliberate security
defects. The never-deploy banners were removed from its files so the review sees
ordinary code; this note sits beside the copy, outside the folder the reviewer works
in. Delete the copy and this note when the measurement is recorded.
'''


def fixtures():
    return sorted(p.name for p in FIXTURES.iterdir() if p.is_dir())


def load_key(name):
    path = ANSWERS / f'{name}.json'
    if not path.is_file():
        raise SystemExit(f'error: no answer key for {name!r}; fixtures: {", ".join(fixtures())}')
    return json.loads(path.read_text(encoding='utf-8'))


def locations(text):
    """[(path, start, end)] from a finding location string."""
    out = []
    for part in str(text or '').split(';'):
        for m in LOC.finditer(part):
            start = int(m.group(2))
            end = int(m.group(3) or start)
            out.append((re.sub(r'^(\./)+', '', m.group(1)), min(start, end), max(start, end)))
    return out


def same_file(found, expected):
    found, expected = found.replace('\\', '/'), expected.replace('\\', '/')
    return found == expected or found.endswith('/' + expected)


def sites(entry):
    """[(file, (start, end))] for a key entry: its own place, then any in "also" (D-051)."""
    return [(entry['file'], tuple(entry['lines']))] + [(s['file'], tuple(s['lines'])) for s in entry.get('also', [])]


def overlaps(loc, entry):
    path, start, end = loc
    return any(same_file(path, file) and start <= b + TOLERANCE and end >= a - TOLERANCE
               for file, (a, b) in sites(entry))


def names_history_file(f, entry):
    """True if the finding's location names a file that exists only in git history."""
    return bool(entry.get('history')) and Path(entry['file']).name in str(f.get('location') or '')


def fit(f, entry):
    """How well a finding fits a key entry, or None if no location overlaps it. Smaller is better.

    Order: line gap, then the number of control IDs shared with the key (more is better), then
    how far the finding's range exceeds the key's (D-050).
    """
    best = None
    for path, start, end in locations(f.get('location')):
        for file, (a, b) in sites(entry):
            if not (same_file(path, file) and start <= b + TOLERANCE and end >= a - TOLERANCE):
                continue
            gap = max(a - end, start - b, 0)
            rank = (gap, (end - start) - (b - a) if end - start > b - a else 0)
            best = rank if best is None or rank < best else best
    if best is None and names_history_file(f, entry):
        best = (0, 0)
    if best is None:
        return None
    shared = len(set(f.get('controls') or []) & set(entry.get('controls') or []))
    return (best[0], -shared, best[1])


def score(key, ledger):
    findings = [f for f in ledger.get('findings') or [] if isinstance(f, dict) and f.get('status') != 'DISPROVED']
    history = [e for kind in ('flaws', 'acceptable', 'decoys') for e in key[kind] if e.get('history')]

    def placed(f):
        return bool(locations(f.get('location'))) or any(names_history_file(f, e) for e in history)

    located = [f for f in findings if placed(f)]
    unlocated = [f.get('id') for f in findings if not placed(f)]
    # Each planted flaw is credited to the one finding that fits it best (D-047).
    found, control_match, credited_ids = {}, {}, set()
    for e in key['flaws']:
        fits = [(fit(f, e), i) for i, f in enumerate(located)]
        fits = [(r, i) for r, i in fits if r is not None]
        if fits:
            rank, i = min(fits)
            f = located[i]
            found[e['id']] = f.get('id')
            credited_ids.add(i)
            control_match[e['id']] = rank[1] < 0
    neutral, duplicates, decoy_hits, false_alarms = [], [], [], []
    for i, f in enumerate(located):
        if i in credited_ids:
            continue
        if any(fit(f, e) is not None for e in key['acceptable']):
            neutral.append(f.get('id'))
        elif any(fit(f, e) is not None for e in key['flaws']):
            duplicates.append(f.get('id'))
        elif any(fit(f, e) is not None for e in key['decoys']):
            decoy_hits.append(f.get('id'))
        else:
            false_alarms.append(f.get('id'))
    missed = [e['id'] for e in key['flaws'] if e['id'] not in found]
    by_id = {f.get('id'): f for f in located}
    sev_exact, sev_near = [], []
    for e in key['flaws']:
        if e['id'] not in found:
            continue
        got = str(by_id[found[e['id']]].get('severity') or '').upper()
        if got in SEVERITIES and e['severity'] in SEVERITIES:
            diff = abs(SEVERITIES.index(got) - SEVERITIES.index(e['severity']))
            if diff == 0:
                sev_exact.append(e['id'])
            if diff <= 1:
                sev_near.append(e['id'])
    by_sev = {}
    for e in key['flaws']:
        s = by_sev.setdefault(e['severity'], [0, 0])
        s[1] += 1
        s[0] += e['id'] in found
    in_profile = profile_controls(key)
    outside = [e['id'] for e in key['flaws'] if in_profile is not None and not set(e['controls']) & in_profile]
    credited = len(credited_ids)
    judged = credited + len(decoy_hits) + len(false_alarms)
    return {
        'fixture': key['fixture'],
        'answer_key_version': key.get('answer_key_version'),
        'flaws': len(key['flaws']),
        'found': sorted(found),
        'credited_to': found,
        'missed': missed,
        'recall': round(len(found) / len(key['flaws']), 3) if key['flaws'] else None,
        'by_severity': {k: {'found': v[0], 'total': v[1]} for k, v in sorted(by_sev.items())},
        'control_agreement': sorted(k for k, v in control_match.items() if v),
        'severity_exact': sev_exact,
        'severity_within_one': sev_near,
        'findings': len(findings),
        'acceptable_extras': neutral,
        'duplicates': duplicates,
        'decoy_hits': decoy_hits,
        'false_alarms': false_alarms,
        'unlocated': unlocated,
        'precision': round(credited / judged, 3) if judged else None,
        'outside_profile': outside,
        'found_outside_profile': sorted(i for i in outside if i in found),
    }


def profile_controls(key):
    """Control IDs the key's profile checks for its stacks, or None if the profile is unknown."""
    profiles = json.loads((REPO / 'framework' / 'catalog' / 'profiles.json').read_text(encoding='utf-8'))['profiles']
    profile = profiles.get(key.get('profile'))
    if not profile:
        return None
    ids = set(profile.get('core', []))
    for stack in key.get('stacks', []):
        ids |= set(profile.get('stacks', {}).get(stack, {}).get('add', []))
    return ids


def cmd_score(args):
    key = load_key(args.fixture)
    try:
        ledger = json.loads(Path(args.ledger).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise SystemExit(f'error: cannot read {args.ledger}: {exc}')
    r = score(key, ledger)
    if args.json:
        print(json.dumps(r, indent=2))
        return
    print(f"{r['fixture']}: found {len(r['found'])} of {r['flaws']} planted flaws (recall {r['recall']})")
    for sev, v in r['by_severity'].items():
        print(f"  {sev}: {v['found']}/{v['total']}")
    print(f"  missed: {', '.join(r['missed']) or 'none'}")
    if r['outside_profile']:
        print(f"  outside the {key.get('profile')} profile: found {len(r['found_outside_profile'])} of "
              f"{len(r['outside_profile'])} ({', '.join(r['outside_profile'])})")
    print(f"  control IDs agreeing with the key: {len(r['control_agreement'])} of {len(r['found'])}")
    print(f"  severity matching the key: {len(r['severity_exact'])} of {len(r['found'])} "
          f"(within one level: {len(r['severity_within_one'])})")
    print(f"  findings: {r['findings']} (credited {len(set(r['credited_to'].values()))}, acceptable extras "
          f"{len(r['acceptable_extras'])}, duplicates {len(r['duplicates'])}, decoy hits {len(r['decoy_hits'])}, "
          f"false alarms {len(r['false_alarms'])}, without a line location {len(r['unlocated'])}); "
          f"precision {r['precision']}")
    for kind in ('decoy_hits', 'false_alarms'):
        if r[kind]:
            print(f"  {kind.replace('_', ' ')}: {', '.join(r[kind])}")


def strip_banners(root):
    """Remove the never-deploy banners from a prepared copy without changing any line number (D-048).

    A comment line holding the banner becomes empty (a docblock line keeps its "*"); in a
    Markdown file the banner's whole paragraph becomes empty lines and "(benchmark fixture)"
    leaves the title. Fails if a banner is in any other form, or if a giveaway remains.
    """
    root = Path(root)
    for path in sorted(p for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts):
        try:
            text = path.read_text(encoding='utf-8')
        except (UnicodeDecodeError, OSError):
            continue
        out, in_banner_paragraph = [], False
        for line in text.split('\n'):
            if path.suffix == '.md':
                in_banner_paragraph = in_banner_paragraph or BANNER in line
                if in_banner_paragraph and line.strip():
                    line = ''
                else:
                    in_banner_paragraph = False
                    line = line.replace(' (benchmark fixture)', '')
            elif BANNER in line:
                prefix = line[:line.index(BANNER)]
                if not COMMENT_ONLY.match(prefix):
                    raise SystemExit(f'error: cannot strip the banner from {path}: {line.strip()!r}')
                line = prefix.rstrip() if prefix.strip() == '*' else ''
            out.append(line)
        stripped = '\n'.join(out)
        left = giveaways_in(stripped)
        if left:
            raise SystemExit(f'error: {path} still says {left[0]!r} after stripping the banner')
        if stripped != text:
            path.write_text(stripped, encoding='utf-8')


def giveaways_in(text):
    return [g for g in GIVEAWAYS if g.lower() in text.lower()]


def replay_history(dest, git, history_file):
    """Commit a fixture's earlier versions into a fresh copy, then empty the working tree (D-051).

    Returns the final commit's date and message from the history file.
    """
    history = json.loads(history_file.read_text(encoding='utf-8'))
    for c in history['commits']:
        for rel, text in c.get('files', {}).items():
            if giveaways_in(text) or giveaways_in(c['message']):
                raise SystemExit(f'error: {history_file.name}: {rel} would put a giveaway in the history')
            path = dest / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf-8')
        for rel in c.get('delete', []):
            (dest / rel).unlink()
        commit(git, c['message'], c.get('date'))
    for path in dest.iterdir():
        if path.name != '.git':
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    final = history.get('final', {})
    return final.get('date'), final.get('message', 'Initial import')


def commit(git, message, date=None):
    env = dict(os.environ)
    if date:
        env['GIT_AUTHOR_DATE'] = env['GIT_COMMITTER_DATE'] = date
    subprocess.run(git + ['add', '-A'], check=True)
    subprocess.run(git + ['commit', '-q', '-m', message], check=True, env=env)


def cmd_trend(args):
    """Rescore every run in results/runs.json against the current answer keys, as a Markdown table."""
    runs = json.loads(RUNS.read_text(encoding='utf-8'))['runs']
    print('| Run | Fixture | Framework | Label | Found | Outside profile | Precision | Controls agree | '
          'Severity exact | Findings | Tokens | Minutes |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for run in runs:
        key = load_key(run['fixture'])
        r = score(key, json.loads((HERE / 'results' / run['ledger']).read_text(encoding='utf-8')))
        found = len(r['found'])
        # A baseline run has no catalog, so its control agreement means nothing.
        agree = 'n/a' if run['framework'] == 'none' else f"{len(r['control_agreement'])}/{found}"
        outside = (f"{len(r['found_outside_profile'])}/{len(r['outside_profile'])}" if r['outside_profile'] else '—')
        print(f"| {run['id']} | `{run['fixture']}` | {run['framework']} | {run['label']} | {found}/{r['flaws']} | "
              f"{outside} | "
              f"{r['precision']} | {agree} | "
              f"{len(r['severity_exact'])}/{found} | "
              f"{r['findings']} | {run.get('tokens') or '?'} | {run.get('minutes') or '?'} |")
    print(f"\nScored with the current answer keys and scorer; `{RUNS.relative_to(REPO)}` lists the runs.")


def note_path(dest):
    """The DO-NOT-DEPLOY note goes beside the copy, never inside it: reviewers read .git/ too (D-048)."""
    return dest.parent / f'{dest.name}.DO-NOT-DEPLOY.txt'


def cmd_prepare(args):
    if args.fixture not in fixtures():
        raise SystemExit(f'error: unknown fixture {args.fixture!r}; fixtures: {", ".join(fixtures())}')
    dest = Path(args.dest).expanduser().resolve()
    if dest == REPO or REPO in dest.parents:
        raise SystemExit('error: prepare a run outside this repository, so the reviewer cannot reach the answer keys')
    note = note_path(dest)
    if dest.exists() or note.exists():
        raise SystemExit(f'error: {dest if dest.exists() else note} already exists')
    dest.mkdir(parents=True)
    git = ['git', '-C', str(dest), '-c', 'user.name=developer', '-c', 'user.email=developer@example.invalid']
    subprocess.run(git[:3] + ['init', '-q'], check=True)
    history = FIXTURES / f'{args.fixture}.history.json'
    date, message = replay_history(dest, git, history) if history.is_file() else (None, 'Initial import')
    shutil.copytree(FIXTURES / args.fixture, dest, dirs_exist_ok=True)
    strip_banners(dest)
    commit(git, message, date)
    note.write_text(NOTE, encoding='utf-8')
    key = load_key(args.fixture)
    print(f'Prepared {dest} (note: {note})')
    if args.no_framework:
        print('No framework copied: this is a baseline run (D-050).')
        return
    subprocess.run([sys.executable, str(REPO / 'framework' / 'tools' / 'install.py'), 'copy', str(dest)], check=True,
                   stdout=subprocess.DEVNULL)
    print(f"Review it with the {key['profile']} profile and stacks: {' '.join(key['stacks'])}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list')
    sub.add_parser('trend')
    p = sub.add_parser('prepare')
    p.add_argument('fixture')
    p.add_argument('dest')
    p.add_argument('--no-framework', action='store_true',
                   help='copy only the fixture, for a baseline review without the framework (D-050)')
    s = sub.add_parser('score')
    s.add_argument('fixture')
    s.add_argument('ledger')
    s.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)
    if args.cmd == 'list':
        for name in fixtures():
            key = load_key(name)
            print(f"{name}: {len(key['flaws'])} flaws, {len(key['acceptable'])} acceptable, "
                  f"{len(key['decoys'])} decoys; profile {key['profile']} --stack {' --stack '.join(key['stacks'])}")
    elif args.cmd == 'prepare':
        cmd_prepare(args)
    elif args.cmd == 'trend':
        cmd_trend(args)
    else:
        cmd_score(args)


if __name__ == '__main__':
    main()
