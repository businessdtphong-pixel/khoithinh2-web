# Landing page Khôi Thịnh 2 (kệ giày)

- `site/` là trang đưa lên host (HTML, CSS, JS thuần, ảnh WebP, font tự chứa). `Dockerfile` chạy nginx, cổng 3000 (Vibe Host trỏ vào cổng này).
- Sửa chữ, mẫu giày: `src/` và danh sách `GIAY` trong `build.py`, rồi chạy `python build.py https://ten-mien`.
- Trang lịch sử cửa hàng: `src/lich-su.html`, build ra `site/lich-su.html`. Bản xem trước một file: `python mot-file.py`.
- Trang giày cưới: `src/giay-cuoi.html`, ảnh từng bộ ở `ANH_BO` trong `build.py`. Điểm Google (`DIEM`, `SO_DG`) sửa tay khi thay đổi.
- `src/do.js`: ô xin phép và Google Analytics (mã `GA` trong `build.py`). Chỉ tải khi khách đồng ý, chỉ gửi số từ khoithinh2.vn. Đổi cách đo thì sửa luôn mục Cookie trong trang chính sách.
- `robots.txt` và `sitemap.xml` do `build.py` tạo theo tên miền truyền vào.
- Đổi ảnh: sửa `anh.py`, chạy `python anh.py` rồi `python build.py`. Thư mục ảnh gốc `anh-goc/` chỉ giữ ở máy, không đưa lên repo.
- 8 mẫu trên kệ còn hàng theo KiotViet ngày 23/12/2026. Hết mẫu nào thì xóa dòng đó trong `GIAY`.
- Không ghi giá, chất liệu hay bảo hành khi chưa được duyệt.

## Trang nhóm hàng

Giày tây, giày nữ, giày bata, túi xách: chữ và ảnh nằm trong `nhom.py`, khung trang ở `src/nhom.html`. Sửa xong chạy `python build.py`.

`site/google28e8a1707a0c7fef.html` là tệp xác minh Google Search Console: giữ nguyên tên và nội dung, không xóa (xóa là mất quyền xác minh).
