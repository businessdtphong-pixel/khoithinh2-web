"""src/ + ảnh trong site/img -> site/ (thư mục đưa lên host). Chạy: python build.py [https://ten-mien]
Cần: pillow fonttools brotli. Đổi ảnh thì chạy anh.py trước."""
import sys, re, json, html, hashlib, pathlib
from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image
from nhom import TRANG, BON
from blog import BAI
import dich
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).parent; S = R/"site"; CU = R.parent/"khoithinh2-landing"/"assets"
URL = (sys.argv[1] if len(sys.argv) > 1 else "https://khoithinh2.vn").rstrip("/")
MAP = "https://www.google.com/maps/dir/?api=1&amp;destination=Kh%C3%B4i%20Th%E1%BB%8Bnh%202%2C%20159%20Ph%E1%BA%A1m%20V%C4%83n%20%C4%90%E1%BB%93ng%2C%20Long%20Hoa%2C%20T%C3%A2y%20Ninh"
BANDO = MAP.replace("dir/?api=1&amp;destination=", "search/?api=1&amp;query=")
ZALO = "https://zalo.me/3329908074667626624"  # Zalo OA "Cửa hàng Khôi Thịnh 2"
# Mẫu còn hàng theo KiotViet ngày 23/12/2026. Hết hàng thì xóa dòng đó rồi chạy lại.
GIAY = [
 ("9189", "9189", "Giày Derby, đen", "Đôi giày dành cho những ngày quan trọng. Thân đen, mũi trơn đánh bóng, cột dây gọn gàng.", ["Một đôi 9189 đen đặt cạnh nhau", "Hai chiếc 9189 đen nhìn nghiêng"]),
 ("c5387", "C5387", "Giày Derby tăng chiều cao, đen", "Cao hơn một chút, tự tin hơn nhiều. Dáng Derby mũi trơn, thêm hàng lỗ nhỏ bên hông cho đỡ đơn điệu.", ["Một đôi C5387 đen", "Cận cảnh dây và đường may C5387", "Mặt đế C5387"]),
 ("c5386", "C5386", "Giày tăng chiều cao xỏ chân, đen", "Muốn cao thêm mà ngại cột dây thì chọn đôi này. Xỏ chân là đi, lót trong in tên Khôi Thịnh 2.", ["Một đôi C5386 đen", "C5386 nhìn từ trên, lót in chữ Khôi Thịnh 2", "Mặt giày và mặt đế C5386"]),
 ("r0815", "R0815", "Giày lười, nâu", "Xỏ vào là đi. Màu nâu ấm, mặt có vân, mang với quần kaki rất hợp.", ["Một đôi R0815 nâu", "R0815 nâu nhìn từ trên chếch xuống", "Hai chiếc R0815 nâu nhìn nghiêng"]),
 ("r0555", "R0555", "Giày lười, đen", "Màu đen dễ phối, đi làm hay đi chơi đều ổn. Chỉ may nổi quanh mũi, mặt đế chia ô vuông.", ["Một đôi R0555 đen", "R0555 đen nhìn từ trên", "Mặt giày và mặt đế chia ô của R0555"]),
 ("b221", "B221", "Dép sục (Mule), nâu", "Bước ra ngoài thật nhanh mà vẫn chỉn chu. Dép sục nâu hở gót, chỉ may nổi quanh mũi, lót in tên Khôi Thịnh 2.", ["Một đôi dép sục B221 nâu", "B221 nhìn từ trên, lót in chữ Khôi Thịnh 2", "Cận cảnh mũi giày B221"]),
 ("b222", "B222", "Dép sục (Mule) khóa ngang, đen", "Điểm nhấn nằm ở chiếc khóa ngang cùng màu. Dép sục đen hở gót, nhìn gọn mà vẫn có nét riêng.", ["Dép sục B222 đen nhìn nghiêng", "B222 nhìn từ trên, lót in chữ Khôi Thịnh 2", "Cận cảnh khóa ngang B222"]),
 ("b198", "B198", "Dép sục (Mule) trơn, nâu", "Càng trơn càng dễ mang. Dép sục nâu hở gót, chỉ may nổi quanh mũi. Cửa hàng có thêm màu đen.", ["Một đôi dép sục B198 nâu", "B198 nhìn từ trên, lót in chữ Khôi Thịnh 2", "Cận cảnh đường may B198"]),
]
CHAN = [("c5387", "Người mẫu mang C5387 với quần tây đen"), ("r0815", "Người mẫu mang R0815 nâu với quần kaki, thấy mặt đế"), ("c5386", "Người mẫu mang C5386 với quần tây đen"), ("r0555", "Người mẫu mang R0555 đen với quần kaki")]
TIEM = [("giay-tay", "Giày tây, giày lười", "Kệ giày lười nam màu kem, đen, nâu"), ("sapo", "Dép sục (Mule)", "Kệ dép sục nam đen, xám, nâu"), ("dep-nam", "Dép nam", "Kệ dép quai ngang nam"), ("sneaker", "Sneaker", "Tường đỏ trưng bày sneaker"), ("cao-got", "Cao gót, sandal", "Kệ cao gót và sandal nữ"), ("bup-be", "Búp bê, giày quai", "Kệ giày búp bê và giày quai cài nữ"), ("be-gai", "Giày bé gái", "Kệ giày bé gái có nơ và quai cài")]
# Bộ sưu tập giày cưới 2026: mỗi bộ là một cặp (hoặc một mẫu) kèm mọi ảnh của nó, c = chung đôi, r = chú rể, d = cô dâu
CUOI = [
 ("Giày tây đen bóng xỏ chân, cao gót kem thắt nơ", "c6422 c6421 d6427"),
 ("Giày tây nâu cột dây, cao gót vàng ánh kim", "c6430 c6428"),
 ("Giày tây đen bóng cột dây, cao gót bạc quai hậu", "c6437 c6436 r6442 r6443"),
 ("Giày tây đen cột dây, sục cao gót bạc", "c6450 c6449 r6452 r6451 r6453 d6454 d6459"),
 ("Giày tây nâu cột dây, cao gót trắng quai cổ chân", "c6462 c6461 c6464"),
 ("Giày tây đen đế dày, sandal kem cao gót", "c6472 c6470 c6473"),
 ("Giày đen vân cá sấu xỏ chân, cao gót kem đính hoa", "c6485 c6482 c6483 c6479 c6481"),
 ("Giày tây đen đục lỗ, cao gót ren trắng", "c6488 c6487 r6497"),
 ("Giày tây đen mũi ngang cho chú rể", "r6500 r6498"),
]
# Trang giày cưới: mỗi bộ hai ảnh (ảnh lớn, ảnh nhỏ), theo đúng thứ tự CUOI
ANH_BO = "c6422 d6427,c6430 c6428,c6437 r6442,c6450 d6454,c6462 c6464,c6472 c6473,c6485 c6479,c6488 r6497,r6500 r6498".split(",")
# Các kiểu giày tây ở trang chính: tên kiểu, câu giới thiệu, mẫu mở ra khi bấm
KIEU = [("Derby - Oxford", "Chỉn chu cho những ngày quan trọng", "9189"), ("Giày tăng chiều cao", "Cao hơn một chút, tự tin hơn nhiều", "c5386"), ("Giày lười", "Xỏ vào là đi, hợp với quần kaki", "r0815"), ("Dép sục (Mule)", "Ra ngoài thật nhanh mà vẫn gọn gàng", "b221")]
DIEM, SO_DG = "4,9", "450"  # Google Maps ngày 24/12/2026: 4,9 sao, 459 đánh giá. Điểm đổi thì sửa ở đây.
SAO = f'<p class="sao"><a href="{BANDO}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.8l3.1 6.6 7.1.9-5.2 5 1.3 7.2L12 18l-6.300 3.500 1.300-7.200-5.200-5 7.100-.9z"/></svg>{DIEM} sao, hơn {SO_DG} đánh giá trên Google</a></p>'
# Dòng địa chỉ và giờ ở đầu trang: bấm vào là chỉ đường. Giờ đổi theo lúc khách xem (src/do.js), ngày nghỉ ghi dạng "2027-02-06".
NGHI = []
GHE = f'<p class="ghe"><a href="{MAP}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7.500 7.500 0 0 0-7.500 7.500C4.500 15 12 22 12 22s7.500-7 7.500-12.500A7.500 7.500 0 0 0 12 2zm0 10.200a2.700 2.700 0 1 1 0-5.400 2.700 2.700 0 0 1 0 5.400z"/></svg><span><b data-gio>Mở cửa 08:00 đến 21:30</b> <span>159 Phạm Văn Đồng, Long Hoa, Tây Ninh</span></span></a></p>'
# Thanh nút dưới màn hình điện thoại: nút chính là Chỉ đường, vì mục tiêu là khách tới cửa hàng
DAY = f'<nav class="day" aria-label="Liên hệ nhanh"><a class="nut nut-do" href="{MAP}" target="_blank" rel="noopener">Chỉ đường</a><a class="nut nut-vien" href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo</a><a class="nut nut-vien" href="tel:0868689334">Gọi</a></nav>'
GA = "G-D9H596G532"  # Google Analytics của cửa hàng, chỉ tải sau khi khách đồng ý (src/do.js)
# Trang chính sách: thứ tự này dùng cho mục lục và chân trang của cả ba trang
CS = [("bao-mat", "Chính sách bảo mật"), ("than-thiet", "Chương trình khách hàng thân thiết"), ("bao-hanh", "Chính sách bảo hành"), ("doi-hang", "Chính sách đổi sản phẩm"), ("hau-mai", "Chế độ hậu mãi"), ("van-chuyen", "Chính sách vận chuyển và giao nhận"), ("thanh-toan", "Chính sách thanh toán")]
DC = "159 Phạm Văn Đồng, phường Long Hoa (thị xã Hòa Thành cũ), Tây Ninh"
HANG = "giày, dép, dây nịt, túi xách, bóp ví, balo, vali, nón, đồ chơi, đồng hồ và kẹp tóc (trừ kẹp thun)"
CHAN_TRANG = '<footer><div class="ct-tiem"><img src="logo.svg" width="240" height="56" alt="Khôi Thịnh 2" loading="lazy"><p>' + DC + '</p><p><a href="lich-su.html">Về chúng tôi</a></p><p><a href="blog/">Blog</a></p><p><button type="button" class="mo-xp">Cài đặt cookie</button></p><p>© 2026 Khôi Thịnh 2</p></div><nav class="ct-hang" aria-label="Món hàng"><ul>' + "".join(f'<li><a href="{f}.html">{t}</a></li>' for f, t, _, _ in BON) + '</ul></nav><nav aria-label="Chính sách"><ul>' + "".join(f'<li><a href="chinh-sach.html#{i}">{t}</a></li>' for i, t in CS) + "</ul></nav></footer>"
e = html.escape
def lon(m):
    f = max(S.glob(f"img/ke-{m}-*.webp"), key=lambda p: int(p.stem.split("-")[-1])); return f"img/{f.name}", *Image.open(f).size
