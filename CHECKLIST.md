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
| Original and remediation interaction records, critique and PDFs | COMPLETED | 12 byte-preserved exchanges and a timeline with the actual timestamps. No external AI history to add per student. Vietnamese critique contains 235 words by whitespace count. |
| Real incremental Git history | COMPLETED | Baseline and phase hashes in remediation report; ZIP git log |
| ZIP with evaluated status | COMPLETED_WITH_LIMITATIONS | `23120127_HW06_AI_API_076.zip` includes `SUBMISSION_STATUS.md`. Overall status is NOT_READY_FOR_SUBMISSION. |

## Kiểm tra cuối theo đề gốc

| Mục đề | Hồ sơ hoặc bằng chứng trong ZIP | Kết quả |
|---|---|---|
| §14 trang 7 · Tên gói, Main Report và repo | `23120127_HW06_AI_API_076.zip`, `reports/Main_Report.md`, `reports/Main_Report.pdf` có phụ lục AI, link GitHub công khai trong [README](README.md) | Đủ tệp |
| §11 trang 6 · MSSV trong Postman Console | Ca A-034 với log pre-request, `X-Student-Id: 23120127`, URL loopback và HTTP 401. [Ảnh](evidence/screenshots/postman-console.png) | Đã xác minh |
| §11 và §14 · Newman thật, hostname, Postman | Collection JSON, danh sách tính năng, báo cáo HTML/JSON và CLI log Original. Cả 140 request có MSSV và URL loopback. Artifact tại hosted run 47609311711 được tải lại và khớp byte. [Đối chiếu](evidence/original-sut/hosted-47609311711/README.md) | Đã xác minh |
| §14 trang 7 · CI/CD | Báo cáo, cấu hình và ảnh cặp full suite Fixed, cùng manifest, 0 fail và đúng 1 fail. [CI/CD](reports/CICD_Report.md) | Đủ bằng chứng kỹ thuật. Chờ xác nhận phương án Fixed SUT riêng |
| §14 trang 7 · Excel | File gốc 14 sheet, số liệu khớp Newman, Original local/hosted có nguồn riêng. [Workbook](reports/HW06_Test_Cases.xlsx) | Đã xác minh |
| §11 và §14 · Sơ đồ, giả mã | Mermaid, giả mã và demo có trong `agent-skill/`. Sơ đồ hiện do AI tạo và khai báo đúng tác giả | Chưa đạt tiêu chí tự vẽ hoặc ngoại lệ |
| §6 và §14 · Bug Report và ảnh Issues | 5 lỗi HTTP và 5 ảnh lỗi gắn trên Issues, đã khớp SHA-256. 6 nhóm SRC có sổ ghi nhận bằng chứng mã nguồn. [Bug Report](reports/Bug_Report.md) | Đã xác minh bằng chứng theo phạm vi |
| §9, §10 và §14 · AI Audit và AI Critique | Cả hai có Markdown và PDF. 12 bản ghi có công cụ, giờ thật, prompt và output. Phê bình tiếng Việt 235 từ theo khoảng trắng | Đủ tệp |
| §12 và §14 · Git Commit Log | `git_commit_log.txt` trích lịch sử thật của bài và nhánh minh chứng Fixed | Đủ tệp |
| §14 trang 8 · README | Bảng tự chấm 76/100, ba API, 119 ca AI sinh, 23 ca bổ sung, 128 ca HTTP, 62 PASS, 33 FAIL và 5 lỗi HTTP | Đã đối chiếu |
| §5–6 · Yêu cầu môn và xác nhận sinh viên | Bài giảng API Testing, tổ hợp API không trùng nhóm, Human Review, ca tự bổ sung và xác nhận cuối | Chờ sinh viên hoặc ngoại lệ chính thức |
| §14 trang 8 · Nộp Moodle | Sinh viên kiểm tra hạn và tự nộp sau khi đáp ứng yêu cầu còn thiếu | Chưa nộp |
