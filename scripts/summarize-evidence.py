"""Create the public audit index and bug report from original artifacts."""
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

AUDIT = Path("ai-audit")
TZ = timezone(timedelta(hours=7))
REVIEWS = {
    "INT-0007": ("Compared SEC-01–07 and FR-04/10/11/12 with the three route registrations, write logic and the UI surfaces. "
                 "The assistant distinguished authenticated success from enforcement.",
                 "Add positive identity binding and safe credential-denial coverage. Keep known gaps source-only.",
                 "INT-0008", "reports/Security_Review.md"),
    "INT-0008": ("Checked all recorded snapshots and the FR-15 input heading. A-009/012/013 persisted malformed populated "
                 "phones. A-014/015/026 do not settle clear/omit semantics. RFC 8259 supports the distinct C-016/017 wire "
                 "types. Six baseline schemas describe compatibility.",
                 "Require business outcomes for A-037, B-030–033 and C-037. Keep both price cases as two manifestations "
                 "of BUG-C-02. Document the numeric-string counterargument.",
                 "INT-0009", "design/remediation/oracles.json"),
    "INT-0009": ("A-106/B-106 returned 403 without changes. A-107/B-107 returned 200 with independently unchanged control "
                 "rows. C-037 returned an integer that matched the new row ID. Reviewed A-036/C-039/C-040 on pinned source.",
                 "Adopt the scoped case wording and out-of-band comparisons. Document that safe runs establish neither "
                 "adversarial ownership enforcement nor known missing guards.",
                 "INT-0010", "evidence/local/full/Newman_Report.json"),
    "INT-0010": ("Compared B-015/016 target-only readback with the earlier B-018/020/022 full projection. Confirmed why the "
                 "snapshot must be taken after all B fixtures are materialized and immediately before request execution.",
                 "Apply verified absence and full projection to B-015/016 as well. Keep lexical examples, input business "
                 "requirements and unresolved normalization distinct.",
                 None, "reports/Domain_Partition_Table.md and evidence/local/B/Newman_Report.json"),
    "INT-0011": ("Checked FR-10/11, API §§4.4/4.6, and the pinned owner-scoped history route. "
                 "B-039/B-040 differ from B-011/B-004 by performing real before/after HTTP reads as the fixture owner.",
                 "Retain both cases as AI-generated additions. Compare the exact order ID, projected status, total "
                 "and order date plus independent persisted state.",
                 "INT-0012", "design/remediation/B-history-ai.json and evidence/original-sut/B/Newman_Report.json"),
    "INT-0012": ("Reconciled the preliminary local four-run manifests and confirmed A-101 was the only failed case. "
                 "The review detected that the first controlled regression also changed A-008's HTTP response.",
                 "Keep preliminary runs. Narrow the deliberate defect to a second ASCII zero and compare all "
                 "recorded response code, body and schema fields in the final hosted pair. A-101 alone differs.",
                 None, "reports/CICD_Report.md and evidence/fixed-sut-trial-failing/"),
}
AUDIT_VI = {
    "INT-0001": (
        "Tìm hiểu kỹ thuật",
        "Xác định điều kiện đánh giá theo đặc tả và cách chuẩn bị dữ liệu kiểm thử.",
        "Đã đối chiếu thứ tự ưu tiên giữa quy tắc và ví dụ với API §§2.2, 3.3, 4.6 và FR-04/10/12/15.",
        "Dùng thay đổi trạng thái và ràng buộc nghiệp vụ để kết luận. Ghi nhận chi tiết phản hồi dưới dạng quan sát.",
    ),
    "INT-0002": (
        "Sinh ca kiểm thử",
        "Sinh ca cập nhật hồ sơ và phân biệt điều kiện theo đặc tả với kiểm thử thăm dò.",
        "Đã đọc 38 ca A và kiểm tra dữ liệu tại các giá trị biên. A-031 và A-033 cần sửa cách diễn đạt và xác minh dữ liệu lưu ở từng bước.",
        "Chấp nhận 36 ca gốc, sửa 2 ca và ghi nhận các ca bổ sung riêng.",
    ),
    "INT-0003": (
        "Sinh ca kiểm thử",
        "Kiểm tra FR-10 rồi sinh ca cho trạng thái đơn, mã đơn và phản hồi khi chủ đơn hủy.",
        "Đã đọc 38 ca B. B-011 mô tả kiểm tra lịch sử qua HTTP nhưng thiếu lượt đọc HTTP. B-012 thiếu dữ liệu đối chứng đã nêu.",
        "Chấp nhận 36 ca gốc và sửa 2 ca. Dùng quy tắc tường minh của FR-10 cho B-003.",
    ),
    "INT-0004": (
        "Sinh ca kiểm thử",
        "Sinh ca tạo sản phẩm cho ba trường bắt buộc và xác định các biến thể cần quan sát.",
        "Đã đọc 41 ca C và kiểm đếm độ dài thực tế của tên. C-021, C-035 và C-036 còn thiếu dữ liệu kiểm thử hoặc điều kiện đối chiếu đủ căn cứ.",
        "Chấp nhận 38 ca gốc và sửa 3 ca. Đọc lại dữ liệu đã lưu để phân biệt việc ghi sản phẩm thành công với sai khác chỉ xuất hiện trong phản hồi.",
    ),
    "INT-0005": (
        "Rà soát sau thực thi",
        "Chất vấn các lỗi thực tế và phạm vi của lượt kiểm tra nhanh trên CI.",
        "Đã kiểm chứng hai ví dụ lỗi bằng Newman, dữ liệu đã lưu và kết quả CI thực tế.",
        "Ghi nhận riêng hai lượt kiểm tra nhanh và lượt chạy toàn bộ bộ kiểm thử có lỗi thực tế. Giữ điều kiện đánh giá ban đầu.",
    ),
    "INT-0006": (
        "Minh họa Agent Skill",
        "Dùng phần đặc tả đã trích xuất làm đầu vào để AI thực sự sinh ca.",
        "Đã chạy công cụ xác thực của dự án trên 5 ca đề xuất. Kiểm đếm một tên dài đúng 255 ký tự và kiểm tra hai nhãn đánh giá thận trọng.",
        "Lưu đầu ra gốc, JSON đã trích và kết quả xác thực. Tính các ca minh họa riêng khỏi thống kê bộ kiểm thử.",
    ),
    "INT-0007": (
        "Phương pháp rà soát",
        "Phân biệt bằng chứng đọc mã phòng thủ với bằng chứng thực thi và xác định điều kiện đánh giá cho mỗi loại.",
        "Đã đối chiếu SEC-01–07 và FR-04/10/11/12 với khai báo ba API, logic ghi và các vị trí trên giao diện. Trợ lý phân biệt một yêu cầu có xác thực thành công với bằng chứng hệ thống thực thi kiểm soát.",
        "Bổ sung kiểm tra danh tính hợp lệ và việc từ chối thông tin xác thực trong phạm vi đã định. Ghi nhận các khoảng trống đã biết bằng bằng chứng đọc mã.",
    ),
    "INT-0008": (
        "Chất vấn điều kiện đánh giá",
        "Đối chiếu cách phân loại ca với các thay đổi dữ liệu đã ghi nhận.",
        "Đã kiểm tra các trạng thái dữ liệu đã lưu và mục ràng buộc đầu vào FR-15. A-009/012/013 lưu số điện thoại sai dạng. A-014/015/026 chưa xác định được quy tắc xóa giá trị hoặc bỏ trường. RFC 8259 phân biệt kiểu dữ liệu gửi qua HTTP của C-016 và C-017. Sáu schema ban đầu phản ánh tính tương thích.",
        "Yêu cầu kiểm tra kết quả nghiệp vụ ở A-037, B-030–033 và C-037. Xếp hai ca giá vào BUG-C-02 và ghi nhận cách diễn giải khác về chuỗi chứa số.",
    ),
    "INT-0009": (
        "Hiệu chỉnh ca có mục tiêu",
        "Rà các kiểm soát xác thực và quyền sở hữu trong phạm vi thực thi đã định.",
        "A-106/B-106 trả 403 và dữ liệu giữ nguyên. A-107/B-107 trả 200, đối chứng dữ liệu độc lập cho thấy các bản ghi đối chứng giữ nguyên. C-037 trả số nguyên trùng mã bản ghi mới. A-036/C-039/C-040 được rà trên mã nguồn đã ghim.",
        "Dùng cách diễn đạt theo đúng phạm vi ca và đối chiếu dữ liệu độc lập. Kết luận HTTP giới hạn ở các tình huống đã chạy. Các khoảng trống kiểm soát được ghi riêng theo bằng chứng đọc mã.",
    ),
    "INT-0010": (
        "Rà phân lớp đầu vào và dữ liệu kiểm thử",
        "Xác định dữ liệu cần đối chiếu khi mã tham chiếu vắng mặt và kiểm tra phân lớp đầu vào.",
        "Đã so sánh việc chỉ đọc bản ghi đích ở B-015/016 với cách đọc toàn bộ các trường cần đối chiếu ở B-018/020/022. Thời điểm chụp trạng thái phải sau khi tạo xong dữ liệu kiểm thử B và ngay trước khi gửi yêu cầu.",
        "Áp dụng kiểm tra mã vắng mặt và đối chiếu đầy đủ cho B-015/016. Ghi riêng ví dụ về dạng biểu diễn, ràng buộc nghiệp vụ và các quy tắc chuẩn hóa chưa xác định.",
    ),
    "INT-0011": (
        "Sinh ca bổ sung cho B",
        "Sinh thêm hai ca tích hợp đọc lịch sử theo chủ đơn trước khi chốt bộ kiểm thử dùng chung.",
        "Đã kiểm tra FR-10/11, API §§4.4/4.6 và mã truy vấn lịch sử theo chủ đơn đã ghim. B-039/B-040 thực sự đọc dữ liệu qua HTTP trước và sau bằng tài khoản chủ đơn trong bộ dữ liệu thử. Các ca B-011/B-004 có phạm vi khác.",
        "Ghi nhận hai ca do AI sinh bổ sung. Đối chiếu đúng mã đơn, trạng thái, tổng tiền, ngày đặt và dữ liệu lưu đọc độc lập.",
    ),
    "INT-0012": (
        "Đối chiếu bộ kiểm thử trên Fixed SUT",
        "Kiểm tra tính tương đương của các lượt, cách ghi ca quan sát và yêu cầu chỉ một ca hồi quy thất bại.",
        "Đã đối chiếu manifest của bốn lượt chạy thử cục bộ và xác nhận A-101 là ca duy nhất thất bại. Bản hồi quy ban đầu cũng làm thay đổi phản hồi HTTP của A-008.",
        "Lưu các lượt thử nghiệm. Thu hẹp hồi quy cố ý vào chữ số ASCII 0 đứng thứ hai và so sánh mã HTTP, nội dung phản hồi và trường schema của cặp lượt hosted cuối. Kết quả cuối chỉ thay đổi ở A-101.",
    ),
}


