# Trạng thái HW06 sau independent remediation

**NOT_READY_FOR_SUBMISSION** · 06-12-2026 · Asia/Saigon
**Dương Trọng Hòa · 23120127** · Điểm tự chấm tạm thời **78/100**.

## Đã xác minh

- Đã đọc đủ tám trang đề gốc và toàn bộ checklist độc lập trong workspace. Giữ lịch sử Git và sáu interaction gốc. Bổ sung bốn lượt thật INT-0007–0010 với prompt, output, thời gian và kiểm duyệt riêng.
- Review độc lập 117 ca gốc và toàn bộ 47 ca từng OBSERVED. Kết quả review thiết kế là 102 VALID, 15 INCOMPLETE đã sửa và 0 INVALID. Giữ 15 extension gốc và bổ sung tám ca, gồm bốn ca HTTP và bốn review mã nguồn. [Bảng audit](reports/Case_Reaudit.md) · [Nguyên nhân extension](reports/Extension_Causes.md)
- 30 ca fail cũ vẫn fail. Ba ca mới A-009, A-012, A-013 cùng củng cố BUG-A-01. A-106/B-106 từ chối credential không hợp lệ, A-107/B-107 xác nhận cập nhật hợp lệ chỉ tác động bản ghi fixture của chủ sở hữu. A-036/C-039/C-040 là điểm thiếu kiểm soát xác minh trên source. [SEC Coverage](reports/Security_Review.md)
- Đã kiểm tra 130 request Newman và bốn request thiết lập đều có mã sinh viên. Xác minh Postman collection import được bằng SDK. Lưu log native Newman và các báo cáo do runner xuất. [Full result](evidence/local/full/Newman_Report.json)

| API | Gốc | Bổ sung | HTTP | Pass | Fail | Quan sát | Rà nguồn | Lỗi nghiệp vụ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 9 | 43 | 14 | 13 | 16 | 4 | 1 |
| B | 38 | 8 | 40 | 32 | 1 | 7 | 6 | 1 |
| C | 41 | 6 | 43 | 14 | 19 | 10 | 4 | 3 |
| Tổng | 117 | 23 | 126 | 60 | 33 | 33 | 14 | 5 |

## Còn thiếu

- 13 ảnh theo quy trình đối chiếu Postman Console, hai run và năm issue. Các thao tác GUI được chuyển vào hướng dẫn sinh viên. [Hướng dẫn bổ sung ảnh](HUONG_DAN_BO_SUNG_MINH_CHUNG.md)
- Full suite trên SUT gốc vẫn đỏ do lỗi thật. Smoke xanh và smoke có một ca fail là minh chứng đúng phạm vi. Cần phiên bản SUT được môn duyệt hoặc xác nhận chấp nhận cách minh chứng thay thế. [Full CI](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606810007)
- Chưa có slide API Testing, AI Templates, danh sách nhóm, deadline Moodle hoặc văn bản xác nhận rõ điều kiện self-drawn diagram. Đề đã đọc đủ. Giữ nguyên ghi nhận tác giả AI và đề nghị người nộp xác minh các mục lớp học trong hướng dẫn.
- Các điểm thiếu kiểm soát đã biết được kiểm tra phòng thủ ở source. Suite giữ phạm vi thực thi thông thường bằng fixture cô lập. Không có transcript bên ngoài được cung cấp để kiểm toán.

Nguồn cập nhật và commit theo từng finding nằm trong [Remediation Report](REMEDIATION_REPORT.md). Chưa thực hiện nộp Moodle.
