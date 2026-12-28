# Bài thực hành 7: Phân rã bài toán và Quản lý mã nguồn với Git, GitHub
**Đề tài:** Chương trình tính tiền Thẻ thành viên Quán cà phê

---

## 1. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình Python giúp nhân viên/khách hàng chọn hạng thẻ thành viên, nhập tổng giá trị hóa đơn và tự động tính số tiền phải trả sau khi áp dụng ưu đãi giảm giá.
- **Quy định hạng thẻ:**
  - **Hạng A:** Phí thành viên 200.000 đồng/năm, giảm **25%** trên mỗi hóa đơn.
  - **Hạng B:** Phí thành viên 100.000 đồng/năm, giảm **10%** trên mỗi hóa đơn.
- **Đầu vào (Input):** Hạng thẻ (`A` hoặc `B`) và tổng tiền hóa đơn (số nguyên không âm, đơn vị đồng).
- **Đầu ra (Output):** Số tiền hóa đơn phải trả sau khi giảm giá (làm tròn đến đồng). *Lưu ý: Phí thành viên chỉ dùng để giới thiệu, không cộng vào hóa đơn.*

---

## 2. Phân rã bài toán & Sơ đồ gọi hàm
Bài toán được phân rã thành các hàm độc lập, mỗi hàm đảm nhiệm một chức năng duy nhất:

```text
Chương trình chính (main)
 ├── chon_hang_the()
 │    └── gioi_thieu_hang_the()
 └── tinh_tien_sau_giam(hang, tong_tien)