def nho(m): return Image.open(S/f"img/ke-{m}-400.webp").size

def alt_cuoi(t, k): a = t.split(", "); return t if k == "c" or len(a) < 2 else a[0] if k == "r" else a[1][0].upper()+a[1][1:]
cuoi = "".join(f'<li><h3>{e(t)}</h3><div>' + "".join(f'<img src="img/cuoi-{f[1:]}-960.webp" srcset="img/cuoi-{f[1:]}-480.webp 480w, img/cuoi-{f[1:]}-960.webp 960w" sizes="(max-width:800px) 78vw, 56vh" width="960" height="1280" loading="lazy" alt="{e(alt_cuoi(t, f[0]))}, ảnh {i+1}">' for i, f in enumerate(fs.split())) + "</div></li>" for t, fs in CUOI)
assert sorted(f[1:] for _, fs in CUOI for f in fs.split()) == sorted(p.stem.split("-")[1] for p in S.glob("img/cuoi-*-960.webp")), "thiếu hoặc thừa ảnh giày cưới"
assert len(ANH_BO) == len(CUOI) and all(f in fs for a, (_, fs) in zip(ANH_BO, CUOI) for f in a.split()), "ảnh trang giày cưới lệch bộ"
def anh_bo(t, f, k, n):
    tai = 'fetchpriority="high"' if n == k == 0 else 'loading="lazy"'; s = ("(max-width:800px) 100vw, 32vw", "(max-width:800px) 33vw, 16vw")[k]
    return f'<img src="img/cuoi-{f[1:]}-960.webp" srcset="img/cuoi-{f[1:]}-480.webp 480w, img/cuoi-{f[1:]}-960.webp 960w" sizes="{s}" width="960" height="1280" {tai} alt="{e(alt_cuoi(t, f[0]))}{", ảnh khác" if k else ""}">'
