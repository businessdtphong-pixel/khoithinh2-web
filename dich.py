"""Dựng bản tiếng Anh (site/en/) từ trang tiếng Việt đã xong: thay từng câu theo bảng D trong tieng_anh.py, giữ nguyên hình, bố cục, link ngoài.
Thiếu câu nào thì build.py dừng và in câu đó ra."""
import re, json, html
from tieng_anh import D, GIU, TEP

NOI = {"a", "b", "span", "small", "button"}          # thẻ nằm trong câu, không cắt câu
TU = r'<[^>]+>'
ten_the = lambda t: re.match(r"</?(\w+)", t)[1].lower()
thieu, dung, goc_D = {}, set(), set()

# địa chỉ sau tên miền: trang thường có đuôi .html, trang trong blog/ thì không
def _dc(t): return t if not t or t.startswith("blog/") else f"{t}.html"
def vi(tep): return "" if tep in ("index", "404") else "blog/" if tep == "blog/index" else _dc(tep)
def duong(tep): return "en/" + _dc(TEP[tep])
def tep_en(tep): return "blog/index" if tep == "blog/index" else TEP[tep] or tep
NGUOC = {vi(t): t for t in TEP if t != "404"}
THANG = "January February March April May June July August September October November December".split()

def _tra(k):
    if k in D: dung.add(k); return D[k]
    if k in GIU or not re.search(r"[^\W\d_]", k) or re.fullmatch(r"[A-Z]?\d{3,}", k): return k
    for mau, f in MAU:
        m = re.fullmatch(mau, k)
        if m: return f(m)
def tra(k, noi=""):
    r = _tra(k)
    if r is None: thieu.setdefault(k, noi); return k
    return r
hoa = lambda s: s[0].upper() + s[1:]
MAU = [
    (r"(.+), ảnh (\d+)", lambda m: f"{tra(m[1])}, photo {m[2]}"),
    (r"(.+), ảnh khác", lambda m: f"{tra(m[1])}, another photo"),
    (r"(.+), mã (\w+), tại Khôi Thịnh 2", lambda m: f"{tra(m[1])}, model {m[2]}, at Khôi Thịnh 2"),
    (r"([A-Z]?\d{3,}), (.+)", lambda m: f"{m[1]}, {tra(m[2])}"),
    (r"Khôi Thịnh 2, (\d\d)/(\d\d)/(\d{4})\. Đọc khoảng (\d+) phút\.", lambda m: f"Khôi Thịnh 2, {THANG[int(m[2])-1]} {int(m[1])}, {m[3]}. {m[4]}\u00a0minute\u00a0read."),
    (r"Bộ (\d+)", lambda m: f"Set {m[1]}"),
    (r"Xem kỹ (\w+)", lambda m: f"See {m[1]} up close"),
    (r"(.+)\.", lambda m: (r := _tra(m[1])) and f"{r}."),
]
def nap(cuoi, **so):
    """Điền số vào bảng dịch. Tên từng chiếc trong một bộ giày cưới lấy từ tên cả bộ."""
    for k in [k for k in D if "{" in k]: D[k.format(**so)] = D.pop(k).format(**so)
    goc_D.update(D)
    for k in cuoi:
        a, b = k.split(", "), D.get(k, "").split(", ")
        if len(a) == len(b) == 2:
            for i, j in zip(a, b): D.setdefault(hoa(i), hoa(j))

def _cau(ts, noi):
    s = "".join(ts); dau, duoi = re.match(r"\s*", s)[0], re.search(r"\s*$", s)[0]; than = s.strip()
    k = html.unescape(re.sub(r"\s+", " ", re.sub(TU, lambda m: f"<{'/' if m[0][1] == '/' else ''}{ten_the(m[0])}>", than)).replace("&nbsp;", "\u00a0")).replace("\u00a0", " ")
    r = tra(k, noi); mo = {}
    for t in re.findall(r"<[^/][^>]*>", than): mo.setdefault(ten_the(t), []).append(t)
    assert sorted(re.findall(TU, r)) == sorted(re.findall(TU, k)), f"bản dịch lệch thẻ: {k}"
    ra = "".join(mo[ten_the(p)].pop(0) if p[0] == "<" and p[1] != "/" else p if p[0] == "<" else html.escape(p, quote=False) for p in re.split(f"({TU})", r) if p)
    return dau + ra + duoi

