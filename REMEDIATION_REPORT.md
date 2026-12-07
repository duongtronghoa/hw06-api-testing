# Independent Quality Audit & Remediation · HW06

**Dương Trọng Hòa · 23120127 · 06-12-2026 · Asia/Saigon**

**Kết luận: NOT_READY_FOR_SUBMISSION.**

Đã đọc toàn bộ `HW06_23120127_Checklist_KiemTra.md` khi tìm thấy trong thư mục HW06, tám trang đề gốc và các deliverable. Mốc đối chiếu là `5dc9492`. SUT giữ nguyên upstream `85af3ba`. Vòng này kiểm bản ghi thực tế, đối chiếu GitHub qua CLI và tái chạy toàn bộ trên fixture cô lập. Không sử dụng Computer Use.

## Kết quả trước và sau

| Chỉ số | Trước | Sau |
|---|---:|---:|
| Original cases | 117 | 117 |
| VALID / INVALID / INCOMPLETE | 110 / 0 / 7 | 102 / 0 / 15 |
| Extension | 15 | 23 |
| HTTP cases | 122 | 126 |
| PASS / FAIL / OBSERVED | 45 / 30 / 47 | 60 / 33 / 33 |
| STATIC | 10 | 14 |
| Newman + setup requests | 126 + 3 | 130 + 4 |
| Business issues | 5 | 5, cả năm có bình luận minh chứng mới |
| Interaction | 6 | 10, trong đó bốn lượt remediation |
| ZIP self-score | 080 tạm thời | 078 tạm thời |

Trong 47 ca trước đây OBSERVED, 11 chuyển PASS khi có oracle định nghĩa được, ba chuyển FAIL theo hậu điều kiện phone đã có, và 33 giữ tính quan sát với bất biến áp dụng. Cả 30 fail gốc được tái xác nhận. Chênh lệch giữa 30 lỗi assertion built-in và 33 ca fail đến từ ba phát hiện qua persistence oracle. [Newman native](evidence/local/full/Newman_CLI.log) · [Wrapper evidence](evidence/local/full/Newman_Report.json)

## Mốc commit đã xác minh

| Mốc | Commit | Nội dung |
|---|---|---|
| M1 | `688060f` | Rà 117 design, quy tắc cho 47 baseline OBSERVED và danh sách 30 fail gốc. |
| M2 | `60b8326`, `f613a09` | Runner, identity/guarded credential cases và hậu điều kiện phone. |
| M3 | `94f497f`, `4818cdb` | Snapshot B-015/B-016, native CLI, chạy A/B/C/full và lưu trace. |
| M4 | `e745776` | Rà từng case, bốn ma trận và nguyên nhân extension. |
| M5 | `dee8a14` | Bốn lượt agent thật, audit PDF, critique và review demo. |
| M6 | `a4197a1` | Readiness có điều kiện và hướng dẫn sinh viên. |
| M7 | `41fd64a` | Hosted evidence, issue comments, workbook, report và các summary. |

## P0 · Điều kiện nộp và minh chứng

| Finding | Trước → sau, file/case/evidence | Commit | Trạng thái |
|---|---|---|---|
| P0-01 Postman Console | Chưa có ảnh → native log có header trên mọi request. Hướng dẫn import và gửi A-034, chụp URL và MSSV đúng tên `postman-console.png`. | M3/M6 | Chờ sinh viên chụp. |
| P0-02 Actions screenshots | Chưa có ảnh → xác minh hai run smoke thật, run full và run smoke sau remediation; hướng dẫn chụp tách phạm vi. `reports/CICD_Report.md`. | M6/M7 | Chờ sinh viên chụp. |
| P0-03 Ảnh bug và issue | Issue có trace → năm issue có bình luận cập nhật tới ca A-001, B-003, C-003, C-011, C-022. `reports/Bug_Report.md`, `evidence/github-issue-updates.json`. | M7 | Chờ đính kèm/chụp 10 ảnh bug và issue. |
| P0-04 Xác minh GitHub | Metadata cũ → đối chiếu trực tiếp repo public, Issues 1–5, hai commit demo và các hosted runs. `github-repo.json`, `evidence/ci/*-remediation`. | M3/M7 | Đã xác minh trực tiếp. |
| P0-05 Full passing | Chỉ smoke 3/3 xanh → giữ 30 fail và thêm 3 case fail theo FR-04, full hosted còn đỏ. Historical one-fail smoke là 2/1. | M3/M7 | Blocker; cần phương án được giảng viên chấp nhận. |
| P0-06 Quy định AI | Có xác nhận miệng qua chat → audit giữ nguyên tác giả AI, PDF ghi khác biệt với đề và hướng dẫn xác minh hoặc cung cấp phần tự làm. | M5/M6 | Chưa có văn bản chính thức. |
| P0-07 Trùng bộ API/deadline | Ba API hợp lệ theo pool → xác minh lại FR và hướng dẫn đối chiếu tổ hợp trong nhóm, deadline Moodle. | M6/M7 | Chưa có danh sách nhóm hoặc quyền/thông tin Moodle. |
| P0-08 Slide/template | Chỉ có PDF gốc → kiểm lại workspace, dùng nguồn tham khảo đã đọc và ghi rõ trong `Knowledge_Notes.md`. | M4/M6 | Slide/template chưa có. |

