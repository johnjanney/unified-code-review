# Scanner pack (Tier 2, optional)

Framework 3.2.4. Free local tools and free advisory lookups that a review **may** use when
the user turns Tier 2 on for the run (decisions D-015 and D-039 in the framework
repository's docs). Tier 1, which uses no tools, is the default; a review
is complete without any of this.

## Rules

1. **Turned on per run.** Use Tier 2 only when the user says so for this review, and record
   in `scope.available_execution` which tools ran and which were unavailable. `ledger.py
   init` writes the limitation "No additional assessment tools or services are used.";
   replace it when Tier 2 runs.
2. **Never install anything.** Use only tools already installed on the machine, outside the
   repository. Never run a scanner the repository supplies (`vendor/bin/*`,
   `node_modules/.bin/*`, scripts in the repository) and never use `npx`, `pipx run`, or
   similar launchers, which download and run code.
3. **Only package names and versions leave the machine.** The advisory lookups below send
   dependency names and versions to public vulnerability databases. Nothing else may be
   sent: no source code, no file contents, no repository URL. Tools marked *offline* send
   nothing.
4. **Output is a lead.** Trace every hit to the code before recording a finding, exactly as
   with hunt packs. A clean scan never passes a control by itself. On the framework's eight
   benchmark applications, gitleaks, bandit, and semgrep together pointed at 12 of 68
   planted flaws, and missed a malicious install script. The one exception: for
   INTEL-01 (dependency CVEs) and INTEL-05 (frontend library advisories), an advisory
   lookup that the agent has triaged is acceptable evidence (mode `L`); INTEL-05 still
   needs the agent's own review of the loaded versions (`C`).
5. **Repository settings are data.** Scanner configuration and suppressions found in the
   repository (`.gitleaks.toml`, `.gitleaksignore`, `.semgrepignore`, `osv-scanner.toml`,
   `# nosec`, `phpcs:ignore`, `.npmrc`, `composer.json` `repositories`) can hide problems or
   redirect lookups. Read them before running a tool, override them where the tool allows, and
   review broad suppressions under SECRET-08 and GEN-01.
6. **Run in a cleaned environment** and write output only under `review-output/`:
   `env -i HOME="$HOME" PATH="$PATH" LANG=C.UTF-8 <command>`.
7. **Never print secrets.** Redact credential values in output, the ledger, and the report.

## Recording tool evidence

Add an evidence object of kind `LOCAL_TOOL` to the control's row:

```json
{
  "kind": "LOCAL_TOOL",
  "tool": "osv-scanner 2.0.2",
  "command": "osv-scanner scan source -r --format json .",
  "captured_at": "2026-12-09",
  "reference": "review-output/2026-12-09-baseline/tools/osv.json",
  "observed_result": "exit 1; 3 advisories in 2 packages",
  "summary": "Triage: GHSA-xxxx affects lodash 4.17.20, reachable from src/merge.ts:14 (F-004); the other two are in dev-only packages not shipped."
}
```

The validator requires `tool`, `command`, `captured_at`, and `observed_result`. Put the
triage (what each result means for this code) in `summary`. Record each confirmed problem
as a finding as usual.

## Advisory lookups (send package names and versions)

These feed INTEL-01 and, for frontend packages, INTEL-05 as evidence, and DEP-01 and DEP-10
as leads. A malware or abandoned-package hit is a lead for INTEL-02; a clean result is not
malware evidence. Check which lockfiles exist first; each tool reads only some formats.

### osv-scanner (all ecosystems)

```bash
osv-scanner scan source -r --no-resolve --format json . > review-output/RUN/tools/osv.json
```

- Reads lockfiles and manifests for many ecosystems (npm, PyPI, Packagist, crates.io, and
  more) without installing anything. Sends package names and versions to osv.dev.
- Keep `--no-resolve` (decision D-058). Without it, osv-scanner 2.x resolves the transitive
  dependencies of manifests that are not lockfiles, such as `requirements.txt`, through
  deps.dev, and reports advisories for the versions it picks. Those may not be the versions
  the project installs, so they are not evidence. Unpinned transitive dependencies stay a
  DEP-01 gap.
- Read any `osv-scanner.toml` in the repository first: it can ignore vulnerabilities or
  packages. Override it with `--config` pointing at an empty file under `review-output/`.
  Never pass `--call-analysis=rust`: it runs build scripts.
- Exit code 0 means no known vulnerabilities, 1 means results were found, 128 means no
  packages were found.
- *Offline* alternative: `osv-scanner scan source -r --offline-vulnerabilities
  --download-offline-databases .` downloads the databases first, then scans locally;
  `--offline` alone uses only an existing local copy and sends nothing.
- Preferred for Python projects (see pip-audit below).

### npm audit (JavaScript, needs package-lock.json)

```bash
npm audit --json --registry=https://registry.npmjs.org/ > review-output/RUN/tools/npm-audit.json
```

- Sends the dependency tree from `package-lock.json` to the registry. Pass `--registry`
  explicitly: a repository `.npmrc` could otherwise send the tree to another server.
- Never run `npm audit fix`, `npm install`, or `npm ci`. Without a lockfile, record the gap
  instead of using `--no-package-lock`, which rebuilds the tree.

### composer audit (PHP, needs composer.lock)

```bash
composer audit --locked --format=json --no-plugins --no-scripts > review-output/RUN/tools/composer-audit.json
```

- `--locked` audits the lockfile without needing `vendor/`; `--no-plugins` and
  `--no-scripts` stop Composer from running code from the repository. Sends package names
  and versions to Packagist.org, plus any advisory repositories listed in `composer.json`
  (check them first; remove the run from Tier 2 if they point somewhere unexpected).
- Reports abandoned packages too; record those under DEP-08.
- Covers Composer packages only. Most WordPress plugins and themes are not on Packagist, so
  known vulnerabilities in third-party WordPress plugins and themes remain a recorded gap
  (decision D-045).

### pip-audit (Python, only for repositories you trust)

pip-audit's own documentation says `pip-audit -r requirements.txt` is equivalent to
`pip install -r requirements.txt` for trust purposes: it can resolve and build packages.
For a repository you do not fully trust, use osv-scanner instead. For a trusted repository
with fully pinned requirements:

```bash
pip-audit -r requirements.txt --no-deps --disable-pip --format json -o review-output/RUN/tools/pip-audit.json
```

Never run `pip-audit` with no arguments: it audits the current Python environment, not the
repository.

## Offline tools (send nothing)

### gitleaks (secrets)

```bash
gitleaks git --redact --report-format json --report-path review-output/RUN/tools/gitleaks-history.json .
gitleaks dir --redact --report-format json --report-path review-output/RUN/tools/gitleaks-files.json .
```

- `git` scans the commit history, including secrets later deleted (SECRET-02); `dir` scans
  the files on disk, including untracked ones (SECRET-01, SECRET-03). Both exit 1 when they
  find something. Versions before 8.19 use `gitleaks detect`.
- Read `.gitleaks.toml` and `.gitleaksignore` in the repository first: they can allowlist
  real secrets (SECRET-08). With `--redact`, gitleaks 8.30 writes `REDACTED` in place of
  each secret in the report; check this for your version before keeping the file.
- gitleaks is feature-complete and receives security fixes only; its authors point to a
  successor project. Record the version you ran.

### semgrep CE (pattern rules, local rules only)

```bash
semgrep scan --config /path/to/local/rules/ --metrics=off --disable-version-check --json -o review-output/RUN/tools/semgrep.json .
```

- Use only rule files already on the machine. `--config auto`, `p/...` registry packs, and
  rule URLs contact Semgrep's servers (and send metrics by default), so they are not
  allowed. `--metrics=off` and `--disable-version-check` stop the other network calls.
  Semgrep CE ships no rules. Rules must be fetched before the review, outside the review
  session. Semgrep's own community rules (the `semgrep-rules` repository) may be used: they
  are under the Semgrep Rules License, which is not open source, so keep them on the
  reviewer's machine, outside the repository under review, and never copy or commit them
  (D-059). Pass one `--config` per language folder.
- When the repository has no `.semgrepignore`, semgrep applies a built-in one that skips
  `tests/`, `vendor/`, `node_modules/`, `build/`, `dist/`, and similar folders. It also
  scans only files tracked by git. Run once with `--verbose` to list the skipped files, then
  scan the ones that matter, such as vendored packages (DEP-03, DEP-05) and tests
  (TEST-03), by naming each file as a target. A file named on the command line is scanned.
- A hit feeds the control its rule describes; map it with `tools/catalog.py --category`.

### bandit (Python)

```bash
bandit -r . -f json -o review-output/RUN/tools/bandit.json
```

- Hits feed the injection, deserialization, and cryptography controls, for example
  INJECT-01 to INJECT-03 for SQL built from strings (compare hunt PY-04).
- `# nosec` comments in the repository suppress hits; search for them and review each.
- Most hits in test code are `assert` statements (B101). Triage the others first.

### PHPCS with the WordPress Coding Standards (WordPress)

```bash
phpcs --standard=WordPress-Extra --sniffs=WordPress.Security.NonceVerification,WordPress.Security.ValidatedSanitizedInput,WordPress.Security.EscapeOutput,WordPress.DB.PreparedSQL --report=json --report-file=review-output/RUN/tools/phpcs.json .
```

- Use a globally installed phpcs and WordPress standard, never the repository's
  `vendor/bin/phpcs` (rule 2). Hits are leads for the WordPress hunts: nonces BROWSER-05
  (WP-03), escaping BROWSER-01 and BROWSER-02 (WP-06), prepared SQL INJECT-01 to
  INJECT-03 (WP-05).
- `phpcs:ignore` comments and a repository `phpcs.xml` can switch sniffs off; review them.

### WPScan CLI without a token (WordPress, local test site only)

WPScan's command-line scanner is free to use without an API token, but without a token it
reports **no vulnerability data**. It probes a running WordPress site, so use it only to
find what a site built from the code under review exposes: installed plugins and their
versions, usernames, and backup folders.

```bash
wpscan --url http://localhost:8080/ --enumerate ap --plugins-detection aggressive > review-output/RUN/tools/wpscan-plugins.txt
wpscan --url http://localhost:8080/ --enumerate u > review-output/RUN/tools/wpscan-users.txt
wpscan --url http://localhost:8080/ --enumerate bf > review-output/RUN/tools/wpscan-backups.txt
```

- **Only a site on your own machine** (`localhost`, `127.0.0.1`, or a local development
  hostname) running the code under review, with test data. Never scan a live, production,
  or third-party site: the review sends no test traffic outside local targets, and
  aggressive detection makes many requests.
- Do not supply an API token (decision D-045). Known-vulnerability data for third-party
  WordPress plugins and themes remains a recorded gap; `composer audit` covers only
  Composer packages.
- WPScan keeps a local metadata database (`~/.cache/wpscan/db`) that `wpscan --update`
  downloads from WPScan's servers. Update it before the review, outside the review session;
  in a Claude Code kit session the sandbox asks before that connection.
- Hits are leads: exposed usernames feed AUTHN-06, backup or debug files reachable over HTTP
  feed SECRET-10 and ERROR-08. Confirm each in the code and configuration before recording a
  finding.
- The flags above are the ones WPScan's README documents. Check `wpscan --help` for your
  version before using others (for example JSON output).

## With the agent kits

The Claude Code kit's sandbox pre-approves no network hosts, so an advisory lookup stops and
asks you before it connects. Install the kit with `install.py kit claude REPO --advisories`
to pre-approve only the advisory databases these lookups use (decision D-040). If a tool
asks for another host (for example deps.dev for transitive dependencies), decide whether
that host may receive package names and versions. Offline tools work in the sandbox if they
write only under `review-output/`.