def get_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def put(path, value):
    path.write_text(value.rstrip() + "\n", encoding="utf-8", newline="\n")


def audit():
    transcript = AUDIT / "local/External_ChatGPT_Transcript.md"
    external_history = transcript.read_text(encoding="utf-8-sig").strip() if transcript.is_file() else ""
    out = [
        "# Báo cáo kiểm toán sử dụng AI", "",
        "Tôi sử dụng công cụ AI cho các công việc sau. Codex hỗ trợ tìm hiểu kỹ thuật kiểm thử, phân tích yêu cầu, "
        "sinh và rà soát ca kiểm thử, bổ sung ca, tự động hóa, viết báo cáo, đánh giá và đóng gói.", "",
        "**Sinh viên** Dương Trọng Hòa · MSSV 23120127. Hai tác nhân Codex tham gia gồm tác nhân đại diện sinh viên "
        "(`/root`) và trợ lý kiểm thử AI (`/root/ai_testing_assistant`). Hồ sơ không có mã định danh mô hình cụ thể. "
        "Giờ lưu đầu ra lấy từ siêu dữ liệu của tệp đầu ra do trợ lý lưu. Prompt và đầu ra bên dưới giữ nguyên ngôn ngữ "
        "gốc để đối chiếu với hồ sơ từng lượt.", "",
        "Sinh viên cho biết môn học cho phép AI thay thế hoàn toàn. Đề gốc có yêu cầu sinh viên tự rà soát và tự vẽ "
        "sơ đồ. Sơ đồ hiện tại được ghi nhận do tác nhân Codex đại diện sinh viên tạo. Sau yêu cầu hạn chế điều khiển "
        "giao diện, bằng chứng cho các lượt ghi nhận được lấy từ rà mã nguồn, thực thi bằng dòng lệnh và artifact tải "
        "từ máy chủ. Ngày 07/12/2026, sinh viên cung cấp ảnh chụp giao diện. Codex đối chiếu ảnh và tệp đính kèm trực tiếp "
        "trên GitHub. [Nguồn ảnh minh chứng](../evidence/screenshots/README.md)", "",
        "INT-0001 đến INT-0006 là các lượt ban đầu, có nhận xét tương ứng trong hồ sơ gốc. INT-0007 đến INT-0010 "
        "thuộc vòng rà soát và khắc phục sau đó. Các nhận xét mới đánh giá lại kết luận trước dựa trên bằng chứng bổ sung.", "",
        "INT-0011 và INT-0012 xử lý phương án dùng Fixed SUT riêng. Bộ kiểm thử dùng chung được chốt sau khi bổ sung hai "
        "ca đọc lịch sử đơn bằng tài khoản của chủ đơn. Các lượt chạy và trao đổi trước đó vẫn có trong hồ sơ.", "",
        "INT-0005 được gửi lúc 10:29:37 (UTC+07:00). Hai lượt A và B liên quan bắt đầu lúc 10:26:35 và 10:26:58, "
        "được lưu tại các commit `a8d30a3` và `dd7fab6`. Lượt chạy toàn bộ sau đó bắt đầu lúc 10:35:09, với artifact "
        "được lưu tại `5dc9492`. Các mốc phân biệt giờ chạy A/B, giờ trao đổi và giờ chạy toàn bộ bộ kiểm thử.", "",
        "Yêu cầu tổng và các chỉ dẫn cá nhân được lưu trong thư mục làm việc. Có thể đối chiếu 12 lượt Codex "
        "với [prompt và đầu ra gốc trên GitHub](https://github.com/duongtronghoa/hw06-api-testing/tree/46c74fdef9a0ca5f3bf47243b435edbcddc03244/ai-audit/raw).", "",
        "## Lịch sử ChatGPT ngoài Codex", "",
        external_history or ("Sinh viên yêu cầu bổ sung lịch sử ChatGPT ngoài Codex. Đang chờ transcript gốc "
                             "có mốc thời gian, prompt và đầu ra để đưa vào phụ lục."), "",
        "## Dòng thời gian", "",
        "Các mốc dùng múi giờ UTC+07:00. Mỗi khoảng ghi giờ gửi prompt đầu tiên và giờ lưu đầu ra cuối cùng "
        "của giai đoạn. Các Git commit ghi nhận những bước xử lý minh chứng và đóng gói sau đó.", "",
        "| Ngày và giờ | Công việc | Minh chứng |",
        "|---|---|---|",
        "| 06/12/2026, 10:20:45–10:33:32 | Thảo luận đặc tả, thiết kế ca, rà kết quả chạy và thiết kế trình sinh ca | INT-0001 đến INT-0006 |",
        "| 06/12/2026, 10:55:17–11:08:20 | Rà kiểm tra nghiệp vụ, phạm vi phòng thủ và đề xuất ca bổ sung | INT-0007 đến INT-0010 |",
        "| 06/12/2026, 11:34:00–11:42:53 | Chốt bộ kiểm thử và chẩn đoán hồi quy ban đầu trên Fixed SUT | INT-0011 và INT-0012 |",
        "| 06/12/2026, 12:33:46 | Tách artifact Original chạy cục bộ và chạy trên GitHub Actions | Git commit `b1d87d1` |",
        "| 07/12/2026, 09:15:57 | Kiểm tra và lập danh mục ảnh sinh viên cung cấp | Git commit `fcfc169` |",
        "| 07/12/2026 | Chốt gói nộp và viết phê bình AI bằng tiếng Việt | [Trạng thái trong README](../README.md#submission-status) |", "",
    ]
    index = []
    for path in sorted((AUDIT / "interactions").glob("INT-*.json")):
        record = get_json(path)
        prompt = (AUDIT / record["prompt"]).read_text(encoding="utf-8-sig").rstrip()
        output_path = AUDIT / record["output"]
        output = output_path.read_text(encoding="utf-8-sig").rstrip()
        if "review" not in record:
            review, decision, followup, deliverable = REVIEWS[record["id"]]
            record.update(
                model="OpenAI Codex; exact runtime model not exposed",
                timeLocal=datetime.fromisoformat(record["sentAt"]).astimezone(TZ).isoformat(timespec="seconds"),
                outputSavedLocal=datetime.fromtimestamp(output_path.stat().st_mtime, TZ).isoformat(timespec="seconds"),
                review=review, decision=decision, followup=followup, deliverable=deliverable,
                verification="Pinned EShop source and requirements, baseline bundle at 5dc9492, and remediated case/run evidence.",
            )
            put(path, json.dumps(record, ensure_ascii=False, indent=2))
        index.append(record)
        phase, purpose, review, decision = AUDIT_VI.get(
            record["id"], (record["phase"].title(), record["purpose"], record["review"], record["decision"]),
        )
        verification = (
            "Mã nguồn và yêu cầu EShop đã ghim, bản mốc `5dc9492` và minh chứng ca kiểm thử cũng như lượt chạy sau khi sửa."
            if "5dc9492" in record["verification"] else
            "Đặc tả API và yêu cầu chức năng đã ghim, hồ sơ rà soát thiết kế và bằng chứng thực tế tương ứng."
        )
        deliverables = " và ".join(f"`{name}`" for name in record["deliverable"].split(" and "))
        out += [f"## {record['id']} · {phase} · API {record['api']}", "",
                f"Gửi lúc {record['timeLocal']} · lưu đầu ra lúc {record['outputSavedLocal']}. "
                f"`{record['sender']}` gửi đến `{record['receiver']}` qua {record['tool']}.", "",
                f"**Mục tiêu** · {purpose}", "", "### Prompt gốc", "", "\x60\x60\x60text", prompt, "\x60\x60\x60", "",
                "### Đầu ra gốc", "", output, "", "### Rà soát và kiểm chứng độc lập", "",
                review, "", f"**Quyết định** · {decision}", "",
                f"**Căn cứ kiểm chứng** · {verification}", "",
                f"**Lượt tiếp nối** · {record.get('followup') or 'Không có'}.", "",
                f"**Tài liệu liên quan** · {deliverables}", ""]
    put(AUDIT / "interaction_index.json", json.dumps(index, ensure_ascii=False, indent=2))
    put(AUDIT / "AI_Audit_Report.md", "\n".join(out))


