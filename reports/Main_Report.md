# HW06 · API Testing
**Dương Trọng Hòa · 23120127**

**EShop · 6 December 2026 · Asia/Saigon**

## 1. Summary

The suite covered three assigned EShop APIs. Codex AI Testing Assistant proposed 117 cases. The separate Codex Student Proxy AI reviewed them, corrected seven incomplete designs and added 15 independent cases. Newman ran 122 HTTP cases and the Student Proxy reviewed 10 cases in source. Of the HTTP cases, 45 passed, 30 failed and 47 captured behavior for undocumented details. Thirty failures were mapped to five confirmed business defects. Their expected results remain unchanged.

The repository and test reports are available through the [public GitHub project](https://github.com/duongtronghoa/hw06-api-testing). See [FINAL_STATUS.md](../FINAL_STATUS.md) for pending evidence.

## 2. Sources and attribution

The workspace provided the eight-page HW06 brief. No separate course slides or AI templates were found in the supplied workspace. The test-design methods are grounded in [ISTQB CTFL v4.0.1 §4.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf). The test oracle is the [pinned EShop API specification](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/api_specification.md) and [functional and security requirements](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/README.md). Implementation is used to design fixtures and investigate observations.

The student confirmed that the course allows AI to substitute fully for student work. The supplied handout also contains its human-review and self-drawn-diagram wording. This report attributes review, independent extensions and the diagram to the Student Proxy AI. The other Codex agent generated the original case sets and answered targeted follow-ups. Six actual tool exchanges are in the attached AI Audit. The student remains responsible for the submitted work and any oral defense.

## 3. Design and independent review

| Pool and source | Test strategy |
|---|---|
| A · FR-04 / API 2.2 | Partition the phone input by length, leading digit and representation. Verify allowable profile values, readback and missing-auth behavior. Observe partial PUT and ambiguous clearing/normalization. |
| B · FR-10 / API 4.6 | Check owner transitions from pending, confirmed, shipping, delivered and canceled. Check repeat cancellation and the independent control order. FR-10's explicit owner shipping guard resolves the summary wording in API 4.6. |
| C · FR-15 / API 3.3 | Exercise product-name bounds, positive numeric price and existing categories. Observe optional field and duplicate behavior. Verify the created record and category integrity. |

Independent review classified 110 original cases VALID, 0 INVALID and 7 INCOMPLETE. The Student Proxy corrected all seven. A-033 now verifies persistence after each repeated request. B-011 now claims the persisted order record only, since the HTTP history view was not invoked. B-012 instantiates a separate control order. C-035 explicitly compares category snapshots. The Excel workbook preserves original and corrected records and links case IDs to the respective Newman entries.

Three API sections omit exact HTTP statuses and success/error response schemas. The contract assertions use status families and independent state checks, with 401/403 for the authentication gate. Six response rows check explicit JSON Schema samples derived from the observed implementation baseline and mark them as compatibility observations. The exact sample shape is not part of the supplied contract.

## 4. Execution environment and evidence

The suite used Express, SQLite and version-locked Newman against EShop main commit `85af3ba875c88283615e22cb108f13e2fccaf0e9`. The Windows local run used Node.js 25.9.0 and exposed only `http://127.0.0.1:3000`. The Linux Actions runs use Node.js 24. Both pin the same backend source. A preload binds Express to loopback without editing upstream source. Each test execution creates and removes a disposable DB. Login and readiness are real HTTP requests, and order pre-states and independent readback are performed in local SQLite. Capture excludes passwords, bearer tokens, and login response bodies.

The runner checks the student header on the outgoing request object. Both setup requests and test request logs carry `X-Student-Id: 23120127`. The 122 HTTP cases generated 126 Newman requests and three setup requests, including replay steps. Source reviews are tracked separately. Details are available in the [full Newman report](../evidence/local/full/Newman_Report.html) and [execution log](../evidence/local/full/Newman_Console.log). The required Postman Console screenshot remains pending.

| API | Generated | Added | Executed | Pass | Fail | Observed | Static | Bugs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 5 | 41 | 11 | 10 | 20 | 2 | 1 |
| B | 38 | 5 | 38 | 21 | 1 | 16 | 5 | 1 |
| C | 41 | 5 | 43 | 13 | 19 | 11 | 3 | 3 |
| Total | 117 | 15 | 122 | 45 | 30 | 47 | 10 | 5 |

## 5. Business defects

| Bug | Representative | Established result |
|---|---|---|
| BUG-A-01 | A-001 | Invalid nine-digit phone accepted and persisted. |
| BUG-B-01 | B-003 | Ordinary owner cancellation turns a shipping order into canceled. |
| BUG-C-01 | C-003 | 256-character product name is accepted and persisted. |
| BUG-C-02 | C-011 | Product price zero is accepted and persisted. |
| BUG-C-03 | C-022 | Product persists a reference to a category absent from the seed. |

The Markdown bug report links five posted issues and their real Newman traces. Issue screenshots remain pending. Defensive security review is separate and documented at [Security Review](Security_Review.md).

## 6. Pipeline and reusable generator

GitHub Actions installs the pinned backend and Newman, executes the selected suite, publishes reports even on failure, and preserves the process exit code. The scoped passing demo used A-002, B-001 and C-001. The controlled failing demo used the same cases and deliberately made one extra assertion fail. The full suite remains red because of genuine defects. Details are in [the CI/CD report](CICD_Report.md).

The generator skill extracts a Markdown contract packet, uses Codex to propose cases and validates exported JSON. The working sample produced five new C candidates and passed the validator. Its author-attributed Mermaid diagram and pseudocode are in [the generator skill](../agent-skill/README.md).

## 7. AI audit appendix

I use AI tools for the following tasks: API test-technique study, specification analysis, case generation, independent review, extensions, automation, documentation, self-assessment and packaging. The full conversations, audit decisions and provenance are provided in [AI Audit Report](../ai-audit/AI_Audit_Report.md), with [AI Critique](../ai-audit/AI_Critique.md) as a separate artifact. The PDF version includes the full audit appendix.