bo = "".join("<li>" + "".join(anh_bo(t, f, k, n) for k, f in enumerate(a.split())) + f'<div><b>Bộ {n+1}</b><h2>{e(t)}</h2></div></li>' for n, (a, (t, _)) in enumerate(zip(ANH_BO, CUOI)))
data = {}
for m, ma, ten, mota, alts in GIAY:
    f, w, h = lon(m); data[m] = dict(ma=ma, ten=ten, mota=mota, lon=f, w=w, h=h, goc=[[f"goc-{m}-{i+1}", a] for i, a in enumerate(alts)])
assert all(m in data for _, _, m in KIEU), "kiểu giày tây trỏ tới mẫu đã bỏ"
kieu = "".join(f'<li><a href="#xem-ky" data-chon="{m}"><b>{t}</b><span>{e(c)}</span></a></li>' for t, c, m in KIEU)
ke = "".join('<button type="button" data-chon="{0}" aria-pressed="{1}" aria-label="{2}, {3}"><img src="img/ke-{0}-400.webp" width="{4}" height="{5}" alt=""><span>{2}</span></button>'.format(m, str(m == "c5387").lower(), ma, e(ten), *nho(m)) for m, ma, ten, _, _ in GIAY)
goc = "".join(f'<figure><img src="img/{f}-1000.webp" srcset="img/{f}-560.webp 560w, img/{f}-1000.webp 1000w" sizes="(max-width:800px) 82vw, 34vw" width="1000" height="1000" loading="lazy" alt="{e(a)}"></figure>' for f, a in data["c5387"]["goc"])
chan = "".join(f'<a href="#xem-ky" data-chon="{m}"><img src="img/chan-{m}-900.webp" srcset="img/chan-{m}-500.webp 500w, img/chan-{m}-900.webp 900w" sizes="(max-width:800px) 50vw, 25vw" width="900" height="900" loading="lazy" alt="{e(a)}"><span>Xem kỹ {data[m]["ma"]}</span></a>' for m, a in CHAN)
ds = "".join(f'<li><a href="#quay-{m}">{e(t)}</a></li>' for m, t, _ in TIEM)
tiem = "".join(f'<figure id="quay-{m}"><img src="img/tiem-{m}-1400.webp" srcset="img/tiem-{m}-700.webp 700w, img/tiem-{m}-1400.webp 1400w" sizes="(max-width:800px) 100vw, 58vw" width="1400" height="1867" loading="lazy" alt="{e(a)}"><figcaption>{e(t)}</figcaption></figure>' for m, t, a in TIEM)

