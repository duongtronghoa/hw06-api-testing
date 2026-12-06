# HW06 final status

**NOT_READY_FOR_SUBMISSION** · 6 December 2026 · Asia/Saigon

The work is available in the [public repository](https://github.com/duongtronghoa/hw06-api-testing). The archive name records the provisional self-assessment of 80/100 as `080`.

## Completed

- Read the supplied eight-page brief, pinned EShop revision and verified the three fixed API contracts.
- Six real exchanges across two distinct Codex agents. The exact prompts, outputs, independent decisions and timestamps are in `ai-audit/`.
- Designed 117 original cases, audited all 117, corrected seven incomplete cases and added 15 independent extensions. Workbook and final Postman collection are included.
- Ran Newman against the disposable SUT, verified the header on 129 actual HTTP requests and published five confirmed business issues.
- Preserved real local and hosted run evidence. The smoke suite has verified green, red with exactly one failure, and restored green runs.
- Built and demonstrated the reusable generator skill with attributed diagram and pseudocode.

| API | Generated | Valid | Invalid | Incomplete | Corrected | Added | HTTP run | Pass | Fail | Observed | Static | Blocked | Business defects |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 36 | 0 | 2 | 2 | 5 | 41 | 11 | 10 | 20 | 2 | 0 | 1 |
| B | 38 | 36 | 0 | 2 | 2 | 5 | 38 | 21 | 1 | 16 | 5 | 0 | 1 |
| C | 41 | 38 | 0 | 3 | 3 | 5 | 43 | 13 | 19 | 11 | 3 | 0 | 3 |
| Total | 117 | 110 | 0 | 7 | 7 | 15 | 122 | 45 | 30 | 47 | 10 | 0 | 5 |

## Agent attribution

Student Proxy: Codex `/root`. AI Testing Assistant: Codex `/root/ai_testing_assistant`. Exact runtime model identifiers were unavailable. Six interactions comprise one learning/contract analysis, three case generation exchanges, one actual-run review follow-up and one skill demo. See B-011 and B-012 for corrected assistant overclaims or incomplete fixtures.

The student authorized full AI substitution. The handout explicitly mentions student review and a self-drawn diagram. The assignment identifies the Student Proxy AI as author of its review, extensions and diagram. The workspace contained no separate lecture slides or written policy update. Main study references the pinned EShop specification and the ISTQB syllabus in lieu of the unavailable slides.

## Remaining

- Mandatory criteria verified: **11 of 17** tracked gates. The reusable Agent Skill is implemented and demonstrated. Optional OpenAPI conversion and YouTube video were omitted. See `REQUIREMENTS_MATRIX.md`.
- Screenshot evidence: Postman Console / MSSV, both Actions samples and the five posted issues. The student declined interface automation. Newman logs and Actions artifacts are preserved. The manual guide provides all required filenames and exact steps.
- Full green CI: blocked by confirmed business defects at the pinned SUT revision. The verified demonstration runs contain one stable case per selected API.
- Defensive security coverage uses source review and routine authentication checks. The suite excludes exploit and vulnerability-reproduction cases.
- Moodle submission and any oral defense are the student's actions. `Oral_Defense.md` cites the implemented cases.

[Manual evidence guide](HUONG_DAN_BO_SUNG_MINH_CHUNG.md)

## Hosted verification

- [Passing smoke run, b319cd8](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223)
- [Exactly-one-failure smoke run, 7971090](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220)
- [Restored smoke run, 6389da8](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603712368)
- [Full CI, five defects grouped from 30 failures](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594177)
- [Published issues 1–5](https://github.com/duongtronghoa/hw06-api-testing/issues)
