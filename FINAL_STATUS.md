# Trạng thái HW06 sau triển khai Fixed SUT

**NOT_READY_FOR_SUBMISSION** · Dương Trọng Hòa · 23120127 · 06-12-2026 · UTC+07:00
Điểm tự chấm tạm thời **78/100**. Kết quả đánh giá môn học vẫn lấy từ Original SUT.

| Phiên bản | HTTP | PASS | FAIL | OBSERVED | STATIC | Hosted evidence |
|---|---:|---:|---:|---:|---:|---|
| Original · `85af3ba` | 128 | 62 | 33 | 33 | 14 | [Full original](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609311711) |
| Fixed passing · `a70ced2` | 128 | 92 | 0 | 36 | 14 | [Full passing](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) |
| Fixed regression · `2fe2088` | 128 | 91 | 1 | 36 | 14 | [Đúng một fail ở A-101](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) |
| Fixed restored · `9f508d4` | 128 | 92 | 0 | 36 | 14 | [Full restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) |

Cùng 142 thiết kế, gồm 119 ca AI sinh và 23 extension, trên mọi phiên bản. Hai ca B mới là B-039 và B-040, xác nhận lịch sử đơn qua HTTP trước/sau, đưa số ca B HTTP do AI sinh lên 35. 136 request Newman và bốn request thiết lập có MSSV. Giữ nguyên 33 ca fail đã xác nhận trên Original và toàn bộ evidence cũ. Fixed pass nghĩa là không có business assertion fail; vẫn ghi đúng 36 OBSERVED, không tính là 36 PASS.

### Sửa lỗi và xác nhận

- BUG-A-01 kiểm tra phone có giá trị trước khi ghi. BUG-B-01 chặn chủ đơn hủy đơn shipping. BUG-C-01/C-02/C-03 kiểm tra tên, giá và danh mục trước khi tạo sản phẩm.
- Rà nguồn và sửa các kiểm soát trong phạm vi đã xác minh: profile writable fields, JWT/admin khi tạo sản phẩm, lỗi DB/terminal-state ở luồng đơn hàng và hai điểm hiển thị HTML. Đây là chứng cứ mã nguồn, tách riêng khỏi năm lỗi HTTP. [Danh sách bản vá](reports/Fixed_SUT_Fixes.md) · [14 mục rà nguồn](reports/Static_Case_Review.md)
- Regression cố ý chỉ đổi hành vi của A-101 trong lượt cuối. GitHub trả job đỏ và upload đủ Newman artifacts; commit sau khôi phục. [Báo cáo CI/CD](reports/CICD_Report.md)

### Các mục cần sinh viên xác nhận

- **Giảng viên chưa xác nhận** cách dùng Fixed SUT để đáp ứng yêu cầu minh chứng CI. Package xác minh kỹ thuật cả ba lượt riêng nhưng giữ gate course acceptance ở trạng thái chờ.
- Chụp Postman Console, hai lượt full CI và ảnh cho năm Issues. Thực hiện theo [hướng dẫn](HUONG_DAN_BO_SUNG_MINH_CHUNG.md).
- Xác nhận quy định Human Review/Extend/sơ đồ tự vẽ, tài liệu lớp, lựa chọn API không trùng nhóm, hạn Moodle và review cuối. Chưa nộp Moodle.

[Báo cáo remediation](REMEDIATION_REPORT.md) · [Repo công khai](https://github.com/duongtronghoa/hw06-api-testing)