## P1 · Thiết kế và thực thi

| Finding | Trước → sau, file/case/evidence | Commit | Trạng thái |
|---|---|---|---|
| P1-01 Business vs shape | OBSERVE bỏ qua persistence → `run-newman.mjs` kiểm bất biến và tách `compatibilityFaults`; 0 drift. | M1/M2/M3 | Đã sửa. |
| P1-02 Phone | A-009/012/013 OBSERVED → FAIL với hậu điều kiện FR-04. A-014/015/026/029/030 ghi clearing/omission thật và giữ bất biến đã biết. | M1–M4 | Đã sửa; partial PUT và clearing chưa định nghĩa. |
| P1-03 Case schema | Chỉ shape hoặc observation → A-037, B-030–033, C-037 hiện PASS theo outcome/persistence. ID trả về ở C-037 được đối chiếu riêng. | M2/M3/M4 | Đã sửa. |
| P1-04 Giá | C-016/C-017 FAIL chưa giải thích coercion → đối chiếu heading FR-15, API §3.3 và RFC 8259. Cả hai vẫn FAIL; cùng BUG-C-02. | M1/M4/M7 | Đã xác minh, giữ oracles. |
| P1-05 Domain | List rời → bảng từng field, phân biệt explicit/inferred/unspecified, mapping case/sources. | M4 | `reports/Domain_Partition_Table.md`. |
| P1-06 State | Tóm tắt → actor, state, guard, event, next state và purpose. Chỉ ra B-003 và fixture DB khác lifecycle HTTP. | M4 | `reports/State_Transition_Table.md`. |
| P1-07 SEC | Narrative → SEC-01–07 × A/B/C, evidence level và lý do N/A. | M4 | `reports/Security_Review.md`. |
| P1-08 Security | A/B chủ yếu no-token, C admin → thêm A-106/A-107 và B-106/B-107 đều PASS. Xác minh A-036/C-039/C-040 là adverse source findings. | M2/M3/M4 | Defensive coverage đã tăng; chưa thử tấn công vào các guard đã biết đang thiếu. |
| P1-09 Snapshot B | Theo dõi mục tiêu lẻ → kiểm ID vắng mặt và toàn bộ projection ngay trước/sau B-015/016/018/020/022; xác nhận `allOrdersUnchanged`. | M1/M3 | Đã sửa. |
| P1-10 47 OBSERVED, 10 STATIC | Không gắn đủ assertion → đối chiếu 47 từng dòng, rà lại 10 source và thêm 4 source. Full có 126 HTTP, 14 STATIC riêng. | M1–M4 | Đã xác minh. |
| P1-11 Original verdicts | 110/0/7 → 102/0/15 sau khi kiểm code thực thi. Không ép INVALID. C-039/C-040 có kết luận bất lợi dù status STATIC. | M1/M4 | 117 dòng trong `Case_Reaudit.md`. |
| P1-12 Extension | 15 giải thích ngắn → giữ 15, thêm 8; phân tích prompt, output, spec, coverage methodology cho từng case. | M2/M4 | `reports/Extension_Causes.md`. |
| P1-13 Import/rerun | Collection dễ nhầm có fixture riêng → SDK parse 130 request items, README và hướng dẫn tách runner với Postman GUI ca lẻ. | M3/M6/M7 | SDK đã xác minh; GUI để sinh viên tự mở. |
| P1-14 Header và secrets | 129 request cũ → 134 mới đều đúng header/loopback. Scan native và wrapper logs, test cases và file đính kèm. | M3 | Đã xác minh; ảnh console còn thiếu theo P0-01. |
| P1-15 Đồng bộ sau test | A/B/C/full cũ → chạy lại tất cả, kèm smoke. JSON/collection, xlsx/HTML/log, lỗi và hosted count khớp. | M3/M7 | Đã sửa. |
| P1-16 Native output | Trước chỉ wrapper → stdio reporter native `Newman_CLI.log` theo từng scope và Actions job log. Báo cáo giải thích 136 built-in assertions và 3 persistence-only failures. | M3/M7 | Đã lưu; wrapper vẫn được gắn nhãn. |

## P1 · AI collaboration và học thuật