# bốn trang nhóm hàng (nhom.py) và dãy ảnh dẫn qua lại
def anh(n, alt, sizes, dau=False):
    fs = sorted(S.glob(f"img/{n}-*.webp"), key=lambda p: int(p.stem.split("-")[-1])); assert len(fs) == 2, n; w, h_ = Image.open(fs[1]).size
    return f'<img src="img/{fs[1].name}" srcset="img/{fs[0].name} {Image.open(fs[0]).width}w, img/{fs[1].name} {w}w" sizes="{sizes}" width="{w}" height="{h_}" {"fetchpriority=" + chr(34) + "high" + chr(34) if dau else "loading=" + chr(34) + "lazy" + chr(34)} alt="{e(alt)}">'
def bon(tru): return "".join(f'<a href="{f}.html">{anh(a, m, "(max-width:800px) 50vw, 25vw")}<span>{t}</span></a>' for f, t, a, m in BON if f != tru)
def o_kieu(t, c, a, m, sz): return f'<li><figure>{anh(a, m, sz)}<figcaption><h3>{e(t)}</h3></figcaption></figure><p>{e(c)}</p></li>'
mau_nh = (R/"src/nhom.html").read_text(encoding="utf-8"); nh = {}
assert "Tám mẫu" != TRANG[0]["h2"][:7] or len(GIAY) == 8, "sửa số mẫu giày tây trong nhom.py"
for g in TRANG:
    if g["kieu"] is None: k = "".join(o_kieu(ma, f"{ten}.", f"goc-{m}-1", f"{ten}, mã {ma}, tại Khôi Thịnh 2", "(max-width:800px) 50vw, 25vw") for m, ma, ten, _, _ in GIAY)
    else: k = "".join(o_kieu(*x, "(max-width:800px) 100vw, 45vw" if len(g["kieu"]) < 6 else "(max-width:800px) 50vw, 31vw") for x in g["kieu"])
    x = mau_nh
    for a, b in {"TITLE": e(g["title"]), "DESC": e(g["desc"]), "MAU": g["mau"], "TEP": g["tep"], "TEN": g["ten"], "H1": g["h1"], "LEAD": e(g["lead"]), "NUT": g["nut"], "ANH_DAU": anh(g["anh"], g["alt"], "(max-width:800px) 100vw, 46vw", True), "TAG": e(g["tag"]), "H2": g["h2"], "P2": e(g["p2"]), "KIEU": k, "H2_MEO": g["h2_meo"], "MEO": "".join(f"<div><dt>{e(q)}</dt><dd>{e(d)}</dd></div>" for q, d in g["meo"]), "DT_DOI": g["dt"], "ANH_TOI": anh(g["toi"][0], g["toi"][1], "(max-width:800px) 100vw, 50vw"), "BON": bon(g["tep"]), "MAP": MAP, "URL": URL, "V": "@@V@@"}.items(): x = x.replace(f"%%{a}%%", b)
    nh[g["tep"]] = x

