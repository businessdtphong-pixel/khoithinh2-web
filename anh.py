"""Xử lý ảnh: anh-goc/*.jpg -> site/img/*.webp
- ke-*: giày đơn, tách nền (nền trong suốt, giữ bóng đổ nhẹ), cắt sát đế để đứng được trên mép kệ
- goc-*: các góc chụp studio; chan-*: ảnh lên chân; tiem-*: ảnh chụp thật trong cửa hàng
Cần: pillow numpy opencv-python-headless"""
import sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
from PIL import Image
R = pathlib.Path(__file__).parent; G = R/"anh-goc"; O = R/"site"/"img"
# mã: (ảnh trên kệ, vùng cắt x0,x1), các góc chụp
GIAY = {
 "9189":  ("studio26", (0, 1), ["studio25", "studio26"]),
 "c5386": ("studio48", (0, 1), ["studio46", "studio47", "studio50"]),
 "c5387": ("studio57", (0, 1), ["studio55", "studio58", "studio56"]),
 "r0815": ("studio92", (0, 1), ["studio91", "studio93", "studio94"]),
 "r0555": ("studio84", (0, 1), ["studio82", "studio83", "studio85"]),
 "b221":  ("studio39", (0, 1), ["studio37", "studio34", "studio35"]),
 "b222":  ("studio41", (0, 1), ["studio42", "studio44", "studio43"]),
 "b198":  ("studio30", (0, 1), ["studio31", "studio28", "studio29"]),
}
CHAN = {"c5386": "studio53", "c5387": "studio63", "r0555": "studio90", "r0815": "studio99"}
TIEM = {"giay-tay": "shop12", "sapo": "shop30", "dep-nam": "shop26", "sneaker": "shop68", "cao-got": "shop53", "bup-be": "shop66", "be-gai": "shop43"}

def save(im, name, widths, q=80):
    for w in widths:
        w = min(w, im.width); a = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
        a.save(O/f"{name}-{w}.webp", quality=q, method=5)

def tach(job):
    ma, (f, (x0, x1), _) = job
    a = np.asarray(Image.open(G/f"{f}.jpg").convert("RGB")); a = a[:, int(x0*2000):int(x1*2000)]
    lum = a.min(axis=2)
    # nền = vùng sáng nối liền với mép ảnh
    bright = (lum > 226).astype(np.uint8); n, lab = cv2.connectedComponents(bright, connectivity=4)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); edge = edge[edge > 0]
    fg = (~np.isin(lab, edge)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg); 
    to = [i for i in range(1, n) if st[i, 4] > 60000]; pick = min(to, key=lambda i: st[i, 0])  # ảnh có 2 chiếc: lấy chiếc bên trái
    fg = (lab == pick).astype(np.uint8); fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    # bỏ bóng/ánh phản chiếu dưới đế: chỉ giữ phần xám tối (đế) ở mép dưới
    dark = (a.max(axis=2) < 80) & (fg > 0)
    H = a.shape[0]; base = np.where(dark.any(0), H-1-dark[::-1].argmax(0), 0)
    yy = np.arange(H)[:, None]; fg = fg*(yy <= base[None, :]+1).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m = cv2.GaussianBlur(cv2.erode(fg, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.1)
    ys, xs = np.where(m > .4); y0, y1, l, r = ys.min(), ys.max(), xs.min(), xs.max()
    im = Image.fromarray(np.dstack([a, (m*255).astype(np.uint8)])[y0:y1+1, l:r+1], "RGBA")
    save(im, f"ke-{ma}", [360, 1300], 84); return ma, im.size

def goc(job):
    name, f, widths, box = job
    im = Image.open(G/f"{f}.jpg").convert("RGB")
    if box: im = im.crop([round(b*s) for b, s in zip(box, im.size*2)])
    save(im, name, widths, 78); return name, im.size

if __name__ == "__main__":
    O.mkdir(parents=True, exist_ok=True)
    jobs = [(f"goc-{m}-{i+1}", f, [560, 1000], None) for m, (_, _, fs) in GIAY.items() for i, f in enumerate(fs)]
    jobs += [(f"chan-{m}", f, [500, 900], None) for m, f in CHAN.items()]
    jobs += [(f"tiem-{m}", f, [700, 1400], None) for m, f in TIEM.items()]
    jobs += [("mat-tien", "shop7", [900, 2000], (0, .04, 1, .9)), ("tui", "shop0", [700, 1300], (0, .12, 1, 1))]
    jobs += [("ls-chinh-dien", "shop3", [900, 2000], (0, .1, .965, .95)), ("ls-goc-duong", "shop5", [700, 1400], (0, .13, .965, .97)), ("ls-bang-hieu", "shop8", [700, 1400], (0, .02, 1, .8))]
    with ProcessPoolExecutor(4) as ex:
        a = ex.map(tach, GIAY.items()); b = ex.map(goc, jobs)
        for x in a: print(*x)
        for x in b: pass
    og = Image.open(G/"shop7.jpg").convert("RGB").crop((0, 100, 2000, 1150)).resize((1200, 630), Image.LANCZOS); og.save(O/"og.jpg", quality=84)
    og = Image.open(G/"shop3.jpg").convert("RGB"); og.crop((0, 240, 2316, 1456)).resize((1200, 630), Image.LANCZOS).save(O/"og-lich-su.jpg", quality=84)
    print(len(list(O.glob("*"))), "ảnh,", sum(p.stat().st_size for p in O.glob("*"))//1024, "KB")
