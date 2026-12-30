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

## Bản tiếng Anh

- `site/en/` do máy dựng từ chính trang tiếng Việt, không sửa tay. Hai bản luôn cùng bố cục, cùng ảnh.
- Lời dịch nằm trong `tieng_anh.py`: mỗi dòng một câu tiếng Việt và câu tiếng Anh. Sửa hay thêm chữ tiếng Việt ở đâu cũng được, rồi chạy `python build.py`: thiếu câu tiếng Anh nào thì build dừng và in câu đó ra để thêm vào bảng `D`. Tên riêng để nguyên thì ghi vào `GIU`. Tên trang tiếng Anh ở `TEP`.
- `dich.py` là phần thay chữ, đổi link, đổi số điện thoại sang +84. Chữ do JS viết ra (giờ mở cửa, ô cookie, mô tả ảnh) có sẵn hai thứ tiếng trong `src/do.js` và `src/app.js`.
- Nút đổi ngôn ngữ (`.nn`) nằm ở đầu mọi trang, đổi xong vẫn đứng đúng chỗ đang xem và đúng đôi đang chọn. Trang không tự đổi theo ngôn ngữ máy của khách.
- Google biết hai bản là một nhờ thẻ `hreflang` ở đầu trang và `sitemap.xml`, đều do `build.py` ghi.

## Blog

- Danh sách bài ở `blog.py` (bài mới nhất nằm trên cùng), chữ từng bài ở `src/blog/<tên>.html`, khung ở `src/blog-bai.html` và `src/blog.html`. Địa chỉ là `/blog/<tên>` và `/en/blog/<tên tiếng Anh>`, đã đăng rồi thì không đổi nữa.
- Thêm bài: thêm mục trong `blog.py`, viết tệp chữ, khai ảnh và ảnh chia sẻ (`OG_BAI`) trong `anh.py` rồi chạy `python anh.py bl`, thêm tên tiếng Anh vào `TEP` và lời dịch vào `D` trong `tieng_anh.py`, chạy `python build.py`. Sửa bài đã đăng thì ghi thêm `sua="năm-tháng-ngày"` vào mục của bài.
- Ảnh đầu bài bị cắt mất mép phải trên máy tính thì thêm `phai=True` vào mục của bài.
- Ảnh trong bài viết tắt là `%%ANH:tên-ảnh|mô tả%%`.

## Đầu trang, link cũ, bảo mật

- Dòng địa chỉ và giờ mở cửa: `GHE` trong `build.py`, giờ tự đổi bằng `src/do.js`. Ngày cửa hàng nghỉ (Tết...) ghi vào `NGHI`, ví dụ `["2027-02-06"]`, rồi build lại. Đổi giờ mở cửa thì sửa cả `GHE`, `MO`/`DONG` trong `src/do.js` và các bảng giờ trong `src/`.
- Link web KiotViet cũ (`/c/...` và `/products/...`) chuyển về trang cùng loại: bảng `$link_cu` trong `nginx.conf`. Link không khớp hiện `src/404.html`.
- Các lớp chặn trình duyệt nằm trong `nginx.conf`. Thêm công cụ ngoài (pixel, bản đồ nhúng...) thì phải thêm tên miền của nó vào Content-Security-Policy, nếu không trình duyệt sẽ chặn.
- Xem thử ở máy với đúng các luật trên: `python xem.py`.
