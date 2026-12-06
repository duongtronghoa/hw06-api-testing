# Verification checklist after remediation

This status follows the actual artifacts. See [Remediation Report](REMEDIATION_REPORT.md) for the 40 numbered findings in the supplied independent checklist.

| Check | Status | Evidence |
|---|---|---|
| Three selected APIs and pinned contract | COMPLETED | reports/Main_Report.md §§2–4; installed SUT at 85af3ba |
| Course slides, templates, group selection and Moodle | PENDING_STUDENT_ACTION | Original brief only under materials; manual guide §4 |
| 117 originals, 15 corrections and 23 extensions | COMPLETED | reports/Case_Reaudit.md; design/remediation; workbook |
| Review every formerly OBSERVED and original source case | COMPLETED | Case_Reaudit.md and Security_Review.md |
| Safe auth, owner binding and known source findings | COMPLETED_WITH_LIMITATIONS | SEC matrix, A-106/A-107/B-106/B-107, A-036/C-039/C-040 |
| Run all APIs, full and smoke, and verify header | COMPLETED | evidence/local; 126 HTTP cases and 134 requests including setup |
| Built-in Newman CLI and wrapper exports | COMPLETED | evidence/local/full/Newman_CLI.log, HTML and JSON |
| Workbook and Postman import/fixtures | COMPLETED | Cached Excel totals; import checked with Collection SDK; fixture setup via wrapper |
| Confirmed issues and GitHub update comments | COMPLETED | github-issues.json; github-issue-updates.json; evidence/bugs |
| Full hosted remediation and scoped demo pair | COMPLETED_WITH_LIMITATIONS | reports/CICD_Report.md; full pass absent |
| Real GUI screenshots | PENDING_STUDENT_ACTION | Manual guide §§1–3 |
| Actual prototype and diagram | COMPLETED_WITH_LIMITATIONS | Demo lint and semantic review complete; course authorship acceptance pending |
| Original and remediation interaction records, critique and PDFs | COMPLETED | Ten total exchanges (six original, four remediation); critique 244 words |
| Real incremental Git history | COMPLETED | Baseline and phase hashes in remediation report; ZIP git log |
| ZIP with evaluated status | COMPLETED_WITH_LIMITATIONS | output/SUBMISSION_STATUS.md; NOT_READY_FOR_SUBMISSION |
