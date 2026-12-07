# Requirements matrix

| ID | Brief | Acceptance criterion | What was verified | Status |
|---|---|---|---|---|
| R01 | pp. 3–4 | One API per pool; group selection unique | A/B/C routes and FRs verified. Group roster unavailable. | PENDING_STUDENT_ACTION |
| R02 | p. 4 | Relevant lectures | Course slides absent. Actual standard and SUT sources documented. | BLOCKED |
| R03 | p. 4 | Guided 35+ executable designs per API and techniques | 38/40/41 AI-generated designs; 36/35/38 HTTP. Domain and state covered, security scope defensive and response shapes compatibility-only. | COMPLETED_WITH_LIMITATIONS |
| R04 | p. 4 | Independent review/corrections | 119 checked, 104 VALID, 15 INCOMPLETE corrected, 0 INVALID. Student Proxy AI attribution retained. | COMPLETED_WITH_LIMITATIONS |
| R05 | p. 4 | At least five independent extension cases/API | 9/8/6 with prompt/coverage gap analysis; AI authorship declared | COMPLETED_WITH_LIMITATIONS |
| R06 | pp. 4, 6–7 | HTTP tests, student header and Newman | 128 HTTP cases, 136 Newman + 4 setup requests per full run. Original local traces and direct hosted artifact 47609311711 are stored separately and reconcile. | COMPLETED |
| R07 | pp. 5, 7 | List actual features | Postman_Features.md and SDK import check | COMPLETED |
| R08 | pp. 5, 7 | Bugs, live issue reports and screenshots | Five HTTP-reproduced defects with Newman and GitHub issue captures. Source-only findings retain their documented scope. | COMPLETED_WITH_LIMITATIONS |
| R09 | pp. 5, 7 | Full passing and one-failure CI evidence | Same 128-case manifest, two Fixed green runs with 0 fail; final regression A-101 alone. Original retains 33 failures. | TECHNICALLY_VERIFIED_COURSE_ACCEPTANCE_PENDING |
| R10 | p. 6 | Student ID Postman screenshot | [A-034 Console](evidence/screenshots/postman-console.png) shows the script log, student header, loopback PUT and HTTP 401. | COMPLETED |
| R11 | pp. 5, 7 | Hosted screenshots | [Fixed run summaries and logs](evidence/screenshots/README.md) match the recorded workflow commits and full-suite counts. Course acceptance is tracked under R09. | COMPLETED |
| R12 | pp. 5, 7 | Screenshots attached to issues | Five issue page captures and five live attachments whose SHA-256 values match the supplied Newman PNGs. [Evidence](evidence/screenshots/README.md) | COMPLETED |
| R13 | pp. 5–7 | Self-drawn diagram and pseudocode | Skill/demo/pseudocode verified, AI diagram attribution explicit. Formal course exception absent. | PENDING_STUDENT_ACTION |
| R14 | pp. 6–7 | Audit and 200–300-word critique | Twelve Codex interactions with original timestamps, prompts and outputs. The external ChatGPT transcript is pending. Vietnamese critique is 235 space-delimited words, excluding the heading. | COMPLETED_WITH_LIMITATIONS |
| R15 | pp. 6–7 | Real Git history and text log | Original hashes preserved; remediation commits and actual generated log. | COMPLETED |
| R16 | pp. 7–8 | Main report, public repo, Excel and grade | Verified live repo, PDFs and workbook. The provisional self-assessment is 76/100. | COMPLETED |
| R17 | pp. 7–8 | Submission-ready package | CI and screenshot checks pass. Course confirmations and student final review remain pending. | BLOCKED |

| Optional or external | Status | File |
|---|---|---|
| Skill implementation and live design demo | COMPLETED | agent-skill/examples/ |
| OpenAPI conversion and video | OPTIONAL_NOT_IMPLEMENTED | Pinned Markdown and actual skill demo retained. |
| Oral defense and Moodle | PENDING_STUDENT_ACTION | Oral_Defense.md and manual guide |
