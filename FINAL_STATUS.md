# Trạng thái cuối của gói HW06

**NOT_READY_FOR_SUBMISSION** · Dương Trọng Hòa · 23120127 · 07-12-2026 · UTC+07:00
Điểm tự chấm tạm thời **76/100** (A 23, B 24, C 23, Agent Skill 6). Phần Agent Skill ghi nhận giả mã, prototype và demo, với tiêu chí sơ đồ tự vẽ còn chờ. Tên ZIP là `23120127_HW06_AI_API_076.zip`.

| Phiên bản | HTTP | PASS | FAIL | OBSERVED | STATIC | Hosted evidence |
|---|---:|---:|---:|---:|---:|---|
| Original · `85af3ba` | 128 | 62 | 33 | 33 | 14 | [Full original](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609311711) |
| Fixed passing · `a70ced2` | 128 | 92 | 0 | 36 | 14 | [Full passing](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) |
| Fixed regression · `2fe2088` | 128 | 91 | 1 | 36 | 14 | [Đúng một fail ở A-101](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) |
| Fixed restored · `9f508d4` | 128 | 92 | 0 | 36 | 14 | [Full restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) |

Cùng 142 thiết kế, gồm 119 ca AI sinh và 23 extension, trên mọi phiên bản. Hai ca B mới là B-039 và B-040, xác nhận lịch sử đơn qua HTTP trước/sau, đưa số ca B HTTP do AI sinh lên 35. 136 request Newman và bốn request thiết lập có MSSV. Giữ nguyên 33 ca fail đã xác nhận trên Original và toàn bộ evidence cũ. Fixed pass nghĩa là không có business assertion fail; vẫn ghi đúng 36 OBSERVED, không tính là 36 PASS.

Lượt Original local (04:37:44.982 UTC, Node.js v25.9.0) và hosted 47609311711 (04:40:10.864 UTC, Node.js v24.22.3) được lưu riêng. Đã tải artifact thật từ Actions và xác minh hai lượt khớp manifest, trạng thái từng case, 33 ID fail, số request và số assertion. [Nguồn và đối chiếu](evidence/original-sut/hosted-47609311711/README.md)

### Sửa lỗi và xác nhận

- BUG-A-01 kiểm tra phone có giá trị trước khi ghi. BUG-B-01 chặn chủ đơn hủy đơn shipping. BUG-C-01/C-02/C-03 kiểm tra tên, giá và danh mục trước khi tạo sản phẩm.
- Sáu nhóm SRC có báo cáo riêng. Ba nhóm thuộc API đã chọn và ba nhóm thuộc bề mặt liên quan. Kết luận về protected fields, từ chối trên C, admin endpoint lân cận, kết xuất UI và lỗi DB dựa trên đọc mã, với giới hạn test ghi rõ. [Sổ lỗi phát hiện từ mã nguồn](reports/Source_Defect_Register.md)
- Regression cố ý chỉ đổi hành vi của A-101 trong lượt cuối. GitHub trả job đỏ và upload đủ Newman artifacts; commit sau khôi phục. [Báo cáo CI/CD](reports/CICD_Report.md)
- **Đã xác minh 13 ảnh bắt buộc và ba ảnh CI bổ sung.** Postman Console có MSSV và HTTP 401 của A-034. Hai lượt Fixed cho thấy 0 fail và đúng 1 fail ở A-101. Năm ảnh Newman đã đính kèm trên Issues #1–#5 và trùng SHA-256 với ảnh trong ZIP. [Danh mục ảnh](evidence/screenshots/README.md)

### Các yêu cầu còn thiếu

- Xin xác nhận phương án dùng Fixed SUT riêng cho cặp CI passing/failing. Đây là phương án do sinh viên chọn. Cả ba lượt Fixed đã được kiểm tra kỹ thuật.
- Xác nhận việc đọc bài giảng API Testing và đối chiếu tổ hợp ba API với nhóm. Thực hiện Human Review và tự bổ sung ca theo đề, hoặc kèm quy định môn cho phép AI thay các phần đó. Sơ đồ cần bản do sinh viên tự thiết kế hoặc ngoại lệ ghi rõ điều kiện này.
- Tự đọc bản cuối, ghi xác nhận và kiểm tra hạn nộp Moodle. [Hướng dẫn chốt hồ sơ](HUONG_DAN_BO_SUNG_MINH_CHUNG.md)

Sinh viên xác nhận không có lịch sử AI bên ngoài Codex cần bổ sung. Đã giữ nguyên 12 lượt tương tác và thêm timeline theo mốc thật. [AI Audit](ai-audit/AI_Audit_Report.md)

[Checklist theo đề](CHECKLIST.md) · [Báo cáo remediation](REMEDIATION_REPORT.md) · [Repo công khai](https://github.com/duongtronghoa/hw06-api-testing)
