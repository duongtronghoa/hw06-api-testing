# Ôn vấn đáp HW06

1. **Vì sao ba API này?** Chúng lần lượt thuộc Pool A, B và C. A cho phép kiểm thử biên số điện thoại. B có state machine thật. C có ràng buộc tên, giá và tham chiếu danh mục.
2. **Partition và boundary khác nhau thế nào?** Partition gom cùng lớp xử lý. Boundary chọn giá trị ngay trước, tại và ngay sau biên. So sánh A-001 đến A-004 và C-001 đến C-003.
3. **Vì sao B-003 fail?** FR-10 cấm user thường hủy đơn đang shipping. Fixture là đơn của chính tài khoản thử nghiệm. HTTP trả 200, và trạng thái thực tế đổi thành canceled.
4. **Ca AI nào cần sửa?** B-011 ban đầu nói xác minh owner history qua HTTP. Runner đối chiếu SQLite nên chỉ chứng minh record vẫn tồn tại. B-012 cần khởi tạo một đơn đối chứng riêng.
5. **Ca bổ sung nào hữu ích?** A-104 đối chiếu hồ sơ thứ hai khi cập nhật hợp lệ. B-102 kiểm tra cả đơn delivered bị từ chối và một đơn pending đối chứng. C-104 kiểm tra danh mục còn nguyên khi reject tham chiếu không tồn tại.
6. **Schema oracle ở đâu?** Đặc tả không nêu schema response chính xác. Tập test kiểm tra sáu schema mẫu theo baseline và ghi OBSERVED. Lỗi nghiệp vụ dựa vào quy tắc FR và dữ liệu SQLite.
7. **Chứng minh header thế nào?** Pre-request gắn X-Student-Id và log. Report có 126 request Newman và ba setup request. Ảnh Postman Console là minh chứng giao diện riêng.
8. **Full CI và demo khác nhau thế nào?** Full có 30 ca fail do năm lỗi nghiệp vụ. Demo dùng ba ca ổn định. Commit đỏ đặt riêng assertion 418 có chủ đích ở A-002. Commit sau phục hồi.
9. **Agent Skill làm gì?** Tách endpoint và yêu cầu thành packet, dùng Codex để sinh ca, rồi Python kiểm JSON và trùng lặp. Mẫu C gồm năm ca, nguồn prompt/output ở INT-0006.
10. **Công việc được ghi tác giả ra sao?** Hai agent thực tương tác sáu lượt. Agent chính duyệt độc lập và giải trình sai sót. Xem AI Audit và quyết định về quy định AI trong báo cáo.
