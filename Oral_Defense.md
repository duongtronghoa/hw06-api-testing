# Ôn vấn đáp HW06 sau remediation

1. **Ba pool và ba API?** A kiểm tra miền phone của FR-04. B tách được năm trạng thái FR-10. C có miền tên, giá và danh mục FR-15.
2. **Vì sao A-009, A-012, A-013 fail?** Cơ chế normalize request chưa được nêu, nhưng phone có giá trị sau khi lưu phải phù hợp FR-04. Kết quả vẫn là chuỗi có khoảng trắng hoặc chuỗi biểu diễn object.
3. **Vì sao A-014/A-015/A-026 vẫn quan sát?** Đề chưa chốt clear, omit và partial PUT. Khi accepted, các field còn lại và identity vẫn được kiểm tra. Nếu phone sau lưu có giá trị, runner kiểm tra form.
4. **Vì sao B-003 fail?** FR-10 cấm chủ đơn thường hủy khi shipping. HTTP 200 và SQLite xác nhận shipping chuyển canceled.
5. **Snapshot B-015 và B-016?** Sau khi tạo toàn bộ fixture, kiểm tra ID không khớp dòng nào. So sánh projection của tất cả đơn trước và sau request. Kiểm tra này không suy ra grammar ID.
6. **Ownership thử thế nào?** A-107/B-107 dùng session hợp lệ thứ hai trên chính bản ghi của họ. Runner so sánh một bản ghi của chủ khác. A-036/C-039/C-040 được rà nguồn phòng thủ.
7. **C-016/C-017 false positive không?** FR-15 đặt kiểu số dương ở ràng buộc đầu vào. Wire JSON string/boolean khác số, kể cả khi SQLite đã chuyển thành số. Cần có quy định normalize nếu chấp nhận numeric string.
8. **Tách business schema ra sao?** B-030–033 và C-037 kiểm tra outcome/dữ liệu thật. Shape chính xác chỉ là compatibility, C-037 còn kiểm tra ID trả về có trùng row mới.
9. **Ghi nhận header và outcome?** 128 ca HTTP, 136 request Newman và bốn setup, mỗi request có student ID. Native CLI có 30 HTTP assertion failures, wrapper có 33 ca fail do ba persistence failures bổ sung.
10. **AI và CI có gì kiểm chứng được?** Mười lượt trước cộng hai lượt mới, bốn ma trận, năm issue thật. Fixed CI full có 0 fail, rồi chỉ A-101 fail và lượt khôi phục 0 fail. Original vẫn có 33 fail; phương án Fixed chờ môn chấp nhận.
11. **Skill chạy được phần nào?** Packet từ spec, Codex sinh năm design candidates và Python kiểm schema/lặp. Test executor là runner Newman riêng. [Báo cáo](reports/Main_Report.md) · [Audit](ai-audit/AI_Audit_Report.md)
