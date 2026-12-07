# SEC coverage matrix and defensive review

Pinned source revision `85af3ba875c88283615e22cb108f13e2fccaf0e9`. References are to the EShop README §9, API specification and the reviewed source in that revision.

| Requirement | A · profile | B · cancel | C · create |
|---|---|---|---|
| SEC-01 | Setup only | Setup only | Setup only |
| SEC-02 | Direct, dynamic and source | Direct, dynamic and source | Direct, positive admin path and adverse source finding |
| SEC-03 | Customer route, N/A | Customer route, N/A | Direct, adverse source finding |
| SEC-04 | Adjacent UI, adverse source finding | Adjacent UI, adverse source finding | Adjacent UI, scoped source coverage |
| SEC-05 | Selected write, source | Selected lookup and write, source | Selected insert, source |
| SEC-06 | Direct, adverse source finding | N/A, no profile write | N/A, no profile write |
| SEC-07 | N/A, no OTP reset | N/A, no OTP reset | N/A, no OTP reset |

| Requirement | Applies to | Evidence and result | Remaining scope |
|---|---|---|---|
| SEC-01 · Password storage | Login fixture setup, outside mutations A/B/C | Normal login supplies the test session. Scope review only. | Fixture login gives no evidence of credential storage; public run evidence omits credential material. |
| SEC-02 · Valid JWT | All three selected mutation routes | A-034/A-106 and B-013/B-014/B-032/B-106 refuse missing or plainly invalid credentials with unchanged state. A-035/B-034 trace JWT middleware. C-039 detects missing authentication in source. | Executed negative credential cases concern A and B. C gate presence and order were evaluated by source inspection. |
| SEC-03 · Admin role | C, via FR-12 | Valid administrator create C-037 demonstrates the allowed path. C-040 identifies the old guard gap and the fixed role decision by source inspection. | No HTTP test checked rejection of a non-admin or unauthenticated actor on C. |
| SEC-04 · Escaped UI rendering | Adjacent UI surfaces fed by A/B/C | A-109 and B-108 identify unsafe direct HTML rendering in the reviewed UI components. C-106 confirms product name and description use text interpolation in the reviewed detail component. | Static coverage of named surfaces only. No GUI or injection workload. |
| SEC-05 · Parameterized queries | Selected write and lookup statements | A-108, B-036 and C-041 find bound values in the selected mutation statements. | Statement-scoped source evidence. |
| SEC-06 · Immutable profile role | A | A-036 detects missing writable-field enforcement on the selected route. A-106/A-107 protect ordinary fixture state and peer profiles. | Source-only for the known protected-field gap. |
| SEC-07 · OTP | Password reset outside selected routes | Source contract mapped as out of scope. | Reset-specific entropy, expiry and one-use tests are absent. |
| FR-04 / FR-10 / FR-11 · Ownership | A/B | A-035/B-035 trace selection by verified account. A-104/A-107 and B-107 use ordinary authorized identity and out-of-band comparison. | Positive isolation evidence covers the exercised owner paths and monitored peers. |

## Reverified source findings

- **A-036 (FR-04/SEC-06).** The selected write is missing a server-enforced allowlist for protected account attributes. Acceptance requires constructing writes only from documented personal fields and using authenticated identity as target. Source reviewed at [backend/server.js L118–135](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/backend/server.js#L118-L135).
- **C-039 (FR-12/SEC-02).** The selected mutation has no valid-JWT gate in its route handler path. Acceptance requires verified session identity before any product write and early termination on authentication failure. [backend/server.js L167–177](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/backend/server.js#L167-L177)
- **C-040 (FR-12/SEC-03).** The selected path has no admin decision before its mutation. Acceptance requires an administrator check on the verified identity before persistence. [backend/server.js L167–177](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/backend/server.js#L167-L177)
- **Selected owner and parameter controls.** Reverified identity and profile targets around L100–135, product insertion around L167–177, and owned-order cancellation and bound statements around L321–343. [Backend source](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/backend/server.js)
- **B-037/B-038 (FR-10).** The owner path rejects delivered/canceled states before writing and misses the ordinary owner's shipping guard, corroborated by B-003. The update callback does not distinguish a failed database write before emitting success. The latter is a source reliability note; there was no database-fault injection. [Cancellation handler](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/backend/server.js#L321-L343)
- **Related UI.** Review surface locations are `frontend-web/src/App.jsx:27` (A-109), `frontend-admin/src/App.jsx:801` (B-108) and `frontend-web/src/pages/ProductDetail.jsx:47,52` (C-106). Findings apply to those render paths. [EShop source tree](https://github.com/ttbhanh/eshop-sut/tree/85af3ba875c88283615e22cb108f13e2fccaf0e9)

The invalid credential was a fixed synthetic value used only against A/B after verifying their authentication middleware. The extra customer logged in separately and operated on its own disposable records. Results and control comparisons are in [Original Newman JSON](../evidence/original-sut/full/Newman_Report.json). The original prompt restrictions in INT-0002–0004 precluded some useful routine controls. INT-0007–0009 distinguish those controls from exploitation and preserve defensive source review for the known gaps. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

The follow-up [static review](Static_Case_Review.md) records Original and Fixed verdicts with source lines. The [patch ledger](Fixed_SUT_Fixes.md) documents the corrected scoped controls. A-036, C-039 and C-040 remain source-only findings on the Original, paired with corrected route source in the Fixed SUT.

The [source defect register](Source_Defect_Register.md) covers six groups and lists their verification boundaries. The full CI green runs verify the unchanged suite's ordinary behavior, persistence and existing authentication checks. They add no HTTP evidence for the protected-field guard, C role refusal or the adjacent admin status guard, and no browser or DB-fault tests.
