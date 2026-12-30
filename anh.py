"""Xử lý ảnh: anh-goc/*.jpg -> site/img/*.webp
- ke-*: giày đơn mũi quay trái, tách nền, viền trắng mảnh, giữ bóng đổ thật
- cuoi-*: bộ sưu tập giày cưới (thư mục Drive "Ảnh giày cưới Chung Đôi")
- goc-*: các góc chụp studio; chan-*: ảnh lên chân; tiem-*: ảnh chụp thật trong cửa hàng
Cần: pillow numpy opencv-python-headless"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
from PIL import Image
R = pathlib.Path(__file__).parent; G = R/"anh-goc"; O = R/"site"/"img"
# mã: (ảnh trên kệ, chiếc cần lấy nếu ảnh có hai chiếc, các góc chụp)
GIAY = {
 "9189":  ("studio26", "trai", ["studio25", "studio26"]),
 "c5386": ("studio49", "", ["studio46", "studio47", "studio50"]),
 "c5387": ("studio62", "", ["studio55", "studio58", "studio56"]),
 "r0815": ("studio94", "trai", ["studio91", "studio93", "studio94"]),
 "r0555": ("studio84", "", ["studio82", "studio83", "studio85"]),
 "b221":  ("studio36", "", ["studio37", "studio34", "studio35"]),
 "b222":  ("studio42", "", ["studio42", "studio44", "studio43"]),
 "b198":  ("studio27", "", ["studio31", "studio28", "studio29"]),
}
CHAN = {"c5386": "studio53", "c5387": "studio63", "r0555": "studio90", "r0815": "studio99"}
TIEM = {"giay-tay": "shop12", "sapo": "shop30", "dep-nam": "shop26", "sneaker": "shop68", "cao-got": "shop53", "bup-be": "shop66", "be-gai": "shop43"}

# Trang giày tây, giày nữ, giày bata, túi xách: ảnh từ thư mục Drive "Photoroom" (pr + số ảnh), kèm khung cắt trái, trên, phải, dưới.
# Không dùng ảnh thấy rõ logo giống thương hiệu lớn.
NHOM = {
 "tay-len-chan": ("studio63", None), "nu-quai-hau": ("pr9697", None), "nu-cao-got": ("pr7517", None), "nu-quai-cai": ("pr7519", None),
 "nu-sandal-cao": ("pr9074", None), "nu-de-xuong": ("pr9273", (.0, .1, 1, .95)), "nu-dep": ("pr9055", None), "nu-sandal-thap": ("pr8451", None),
 "bata-tuong": ("pr9287", (.18, .0, 1, .82)), "bata-nu": ("pr9286", (0, .03, .82, .74)), "bata-be": ("pr7555", (.06, .46, 1, 1)),
 "tui-quai-kim": ("pr9713", None), "tui-nau": ("pr9700", (.2, 0, 1, .44)), "tui-trang": ("pr9952", (.3, 0, 1, .42)), "tui-deo": ("pr9690", (.4, .12, 1, .54)), "tui-be": ("pr8829", (.6, .385, 1, .625)),
}

def save(im, name, widths, q=80):
    for w in widths:
        w = min(w, im.width); a = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
        a.save(O/f"{name}-{w}.webp", quality=q, method=5)

# mép trên bắt sáng gần bằng nền: cần ngưỡng sát hơn và vùng tìm rộng hơn
NGUONG = {"b198": .965, "c5386": .95}; TIM = {"b198": 221, "c5386": 121}
VIEN = {1200: 6, 400: 4}  # (trình duyệt giữ ảnh rất lâu: đổi hình thì phải đổi tên tệp) bề dày viền trắng quanh giày, tính theo px của từng cỡ ảnh
E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))

def tach(job):
    ma, (f, chiec, _) = job
    a = np.asarray(Image.open(G/f"{f}.jpg").convert("RGB")).astype(np.float32); mx = a.max(2); H, W = mx.shape
    bg = cv2.GaussianBlur(cv2.morphologyEx(cv2.resize(mx, (W//8, H//8), interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((151, 151), np.uint8)), (0, 0), 20)
    bg = np.clip(cv2.resize(bg, (W, H)), 200, 255); mn = a.min(2); sat = mx-mn
    # lõi giày: phần tối hoặc có màu rõ
    core = cv2.morphologyEx(((mn < 120) | ((sat > 38) & (mn < 200))).astype(np.uint8), cv2.MORPH_CLOSE, E(15))
    n, lab, st, ce = cv2.connectedComponentsWithStats(core); to = [i for i in range(1, n) if st[i, 4] > 50000]
    k = min(to, key=lambda i: ce[i][0]) if chiec == "trai" else max(to, key=lambda i: st[i, 4])
    dac = lambda m: cv2.drawContours(np.zeros_like(m), [max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)], -1, 1, -1)
    fg = dac((lab == k).astype(np.uint8))
    # nới lên phần da bắt sáng, không nới xuống dưới đế vì dưới đó là bóng đổ
    kh = cv2.morphologyEx(((mx < bg*NGUONG.get(ma, .86)) | (sat > 22)).astype(np.uint8), cv2.MORPH_CLOSE, E(9))
    kh = cv2.drawContours(np.zeros_like(kh), cv2.findContours(kh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 1, -1)
    day = np.where(fg.any(0), H-1-fg[::-1].argmax(0), -1); gan = cv2.dilate(fg, E(TIM.get(ma, 61)))
    fg |= kh & gan & (np.arange(H)[:, None] <= day[None, :]).astype(np.uint8)
    if ma in ("c5387", "c5386"): fg |= ((mx < bg*.8) & (np.arange(W)[None, :] < np.where(fg.any(0))[0].min()+70)).astype(np.uint8) & gan  # mũi đế
    fg = dac(cv2.morphologyEx(cv2.morphologyEx(fg, cv2.MORPH_CLOSE, E(7)), cv2.MORPH_OPEN, E(7))); x, y, w, h = cv2.boundingRect(fg)
    than = cv2.GaussianBlur(cv2.erode(fg, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1)
    bong = np.clip((bg*.965-mx)/(bg*.965), 0, 1); khac = np.isin(lab, [i for i in to if i != k]).astype(np.uint8)
    if khac.any(): bong *= np.clip((cv2.distanceTransform(1-khac, cv2.DIST_L2, 5)-cv2.distanceTransform(1-fg, cv2.DIST_L2, 5))/60, 0, 1)
    px, py = int(w*.06), int(h*.1); x0, x1, y0, y1 = max(0, x-px), min(W, x+w+px), max(0, y-py), min(H, y+h+py)
    yy, xx = np.mgrid[0:H, 0:W]; bong *= np.clip(np.minimum.reduce([(xx-x0)/(px+1), (x1-xx)/(px+1), (y1-yy)/(py+1), (yy-y0)/(py+1)])*1.6, 0, 1)
    y1 = y0+int((y1-y0)*.955)
    # mọi đôi cùng một khung 1200x690, đế nằm cùng một mức để đứng thẳng hàng trên kệ
    for cw, day_vien in VIEN.items():
        ch = round(cw*690/1200); s = min(cw/(x1-x0), ch/(y1-y0)); size = (round((x1-x0)*s), round((y1-y0)*s)); ox, oy = (cw-size[0])//2, ch-size[1]
        def dat(m):
            r = cv2.resize(m[y0:y1, x0:x1].astype(np.float32), size, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
            o = np.zeros((ch, cw)+m.shape[2:], np.float32); o[oy:oy+size[1], ox:ox+size[0]] = r; return np.clip(o, 0, 255)
        t, b, c = dat(than), dat(bong), dat(a); t, b = np.minimum(t, 1), np.minimum(b, 1)
        ngoai = cv2.resize(cv2.GaussianBlur(t, (0, 0), cw/800), None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR)
        d = cv2.distanceTransform((ngoai < .5).astype(np.uint8), cv2.DIST_L2, 5)/4; v = cv2.resize(np.clip(day_vien-d+.5, 0, 1), (cw, ch), interpolation=cv2.INTER_AREA)
        # chồng lớp: bóng đổ, viền trắng, giày
        al = v+(1-v)*b; rgb = 255*v[..., None]*np.ones(3, np.float32); al2 = t+(1-t)*al; rgb = c*t[..., None]+rgb*(1-t)[..., None]
        out = np.dstack([rgb/np.maximum(al2, 1e-4)[..., None], al2*255])
        Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(O/f"ke-{ma}-{cw}.webp", quality=86, method=5)
    return ma, (w, h)

def goc(job):
    name, f, widths, box = job
    im = Image.open(G/f"{f}.jpg").convert("RGB")
    if box: im = im.crop([round(b*s) for b, s in zip(box, im.size*2)])
    save(im, name, widths, 78); return name, im.size

def og_bai(ten, f, box, chu):
    """Ảnh khi chia sẻ link một bài blog: tựa bài bên trái, ảnh bên phải."""
    from PIL import ImageDraw, ImageFont
    im = Image.new("RGB", (1200, 630), "#7E0E12"); p = Image.open(G/f"{f}.jpg").convert("RGB"); p = p.crop([round(b*s) for b, s in zip(box, p.size*2)]); w = 500; h = round(p.height*w/p.width); a = round((h-630)*.55)
    im.paste(p.resize((w, h), Image.LANCZOS).crop((0, a, w, a+630)), (1200-w, 0)); d = ImageDraw.Draw(im); co = 112; ttf = str(pathlib.Path(__file__).parent.parent/"khoithinh2-landing"/"assets"/"fonts"/"UTM-Swiss-721-Black-Condensed.ttf")
    while max(d.textlength(c.upper(), ImageFont.truetype(ttf, co)) for c in chu) > 600: co -= 2
    cao = round(co*1.17); y = (540-cao*len(chu))//2 + 10
    for i, c in enumerate(chu): d.text((52, y+i*cao), c.upper(), "#FFF7EC", ImageFont.truetype(ttf, co))
    d.text((54, 556), "khoithinh2.vn", "#FFF7EC", ImageFont.truetype(ttf, 34)); im.save(O/f"og-{ten}.jpg", quality=86)
OG_BAI = [("giay-tet-cho-be", "pr8433-sach", (0, .035, 1, .99), ["Chọn giày", "Tết cho bé"]), ("choosing-tet-shoes-for-kids", "pr8433-sach", (0, .035, 1, .99), ["Choosing", "Tết shoes for", "your child"]),
  ("chon-giay-cuoi", "cuoi-6422", (0, 0, .91, 1), ["Chọn giày cưới", "để đi tới", "bàn tiệc cuối", "vẫn êm chân"]), ("choosing-wedding-shoes", "cuoi-6422", (0, 0, .91, 1), ["Wedding shoes", "that still feel", "good at the", "last table"])]

if __name__ == "__main__":
    O.mkdir(parents=True, exist_ok=True); chi = sys.argv[1:]  # vd: python anh.py ke cuoi
    jobs = [(f"goc-{m}-{i+1}", f, [560, 1000], None) for m, (_, _, fs) in GIAY.items() for i, f in enumerate(fs)]
    jobs += [(f"chan-{m}", f, [500, 900], None) for m, f in CHAN.items()]
    jobs += [(f"tiem-{m}", f, [700, 1400], None) for m, f in TIEM.items()]
    jobs += [(p.stem, p.stem, [480, 960], None) for p in sorted(G.glob("cuoi-*.jpg"))]
    jobs += [("mat-tien", "shop7", [900, 2000], (0, .04, 1, .9)), ("tui", "shop0", [700, 1300], (0, .12, 1, 1))]
    jobs += [("ls-chinh-dien", "shop3", [900, 2000], (0, .1, .965, .95)), ("ls-goc-duong", "shop5", [700, 1400], (0, .13, .965, .97)), ("ls-bang-hieu", "shop8", [700, 1400], (0, .02, 1, .8)), ("ls-2024", "cu2024", [900, 1800], None), ("ls-bien-cu", "cu2024", [640, 1280], (100/2560, 270/1920, 1380/2560, 1290/1920))]
    jobs += [(f"nh-{m}", f, [700, 1400], box) for m, (f, box) in NHOM.items()]
    jobs += [("bl-cuoi-dau", "cuoi-6422", [700, 1400], (0, 0, .91, 1)), ("bl-cuoi-chu-re", "cuoi-6452", [550, 1100], (.03, .09, .885, .89)), ("bl-cuoi-co-dau", "cuoi-6472", [550, 1100], (0, .06, 1, 1)),
      ("bl-be-dau", "pr8433-sach", [700, 1400], (0, .035, 1, .99)), ("bl-be-quai", "pr0574", [450, 900], (.2, .325, .5214, .5661))]  # ảnh trong bài blog
    if chi: jobs = [j for j in jobs if j[0].split("-")[0] in chi]
    with ProcessPoolExecutor(6) as ex:
        a = ex.map(tach, GIAY.items() if not chi or "ke" in chi else []); b = ex.map(goc, jobs)
        for x in a: print(*x)
        for x in b: pass
    if not chi or "bl" in chi:
        for x in OG_BAI: og_bai(*x)
    if chi: sys.exit()
    og = Image.open(G/"shop7.jpg").convert("RGB").crop((0, 100, 2000, 1150)).resize((1200, 630), Image.LANCZOS); og.save(O/"og.jpg", quality=84)
    og = Image.open(G/"shop3.jpg").convert("RGB"); og.crop((0, 240, 2316, 1456)).resize((1200, 630), Image.LANCZOS).save(O/"og-lich-su.jpg", quality=84)
    for t, f, y in (("giay-tay", "studio63", .3), ("giay-nu", "pr9697", .22), ("giay-bata", "pr9287", .25), ("tui-xach", "pr9713", .0)):
        og = Image.open(G/f"{f}.jpg").convert("RGB"); W, H = og.size; h = round(W*630/1200); a = round(y*H); og.crop((0, a, W, a+h)).resize((1200, 630), Image.LANCZOS).save(O/f"og-{t}.jpg", quality=84)
    print(len(list(O.glob("*"))), "ảnh,", sum(p.stat().st_size for p in O.glob("*"))//1024, "KB")
