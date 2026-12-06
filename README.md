# HW06 AI API Testing · EShop

Dương Trọng Hòa · 23120127

Student Proxy AI and AI Testing Assistant: OpenAI Codex.

[Public GitHub repository](https://github.com/duongtronghoa/hw06-api-testing)

| Pool | Requirement | Endpoint |
|---|---|---|
| A | FR-04 Update Profile | `PUT /api/users/me` |
| B | FR-10 Cancel Order | `PUT /api/orders/:id/cancel` |
| C | FR-15 Create Product | `POST /api/products` |

## Run locally

Requires Git, Node.js 24+ and npm. Run from the repository root. Use the existing `.sut` checkout if present and verify the commit instead of cloning again.

```powershell
git clone https://github.com/ttbhanh/eshop-sut.git .sut
git -C .sut checkout 85af3ba875c88283615e22cb108f13e2fccaf0e9
npm ci --prefix .sut/backend
npm ci
npm run build
npm test
npm run demo
```

`npm test` discovers the confirmed business-rule failures and returns exit code 1. `npm run demo` runs three contract-backed passing cases with the restored configuration. Both commands create a disposable backend and SQLite database on `127.0.0.1:3000`, so run them sequentially. The runner obtains only the local demo fixture credentials from the disposable seed. It records the student header but omits credentials and tokens from evidence.

- `postman/`: collection and local environment. `scripts/`: build, execution, evidence and packaging.
- `cases/` and `design/`: original provenance, corrections and execution-ready cases.
- `evidence/local/`, `evidence/ci/`: actual local and GitHub-hosted Newman reports.
- `reports/`: main report, workbook, CI notes, bugs, and Postman feature inventory.
- `agent-skill/`: reusable prototype, diagram and demonstrated sample.
- `ai-audit/`: complete recorded collaboration and critique.

## Verified results

| Pool | Original | Added | HTTP executed | Pass | Fail | Observed | Static | Bugs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 5 | 41 | 11 | 10 | 20 | 2 | 1 |
| B | 38 | 5 | 38 | 21 | 1 | 16 | 5 | 1 |
| C | 41 | 5 | 43 | 13 | 19 | 11 | 3 | 3 |
| **Total** | **117** | **15** | **122** | **45** | **30** | **47** | **10** | **5** |

Observed means the case ran while its precise behavior remained unspecified in the contract. Static rows were reviewed in source. Four cases used two HTTP requests, giving 126 Newman requests and three setup requests from the runner.

- [Passing CI smoke run](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223)
- [Failing CI smoke run](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220)
- [Full CI run](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594177)
- [Five business-defect issues](https://github.com/duongtronghoa/hw06-api-testing/issues)

## Provisional self-assessment

| Criterion | Maximum | Assessed |
|---|---:|---:|
| API A | 30 | 24 |
| API B | 30 | 24 |
| API C | 30 | 24 |
| Agent Skill | 10 | 8 |
| **Total** | **100** | **80** |

The provisional grade reflects the documented test pipeline and deductions for missing GUI screenshots, defensive security scope, underspecified response contracts and the attributed AI diagram. The full passing CI requirement remains blocked by SUT defects. The passing and one-failure examples are scoped smoke runs. The current bundle is incomplete for submission. See [the remaining evidence instructions](HUONG_DAN_BO_SUNG_MINH_CHUNG.md).
