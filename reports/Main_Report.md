# HW06 · EShop API Testing

**Dương Trọng Hòa · 23120127**  
**Independent remediation and separate fixed-SUT CI · 6 December 2026 · Asia/Saigon**

## 1. Assignment and approach

The selected endpoints are A `PUT /api/users/me`, B `PUT /api/orders/:id/cancel`, and C `POST /api/products`. The suite uses the pinned EShop revision `85af3ba875c88283615e22cb108f13e2fccaf0e9`. The baseline submission is Git commit `5dc9492`. The independent pass followed all numbered findings in the supplied HW06 checklist and the eight-page assignment. It verified case content, human-readable evidence, executable assertions, GitHub records and the ZIP gates independently from previous status labels.

The course material supplied here contains the assignment, no separate lecture slides or AI templates. The primary contract is the EShop API specification and FR/SEC requirements. The ISTQB syllabus informs partitioning and state-transition design. [Pinned API specification](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/api_specification.md) · [Pinned EShop requirements](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/README.md) · [ISTQB CTFL v4.0.1 §4.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)

Two Codex agents collaborated. The assistant generated the original cases and discussed four narrower follow-ups, then added and reviewed two targeted owner-history cases before the final suite freeze. The Student Proxy AI performed independent review, execution, extensions and packaging. All 117 previously generated cases and ten earlier interactions were preserved. The student stated that AI substitution is permitted. The supplied handout still specifies student review and a self-drawn diagram; authorship of the AI-created diagram is explicit, and formal course acceptance remains unverified.

## 2. API A · Profile update

**Selection and input design.** FR-04 and API §2.2 allow the signed-in user to update name, default shipping address and phone. FR-04 states a leading zero and 10–11 digits for a valid phone. Cases A-001–A-013 exercise adjacent lengths, wrong prefix, digit variants and JSON representations. A-014–A-031 vary clearing, omission and other editable fields. The method distinguishes explicit phone form from undocumented name length, optionality, trimming and coercion. Domain partition details are in the linked companion table.

**Independent review and extensions.** A-009, A-012 and A-013 initially collected responses without a required valid-phone check. The revised test allows rejection or valid normalization and asserts FR-04 for any populated resulting phone. The old and new runs show 200 with outer spaces for A-009 and object text for A-012/A-013. These now fail under the existing A phone defect. A-014 and A-015 record explicit null and empty values. A-026 records clearing a previously valid phone when the field is omitted. Those three do not assume the API supports either PATCH-style retention or a specific full replacement policy. They still verify valid companion fields, unchanged identity and any populated resulting phone. A-029/A-030 capture clearing with a body that supplies no recognized fields. The lack of a required-field or partial-write rule limits the verdict.

**State, identity and schema.** A-033 verifies both phases of a repeated write. A-104/A-107 check normal owner updates with independent peer comparison. A-034 and A-106 check absent and plainly invalid authentication. A-106 returned 403 and both monitored profiles stayed unchanged. A-107 used a separately logged-in customer and changed only that customer's profile. A-035, A-036 and A-108 cover source identity binding, the protected-field control and bound SQL. A-036 remains an adverse source finding. A-037 checks all three persisted values and the independent compatibility schema.