css = (R/"src/style.css").read_text(encoding="utf-8"); js = (R/"src/app.js").read_text(encoding="utf-8"); dem = (R/"src/do.js").read_text(encoding="utf-8").replace("%%GA%%", GA).replace("%%NGHI%%", json.dumps(NGHI))
RG = {"vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB", "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212"}
css = css.replace("%%BVP%%", "\n".join(f'@font-face{{font-family:"Be Vietnam Pro";src:url(fonts/bvp-{w}-{k}.woff2) format("woff2");font-weight:{w};font-display:swap;unicode-range:{u}}}' for w in (400, 600) for k, u in RG.items()))
h = (R/"src/index.html").read_text(encoding="utf-8"); ls = (R/"src/lich-su.html").read_text(encoding="utf-8"); cs = (R/"src/chinh-sach.html").read_text(encoding="utf-8"); gc = (R/"src/giay-cuoi.html").read_text(encoding="utf-8")
assert re.findall(r'<section id="([^"]+)">\n  <h2>([^<]+)', cs) == CS, "mục lục lệch với trang chính sách"
h, ls, cs, gc = (x.replace("%%CHAN_TRANG%%", CHAN_TRANG).replace("%%ZALO%%", ZALO).replace("%%BANDO%%", BANDO).replace("%%SAO%%", SAO).replace("%%DIEM%%", DIEM).replace("%%SO_DG%%", SO_DG).replace("%%SO_CUOI%%", str(len(CUOI))).replace("%%DC%%", DC).replace("%%GHE%%", GHE).replace("%%DAY%%", DAY).replace("%%BON%%", bon("giay-cuoi")) for x in (h, ls, cs, gc)); nh = {k: x.replace("%%CHAN_TRANG%%", CHAN_TRANG).replace("%%ZALO%%", ZALO).replace("%%BANDO%%", BANDO).replace("%%SAO%%", SAO).replace("%%DC%%", DC).replace("%%GHE%%", GHE).replace("%%DAY%%", DAY) for k, x in nh.items()}; cao = lambda n: str(Image.open(S/"img"/n).height)
# Về chúng tôi: cùng một góc đường qua từng năm. Cảnh Google phải nhúng thẳng từ Google (không được chụp màn hình đưa lên web), chỉ tải khi khách bấm năm đó.
# Mỗi dòng: mã, ngày, câu kể, rồi hoặc (mã cảnh Google, vĩ độ, hướng nhìn, độ ngước, độ phóng), canh sao cho mái gạch nằm cùng một chỗ ở mọi năm, hoặc (ảnh của mình, các cỡ, mô tả, ghi chú)
NAM = [
 ("2017", "5/2017", "Sân trước kín xe. Dòng “Đỉnh cao của chất lượng” đã nằm trên bảng hiệu.", ("G8nEzU5nUFtZzQB0tuiJNg", 11.2862235, 195, 12, .85)),
 ("2020", "5/2020", "Cửa hàng mở rộng sang bên phải, thêm một gian kính lớn.", ("s1H6VFKvxBo-cbIGYCpg6A", 11.2862216, 195.5, 12, .8)),
 ("2024", "8/2024", "Những tháng cuối của mặt tiền cũ.", ("ls-2024", (900, 1800), "Mặt tiền cũ của Khôi Thịnh 2 lúc chưa mở cửa, bảng hiệu chữ đỏ viền xanh, mái gạch đỏ trên nóc", "Ảnh: Thành Đức")),
 ("sua", "4/2025", "Cửa hàng tạm nghỉ từ 07/04 đến 26/04 để làm lại mặt tiền.", ("fJxMRA0IBhrAimpmEbO9_g", 11.2862642, 191.5, 11, 1.05)),
 ("moi", "27/04/2025", "Khai trương diện mạo mới.", ("ls-goc-duong", (700, 1400), "Cửa hàng Khôi Thịnh 2 nhìn từ góc đường, bảng hiệu chạy quanh ba mặt", "")),
 ("nay", "6/2026", "Bạn ghé đúng góc đường này là gặp Khôi Thịnh 2.", ("Hu1Q5dN4JemhLyr8tE0Y-Q", 11.2862670, 191.5, 11, 1.05)),
]
MAC_DINH = "2024"
def canh(m, ngay, x):
    if isinstance(x[1], tuple):
        f, co, alt, ghi = x; anh_ = f'<img src="img/{f}-{co[1]}.webp" srcset="' + ", ".join(f"img/{f}-{w}.webp {w}w" for w in co) + f'" sizes="(max-width:800px) 100vw, 62vw" width="{co[1]}" height="{cao(f"{f}-{co[1]}.webp")}" loading="lazy" alt="{e(alt)}">'
        return f'      <figure class="c-{m}">{anh_}' + (f"<figcaption>{ghi}</figcaption>" if ghi else "") + "</figure>"
    pano, vi, huong, nguoc, gan = x
    return f'      <figure class="c-{m}"><iframe src="https://www.google.com/maps/embed?pb=!4v1766600000000!6m8!1m7!1s{pano}!2m2!1d{vi}!2d106.1262303!3f{huong}!4f{nguoc}!5f{gan}" loading="lazy" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" title="Cửa hàng Khôi Thịnh 2, {ngay}, trên Google Street View"></iframe></figure>'