def bugs():
    rows = get_json(Path("design/bugs.json"))
    links = get_json(Path("evidence/github-issues.json"))
    updates = get_json(Path("evidence/github-issue-updates.json"))
    screen_review = Path("evidence/screenshots/review.json")
    attachments = get_json(screen_review)["issueAttachments"] if screen_review.is_file() else {}
    original = Path("evidence/original-sut/full/Newman_Report.json")
    local = original if original.is_file() else Path("evidence/local/full/Newman_Report.json")
    full = get_json(local)
    out = ["# Bug Report", "", "Five business defects were reproduced with ordinary accounts in the disposable "
           "EShop fixture. Each response and before/after trace comes from Newman and the independent local SQLite "
           f"snapshot. This report groups {full['totals']['FAIL']} failed cases by the verified business rules.", "",
           f"Environment: Windows, Node.js {full['node']}, {full['baseUrl']}, EShop commit {full['sutCommit']}.", ""]
    for row in rows:
        key = row["id"]
        proof = attachments.get(key)
        images = "Screenshot pending."
        if proof and proof["caseId"] == row["caseId"] and proof["issueUrl"] == links[key]:
            images = (f"[Newman screenshot](../evidence/screenshots/{proof['bugScreenshot']}) · "
                      f"[Issue page with attachment](../evidence/screenshots/{proof['issueScreenshot']}) · "
                      f"[Live attachment]({proof['attachmentUrl']})")
        req = full["cases"][row["caseId"]]["requests"][0]
        out += [f"## {key} · {row['title']}", "", f"Requirement: {row['ref']}.", "",
                f"Precondition: {row['setup']}", "", f"Procedure: {row['steps']}", "",
                f"Representative request: {req['method']} {req['url']}. Case: {row['caseId']}.", "",
                f"Expected: {row['expected']}", "", f"Actual: {row['actual']}", "",
                f"Severity {row['severity']}. Priority {row['priority']}. "
                f"Case outcomes independently reproduced in per-API and full local runs and the hosted full run.", "",
                "Related cases: " + ", ".join(row["cases"]) + ".", "",
                f"[GitHub Issue]({links[key]}) · [Remediation comment]({updates[key]}) · "
                f"[Newman trace](../evidence/bugs/{key}.json) · "
                f"[Local full run row](../{local.with_suffix('.html').as_posix()}#{row['caseId']}) · " + images, ""]
    out += ["## Reaudit notes", "", "A-009, A-012 and A-013 joined BUG-A-01 after adding the populated-phone "
            "postcondition. A-014, A-015 and A-026 document clearing or omission without assuming exact semantics. "
            "C-016 and C-017 remain grouped under BUG-C-02 because FR-15 applies to the wire input. "
            "A coercion policy could change the numeric-string oracle if the course or API contract documents it.", "",
            "Read-only control discrepancies from the selected source paths are documented in Security Review. "
            "This report and its public Issues contain the dynamically verified business defects.", ""]
    if original.is_file():
        out += ["## Fixed SUT verification, with Original SUT evidence preserved", "",
                "The pinned Original still reproduced all 33 failing business cases. The five existing Issues "
                "remain evidence about that revision. The separately patched SUT was used to verify fixes only. "
                "[Fix ledger](Fixed_SUT_Fixes.md) · [Static Review](Static_Case_Review.md)", "",
                "Representative requests from the local Original execution and complete recorded JSON envelopes are below. Tokens are "
                "redacted. Request paths use the fixture order ID allocated in that run.", ""]
        for row in rows:
            req = full["cases"][row["caseId"]]["requests"][0]
            trace = f"../evidence/original-sut/full/Newman_Report.html#{row['caseId']}"
            out += [f"### {row['id']} · {row['caseId']}", "",
                    f"{req['method']} {req['url']}  ",
                    "X-Student-Id: 23120127 · Authorization: redacted  ",
                    "JSON body: " + (req.get("requestBody") or "(omitted)"), "",
                    f"HTTP {req['code']} · `{json.dumps(req['responseBody'], ensure_ascii=False)}`.", "",
                    f"Fixture: {row['setup']}", "",
                    f"Severity {row['severity']} because this defect compromises " +
                    {"A": "stored contact details", "B": "fulfillment state", "C": "catalog data integrity"}[row["api"]] +
                    f". Priority {row['priority']} because it violates {row['ref']}.", "",
                    f"[Local Original trace]({trace}) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#{row['caseId']}) · "
                    f"[GitHub Issue]({links[row['id']]})", ""]
    out += ["## Source-confirmed defects", "",
            "Six source-confirmed groups are recorded in a separate [defect register](Source_Defect_Register.md). "
            "Three concern selected API paths and three concern adjacent surfaces. Their source evidence and patch "
            "verification are separate from the five HTTP business defects and existing GitHub Issues.", ""]
    put(Path("reports/Bug_Report.md"), "\n".join(out))