| Finding | Trước → sau, file/case/evidence | Commit | Trạng thái |
|---|---|---|---|
| P1-17 Lịch sử AI | Sáu lượt gốc → Git diff xác nhận 18 file raw/metadata gốc giữ nguyên. Thêm INT-0007–0010. | M5 | Đã xác minh. |
| P1-18 Follow-up thật | Vòng đầu có trao đổi hạn chế → cùng sub-agent đi từ taxonomy/SEC, chất vấn schema và giá, sửa ca identity, rồi kiểm lại partition/snapshot. | M5 | Bốn lượt thật liên kết quyết định. |
| P1-19 Metadata | Tool/timestamp gốc → thêm prompt, full output và review/decision/follow-up của bốn lượt mới. Model chính xác không được cung cấp. | M5 | Không có native thread export. Metadata và file nguyên văn đã lưu. |
| P1-20 Hội thoại ngoài Codex | Master Prompt và ghi chú user có sẵn → bổ sung ghi chú yêu cầu phiên remediation trong local appendix. | M5 | Không có hội thoại ngoài phiên được cung cấp để xác minh. |
| P1-21 Kiến thức | Tổng quát → gắn partition/state/SEC/schema/Newman vào case và nguồn đọc thật. | M4 | `Knowledge_Notes.md`. |
| P1-22 AI Critique | 239 từ → 244 từ, prompt scope, weak OBSERVE, C-016/017 và giới hạn AI review/test. | M5 | Markdown và PDF mới. |
| P1-23 Lý do kiểm duyệt | Verdict tổng → căn cứ và kết quả thực tế theo từng dòng, tách chuyện thiết kế và SUT. | M1/M4 | `original-review.json` và `Case_Reaudit.md`. |
| P1-24 Git và INT-0005 | Nhiều mốc commit cùng giây → xác minh parent/diff khác nhau. A chạy 10:26:35 (a8d30a3), B 10:26:58 (dd7fab6), INT-0005 gửi 10:29:37. Full baseline hiện có chạy 10:35:09. | M3/M5 | Đã đối chiếu thời gian UTC+07; lịch sử giữ nguyên. |

## P2 · Deliverables và sử dụng

| Finding | Trước → sau, file/case/evidence | Commit | Trạng thái |
|---|---|---|---|
| P2-01 Main Report | Tóm tắt chung → mỗi API có pipeline, technique, ví dụ sửa, kết quả, limitation và nguồn. | M7 | Markdown/PDF hoàn chỉnh, AI Audit gắn appendix. |
| P2-02 Workbook | Fixed row height và data delta → co giãn theo nội dung, exact JSON, snapshot trước/sau, checks và liên kết. 12 sheets, formula cache khớp. | M7 | `reports/HW06_Test_Cases.xlsx`. |
| P2-03 Agent Skill | Demo 5 ứng viên → chạy lại validator và kiểm semantic, đúng 255 ký tự ở DEMO-C-01. Phân biệt design với executor. | M5 | Bản diagram hiện là AI, chờ quyết định P0-06. |
| P2-04 Postman features | Dễ nhầm data-generated với GUI Runner → ghi đúng SDK, generated collection, CLI, wrapper, không nhận đã dùng CSV Runner/monitor/mock. | M7 | `reports/Postman_Features.md`. |
| P2-05 Trạng thái | Số cũ và COMPLETED rộng → cập nhật README, checklist, matrix, final status, blockers và manifest theo evidence/gates. | M6/M7 | Đã đồng bộ. |
| P2-06 Packaging | Ghi cứng NOT_READY → đánh giá file, run, issue, ảnh đã xác nhận, hồ sơ môn và review trước khi đặt trạng thái. | M6 | Archive hiện NOT_READY do gate thiếu. |
| P2-07 Tự chấm | 080 tạm → 23/24/23/8 = 78 kèm căn cứ và giới hạn §17. ZIP 078. | M7 | Điểm dự kiến; chưa nộp. |
| P2-08 Deliverables | Bundle cũ → xuất lại 3 PDF, md, workbook, HTML/JSON/CLI, Git log và ZIP. Kiểm bố cục, công thức, relative links, CRC và secret markers. | M3/M5–M7 | Đã xác minh. |

OpenAPI và video là tùy chọn, chưa thực hiện. Ôn vấn đáp đã cập nhật theo evidence cuối. [Oral defense](Oral_Defense.md)

## Bằng chứng trực tiếp

- [Full CI sau remediation, 33 fail thật](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606810007) · [Smoke sau remediation, 3/3 pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606809971)
- [Historical scoped pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223) · [Historical exactly-one fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220)
- [GitHub issues và bình luận cập nhật](evidence/github-issue-updates.json) · [Hướng dẫn minh chứng GUI](HUONG_DAN_BO_SUNG_MINH_CHUNG.md) · [Bản trạng thái tiếng Việt](FINAL_STATUS.md).

