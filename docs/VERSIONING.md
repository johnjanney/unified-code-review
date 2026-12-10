# Versioning

Last updated: 2026-12-09 · Framework version: 3.1.0

## 1. Scheme

This project adheres to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html). Versions follow the `MAJOR.MINOR.PATCH` format, with optional pre-release identifiers (such as `-rc.1`). Git tags are prefixed with `v` (e.g., `v2.0.0`).

## 2. What is versioned

There is one product version for the entire framework repository. However, the catalog schema version and ledger schema version are tracked independently to allow for controlled migration and validation. 

A major bump to the ledger schema forces a corresponding major bump to the framework version.

| Framework version | Catalog schema | Ledger schema |
| --- | --- | --- |
| 2.0.0 | 2.0 | 2.0 |
| 2.0.1 | 2.0 | 2.0 |
| 2.1.0 | 2.0 | 2.0 |
| 2.1.1 | 2.0 | 2.0 |
| 2.2.0 | 2.0 | 2.0 |
| 3.0.0 | 3.0 | 3.0 |
| 3.1.0 | 3.0 | 3.0 |
| 3.1.1 | 3.0 | 3.0 |
| 3.1.2 | 3.0 | 3.0 |
| 3.1.3 | 3.0 | 3.0 |
| 3.1.4 | 3.0 | 3.0 |
| 3.1.5 | 3.0 | 3.0 |
| 3.1.6 | 3.0 | 3.0 |
| 3.2.0 | 3.0 | 3.0 |
| 3.2.1 | 3.0 | 3.0 |
| 3.2.2 | 3.0 | 3.0 |
| 3.2.3 | 3.0 | 3.0 |
| 3.2.4 | 3.0 | 3.0 |

## 3. Meaning of MAJOR, MINOR, and PATCH

The "API" of this framework consists of control IDs, evidence and status semantics, the ledger format, tool command-line interfaces, and installation paths. Changes are categorized as follows:

- **MAJOR:**
  - A control is removed, renumbered, or repurposed.
  - A control's modes change in a way that turns a previously valid PASS into an invalid one.
  - Statuses, evidence kinds, or decision values change meaning.
  - The ledger format changes so that older ledgers no longer validate.
  - The install or directory paths that adopters reference change.
  - The framework completion gate logic changes.
