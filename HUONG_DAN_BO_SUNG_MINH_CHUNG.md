# Hướng dẫn kiểm tra minh chứng và chốt hồ sơ HW06

Đã kiểm tra 13 ảnh giao diện bắt buộc do sinh viên cung cấp và ba ảnh CI bổ sung. Năm ảnh gốc trên Issues #1–#5 khớp ảnh trong ZIP. Xem [danh mục đã xác minh](evidence/screenshots/README.md). Mục 1–3 dùng nếu cần chụp lại. Các việc còn thiếu nằm ở mục 4–5. Gói hiện tại có trạng thái `NOT_READY_FOR_SUBMISSION`.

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

## 2. Hai full-suite GitHub Actions runs trên Fixed SUT

1. Mở [Fixed full passing](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609314502). Chụp workflow **EShop fixed SUT full contract suite**, branch **sut-fixed-ci**, trạng thái **Success** và commit `63fbe13`. Mở job **fixed-contract**, bước **Execute full fixed-SUT contract suite**, để thấy **92 pass, 0 fail, 36 observed**. Lưu `evidence/screenshots/actions-passing.png`.
2. Mở [Fixed full regression](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609624336). Chụp tên workflow, trạng thái **Failure**, commit `1e5858b` và bước test có **91 pass, 1 fail, 36 observed**, với **A-101** là ca fail duy nhất. Lưu `evidence/screenshots/actions-failing.png`.
3. Nếu cần thêm ảnh khôi phục, chụp [Fixed full restored](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609759902) ở commit `15ca388`, lưu `actions-fixed-restored.png`. Nếu cần ảnh tái hiện lỗi, chụp [Original full](https://github.com/duongtronghoa/hw06-api-testing/actions/runs/47609311711) và đặt tên `actions-original-full.png`. Original có 33 fail thật, không dùng ảnh đó làm minh chứng một regression cố ý.

## 3. Ảnh cho năm GitHub Issues

1. Mở [Newman report HTML của Original SUT](evidence/original-sut/full/Newman_Report.html) cục bộ. Dùng Ctrl+F tìm ID. Chụp expected, HTTP actual và phần Before/After liên quan. Nếu dữ liệu dài, ưu tiên để thấy ID, status và dòng xác nhận row đã được tạo.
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
4. Hỏi giảng viên có chấp nhận cách giữ Original để báo lỗi và dùng Fixed SUT riêng cho hai minh chứng CI full-scope hay không. Gửi hai liên kết full passing/failing và giải thích 36 ca OBSERVED vẫn được chạy và đều đạt bất biến nghiệp vụ. Nếu có chấp nhận chính thức, lưu nguồn được phép chia sẻ thành `ai-audit/local/Instructor_Fixed_SUT_CI_Permission.pdf`.

## 5. Làm mới tài liệu và ZIP

- Tạo `ai-audit/local/readiness-review.json` sau khi chính bạn kiểm tra hồ sơ. Ghi `reviewedBy` là `Dương Trọng Hòa (23120127)`. Trong object `course`, ghi `lectureReview` với tên tài liệu và ghi chú thật, `groupSelectionUnique` sau khi xác nhận, `diagramHash` là SHA-256 chữ thường của `agent-skill/Generator_Diagram.md`, và `diagramAuthor` là `student` hoặc `course-exception` theo thực tế. Chỉ đặt `finalReview: true` sau khi bạn đọc bản cuối.
- Với Human Review và Extend, ghi `course.studentReviewedCases: true` và `course.studentOwnedExtensions: true` sau khi bạn thực sự rà soát và tự bổ sung ít nhất 5 ca mỗi API. Nếu có quy định cho phép AI thực hiện cả hai phần này, lưu nguồn ở `ai-audit/local/Instructor_AI_Permission.pdf` và ghi `course.aiReviewAndExtendApproved: true` theo phạm vi xác nhận.
- Gói đối chiếu ảnh hiện tại với [hash đã rà](evidence/screenshots/review.json). Nếu thay ảnh, tự kiểm tra nội dung ảnh mới và điền object `screenshots` trong `ai-audit/local/readiness-review.json` với tên file và SHA-256 chữ thường. Lấy hash bằng `Get-FileHash -Algorithm SHA256 .\evidence\screenshots\*.png`. Khi thay ảnh đính kèm Issue, cập nhật ảnh trên GitHub và đối chiếu lại ảnh trang Issue.
- Khi có chấp nhận chính thức cho Fixed SUT, ghi `course.fixedSutCiApproved: true` và `course.fixedSutCiApprovalSha256` bằng SHA-256 chữ thường của đúng file PDF nêu trên. Quyết định của sinh viên chọn phương án này chưa phải xác nhận của giảng viên.
- Chạy các lệnh sau trong bản checkout Git. Nếu đang ở thư mục giải nén không có `.git`, clone [repo công khai](https://github.com/duongtronghoa/hw06-api-testing), rồi chép ảnh, các bản Markdown đã cập nhật và `ai-audit/local/` từ thư mục bài làm sang bản clone. Gói cập nhật sẽ nằm trong `output/`.

   ```powershell
   python -m pip install reportlab markdown
   python scripts/render-reports.py
   git add reports FINAL_STATUS.md REQUIREMENTS_MATRIX.md CHECKLIST.md evidence/screenshots
   git commit -m "Attach actual Postman, CI and issue screenshots"
   git push
   python scripts/package.py --grade 76
   ```

- Nếu thay đổi điểm tự chấm, đồng bộ bảng README và tham số `--grade`. Mở ZIP kiểm tra `SUBMISSION_STATUS.md`. Suite đầy đủ vẫn đỏ khi chạy trên SUT gốc do năm lỗi nghiệp vụ. Cần xác nhận với lớp nếu điều kiện chấm yêu cầu workflow chạy xanh trọn bộ trên một phiên bản SUT đã sửa. Kiểm tra deadline Moodle trước khi nộp.
