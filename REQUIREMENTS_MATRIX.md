# Requirements matrix

| ID | Brief | Acceptance criterion | Artifact and evidence | Status |
|---|---|---|---|---|
| R01 | pp. 3–4 | One selected endpoint per A/B/C pool | reports/Main_Report.md §3; pinned API spec | COMPLETED |
| R02 | p. 4 | Review the relevant course lectures | Course slides absent. Knowledge_Notes.md cites ISTQB and SUT sources. | BLOCKED |
| R03 | p. 4 | Guided AI generation and 35+ candidates per API | AI Audit; workbook Original tabs (38 / 38 / 41) | COMPLETED |
| R04 | p. 4 | Assess each original and correct incomplete results | Workbook Audit tabs and design/*-audit.json | COMPLETED |
| R05 | p. 4 | Add at least five independent items per API | design/*-extensions.json, attributed to Student Proxy AI | COMPLETED |
| R06 | pp. 4, 6–7 | Run the tests with student header and produce Newman evidence | Postman collection; evidence/local/full; 129 total requests | COMPLETED |
| R07 | pp. 5, 7 | Record features used | reports/Postman_Features.md | COMPLETED |
| R08 | pp. 5, 7 | Report genuine bugs with issue links | reports/Bug_Report.md; issues 1–5; evidence/bugs | COMPLETED |
| R09 | pp. 5, 7 | Two CI runs, one all cases passing and one with one failure | Actual smoke pair exists. Full passing is blocked by SUT defects. | BLOCKED |
| R10 | p. 6 | Postman Console screenshot with MSSV | Manual guide §1 | PENDING_STUDENT_ACTION |
| R11 | pp. 5, 7 | Actual CI screenshots | Manual guide §2 | PENDING_STUDENT_ACTION |
| R12 | pp. 5, 7 | Screenshots attached to GitHub issues | Manual guide §3 | PENDING_STUDENT_ACTION |
| R13 | pp. 5–7 | Generator diagram and pseudocode | agent-skill; Student Proxy AI attribution under student-confirmed substitution | COMPLETED |
| R14 | pp. 6–7 | Audit and 200–300-word critique in Markdown and PDF | ai-audit; six recorded exchanges; critique 239 words | COMPLETED |
| R15 | pp. 6–7 | Git history per step and text log | git_commit_log.txt; repository history | COMPLETED |
| R16 | pp. 7–8 | Main report, public repo, Excel and self-assessment | reports, README.md, GitHub repo | COMPLETED |
| R17 | pp. 7–8 | Valid submission-ready package | ZIP built and verified; screenshots and full CI gate pending | BLOCKED |

Counts are 11 COMPLETED, 3 BLOCKED and 3 PENDING_STUDENT_ACTION. R03 includes defensive security coverage and observational response schemas. See Main Report and Security Review for scope.

| Optional or external | Status | Evidence |
|---|---|---|
| Reusable skill and genuine demo | COMPLETED | agent-skill/examples/ |
| YouTube demonstration | OPTIONAL_NOT_IMPLEMENTED | Prototype output and validation are included |
| OpenAPI conversion | OPTIONAL_NOT_IMPLEMENTED | Pinned Markdown contract used |
| Oral defense if selected | PENDING_STUDENT_ACTION | Oral_Defense.md |
| Submit via Moodle | PENDING_STUDENT_ACTION | Student submits after course checks |
