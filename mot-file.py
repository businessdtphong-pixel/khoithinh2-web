"""Gộp site/ thành một file HTML tự chứa (ảnh, font nhúng sẵn) để xem trước: xem-truoc/khoi-thinh-2.html"""
import re, base64, json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).parent; S = R/"site"
MIME = {".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2"}
uri = lambda p: f"data:{MIME[pathlib.Path(p).suffix]};base64," + base64.b64encode((S/p).read_bytes()).decode()
h, css, js = ((S/f).read_text(encoding="utf-8") for f in ("index.html", "style.css", "app.js"))
h = re.sub(r'<link rel="(canonical|preload)"[^>]*>\n', "", h); h = re.sub(r'<meta property="og:[^>]*>\n', "", h)
h = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", h)
h = h.replace(", viewport-fit=cover", "").replace('<meta name="description"', '<meta name="claude:search" content="Bản xem trước landing page cửa hàng giày Khôi Thịnh 2 ở Tây Ninh. Kệ giày đỏ trắng, bấm một đôi để phóng to và xem các góc chụp studio, xem ảnh lên chân, đi một vòng cửa hàng bằng ảnh thật, địa chỉ và Zalo.">\n<meta name="description"', 1)
h = re.sub(r' srcset="[^"]*" sizes="[^"]*"', "", h)
data = json.loads(re.search(r'id="du-lieu">(.*?)</script>', h, re.S)[1])
anh = {}
for g in data.values():
    for f, _ in g["goc"]: anh[f] = uri(f"img/{f}-1000.webp")
    anh[g["lon"]] = uri(g["lon"])
a = 'src="img/${f}-1000.webp" srcset="img/${f}-560.webp 560w, img/${f}-1000.webp 1000w" sizes="(max-width:800px) 82vw, 34vw"'; assert a in js
js = js.replace(a, 'src="${ANH[f]}"'); assert js.count("src: g.lon") == 1 and js.count("anh.src = D[ma].lon") == 1
js = js.replace("src: g.lon", "src: ANH[g.lon]").replace("anh.src = D[ma].lon", "anh.src = ANH[D[ma].lon]")
css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url({uri(m[1])})", css)
h = re.sub(r'<link rel="stylesheet"[^>]*>', lambda m: f"<style>\n:root{{color-scheme:light}}\n{css}</style>", h)
h = re.sub(r'(src|href)="((?:img/|logo)[^"]+)"', lambda m: f'{m[1]}="{uri(m[2])}"', h)
h = re.sub(r'<script src="app.js[^>]*></script>', lambda m: f"<script>\nconst ANH = {json.dumps(anh)};\n{js}</script>", h)
left = re.findall(r'(?:src|href)="(?!data:|https?:|#|tel:|\$)[^"]*"', h); assert not left, left
o = R/"xem-truoc"/"khoi-thinh-2.html"; o.parent.mkdir(exist_ok=True); o.write_text(h, encoding="utf-8", newline="\n")
print(round(o.stat().st_size/2**20, 1), "MB,", h.count("data:"), "data URI")
