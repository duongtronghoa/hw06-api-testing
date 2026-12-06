# Fixed SUT patch ledger

The separate CI variant is the student's selected approach. The original revision and all original reports remain intact. The full suite and patch revisions below were reconstructed in a disposable checkout, with no change to the lecturer's repository. A pass on this variant tests the fixes and CI; course acceptance of the evidence substitution remains pending.

## Five dynamically verified business defects

| Bug | Requirement and root cause on original | Corrected behavior and changed files | SUT commit and regression evidence |
|---|---|---|---|
| BUG-A-01 | FR-04 / API §2.2. Update wrote supplied phone data without validating a populated number. 13 cases showed invalid persisted values, including raw spaces and structured input coerced to text. | `backend/server.js` rejects nonempty values that are not valid scalar phone numbers before updating. Existing clear/omit policy remains observational. | `cc707ffc3a047624a9b7238d68b6a5e887253420`, [profile patch](../fixed-sut/01-profile.patch). A-001/004–007/009–013/038/103/105 no longer fail. A-009/012/013 remain observations with passing business checks. |
| BUG-B-01 | FR-10 / API §4.6. The original owner route excluded only delivered/canceled and used a separate update without an owner/state predicate. B-003 canceled shipping. | `backend/server.js` uses a single owner-scoped update for pending/confirmed, checks the write result and distinguishes absent target from a prohibited transition. | `3ec7effc43f498fb3c0c11da2aa63f675f6b2a3f`, [order patch](../fixed-sut/02-orders.patch). B-003 rejects and the original shipping state remains. B-001/002 and B-039/040 cover normal transitions and history. |
| BUG-C-01 | FR-15 / API §3.3. Product insertion lacked required-name and length checks. Empty, missing and 256-character names produced rows. | `backend/server.js` requires a nonempty name and a ceiling of 255 characters, implemented as Unicode code points. Whitespace policy stays observational. | `e16849fa3ba29c7677570f5ae3a020d8266959e4`, [product patch](../fixed-sut/03-products.patch). C-003/005/007/008/102/103 pass rejection. |
| BUG-C-02 | FR-15 / API §3.3. Direct SQLite binding accepted or coerced zero, negative and nonnumeric price input. | `backend/server.js` checks finite positive JSON number before insert. Supports positive fractions without deciding currency precision. | Same product commit. C-011/013/016–020/038 now refuse invalid wire input and leave inventory unchanged. |
| BUG-C-03 | FR-15 / API §3.3. Product insert wrote category values without resolving the seeded relation. | `backend/server.js` inserts through a bound category lookup within a single SQL statement. An absent category creates no row. | Same product commit. C-022–024/026/103/104 pass, and C-025 remains an encoding observation. |

Representative original request/response and original fixture evidence remain available in [the original run](../evidence/original-sut/full/Newman_Report.json). The [fixed passing execution](../evidence/fixed-sut-passing/fixed-passing/full/Newman_Report.json) proves these business corrections with the same test IDs, manifests and fixtures.

## Source-confirmed controls and adjacent bounded fixes

| Finding | Pinned observation and correction | Changed source and commit | Verification |
|---|---|---|---|
| SRC-A-01 | SEC-06: original profile write did not enforce protected-field immutability. Corrected SQL writes only documented personal fields for the authenticated target. | `backend/server.js`; `cc707ff` | A-036 source comparison. A-107 confirms the allowed owner path only. |
| SRC-A-02 | SEC-04: reviewed customer display-name greeting used raw HTML. Changed rendering to text interpolation. | `frontend-web/src/App.jsx`; `73c8564` | A-109 source comparison. |
| SRC-B-01 | FR-10 reliability: the original cancellation callback did not handle a DB write error before acknowledging success. Corrected path checks errors and affected row. | `backend/server.js`; `3ec7eff` | B-038 source comparison; no DB fault injection. |
| SRC-B-02 | SEC-04: reviewed admin order-address surface used raw HTML with stored text. Changed that cell to text interpolation. | `frontend-admin/src/App.jsx`; `73c8564` | B-108 source comparison. |
| SRC-B-03 | FR-10 / FR-12: adjacent admin state route allowed an outgoing transition from canceled and did not verify the administrator role. The patch removes the transition, adds the trusted-role guard and conditions the write on the checked prior state. | `backend/server.js`; `a70ced2` | B-037 source comparison. The selected owner-cancel HTTP paths remain the only dynamic transition scope. |
| SRC-C-01 | FR-12 / SEC-02 / SEC-03: product create lacked a valid-JWT gate and an administrator decision. Both now run before create validation and writing. | `backend/server.js`; `e16849f` | C-039/C-040 source comparison. C-037 confirms the supported administrator path only. |

These six source-confirmed groups have separate [defect reports](Source_Defect_Register.md). Three concern the selected APIs and three concern adjacent surfaces. Fixed-source verification applies to the reviewed paths. HTTP tests exercise the ordinary or authorized paths described above; they do not establish protected-field rejection, C role denial, adjacent admin denial, UI escaping behavior or DB-fault handling. [Fourteen static case entries](Static_Case_Review.md)