- **MINOR:**
  - New controls, categories, profiles, hunt packs, templates, tools, or tags are added.
  - New optional ledger fields are introduced.
  - Stricter validation of data that was previously unchecked is enforced, provided no previously valid well-formed ledger is rejected.
  - *Note on catalog additions (since 2.1.0, [D-026](DECISIONS.md#d-026)):* a new control carries `added_in` with the release that adds it. The validator requires rows only for controls whose `added_in` is not newer than the ledger's `framework_version`, so older ledgers stay valid and adding a control is **MINOR**. A new control without `added_in` would invalidate older ledgers and would be **MAJOR**.
  - *Note on profile additions (since 2.2.0, [D-032](DECISIONS.md#d-032)):* a control that joins a profile is listed in the profile's `joined` map with the release that adds it, so older ledgers keep their profile and the change is **MINOR**.
  - *Note on stricter validation:* a ledger is "well-formed" when it uses only the values FRAMEWORK.md defines (statuses, evidence kinds, decision values) and a valid `framework_version`. 2.1.0's decision-value check (V3) rejects only ledgers that were not well-formed in this sense ([A-013](ASSUMPTIONS.md#a-013)).
- **PATCH:**
  - Wording clarifications that do not alter a requirement's meaning.
  - Typo fixes and documentation updates.
  - Validator bug fixes that only turn unexpected crashes into clean error messages.
  - Addition of test suites or test cases.
  - Fixes to a hunt's search commands that reduce false alarms or errors without changing which controls the hunt feeds ([D-031](DECISIONS.md#d-031)).

## 4. Where the version lives

The framework version number is declared in these places, all under `framework/`:
- `FRAMEWORK.md` ("Version **3.1.0**")
- `catalog/controls.json` (`framework_version`; the validator compares ledgers against it)
- `catalog/profiles.json` (`framework_version`)
- The header line of each hunt pack in `hunt-packs/` ("Framework 3.1.0."), and the same header line in `SCANNERS.md` and `PERFORMANCE.md`
- The generated files (`templates/assessment-template*.json`, `catalog/stats.json`, `CONTROLS.md`) take it from `controls.json` when `tools/build.py` runs
- Git annotated tags

`tests/test_catalog_consistency.py` checks that all hand-edited stamps agree, and `tests/test_generated_in_sync.py` that the generated files are current. `install.py copy` records the version and git description in `VERSION.json`, and `install.py check` compares a repository's copy or pointer with the central install.

Three format versions are separate from the framework version and change only when their format does (MAJOR for an incompatible change): the ledger `schema_version` (3.0 since framework 3.0.0), the catalog `schema_version` in `controls.json` (3.0, recorded in each ledger as `catalog_version`), and the profiles `schema_version` in `profiles.json` (2.0; the optional `gate` field added in 3.1.0, and `findings_only` and `index` added in 3.2.0, are backward compatible). `framework/schemas/` describes each format.

*Note on two-part vs three-part numbering:* labels before the first tagged release used "2.0" (two-part). Every tagged release uses the three-part form (`2.0.0`).

## 5. Tagging procedure

Releases must use annotated tags. Follow these steps when cutting a release:

```bash
git switch main && git pull --ff-only        # if a remote exists
python3 -m unittest discover -s tests         # must pass (from v2.0.1 onward)
# update CHANGELOG: move [Unreleased] → [X.Y.Z] - YYYY-MM-DD
git commit -am "release: vX.Y.Z"
git tag -a vX.Y.Z -m "vX.Y.Z — <one-line summary>"
git push origin main --follow-tags            # if a remote exists
```

Tags are immutable; they are never moved or deleted after being pushed. If a release contains a defect, a new PATCH release must be cut. Signed tags (`-s`) are optional. Tags are currently annotated and unsigned ([D-023](DECISIONS.md#d-023)).

## 6. Retroactive baseline

The v2.0.0 baseline is established retroactively at commit `d468486` in accordance with recommendation R-01 of the [Project Update Brief](PROJECT-UPDATE-BRIEF.md). It was tagged on 2026-12-08 with the following command:

```bash
git tag -a v2.0.0 d468486 -m "v2.0.0 — unified catalog baseline (retroactive)"
```

## 7. Branching strategy

For a solo maintainer, development uses short-lived topic branches that are merged directly into `main`. Releases and tags are cut exclusively from `main`. Recorded as [D-023](DECISIONS.md#d-023).

## 8. Deprecation policy

Features and controls are phased out responsibly:
1. **Deprecate:** Mark the control as deprecated (e.g., `"deprecated": true` with a note indicating the replacement) in a **MINOR** release.
2. **Remove:** Drop the control in a subsequent **MAJOR** release.

---

## Release checklist

- [ ] All unit tests pass (`python3 -m unittest discover -s tests`).
- [ ] Version strings in `framework/FRAMEWORK.md`, `framework/catalog/controls.json`, `framework/catalog/profiles.json`, and the hunt-pack headers agree, and `python3 framework/tools/build.py --check` passes.
- [ ] [CHANGELOG.md](CHANGELOG.md) is updated, moving entries out of `[Unreleased]`.
- [ ] [STATUS.md](STATUS.md) is updated to reflect the new version state.
- [ ] Related entries in [DECISIONS.md](DECISIONS.md), [ASSUMPTIONS.md](ASSUMPTIONS.md), and [OPENQUESTIONS.md](OPENQUESTIONS.md) are closed or updated.
- [ ] Git tag created using annotated tag syntax (`git tag -a vX.Y.Z`).
