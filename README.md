# HW06 AI API Testing · EShop

Dương Trọng Hòa · 23120127
[Public repository](https://github.com/duongtronghoa/hw06-api-testing) · [Main report](reports/Main_Report.md) · [CI/CD](reports/CICD_Report.md)

| Pool | Requirement | Endpoint |
|---|---|---|
| A | FR-04 Update Profile | `PUT /api/users/me` |
| B | FR-10 Cancel Order | `PUT /api/orders/:id/cancel` |
| C | FR-15 Create Product | `POST /api/products` |

## Run from the ZIP

Use Git and Node.js 24 or newer. Reuse a pinned clean `.sut` if it exists. The final suite creates isolated databases and owns loopback port 3000 during execution.

```powershell
git clone https://github.com/ttbhanh/eshop-sut.git .sut
git -C .sut checkout 85af3ba875c88283615e22cb108f13e2fccaf0e9
npm ci --prefix .sut/backend
npm ci
npm test
```

The original suite returns exit code 1 for verified failures. The importable Postman collection depends on the runner for the full seeded suite. For the fixed demonstration, run:

```powershell
node scripts/materialize-fixed-sut.mjs passing
npm ci --prefix .sut-fixed/backend
node scripts/run-newman.mjs full --fixed passing
```

Repeat the materialize and run commands with `failing` or `restored`. The fixed checkout stays separate from `.sut` and verifies the expected Git SHA. New reports and manifests go into `output/execution/`. The supplied evidence stays in `evidence/`.

The runner reads the compiled JSON in `cases/`. To regenerate those cases from the design inputs, clone the [full project repository](https://github.com/duongtronghoa/hw06-api-testing) and run `node scripts/compile-cases.mjs` there.

## Test summary · Original SUT

| Pool | AI-generated | Extensions | HTTP | Pass | Fail | Observed | Static | Bugs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 9 | 43 | 14 | 13 | 16 | 4 | 1 |
| B | 40 | 8 | 42 | 34 | 1 | 7 | 6 | 1 |
| C | 41 | 6 | 43 | 14 | 19 | 10 | 4 | 3 |
| Total | 119 | 23 | 128 | 62 | 33 | 33 | 14 | 5 |

All 33 established failures are preserved. B-039/B-040 add history reads on the customer's own fixture and bring B to 35 AI-generated HTTP cases. The local and hosted Original executions each recorded 136 Newman requests and four setup requests with the student header. [Local Original results](evidence/original-sut/full/Newman_Report.html) · [Hosted Original artifact and comparison](evidence/original-sut/hosted-47609311711/README.md) · [Case workbook](reports/HW06_Test_Cases.xlsx)

[Bug reports](reports/Bug_Report.md) count five HTTP-reproduced business defects. The [six source-confirmed groups](reports/Source_Defect_Register.md) have separate evidence and execution limits.

## Fixed SUT CI

The separate learner-owned branch supplies a fixed SUT for regression evidence. Exact scope and manifest match all four stages. [Full pass, 92 PASS / 0 FAIL / 36 OBSERVED](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) · [Exactly one full-suite failure, A-101](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) · [Restored full pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902). Observations retain their classification. [Source fixes and verification](reports/Fixed_SUT_Fixes.md)

## Provisional self-assessment

| Criterion | Maximum | Proposed | Basis and pending items |
|---|---:|---:|---|
| API A | 30 | 23 | Complete design and execution pipeline, Postman Console capture, one corroborated issue and a separate protected-field source finding. |
| API B | 30 | 24 | 35 AI-generated HTTP cases, explicit state guards and history reads, independent projections and one corroborated issue with a verified attachment. |
| API C | 30 | 23 | Domain checks and three corroborated business issues with verified attachments. Authentication and role findings retain source evidence scope. |
| Agent Skill | 10 | 6 | Pseudocode, design prototype and five-case demo verified. Self-drawn diagram credit is pending. |
| **Total** | **100** | **76** | Provisional estimate for the ZIP filename. The three API scores follow the verified evidence, with the Agent Skill estimate reduced for the diagram requirement. |

## Submission status

**NOT_READY_FOR_SUBMISSION.** The Postman, Actions and GitHub Issues screenshots are verified. The external ChatGPT transcript has been requested. Course confirmations, the student-authorship requirements, and final student review are pending. [Screenshot evidence](evidence/screenshots/README.md) · [AI audit](ai-audit/AI_Audit_Report.md) · [Source-only evidence and issue reporting](reports/Source_Defect_Register.md)
