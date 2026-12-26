"""Gộp site/ thành một file HTML tự chứa (ảnh, font nhúng sẵn) để xem trước: xem-truoc/khoi-thinh-2.html"""
import re, base64, json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).parent; S = R/"site"
MIME = {".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2"}
uri = lambda p: f"data:{MIME[pathlib.Path(p.split("?")[0]).suffix]};base64," + base64.b64encode((S/p.split("?")[0]).read_bytes()).decode()
h, css, js = ((S/f).read_text(encoding="utf-8") for f in ("index.html", "style.css", "app.js"))
h = re.sub(r'<link rel="(canonical|preload)"[^>]*>\n', "", h); h = re.sub(r'<meta property="og:[^>]*>\n', "", h)
h = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", h)
h = h.replace(", viewport-fit=cover", "").replace('<meta name="description"', '<meta name="claude:search" content="Bản xem trước landing page cửa hàng giày Khôi Thịnh 2 ở Tây Ninh. Kệ giày đỏ trắng, bấm một đôi để phóng to và xem các góc chụp studio, xem ảnh lên chân, đi một vòng cửa hàng bằng ảnh thật, địa chỉ và Zalo.">\n<meta name="description"', 1)
h = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", h)
# gộp trang lịch sử, chính sách vào cùng file, đổi qua lại bằng #lich-su, #chinh-sach
ls = (S/"lich-su.html").read_text(encoding="utf-8"); than = lambda x: re.search(r"<body[^>]*>(.*?)(?=<script|</body>)", x, re.S)[1]
cs = (S/"chinh-sach.html").read_text(encoding="utf-8")
gc = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", (S/"giay-cuoi.html").read_text(encoding="utf-8"))
b1, b2, b3, b4 = than(h), re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", than(ls)), than(cs), than(gc)
b2, b3, b4 = (b.replace('href="index.html#', 'href="#').replace('href="index.html"', 'href="#ke"') for b in (b2, b3, b4))
h = h.replace(b1, f'\n<div id="v-chinh">{b1}</div>\n<div id="v-ls" class="trang-ls" hidden>{b2}</div>\n<div id="v-cs" class="trang-cs" hidden>{b3}</div>\n<div id="v-gc" class="trang-gc" hidden>{b4}</div>\n').replace('href="giay-cuoi.html"', 'href="#trang-cuoi"').replace('href="lich-su.html"', 'href="#lich-su"').replace('href="chinh-sach.html#', 'href="#')
DOI = """
const doiTrang = () => {
  const id = location.hash.slice(1), t = id && document.getElementById(id), v = id === 'lich-su' ? 'v-ls' : id === 'trang-cuoi' ? 'v-gc' : t?.closest('#v-ls,#v-cs,#v-gc')?.id || 'v-chinh';
  for (const x of ['v-chinh', 'v-ls', 'v-cs', 'v-gc']) document.getElementById(x).hidden = x !== v;
  if (t) t.scrollIntoView({ behavior: 'instant' }); else scrollTo({ top: 0, behavior: 'instant' });
};
addEventListener('hashchange', doiTrang); if (location.hash) doiTrang();
"""
data = json.loads(re.search(r'id="du-lieu">(.*?)</script>', h, re.S)[1])
anh = {}
for g in data.values():
    for f, _ in g["goc"]: anh[f] = uri(f"img/{f}-1000.webp")
    anh[g["lon"]] = uri(g["lon"])
a = 'src="${IMG}${f}-1000.webp" srcset="${IMG}${f}-560.webp 560w, ${IMG}${f}-1000.webp 1000w" sizes="(max-width:800px) 82vw, 34vw"'; assert a in js
js = js.replace(a, 'src="${ANH[f]}"'); assert js.count("src: g.lon") == 1 and js.count("anh.src = D[ma].lon") == 1
js = js.replace("src: g.lon", "src: ANH[g.lon]").replace("anh.src = D[ma].lon", "anh.src = ANH[D[ma].lon]")
css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url({uri(m[1])})", css)
h = re.sub(r'<link rel="stylesheet"[^>]*>', lambda m: f"<style>\n:root{{color-scheme:light}}\n{css}</style>", h)
h = re.sub(r'(src|href)="((?:img/|logo)[^"]+)"', lambda m: f'{m[1]}="{uri(m[2])}"', h)
h = re.sub(r'<script src="app.js[^>]*></script>', lambda m: f"<script>\nconst ANH = {json.dumps(anh)};\n{js}{DOI}</script>", h)
h = re.sub(r'<script src="do.js[^>]*></script>', lambda m: "<script>\n" + (S/"do.js").read_text(encoding="utf-8").replace('href="/chinh-sach.html#', 'href="#') + "</script>", h)
for t in ('giay-tay', 'giay-nu', 'giay-bata', 'tui-xach'): h = h.replace(f'href="{t}.html"', f'href="https://khoithinh2.vn/{t}.html"')
h = h.replace('href="en/', 'href="https://khoithinh2.vn/en/').replace('href="/en/policies.html#', 'href="https://khoithinh2.vn/en/policies.html#').replace('href="blog/', 'href="https://khoithinh2.vn/blog/')
left = re.findall(r'(?:src|href)="(?!data:|https?:|#|tel:|\$)[^"]*"', h); assert not left, left
o = R/"xem-truoc"/"khoi-thinh-2.html"; o.parent.mkdir(exist_ok=True); o.write_text(h, encoding="utf-8", newline="\n")
print(round(o.stat().st_size/2**20, 1), "MB,", h.count("data:"), "data URI")