def _doan(ts, noi):
    """ts: chữ và thẻ trong câu, thẻ nào cũng có cặp. Chỉ toàn thẻ nằm cạnh nhau thì dịch từng thẻ, có chữ xen giữa thì dịch cả câu."""
    if not any(t[0] != "<" and t.strip() for t in ts): return "".join(ts)
    sau, nhom = 0, []
    for i, t in enumerate(ts):
        if t[0] != "<":
            if sau == 0 and t.strip(): return _cau(ts, noi)
        elif t[1] == "/":
            sau -= 1
            if sau == 0: nhom[-1].append(i)
        else:
            if sau == 0: nhom.append([i])
            sau += 1
    ra, cu = "", 0
    for a, b in nhom: ra += "".join(ts[cu:a+1]) + _doan(ts[a+1:b], noi) + ts[b]; cu = b + 1
    return ra + "".join(ts[cu:])

def _chay(ts, noi):
    chong, cap = [], set()
    for i, t in enumerate(ts):
        if t[0] != "<": continue
        if t[1] != "/": chong.append(i)
        elif chong and ten_the(ts[chong[-1]]) == ten_the(t): cap |= {chong.pop(), i}
    ra, g = "", []
    for i, t in enumerate(ts):
        if t[0] == "<" and i not in cap: ra += _doan(g, noi) + t; g = []
        else: g.append(t)
    return ra + _doan(g, noi)

def _the(t, noi):
    f = lambda m: f'{m[1]}="{html.escape(tra(html.unescape(m[2]), noi))}"'
    if re.match(r'<meta (name="description"|property="og:(title|description)")', t): return re.sub(r'(content)="([^"]*)"', f, t)
    t = re.sub(r'\b(alt|aria-label)="([^"]+)"', f, t)
    t = re.sub(r'srcset="[^"]*"', lambda m: m[0].replace("img/", "/img/"), t)
    t = re.sub(r'\b(src|href)="((?:img/|fonts/|style\.css|app\.js|do\.js|logo)[^"]*)"', r'\1="/\2"', t)
    t = re.sub(r'\bhref="(/?)([\w-]+)\.html', lambda m: f'href="{m[1]}{TEP[m[2]] or "index"}.html' if m[2] in TEP else m[0], t)
    t = re.sub(r'\bhref="(blog/[\w-]+)"', lambda m: f'href="{TEP[m[1]]}"', t)
    return t.replace('href="tel:0', 'href="tel:+84')

def dich(tep, h, url):
    def ma(m):
        mo, than = m[1], m[2]
        if 'id="du-lieu"' in mo:
            d = json.loads(than)
            for g in d.values(): g.update(ten=tra(g["ten"], tep), mota=tra(g["mota"], tep), lon="/" + g["lon"], goc=[[f, tra(a, tep)] for f, a in g["goc"]])
            than = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
        elif "BreadcrumbList" in than:
            d = json.loads(than)
            for b in d["itemListElement"]: b.update(name=tra(b["name"], tep), item=f"{url}/{duong(NGUOC[b['item'][len(url)+1:]])}")
            than = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        elif "BlogPosting" in than:
            d = json.loads(than); d.update(headline=tra(d["headline"], tep), description=tra(d["description"], tep), inLanguage="en", mainEntityOfPage=f"{url}/{duong(tep)}")
            than = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        return f"{_the(mo, tep)}{than}</script>"
    kho = []
    h = re.sub(r"(<script[^>]*>)(.*?)</script>", lambda m: (kho.append(ma(m)), f"<!--{len(kho)-1}-->")[1], h, flags=re.S)
    ra, g = "", []
    for t in re.split(r"(<!--.*?-->|<[^>]+>)", h, flags=re.S):
        if not t: continue
        if t[0] == "<" and (t[1] == "!" or ten_the(t) not in NOI): ra += _chay(g, tep) + (t if t[1] in "!/" else _the(t, tep)); g = []
        else: g.append(_the(t, tep) if t[0] == "<" and t[1] != "/" else t)
    ra += _chay(g, tep)
    ra = re.sub(r"<!--(\d+)-->", lambda m: kho[int(m[1])], ra)
    ra = ra.replace('<html lang="vi">', '<html lang="en">').replace('content="vi_VN"', 'content="en_US"').replace('<base href="/">', '<base href="/en/">').replace('href="/#', 'href="/en/#')
    for t in TEP:  # ảnh khi chia sẻ link bài blog có chữ, nên mỗi thứ tiếng một ảnh
        if t[:5] == "blog/" and t != "blog/index": ra = ra.replace(f"img/og-{t[5:]}.jpg", f"img/og-{TEP[t][5:]}.jpg")
    cu, moi = f"{url}/{vi(tep)}", f"{url}/{duong(tep)}"
    return re.sub(r'(<link rel="canonical" href|<meta property="og:url" content)="' + re.escape(cu) + '"', rf'\1="{moi}"', ra)

def kiem():
    if thieu: raise SystemExit("THIẾU BẢN TIẾNG ANH, thêm vào D trong tieng_anh.py:\n" + "\n".join(f"  [{n}] {k}" for k, n in thieu.items()))
    return sorted(k for k in goc_D if k not in dung)
