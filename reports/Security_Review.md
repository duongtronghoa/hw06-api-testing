# Defensive source review

Review scope: the selected routes at upstream commit `85af3ba875c88283615e22cb108f13e2fccaf0e9`.

| Case | Requirement | Source conclusion |
|---|---|---|
| A-035 | FR-04, SEC-02 | Route uses JWT middleware and selects the record by signed-in identity. |
| A-036 | FR-04, SEC-06 | Writable field enforcement needs remediation. Use an explicit server-side allowlist of the personal profile fields. |
| B-034 | SEC-02 | Route uses JWT middleware. Normal absence of a token also returned 401. |
| B-035 | FR-10 / FR-11 | Lookup is scoped to the authenticated owner by the database predicate. |
| B-036 | SEC-05 | Owned-order lookup and update use bound parameters. |
| B-037 | FR-10 | Customer guard permits a prohibited state. B-003 confirms the business-rule failure with the ordinary owner fixture. |
| B-038 | FR-10 | Terminal states have an early return. The update callback should handle write errors before reporting success. |
| C-039 | FR-12 / SEC-02 | Create route lacks the required JWT gate. Apply authentication before the write. |
| C-040 | FR-12 / SEC-03 | Create route lacks the required admin guard. Enforce the administrator role on the server before the write. |
| C-041 | SEC-05 | Insert values use database parameter binding. |

Static findings are design and remediation observations. The Newman suite did not run attacks, role escalation, cross-account access or injection reproduction. SEC-01 and SEC-07 concern credential storage/reset outside the chosen routes' functional scope. SEC-04 is a rendering requirement that needs separate frontend review. These conclusions do not attest to the security of the whole SUT.
