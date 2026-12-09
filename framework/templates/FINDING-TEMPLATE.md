# Finding template

A finding is a defect, or a credible suspicion of one, found during a
review. Each finding is an object in the ledger's `findings` array, and each control row
that it affects lists the finding's `id` in `finding_ids`. Every FAIL row must link at
least one finding, and every linked ID must exist (V5). The validator checks the required
fields below (V4; decision D-025).

## Fields

| Field | Required | Content |
|---|---|---|
| `id` | yes | Unique within the ledger, for example `F-001`. |
| `title` | yes | One line: what is wrong and where. |
| `controls` | yes | Control IDs this finding fails or puts at risk, for example `["AUTHZ-02", "LOGIC-02"]`. |
| `location` | yes | `path/to/file.ext:line` or `:start-end`. Several locations go in one string, separated by `; `. |
| `status` | yes | `OPEN`, `FIXED`, `DISPROVED`, or `ACCEPTED_RISK` (see below). |
| `severity` | yes | `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `INFO` (see below). |
| `severity_rationale` | yes | One line: the impact, who can trigger it, and the preconditions. |
| `confidence` | yes | `CONFIRMED`, `LIKELY`, or `POSSIBLE` (see below). |
| `cwe` | recommended | CWE IDs, for example `["CWE-639"]`. |
| `input_path` | recommended | How attacker-controlled data reaches the code: route, parameter, file, message. |
| `preconditions` | recommended | What an attacker needs first: an account, a role, a setting, timing. |
| `expected` | recommended | What the code should do. |
| `actual` | recommended | What it does instead. |
| `impact` | recommended | What an attacker gains or what breaks. |
| `evidence` | recommended | Evidence objects in the same form as control evidence (`kind`, `reference`, `summary`, ...). |
| `proposed_fix` | recommended | The smallest change that closes the defect. |
| `retest` | when `FIXED` | The test or check that now shows the fix works, with its observed result. |
| `resolution` | when `DISPROVED` or `ACCEPTED_RISK` | Why the finding is not a defect, or why the risk is accepted. |
| `risk_owner` | when `ACCEPTED_RISK` | The person who accepted the risk. |
| `risk_expires` | when `ACCEPTED_RISK` | `YYYY-MM-DD`: the date the acceptance must be reviewed again. |

Never put secret values, personal data from the repository, or full tokens in a finding.
Point to the file and line, and describe the value ("a live API key").

### Choosing controls

Link the controls the defect actually fails, even when they are outside the profile you
are running. A profile lists the controls a review must cover; it does not limit which
controls a finding can name. Add a row for each out-of-profile control, set it to `FAIL`,
and link the finding ID, as you would for any other control. Browse a category with
`python3 tools/catalog.py --category LOGIC` to find the closest match.

Pairs that are easy to confuse:

| Defect | Control |
|---|---|
| Code returns success, or a stub value, from a branch that was never finished | LOGIC-07 |
| A real operation fails (a database write, an API call, an email) but the caller is told it worked | LOGIC-08 |
| A value the client sends decides a price, balance, or entitlement | LOGIC-02 |
| A one-time action (redeem, refund, issue) can be repeated for extra benefit | LOGIC-04 |
| A security control is turned off or weakened so the code works | GEN-01 |
| A bypass switch, such as an environment flag or header, skips authentication | AUTHN-10 |

## Severity

Severity is the harm if the defect is exploited, adjusted for how hard it is to exploit.
Decide impact first, then move down one level for each strong precondition (an
administrator account, a non-default setting, physical access, an unlikely race).

| Severity | Typical impact |
|---|---|
| `CRITICAL` | Anyone on the internet, without an account, can run code, take over accounts or the site, read or change all data, or move money. |
| `HIGH` | An ordinary user (customer, subscriber) can reach other users' data or administrator actions, change prices or payments, or cause lasting damage; or a critical impact needs one realistic precondition. |
| `MEDIUM` | Limited data exposure, abuse that needs user interaction (for example CSRF or stored XSS reachable only by trusted roles), missing rate limits on sensitive actions, or a high impact with strong preconditions. |
| `LOW` | Hardening gaps with no demonstrated path to harm: information leaks such as version numbers, missing defence-in-depth headers, weak but unexploited patterns. |
| `INFO` | Quality or maintainability observations with no security or correctness impact. |

Write the reasoning in `severity_rationale`, for example: "Unauthenticated caller can read
any order by ID; order IDs are sequential."

Priority (P0, P1, P2) belongs to controls and says how important a control is in general.
Severity belongs to findings and says how bad this particular defect is. A P2 control can
have a HIGH finding.

## Confidence

| Confidence | Meaning |
|---|---|
| `CONFIRMED` | Shown by a local test, a local run, or a complete trace from input to effect with no unverified step. |
| `LIKELY` | The code path is traced, but one step could not be executed or verified (for example a framework default or a deployment setting). |
| `POSSIBLE` | A pattern that is often a defect, not yet traced. Keep it OPEN until it is confirmed or disproved. |

Agreement between AI models is not confirmation. Only evidence raises confidence.

## Status

| Status | Meaning | Resolved? |
|---|---|---|
| `OPEN` | Not fixed and not disproved. | No |
| `FIXED` | Changed and retested; `retest` records the evidence. | Yes |
| `DISPROVED` | Shown not to be a defect; `resolution` records why. | Yes |
| `ACCEPTED_RISK` | A person decided to keep the defect for now; `resolution`, `risk_owner`, and `risk_expires` are recorded. | **No.** It still blocks a completion decision. |

## Example

```json
{
  "id": "F-001",
  "title": "Gift-wrap fee taken from the request in the cart fee hook",
  "controls": ["LOGIC-02"],
  "cwe": ["CWE-602"],
  "location": "includes/class-gift-wrap.php:88-104",
  "input_path": "POST /?wc-ajax=update_order_review, field gift_wrap_fee",
  "preconditions": "None; any shopper can edit the request.",
  "expected": "The server looks up the fee for the chosen wrap option.",
  "actual": "The fee uses the posted amount after casting it to float.",
  "impact": "A shopper can set any fee, including a negative one that discounts the order.",
  "severity": "HIGH",
  "severity_rationale": "Any shopper can change the order total; no account needed; limited to their own order.",
  "confidence": "CONFIRMED",
  "evidence": [
    {"kind": "LOCAL_TEST", "reference": "tests/test-gift-wrap-fee.php::test_negative_fee", "summary": "Posted -50.00; order total dropped by 50.00", "observed_result": "fee line -50.00"}
  ],
  "proposed_fix": "Accept only the wrap option ID from the request and read its fee from the product settings.",
  "status": "OPEN"
}
```

This example is invented for illustration.
