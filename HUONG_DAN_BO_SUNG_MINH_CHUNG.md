# Hướng dẫn bổ sung ảnh minh chứng HW06

Newman và GitHub Actions đã có log thật. Đề vẫn yêu cầu ảnh từ giao diện. Hoàn thành ba phần ảnh dưới đây trước khi đóng gói lại. Gói hiện tại có trạng thái `NOT_READY_FOR_SUBMISSION`.

## 1. Postman Console có MSSV

1. Mở PowerShell trong thư mục HW06. Nếu vừa giải nén trên máy mới, chuẩn bị backend theo phần **Run locally** trong README. Chạy lệnh dưới đây và giữ cửa sổ mở.

   ```powershell
   node scripts/serve-local.mjs
   ```

2. Chờ backend báo cổng `3000`. Nếu cổng bận, dừng đúng backend thử nghiệm đang chạy hoặc chờ Newman chạy xong.
3. Mở Postman Desktop. Bấm **Import** trong workspace phù hợp. Chọn `postman/HW06.postman_collection.json`.
   Collection có thể import để gửi ca lẻ. Chạy toàn bộ qua `npm test` vì Newman wrapper mới tạo tài khoản, trạng thái DB và order ID riêng cho từng ca B. Không bấm Run cả collection theo biến ID mặc định rồi dùng kết quả đó thay cho full suite.
4. Mở collection **HW06 EShop API testing**, thư mục **A**, rồi chọn **A-034 | Missing Authorization header**. Request PUT dùng biến collection `baseUrl=http://127.0.0.1:3000`. Ca này không cần đăng nhập EShop.
5. Mở **Console** ở thanh dưới trước khi bấm **Send**. Kiểm tra response `401` và dòng `X-Student-Id: 23120127`. Nếu cần, mở rộng dòng request và xem **Request Headers**.
6. Dùng Snipping Tool chụp vùng có cả dòng console và request `PUT http://127.0.0.1:3000/api/users/me`. Lưu thành `evidence/screenshots/postman-console.png`. Chọn khung để URL và MSSV đọc được và tránh lộ dữ liệu workspace khác.
7. Bấm Ctrl+C trong PowerShell để dừng backend thử nghiệm.

## 2. Hai GitHub Actions runs

1. Mở [run pass](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603594223). Chụp tên workflow **EShop Newman smoke**, trạng thái **Success** và commit `b319cd8`. Nếu cần số ca, mở job **test**, bước **Execute Newman and verify persisted state**. Log có 3 pass, 0 fail.
2. Mở [run fail](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47603623220). Chụp tên workflow, trạng thái **Failure**, commit `7971090` và bước Newman nếu vừa khung. Log có 2 pass, 1 fail ở A-002.
3. Lưu lần lượt thành `evidence/screenshots/actions-passing.png` và `evidence/screenshots/actions-failing.png`. Hai run là smoke. [Run full sau remediation](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47606810007) ghi 33 ca fail. Nếu chụp thêm run này để giải thích blocker, đặt tên `actions-full-remediation.png` để tránh nhầm phạm vi.

## 3. Ảnh cho năm GitHub Issues

1. Mở [Newman report HTML](evidence/local/full/Newman_Report.html) cục bộ. Dùng Ctrl+F tìm ID. Chụp expected, HTTP actual và phần Before/After liên quan. Nếu dữ liệu dài, ưu tiên để thấy ID, status và dòng xác nhận row đã được tạo.
2. Mở issue tương ứng. Dán/kéo ảnh vào mô tả issue hoặc viết comment mới và bấm **Save** hoặc **Comment**.
3. Sau khi ảnh hiển thị, chụp vùng có số hoặc tiêu đề issue cùng tệp đính kèm. Lưu cả hai ảnh trong `evidence/screenshots/`.

