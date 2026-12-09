# Versioning

Last updated: 2026-12-08 · Framework version: 2.0.1

## 1. Scheme

This project adheres to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html). Versions follow the `MAJOR.MINOR.PATCH` format, with optional pre-release identifiers (such as `-rc.1`). Git tags are prefixed with `v` (e.g., `v2.0.0`).

## 2. What is versioned

There is one product version for the entire framework repository. However, the catalog schema version and ledger schema version are tracked independently to allow for controlled migration and validation. 

A major bump to the ledger schema forces a corresponding major bump to the framework version.

| Framework version | Catalog schema | Ledger schema |
| --- | --- | --- |
| 2.0.0 | 2.0 | 2.0 |
| 2.0.1 | 2.0 | 2.0 |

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
  - *Note on Catalog Additions under v2.x:* Under ledger schema v2.x, adding any new control invalidates existing full ledgers because the validator requires every catalog ID to be present. Therefore, adding a control is a **MAJOR** change until ledger schema v3 (which introduces profile subsets with a pinned catalog version) is implemented. Once v3 is active, adding controls becomes **MINOR**.
- **PATCH:**
  - Wording clarifications that do not alter a requirement's meaning.
  - Typo fixes and documentation updates.
  - Validator bug fixes that only turn unexpected crashes into clean error messages.
  - Addition of test suites or test cases.

## 4. Where the version lives

The framework version number is declared in several locations across the repository:
- `FRAMEWORK.md` ("Version **2.0.1**")
- `assessment-template.json` (`framework_version`)
- Git annotated tags

`controls.json` `schema_version` and `assessment-template.json` `schema_version` are the **catalog** and **ledger** schema versions, not the framework version; they change only when those formats change (see the table above). A dedicated `framework_version` field in controls.json is planned. `tests/test_catalog_consistency.py` checks that FRAMEWORK.md and the template agree.

*Note on two-part vs three-part numbering:* Current internal labels use "2.0" (two-part). Starting with the first tagged release, version numbers adopt the strict three-part "2.0.0" SemVer form. A release checklist step ensures all version references agree prior to tagging.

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
- [ ] Version strings in `FRAMEWORK.md`, `controls.json`, and assessment templates agree.
- [ ] [CHANGELOG.md](CHANGELOG.md) is updated, moving entries out of `[Unreleased]`.
- [ ] [STATUS.md](STATUS.md) is updated to reflect the new version state.
- [ ] Related entries in [DECISIONS.md](DECISIONS.md), [ASSUMPTIONS.md](ASSUMPTIONS.md), and [OPENQUESTIONS.md](OPENQUESTIONS.md) are closed or updated.
- [ ] Git tag created using annotated tag syntax (`git tag -a vX.Y.Z`).