## Bổ sung theo checklist 078 và quyết định Fixed SUT

- **Giữ lịch sử.** Evidence cũ, Issues và raw AI Audit được giữ nguyên. Commit `d34e48a` lưu lượt Original mới riêng. Repository và Issues #1–#5 trả HTTP 200 qua API công khai không credential. [Kiểm tra công khai](evidence/original-sut/public-availability.json)
- **Hoàn thiện bộ test gốc.** INT-0011 đề xuất B-039/B-040. Commit `f01d9da` đóng băng 142 thiết kế, 128 ca HTTP và đủ 35 ca B HTTP do AI sinh. Tách 14 review source, ghi nguồn, dòng, kết luận và test liên quan trong [Static Review](reports/Static_Case_Review.md) và Excel. C OBSERVED kiểm tra giới hạn tên đã lưu. Quy tắc clear/omit, whitespace và precision vẫn được ghi rõ là chưa định nghĩa.
- **Chẩn đoán và bản vá.** Commit `a85f9f1` tạo patch series dựng Fixed SUT từ một checkout riêng. Sửa năm lỗi HTTP và sáu nhóm phát hiện phòng thủ đã rà. [Nguyên nhân và từng commit SUT](reports/Fixed_SUT_Fixes.md)
- **Chứng cứ full thật.** Passing `63fbe13` có 0 fail. Trial `99b8e23` có một verdict FAIL và còn làm đổi HTTP của A-008. INT-0012 phát hiện điểm này, nên giữ trial và thu hẹp tại `1e5858b` để chỉ A-101 đổi response và fail. `15ca388` khôi phục tree passing. [Run links và manifest](reports/CICD_Report.md)
- **Đóng gói.** Main Report, Excel và summary giữ kết quả Original 62 PASS / 33 FAIL / 33 OBSERVED. Ba lượt Fixed có khu vực evidence riêng. Gate kỹ thuật full CI đã qua, nhưng chấp nhận của môn, ảnh GUI và xác nhận sinh viên còn thiếu. [Trạng thái mới](FINAL_STATUS.md)

## Hiệu chỉnh nguồn minh chứng sau rà soát Fixed SUT

- [Artifact Original hosted 47609311711](evidence/original-sut/hosted-47609311711/README.md) được tải trực tiếp và lưu riêng khỏi báo cáo Windows local. Hai lượt khớp byte manifest, kết quả từng case và thống kê. Báo cáo và workbook ghi rõ nguồn, thời điểm và Node.js cho mỗi lượt.
- Rà lại [sáu nhóm phát hiện từ mã nguồn](reports/Source_Defect_Register.md). Giữ năm lỗi HTTP và các Issue hiện tại. Phạm vi kiểm tra quyền HTTP và bằng chứng đọc mã được mô tả riêng.
- Giữ nguyên source, test cases, manifests và 12 tương tác. Cập nhật AI Critique theo bài học từ INT-0012. Lịch sử AI ngoài Codex, nếu có, vẫn chờ sinh viên bổ sung.
- Packaging kiểm tra hosted artifact Original và tiếp tục giữ `NOT_READY_FOR_SUBMISSION` khi thiếu xác nhận môn, ảnh thật hoặc review sinh viên. Không thực hiện lượt test mới trong vòng đồng bộ này.

## Kiểm tra ảnh do sinh viên bổ sung ngày 07-12-2026

- **P0-01.** Ảnh Postman A-034 lúc 08:55:09 có log từ pre-request script, MSSV, URL loopback và HTTP 401. Bản lúc 08:53:35 báo lỗi URL được lưu ngoài gói. [Postman Console](evidence/screenshots/postman-console.png)
- **P0-02.** Đã đối chiếu ảnh summary và job log của passing `63fbe13` và regression `1e5858b`, cùng ảnh summary restore `15ca388`. Giữ nguyên phạm vi Fixed SUT và trạng thái chờ chấp nhận của môn. [CI/CD](reports/CICD_Report.md)
- **P0-03.** Đã đối chiếu năm ảnh Newman cho A-001, B-003, C-003, C-011 và C-022 với ảnh trang Issues #1–#5. Tệp tải trực tiếp từ từng issue trùng SHA-256 với ảnh Newman tương ứng. [Báo cáo lỗi](reports/Bug_Report.md) · [Bản ghi kiểm tra](evidence/screenshots/review.json)
- **P2-05/P2-06.** Đã đồng bộ báo cáo và ZIP. Kiểm tra ảnh chạy độc lập với phần xác nhận của giảng viên và review cuối của sinh viên. [Trạng thái](FINAL_STATUS.md)