| Bug | Ca | Issue | Ảnh Newman | Ảnh issue sau khi đính kèm |
|---|---|---|---|---|
| BUG-A-01 | A-001 | [#1](https://github.com/duongtronghoa/hw06-api-testing/issues/1) | `bug-a-01.png` | `issue-1.png` |
| BUG-B-01 | B-003 | [#2](https://github.com/duongtronghoa/hw06-api-testing/issues/2) | `bug-b-01.png` | `issue-2.png` |
| BUG-C-01 | C-003 | [#3](https://github.com/duongtronghoa/hw06-api-testing/issues/3) | `bug-c-01.png` | `issue-3.png` |
| BUG-C-02 | C-011 | [#4](https://github.com/duongtronghoa/hw06-api-testing/issues/4) | `bug-c-02.png` | `issue-4.png` |
| BUG-C-03 | C-022 | [#5](https://github.com/duongtronghoa/hw06-api-testing/issues/5) | `bug-c-03.png` | `issue-5.png` |

## 4. Kiểm tra điều kiện môn học

1. Mở đúng học phần và mục HW06 trên Moodle. Đối chiếu hạn nộp, định dạng ZIP, slide API Testing và AI Templates. Ghi rõ tên tài liệu và nội dung thực sự đã đọc.
2. So với danh sách của nhóm để xác nhận tổ hợp API không trùng. Lưu ghi chú có nguồn đối chiếu.
3. Đề gốc yêu cầu Human Review, Extend và sơ đồ tự vẽ. Nếu có thông báo chính thức cho phép AI thay thế các phần này, lưu bản được phép đính kèm thành `ai-audit/local/Instructor_AI_Permission.pdf`. Nếu đề vẫn áp dụng yêu cầu tự vẽ, tự thiết kế và thay sơ đồ bằng bản do bạn thực hiện.
4. Kiểm tra mục CI với lớp. Full suite hiện vẫn đỏ trên SUT gốc. Hỏi giảng viên về SUT đã sửa được phép dùng hoặc cách nộp chứng cứ thay thế. Giữ nguyên business oracle khi thực thi lại.

## 5. Làm mới tài liệu và ZIP

- Kiểm tra 13 ảnh chụp thật theo danh sách, bảo đảm chữ đọc được và không có token.
- Cập nhật các mục ảnh còn chờ trong `FINAL_STATUS.md`, `REQUIREMENTS_MATRIX.md`, `CHECKLIST.md` và các báo cáo trong `reports/`. Giữ ghi chú về kết quả suite đầy đủ.
- Khi đã tự mở từng ảnh để kiểm tra đúng nội dung, lấy SHA-256 bằng `Get-FileHash -Algorithm SHA256 .\evidence\screenshots\*.png` và tạo `ai-audit/local/readiness-review.json`. Ghi `reviewedBy` là `Dương Trọng Hòa (23120127)`, `screenshots` là object ánh xạ từng tên file sang SHA-256 chữ thường. Trong object `course`, ghi `lectureReview` với tên tài liệu và ghi chú thật, `groupSelectionUnique` sau khi xác nhận, `diagramHash` là SHA-256 chữ thường của `agent-skill/Generator_Diagram.md`, và `diagramAuthor` là `student` hoặc `course-exception` theo thực tế. Chỉ đặt `finalReview: true` sau khi bạn đọc bản cuối. Gate CI đọc bằng chứng hosted riêng và vẫn chặn nếu thiếu full passing.
- Chạy các lệnh sau trong bản checkout Git. Nếu đang ở thư mục giải nén không có `.git`, clone [repo công khai](https://github.com/duongtronghoa/hw06-api-testing), rồi chép ảnh, các bản Markdown đã cập nhật và `ai-audit/local/` từ thư mục bài làm sang bản clone. Gói cập nhật sẽ nằm trong `output/`.

   ```powershell
   python -m pip install reportlab markdown
   python scripts/render-reports.py
   git add reports FINAL_STATUS.md REQUIREMENTS_MATRIX.md CHECKLIST.md evidence/screenshots
   git commit -m "Attach actual Postman, CI and issue screenshots"
   git push
   python scripts/package.py --grade 78
   ```

- Nếu thay đổi điểm tự chấm, đồng bộ bảng README và tham số `--grade`. Mở ZIP kiểm tra `SUBMISSION_STATUS.md`. Suite đầy đủ vẫn đỏ khi chạy trên SUT gốc do năm lỗi nghiệp vụ. Cần xác nhận với lớp nếu điều kiện chấm yêu cầu workflow chạy xanh trọn bộ trên một phiên bản SUT đã sửa. Kiểm tra deadline Moodle trước khi nộp.
