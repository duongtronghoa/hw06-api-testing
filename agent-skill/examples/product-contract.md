# Evidence packet for POST /api/products

### 3.3 Thêm / Sửa / Xóa Sản phẩm (Dành cho Admin)
- **Thêm sản phẩm:** `POST /api/products`
- **Cập nhật:** `PUT /api/products/:id`
- **Xóa:** `DELETE /api/products/:id`
- **Body khi Thêm/Sửa (JSON):**
  ```json
  {
    "name": "Tên sản phẩm",
    "price": 100000,
    "description": "Mô tả",
    "imageUrl": "http://...",
    "category_id": 1
  }
  ```

### FR-12: Kiểm soát truy cập (Access Control)

- Phân hệ Admin chỉ dành cho tài khoản có `role = 'admin'`.
- **Tất cả** các API Admin (`/api/admin/*`) và các API có tính ảnh hưởng dữ liệu (`POST/PUT/DELETE /api/products`, `/api/categories`, `/api/coupons`) đều phải yêu cầu:
  1. Token JWT hợp lệ.
  2. `role = 'admin'` trong Token.

### FR-15: Quản lý Sản phẩm (Product CRUD)

- Admin có thể Thêm / Xem / Sửa / Xóa sản phẩm.
- **Ràng buộc đầu vào:**
  - Tên sản phẩm: bắt buộc, tối đa 255 ký tự.
  - Giá: bắt buộc, phải là số **dương** (> 0).
  - Danh mục: bắt buộc, phải chọn từ danh sách có sẵn.
- Khi Sửa một sản phẩm, chỉ sản phẩm đó bị thay đổi — các sản phẩm khác giữ nguyên.
