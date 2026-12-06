# HW06 AI API Testing · EShop

Dương Trọng Hòa · 23120127
Student Proxy AI and AI Testing Assistant: OpenAI Codex.
[Public GitHub repository](https://github.com/duongtronghoa/hw06-api-testing)

| Pool | Requirement | Endpoint |
|---|---|---|
| A | FR-04 Update Profile | `PUT /api/users/me` |
| B | FR-10 Cancel Order | `PUT /api/orders/:id/cancel` |
| C | FR-15 Create Product | `POST /api/products` |

## Execution

Run from the repo root with Git and Node.js 24 or newer. If `.sut` exists, skip the clone and verify the pinned commit.

```powershell
git clone https://github.com/ttbhanh/eshop-sut.git .sut
git -C .sut checkout 85af3ba875c88283615e22cb108f13e2fccaf0e9
npm ci --prefix .sut/backend
npm ci
node scripts/compile-cases.mjs
npm run build
npm test
npm run demo
```

`npm test` uses the disposable local fixture and returns exit code 1 for confirmed failures. `npm run demo` verifies the three smoke cases. Both own loopback port 3000 while running. The exported collection is importable in Postman. Full execution depends on the Newman wrapper for identity setup, B fixture IDs, seed snapshots and persistence assertions. See [the capture guide](HUONG_DAN_BO_SUNG_MINH_CHUNG.md) for an independent GUI sample.

## Results

| Pool | Original | Added | HTTP | Pass | Fail | Observed | Static | Bugs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 9 | 43 | 14 | 13 | 16 | 4 | 1 |
| B | 38 | 8 | 40 | 32 | 1 | 7 | 6 | 1 |
| C | 41 | 6 | 43 | 14 | 19 | 10 | 4 | 3 |
| Total | 117 | 23 | 126 | 60 | 33 | 33 | 14 | 5 |

All 30 original failures recurred. A-009/A-012/A-013 now fail a previously missing persisted-phone invariant. OBSERVED denotes unspecified input policy with applicable assertions executed. Four repeated stages yield 130 Newman requests and four setup requests. Static rows are source reviews. [Native log](evidence/local/full/Newman_CLI.log) · [Enriched report](evidence/local/full/Newman_Report.html)

- [Main report](reports/Main_Report.md), [Excel](reports/HW06_Test_Cases.xlsx), [postman collection](postman/HW06.postman_collection.json) and [case reaudit](reports/Case_Reaudit.md).
- [AI audit](ai-audit/AI_Audit_Report.md), [critique](ai-audit/AI_Critique.md) and [Agent Skill](agent-skill/README.md).
- [Passing demo](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223), [one-failure demo](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220), [remediated full run](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606810007) and [business issues](https://github.com/duongtronghoa/hw06-api-testing/issues).

## Provisional self-assessment

| Criterion | Maximum | Proposed | Evidence and remaining deductions |
|---|---:|---:|---|
| API A | 30 | 23 | Full design and execution pipeline, one corroborated issue. The protected-write gap has source evidence and the required GUI images are pending. |
| API B | 30 | 24 | Explicit state guard and seeded full-projection checks, dynamic identity controls, one corroborated issue. Hosted all-pass and GUI evidence remain open. |
| API C | 30 | 23 | Domain boundaries, independent inserts, three corroborated issues. Authentication and administrator guard findings are source-only, and issue images remain open. |
| Agent Skill | 10 | 8 | The executable design prototype and five-case demo are verified. The supplied handout's authorship condition for the diagram is unresolved. |
| **Total** | **100** | **78** | Provisional score used in the archive filename. |

This is an estimate using the 30/30/30/10 rubric. Missing required evidence can affect eligibility to grade. The package is **NOT_READY_FOR_SUBMISSION**. [Final status](FINAL_STATUS.md) · [Remediation report](REMEDIATION_REPORT.md)
