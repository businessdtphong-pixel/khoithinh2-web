# Landing page Khôi Thịnh 2 (kệ giày)

- `site/` là trang đưa lên host (HTML, CSS, JS thuần, ảnh WebP, font tự chứa). `Dockerfile` chạy nginx, cổng 3000 (Vibe Host trỏ vào cổng này).
- Sửa chữ, mẫu giày: `src/` và danh sách `GIAY` trong `build.py`, rồi chạy `python build.py https://ten-mien`.
- Trang lịch sử cửa hàng: `src/lich-su.html`, build ra `site/lich-su.html`. Bản xem trước một file: `python mot-file.py`.
- Đổi ảnh: sửa `anh.py`, chạy `python anh.py` rồi `python build.py`. Thư mục ảnh gốc `anh-goc/` chỉ giữ ở máy, không đưa lên repo.
- 8 mẫu trên kệ còn hàng theo KiotViet ngày 23/12/2026. Hết mẫu nào thì xóa dòng đó trong `GIAY`.
- Không ghi giá, chất liệu hay bảo hành khi chưa được duyệt.