nam_canh = "\n".join(canh(m, n, x) for m, n, _, x in NAM)
nam_chon = "\n".join(f'      <label><input type="radio" name="nam" value="{m}"{" checked" if m == MAC_DINH else ""}><b>{n}</b><span>{c}</span></label>' for m, n, c, _ in NAM)
for k, x in {"MAP": MAP, "URL": URL, "V": "@@V@@", "H_CD": cao("ls-chinh-dien-2000.webp"), "H_BC": cao("ls-bien-cu-1280.webp"), "NAM_CANH": nam_canh, "NAM_CHON": nam_chon, "H_BH": cao("ls-bang-hieu-1400.webp")}.items(): ls = ls.replace(f"%%{k}%%", x)
for k, x in {"BO": bo, "MAP": MAP, "URL": URL, "V": "@@V@@"}.items(): gc = gc.replace(f"%%{k}%%", x)
for k, x in {"BANDO_LD": BANDO.replace("&amp;", "&"), "KE": ke, "KIEU": kieu, "CUOI": cuoi, "MOTA": e(data["c5387"]["mota"]), "GOC": goc, "CHAN": chan, "DS": ds, "TIEM": tiem, "MAP": MAP, "URL": URL, "V": "@@V@@", "KE_C5387": lon("c5387")[0], "DATA": json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")}.items(): h = h.replace(f"%%{k}%%", x)
for k, x in {"MAP": MAP, "URL": URL, "V": "@@V@@", "HANG": HANG, "MUC_CS": "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in CS)}.items(): cs = cs.replace(f"%%{k}%%", x)
loi = (R/"src/404.html").read_text(encoding="utf-8")
for k, x in {"CHAN_TRANG": CHAN_TRANG, "GHE": GHE, "DAY": DAY, "BON": bon("giay-cuoi"), "ZALO": ZALO, "BANDO": BANDO, "MAP": MAP, "V": "@@V@@"}.items(): loi = loi.replace(f"%%{k}%%", x)
# blog: trang danh sách và từng bài (blog.py, src/blog/)
def ngay_bai(g): return "Khôi Thịnh 2, {2}/{1}/{0}. Đọc khoảng {3}&nbsp;phút.".format(*g["ngay"].split("-"), g["phut"])
def the_bai(g, i): return f'<li><a href="blog/{g["tep"]}">{anh(g["anh"], g["alt"], "(max-width:800px) 100vw, " + ("50vw" if i else "58vw"), i == 0)}<div><h2>{g["h1"]}</h2><p>{e(g["dan"])}</p><p class="bl-ngay">{ngay_bai(g)}</p><b>Đọc bài</b></div></a></li>'
def ld(*x): return "\n".join('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **d}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + "</script>" for d in x)
def loi_di(*muc): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": f"{URL}/{d}"} for i, (n, d) in enumerate([("Khôi Thịnh 2", ""), ("Blog", "blog/"), *muc])]}
def bai_ld(g):
    ten = html.unescape(g["h1"]).replace("\u00a0", " "); cua = {"@type": "Organization", "name": "Khôi Thịnh 2", "url": f"{URL}/"}
    return {"@type": "BlogPosting", "headline": ten, "description": g["desc"], "image": f"{URL}/img/og-{g['tep']}.jpg", "datePublished": g["ngay"], "dateModified": g.get("sua", g["ngay"]), "inLanguage": "vi", "mainEntityOfPage": f"{URL}/blog/{g['tep']}", "author": cua, "publisher": cua}
CHUNG = {"CHAN_TRANG": CHAN_TRANG, "DAY": DAY, "ZALO": ZALO, "BANDO": BANDO, "MAP": MAP, "DC": DC, "SO_CUOI": str(len(CUOI)), "URL": URL, "V": "@@V@@"}
def dien(x, o):
    for k, y in {**o, **CHUNG}.items(): x = x.replace(f"%%{k}%%", y)
    return re.sub(r"%%ANH:([\w-]+)\|([^%]+)%%", lambda m: anh(m[1], html.unescape(m[2]), "(max-width:800px) 100vw, 38vw"), x)
assert [g["ngay"] for g in BAI] == sorted((g["ngay"] for g in BAI), reverse=True), "bài mới nhất phải nằm trên cùng trong blog.py"
bl = {"blog/index": dien((R/"src/blog.html").read_text(encoding="utf-8"), {"TITLE": "Blog: cách chọn giày, thử giày | Khôi Thịnh 2", "DESC": "Bài viết của Khôi Thịnh 2, cửa hàng giày ở Tây Ninh từ năm 1996: cách chọn, cách thử và cách giữ giày.", "DUONG": "blog/", "OG": f"og-{BAI[0]['tep']}.jpg", "LD": ld(loi_di()), "CAC_BAI": "".join(the_bai(g, i) for i, g in enumerate(BAI)), "BON": bon("giay-cuoi")})}
for g in BAI: bl[f"blog/{g['tep']}"] = dien((R/"src/blog-bai.html").read_text(encoding="utf-8"), {"THAN": (R/f"src/blog/{g['tep']}.html").read_text(encoding="utf-8").strip(), "TITLE": e(g["title"]), "DESC": e(g["desc"]), "DUONG": f"blog/{g['tep']}", "OG": f"og-{g['tep']}.jpg", "LD": ld(bai_ld(g), loi_di((html.unescape(g["h1"]).replace("\u00a0", " "), f"blog/{g['tep']}"))), "H1": g["h1"], "DAN": e(g["dan"]), "NGAY": ngay_bai(g), "ANH_DAU": anh(g["anh"], g["alt"], "(max-width:800px) 100vw, 42vw", True).replace("<img ", '<img class="phai" ' if g.get("phai") else "<img ", 1)})
# mọi trang, rồi bản tiếng Anh của từng trang (dich.py + tieng_anh.py), nút đổi ngôn ngữ và thẻ báo Google hai bản là một cặp
trang = {"index": h, **nh, "giay-cuoi": gc, "lich-su": ls, "chinh-sach": cs, "404": loi, **bl}
dich.nap([t for t, _ in CUOI], DIEM=DIEM, DIEM_EN=DIEM.replace(",", "."), SO_DG=SO_DG, SO_CUOI=len(CUOI))
anh_ = {t: dich.dich(t, x, URL) for t, x in trang.items()}
if thua := dich.kiem(): print("Câu dịch không còn dùng:", *thua, sep="\n  ")
def ghep(t, x, en):
    vi_, en_ = dich.vi(t), dich.duong(t)
    nn = f'<a class="nn" href="/{vi_}" hreflang="vi" lang="vi" aria-label="Tiếng Việt"><span>Tiếng Việt</span><span>VI</span></a>' if en else f'<a class="nn" href="{en_}" hreflang="en" lang="en" aria-label="English"><span>English</span><span>EN</span></a>'
    cap = "".join(f'<link rel="alternate" hreflang="{l}" href="{URL}/{d}">\n' for l, d in (("vi", vi_), ("en", en_), ("x-default", vi_)))
    x = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m[1] + cap, x)
    x = re.sub(r'(<meta property="og:locale" content="[^"]*">\n)', lambda m: m[1] + f'<meta property="og:locale:alternate" content="{"vi_VN" if en else "en_US"}">\n', x)
    x = x.replace("<!--NN-->", nn)
    if not t.startswith("blog/"): return x
    # trang nằm trong /blog/ thì mọi đường dẫn phải tính từ gốc
    x = re.sub(r'srcset="[^"]*"', lambda m: re.sub(r"(?<!/)img/", "/img/", m[0]), x)
    return re.sub(r'\b(src|href)="(?!https?:|/|#|tel:|data:)', r'\1="' + ("/en/" if en else "/"), x)
ra = {f"{t}.html": ghep(t, x, False) for t, x in trang.items()} | {f"en/{dich.tep_en(t)}.html": ghep(t, x, True) for t, x in anh_.items()}
moi = "".join(ra.values()); assert "%%" not in moi+css+dem, re.findall("%%.*?%%", moi+css+dem)
# trình duyệt giữ font, css, js rất lâu: nội dung đổi thì địa chỉ phải đổi theo
vf = hashlib.sha1("".join(sorted(set(moi))).encode()).hexdigest()[:8]; css = css.replace("fonts/utm-swiss.woff2", f"fonts/utm-swiss.woff2?v={vf}")
v = hashlib.sha1((css+js+dem).encode()).hexdigest()[:8]
for d in ("blog", "en/blog"): (S/d).mkdir(parents=True, exist_ok=True)
for k, x in ra.items(): (S/k).write_text(x.replace("fonts/utm-swiss.woff2", f"fonts/utm-swiss.woff2?v={vf}").replace("@@V@@", v), encoding="utf-8", newline="\n")
(S/"do.js").write_text(dem, encoding="utf-8", newline="\n")
(S/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8", newline="\n")
(S/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{URL}/{d(t)}</loc></url>\n" for d in (dich.vi, dich.duong) for t in trang if t != "404") + "</urlset>\n", encoding="utf-8", newline="\n")
(S/"style.css").write_text(css, encoding="utf-8", newline="\n"); (S/"app.js").write_text(js, encoding="utf-8", newline="\n")

# font tiêu đề: chỉ giữ ký tự trang dùng
ttf = CU/"fonts"/"UTM-Swiss-721-Black-Condensed.ttf"; f = TTFont(ttf); cm = f.getBestCmap(); ch = set(moi) | set(moi.upper()) | set("0123456789")
o = subset.Options(); o.flavor = "woff2"; o.layout_features = ["kern", "liga"]; sb = subset.Subsetter(o); sb.populate(unicodes=[ord(c) for c in ch if ord(c) in cm]); sb.subset(f); f.flavor = "woff2"; f.save(S/"fonts"/"utm-swiss.woff2")
# logo chuẩn (vector gốc): biểu tượng + chữ, màu trắng, nằm ngang như trên bảng hiệu
p = re.findall(r'<path fill-rule="\w+" d="([^"]+)"/>', (CU/"logo-full.svg").read_text()); assert len(p) == 45
r1 = lambda d: re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m[0])).rstrip("0").rstrip("."), d)
mk, tx = "".join(map(r1, p[:4])), "".join(map(r1, p[4:26]))
(S/"logo.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 96" fill="#fff"><path transform="scale(.413) translate(-173.4 -84.6)" d="{mk}"/><path transform="translate(112 13) scale(.72) translate(-80 -336)" d="{tx}"/></svg>')
(S/"logo-tron.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="173.4 84.6 232.4 232.4"><path fill="#EF4038" d="{mk}"/></svg>')
print(len(ra), "trang, index", len(ra["index.html"].encode())//1024, "KB, font", (S/"fonts/utm-swiss.woff2").stat().st_size//1024, "KB, v", v, URL)
