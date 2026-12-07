# HW06 · Kiểm thử API EShop bằng AI

Dương Trọng Hòa · 23120127
[Kho mã công khai](https://github.com/duongtronghoa/hw06-api-testing) · [Báo cáo chính](reports/Main_Report.md) · [Báo cáo CI/CD](reports/CICD_Report.md)

| Nhóm | Yêu cầu | Endpoint |
|---|---|---|
| A | FR-04 · Cập nhật hồ sơ | `PUT /api/users/me` |
| B | FR-10 · Hủy đơn hàng | `PUT /api/orders/:id/cancel` |
| C | FR-15 · Tạo sản phẩm | `POST /api/products` |

## Chạy từ gói ZIP

Dùng Git và Node.js 24 trở lên. Nếu đã có `.sut` ở đúng commit bên dưới và không có thay đổi trong tệp được Git theo dõi, bỏ qua hai lệnh Git đầu tiên. Bộ kiểm thử tạo cơ sở dữ liệu riêng và cần cổng loopback 3000 trong khi chạy.

```powershell
git clone https://github.com/ttbhanh/eshop-sut.git .sut
git -C .sut checkout 85af3ba875c88283615e22cb108f13e2fccaf0e9
npm ci --prefix .sut/backend
npm ci
npm test
```

Bộ kiểm thử trả mã thoát `1` trên Original SUT do các lỗi đã xác minh. Có thể nhập collection vào Postman để gửi từng yêu cầu. Khi chạy toàn bộ bộ kiểm thử, script Newman chuẩn bị dữ liệu cho từng ca.

Dùng các lệnh sau để chạy bản Fixed SUT ở chế độ `passing`.

```powershell
node scripts/materialize-fixed-sut.mjs passing
npm ci --prefix .sut-fixed/backend
node scripts/run-newman.mjs full --fixed passing
```

Để chạy chế độ `failing` hoặc `restored`, dùng tên chế độ đó trong cả lệnh dựng SUT và lệnh chạy Newman. Script dựng bản sửa riêng trong `.sut-fixed` và kiểm tra đúng Git SHA. Báo cáo và manifest mới được ghi vào `output/execution/`. Minh chứng nộp nằm trong `evidence/`.

Script chạy kiểm thử đọc trực tiếp các ca JSON đã biên dịch trong `cases/`. Để biên dịch lại từ dữ liệu thiết kế, clone kho mã đầy đủ rồi chạy `node scripts/compile-cases.mjs` trong bản clone. [Kho mã đầy đủ](https://github.com/duongtronghoa/hw06-api-testing)

## Tổng hợp kiểm thử · Original SUT

| Nhóm | Ca do AI sinh | Ca bổ sung | Ca chạy HTTP | Đạt | Thất bại | Quan sát | Rà mã | Lỗi |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 38 | 9 | 43 | 14 | 13 | 16 | 4 | 1 |
| B | 40 | 8 | 42 | 34 | 1 | 7 | 6 | 1 |
| C | 41 | 6 | 43 | 14 | 19 | 10 | 4 | 3 |
| Tổng cộng | 119 | 23 | 128 | 62 | 33 | 33 | 14 | 5 |

Original SUT có 33 ca thất bại đã xác minh. B-039 và B-040 đọc lịch sử đơn bằng tài khoản chủ đơn trong dữ liệu kiểm thử, đưa số ca HTTP do AI sinh của nhóm B lên 35. Mỗi lượt Original chạy cục bộ hoặc trên GitHub Actions đều ghi 136 yêu cầu Newman và 4 yêu cầu thiết lập, tất cả mang header mã số sinh viên. [Kết quả Original cục bộ](evidence/original-sut/full/Newman_Report.html) · [Artifact Original trên GitHub Actions và bảng đối chiếu](evidence/original-sut/hosted-47609311711/README.md) · [Excel ca kiểm thử](reports/HW06_Test_Cases.xlsx)

Đã tái hiện qua HTTP năm lỗi nghiệp vụ. Sáu nhóm phát hiện từ mã nguồn được ghi riêng, kèm bằng chứng và phạm vi kiểm thử. [Báo cáo lỗi](reports/Bug_Report.md) · [Phát hiện từ mã nguồn](reports/Source_Defect_Register.md)

## CI/CD cho Fixed SUT

Nhánh riêng của sinh viên dùng Fixed SUT để minh họa kiểm thử hồi quy. Cả bốn lượt dùng cùng phạm vi kiểm thử và cùng manifest. Các ca quan sát vẫn được ghi riêng. [Lượt passing, 92 đạt / 0 thất bại / 36 quan sát](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502) · [Lượt failing, chỉ A-101 thất bại](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336) · [Lượt restored, khôi phục về 0 thất bại](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) · [Các bản sửa và bằng chứng kiểm chứng](reports/Fixed_SUT_Fixes.md)

## Điểm tự chấm tạm thời

| Tiêu chí | Tối đa | Tự chấm | Căn cứ và mục còn thiếu |
|---|---:|---:|---|
| API A | 30 | 23 | Đã thiết kế và chạy kiểm thử, có ảnh Postman Console và một Issue đã xác minh. Phát hiện về thuộc tính được bảo vệ có bằng chứng mã nguồn riêng. |
| API B | 30 | 24 | Có 35 ca HTTP do AI sinh, kiểm tra quy tắc chuyển trạng thái, đọc lịch sử đơn và đối chiếu dữ liệu độc lập. Một Issue có ảnh đính kèm đã xác minh. |
| API C | 30 | 23 | Đã kiểm tra miền dữ liệu và xác minh ảnh đính kèm của ba lỗi nghiệp vụ. Các phát hiện về xác thực và vai trò dựa trên mã nguồn. |
| Agent Skill | 10 | 6 | Đã kiểm tra giả mã, nguyên mẫu thiết kế và phần minh họa sinh 5 ca. Còn thiếu xác nhận cho tiêu chí sơ đồ tự vẽ. |
| **Tổng cộng** | **100** | **76** | Điểm tạm dùng trong tên ZIP. Điểm của ba API dựa trên minh chứng đã xác minh. Điểm Agent Skill đã tính đến phần sơ đồ còn thiếu. |

<a id="submission-status" name="submission-status"></a>

## Trạng thái nộp bài

**`NOT_READY_FOR_SUBMISSION`.** Đã xác minh ảnh Postman, GitHub Actions và GitHub Issues. Còn chờ bản ghi ChatGPT ngoài Codex, xác nhận của môn, các phần sinh viên phải tự thực hiện và lượt rà soát cuối của sinh viên. [Ảnh minh chứng](evidence/screenshots/README.md) · [Báo cáo kiểm toán AI](ai-audit/AI_Audit_Report.md) · [Bằng chứng mã nguồn và cách báo cáo lỗi](reports/Source_Defect_Register.md)
