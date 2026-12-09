# Start a unified agent-led review

Use FRAMEWORK.md and controls.json for a baseline review of this repository.
Use no additional third-party assessment tools or services. Inspect code, trace
cross-file behavior, and run targeted local tests with available project or
standard-library facilities. Do not install dependencies, query vendor scanners,
or send test traffic outside local targets. Existing Codex or Claude Code model
operation remains subject to its configured data handling.

Start in review-only mode unless fixing is already authorized. Preserve unrelated
edits. Read the applicable repository instructions and inspect scripts before
execution. Record exact scope and available execution facilities. Process controls
in batches and save progress after each batch. An interrupted review remains
incomplete; resume from its ledger.

Save an assessment report, assessment-results.json based on the template, a
reviewed-file ledger, and redacted local evidence. Cite file and line for findings.
State expected behavior, actual behavior, impact, preconditions, and confidence.
Separate confirmed findings from suspected findings. Test meaningful negative
cases, including two identities and two tenants when applicable.

For each control, record PASS, FAIL, NOT_APPLICABLE, NOT_TESTED, or BLOCKED.
Supply the required evidence kinds. Do not invent scanner results, current CVEs,
credential validity, numeric coverage, or deployed-system facts. When evidence is
absent, state 'Not found in documents.' and preserve the limitation.

If fixes are authorized, make focused fixes and meaningful regression tests, then
retest the affected controls. Do not weaken checks to obtain a pass. End with the
local review decision, external evidence gaps, unresolved findings, and remaining
human decisions. Never state that all vulnerabilities have been eliminated.