**Execution result.** A has 38 originals and nine extensions. Newman executed 43 HTTP cases. There were 14 pass, 13 fail and 16 observational outcomes with applicable invariant checks. Four static cases were reviewed. The 13 failures belong to BUG-A-01. [API A results](../evidence/original-sut/A/Newman_Report.html) · [Issue #1](https://github.com/duongtronghoa/hw06-api-testing/issues/1)

## 3. API B · Cancel order

**Contract and state model.** API §4.6 describes cancellation before delivery. FR-10 specifies the actual owner transitions: pending or confirmed can move to canceled; an ordinary owner cannot cancel shipping; delivered and canceled are terminal. Fixtures are seeded directly into these states. The suite exercises the cancellation endpoint over HTTP without claiming it executed the entire administrator lifecycle. Repeat cases B-006/B-007/B-103 distinguish the first success from terminal refusal.

**Independent review and extensions.** B-011 originally claimed customer history visibility. The runner reads the stored order directly, so the corrected expectation is that the record stays present. B-012 adds an independent control order. The prior B-015/B-016/B-018/B-020/B-022 scope did not adequately demonstrate preservation beyond one row. The revised runner first verifies each absent identifier against the seeded DB. It samples the full seeded order projection after fixture setup and immediately before the request, then compares it after the response. Exact lexical grammar remains unspecified. B-017 and B-023–B-027 test ambiguous ID/body acceptance while checking that an accepted eligible request cancels only the tracked order and a refusal leaves it unchanged.

**Security and compatibility.** B-013/B-014/B-032 check absent authentication. B-106 tests a plainly invalid credential against the existing JWT gate. B-107 signs in independently as the second customer, cancels that customer's confirmed order and verifies a different owner's pending control remains unchanged. B-034–B-036 provide source evidence of JWT, owner scoping and bound values. This demonstrates positive owner isolation in the exercised path. B-030 through B-033 now require business success or refusal and appropriate persisted state. Their exact JSON shapes remain compatibility checks.

**Final owner-history coverage and result.** B-039 and B-040 correlate the exact ID, status, total and order date through actual authenticated history GETs before and after cancellation, with independent SQLite readback. B has 40 AI-generated cases, including 35 HTTP cases and five source reviews. With eight extensions, Newman executed 42 HTTP cases: 34 pass, one fail and seven observational outcomes. Six source cases were reviewed across all B designs. In B-003 an ordinary owner received HTTP 200 and the shipping order became canceled, contradicting FR-10. [API B results](../evidence/original-sut/B/Newman_Report.html) · [Issue #2](https://github.com/duongtronghoa/hw06-api-testing/issues/2)

## 4. API C · Product creation

**Contract and partitioning.** FR-15 and API §3.3 describe a required product name up to 255 characters, positive numeric price and an existing category. Cases C-001–C-010 contain ASCII name boundaries and distinct representations. C-011–C-020 distinguish price sign and wire type. C-021–C-026 distinguish existing references, unknown IDs, omission and encodings. C-027–C-033 cover optional fields, and C-036 observes duplicate behavior. FR-12/SEC-02/SEC-03 restrict the selected route to an authenticated administrator.

**Independent review and extensions.** C-021 was narrowed to the required category write. C-035 now compares full category snapshots during accepted creation. C-036 seeds a prior row at a distinguishable price, independently verifies it remains unchanged and checks any new product. C-027–C-029 verify supplied fields without assuming optional defaults. C-016 and C-017 remain contract failures because FR-15 places positive numeric price under input constraints. JSON string and Boolean wire types are distinct from numbers. The SUT wrote numeric values after coercion. Numeric-string normalization would need a documented contract exception. C-025 leaves category representation open while requiring that an accepted result resolve to the intended category. [RFC 8259 §3](https://www.rfc-editor.org/rfc/rfc8259#section-3) · [SQLite type affinity](https://sqlite.org/datatype3.html#type_affinity)

**Security and compatibility.** Routine create tests use the seeded administrator. C-039 and C-040 independently trace the missing JWT/admin controls as source findings. No unauthorized mutation was run against the known gaps. C-041 checks parameter binding, and C-106 scopes rendering review to the product detail view. C-037 verifies exactly one new row and all supplied values. The returned integer ID matched the readback ID during the run; that optional correlation is classified as compatibility.

**Execution result.** C has 41 originals and six extensions. Newman executed 43 HTTP cases: 14 pass, 19 fail and ten observational outcomes. Four source cases were reviewed. The three confirmed business defects cover name, price and category. [API C results](../evidence/original-sut/C/Newman_Report.html) · [Issues #3–#5](https://github.com/duongtronghoa/hw06-api-testing/issues)

## 5. Reconciliation and deployment evidence

| API | Original | Added | HTTP | Pass | Fail | Observed | Static | Business defects |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 9 | 43 | 14 | 13 | 16 | 4 | 1 |
| B | 40 | 8 | 42 | 34 | 1 | 7 | 6 | 1 |
| C | 41 | 6 | 43 | 14 | 19 | 10 | 4 | 3 |
| Total | 119 | 23 | 128 | 62 | 33 | 33 | 14 | 5 |

The design review has 104 VALID, 15 INCOMPLETE with corrections, and zero INVALID. It tracks each verdict independently from the SUT outcome. Of the 47 formerly OBSERVED cases, 11 now pass explicit checks, three fail a persisted business postcondition and 33 retain observations with applicable checks. Every one of the original 30 failures is still present. The three newly detected failures are manifestations of the existing phone defect. The four matrices and the extension analysis are separate linked documents. [Case reaudit](Case_Reaudit.md) · [Domain partitions](Domain_Partition_Table.md) · [State transitions](State_Transition_Table.md) · [SEC matrix](Security_Review.md) · [Response schema](Response_Schema_Analysis.md) · [Extension causes](Extension_Causes.md)

The isolated runner launches Express/SQLite on `127.0.0.1:3000` from unmodified backend files and starts a new disposable fixture DB per run. All 136 Newman requests and four setup requests carried `X-Student-Id: 23120127`. Four cases used two stages. The two history cases each used three. Newman recorded 142 built-in assertions, with 30 HTTP assertion failures. Three additional failures come from independent SQLite phone invariants. There were no infrastructure failures, blocked cases or schema compatibility failures. The assignment's local traces use the Windows execution at 04:37:44.982 UTC on Node.js v25.9.0. [Local Newman CLI log](../evidence/original-sut/full/Newman_CLI.log) · [Local wrapper report](../evidence/original-sut/full/Newman_Report.html)

Hosted Original run 47609311711 started at 04:40:10.864 UTC on Node.js v24.22.3. Its downloaded artifact is stored separately. Both executions have a byte-identical manifest, the same case statuses and failing IDs, and matching request and assertion counts. [Hosted wrapper report](../evidence/original-sut/hosted-47609311711/Newman_Report.html) · [Original run provenance](../evidence/original-sut/hosted-47609311711/README.md)

## 6. Separate Fixed SUT and full-scope CI

The Original SUT remains the basis for the evaluated results and bug reports. The student's selected Fixed SUT is reconstructed from the same upstream plus tracked patches in a separate checkout. The fixes enforce populated phone format, owner cancellation transitions and product name, price and category validation. The defensive scope also covers profile writable fields, authentication and administrator checks for create-product, two named text rendering surfaces and an adjacent admin order transition. [Root causes, commits and verification](Fixed_SUT_Fixes.md) · [Pinned-source conclusions](Static_Case_Review.md)

The five numbered business bugs have HTTP reproduction. The six SRC groups have code evidence and fixed-source comparison. C-037 exercises a valid administrator only. Product-create denial, protected-field changes, adjacent admin transitions, browser rendering and DB-fault behavior remain outside the executed HTTP coverage. [Source defect register](Source_Defect_Register.md)

| Fixed CI run | Executable cases | PASS / FAIL / OBSERVED | Business result |
|---|---|---|---|
| Passing | 128 | 92 / 0 / 36 | All applicable business checks passed |
| Single regression | 128 | 91 / 1 / 36 | A-101 failed when a second leading ASCII zero was rejected |
| Restored | 128 | 92 / 0 / 36 | Passing source tree recovered |

All four variants share an identical suite manifest. Fixed green runs retain OBSERVED for unspecified behavior while passing every applicable business assertion. On fixed, A-009/A-012/A-013 now pass their conditional invariant and are recorded as observations. The final controlled change affects only A-101's recorded response and failure verdict. Its workflow returns failure and publishes artifacts. A separate commit restores the source. Course acceptance of this technical full-scope demonstration remains pending. [CI/CD commits, run links and logs](CICD_Report.md)

## 7. Skill, evidence and remaining submission gates

The prototype extracts safe Markdown contract sections, generates candidates with Codex and validates output structure and uniqueness using Python. The actual five-candidate demo was revalidated, including the 255-character case. The skill supports design review; the Newman harness supplies fixture setup and execution separately. [Agent Skill and demo](../agent-skill/README.md)

The student supplied the Postman Console, GitHub Actions and issue screenshots. Codex checked 13 required PNGs and three supplementary Actions captures, then verified that the five live issue attachments match the Newman captures byte for byte. The ZIP remains NOT_READY_FOR_SUBMISSION pending course acceptance of the Fixed SUT evidence, course lecture and group checks, diagram authorship or an approved exception, and the student's final review. The Moodle deadline remains to be checked. [Screenshot evidence](../evidence/screenshots/README.md) · [Final status](../FINAL_STATUS.md)

## 8. AI audit appendix

I use AI tools for domain analysis, coverage review, test generation, test implementation, execution support and documentation. All 12 Codex interactions retain their original prompts, answers, decisions and evidence. The student confirmed there is no external AI history to add. The audit timeline uses the recorded interaction and Git timestamps. [AI Audit Report](../ai-audit/AI_Audit_Report.md) · [Vietnamese AI Critique](../ai-audit/AI_Critique.md) · [Independent remediation findings](../REMEDIATION_REPORT.md)