def sample():
    output = (AUDIT / "raw/INT-0006.output.md").read_text(encoding="utf-8")
    result = re.search(r"\x60\x60\x60json\s*(.*?)\s*\x60\x60\x60", output, re.S)
    if not result:
        raise SystemExit("Generator demo output has no JSON fence")
    put(Path("agent-skill/examples/product-candidates.json"), result.group(1))


def reaudit():
    baseline = "5dc94921cd0cf1ba3473cf9b24c41a574dd5c1ae"
    name = "evidence/local/full/Newman_Report.json"
    old = json.loads(subprocess.check_output(["git", "show", f"{baseline}:{name}"]))["cases"]
    original_run = Path("evidence/original-sut/full/Newman_Report.json")
    new = get_json(original_run if original_run.is_file() else Path(name))["cases"]
    link = "../evidence/original-sut/full/Newman_Report.html#" if original_run.is_file() else "../evidence/local/full/Newman_Report.html#"
    original = [key for key, case in old.items() if case.get("original")]
    observed = [key for key, case in old.items() if case["status"] == "OBSERVED"]
    if len(original) != 117 or len(observed) != 47 or not set(old).issubset(new):
        raise ValueError("Baseline and remediation case IDs do not reconcile")

    def cell(value):
        return str(value).replace("|", "/").replace("\n", " ")

    def summary(case):
        codes = " / ".join(str(row["code"]) for row in case["requests"])
        return case["status"] + (f" · {codes}" if codes else "")

    def row(cells):
        return "| " + " | ".join(map(cell, cells)) + " |"

    out = [
        "# Case-by-case independent reaudit", "",
        f"Baseline commit: `{baseline}`. The 117 original cases remain attributable to INT-0002–0004. "
        "This second pass compares each original purpose and contract reference with actual HTTP and persistence handling. "
        "The audit verdict labels the case design. The execution status labels the SUT evidence.", "",
        "Contract sources: [pinned API specification](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/api_specification.md) "
        "and [functional/security requirements](https://github.com/ttbhanh/eshop-sut/blob/85af3ba875c88283615e22cb108f13e2fccaf0e9/README.md).", "",
        "## 117 originals", "",
        "| Case | Source requirement | Design verdict before → after | Runtime before → after | Independent review |",
        "|---|---|---|---|---|",
    ]
    for key in original:
        prev, now = old[key], new[key]
        out.append(row([
            f"[{key}]({link}{key})", now["basis"],
            f"{prev['audit']} → {now['audit']}", f"{summary(prev)} → {summary(now)}", now["reason"],
        ]))
    out.extend(["", "## All 47 formerly OBSERVED cases", "",
                "The former OBSERVE branch accepted all status codes and exempted the row from persisted business checks. "
                "The table lists the actual new checks. The exact response and ambiguous input policy remain observational.", "",
                "| Case | Source requirement | Runtime before → after | Remediated assertion evidence |",
                "|---|---|---|---|"])
    for key in observed:
        prev, now = old[key], new[key]
        req = now["requests"][0]
        evidence = "; ".join(req.get("businessChecks", []))
        if req.get("allOrdersUnchanged"):
            evidence += "; all seeded order projections unchanged"
        if now["faults"]:
            evidence += "; " + "; ".join(now["faults"])
        out.append(row([f"[{key}]({link}{key})", now["basis"],
                        f"{summary(prev)} → {summary(now)}", evidence]))
    if original_run.is_file():
        out += ["", "## Additional AI-generated HTTP cases before suite freeze", "",
                "| Case | Requirement | Result on original | Independent review |", "|---|---|---|---|"]
        for key in ("B-039", "B-040"):
            item = new[key]
            out.append(row([f"[{key}]({link}{key})", item["basis"], summary(item), item["reason"]]))
        out += ["", "The B pool now contains 35 AI-generated HTTP cases and five original STATIC reviews. "
                "Two new cases came from INT-0011, followed by independent review and real execution."]
    put(Path("reports/Case_Reaudit.md"), "\n".join(out))


if __name__ == "__main__":
    audit()
    bugs()
    sample()
    reaudit()
