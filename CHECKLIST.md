# Verification checklist after remediation

This status follows the actual artifacts. See [Remediation Report](REMEDIATION_REPORT.md) for the 40 numbered findings in the supplied independent checklist.

| Check | Status | Evidence |
|---|---|---|
| Three selected APIs and pinned contract | COMPLETED | reports/Main_Report.md §§2–4; installed SUT at 85af3ba |
| Course slides, templates, group selection and Moodle | PENDING_STUDENT_ACTION | Original brief only under materials; manual guide §4 |
| 119 AI-generated, 15 corrections and 23 extensions | COMPLETED | Case_Reaudit.md; 35 executable AI-generated B cases; workbook |
| Review every formerly OBSERVED and original source case | COMPLETED | Case_Reaudit.md and Security_Review.md |
| HTTP auth and owner paths, source-only findings | COMPLETED_WITH_LIMITATIONS | SEC matrix and Source_Defect_Register.md. A/B routine auth and owner paths ran. C administrator positive path ran. Protected-field and C denial controls were reviewed in code. |
| Original A/B/C/full and Fixed full with student header | COMPLETED | evidence/original-sut and fixed variants; 128 executable cases and 140 requests per full run |
| Original local and hosted provenance | COMPLETED | Local reports in evidence/original-sut/full. Run 47609311711 artifacts and job log in evidence/original-sut/hosted-47609311711. Identical manifest and case outcomes. |
| Workbook and Postman import/fixtures | COMPLETED | Cached Excel totals; import checked with Collection SDK; fixture setup via wrapper |
| Confirmed issues and GitHub update comments | COMPLETED | github-issues.json; github-issue-updates.json; evidence/bugs |
| Full Fixed-SUT hosted pass, one failure and restore | COMPLETED_WITH_LIMITATIONS | reports/CICD_Report.md; technical evidence verified; instructor acceptance pending. |
| Real GUI screenshots | COMPLETED | [13 required PNGs and three supplementary Actions captures](evidence/screenshots/README.md). Five live issue attachments match the Newman captures byte for byte. |
| Actual prototype and diagram | COMPLETED_WITH_LIMITATIONS | Demo lint and semantic review complete; course authorship acceptance pending |
| Original and remediation interaction records, critique and PDFs | COMPLETED_WITH_LIMITATIONS | 12 byte-preserved exchanges. Student must supplement any AI history used outside Codex. |
| Real incremental Git history | COMPLETED | Baseline and phase hashes in remediation report; ZIP git log |
| ZIP with evaluated status | COMPLETED_WITH_LIMITATIONS | output/SUBMISSION_STATUS.md; NOT_READY_FOR_SUBMISSION |
