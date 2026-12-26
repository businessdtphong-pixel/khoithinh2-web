"""Xem thử site/ ở máy với đúng lớp chặn, luật chuyển link cũ và trang 404 trong nginx.conf: python xem.py [cổng]"""
import http.server, pathlib, re, sys, urllib.parse
R = pathlib.Path(__file__).parent; C = (R/"nginx.conf").read_text(encoding="utf-8")
DAU = [(a, b) for a, b in re.findall(r'^\s*add_header (\S+) "?(.*?)"? always;', C, re.M) if a != "Strict-Transport-Security"]
bang = lambda t: re.search(r"map \$\w+ \$" + t + r" \{(.*?)\n\}", C, re.S)[1]
CU = [(re.compile(a), b) for a, b in re.findall(r"^\s*~(\S+)\s+(\w+);", bang("link_cu"), re.M)]
gia = lambda t: {a: b.strip('"') for a, b in re.findall(r'^\s*(\w+)\s+(\S+);', bang(t), re.M)}
TRANG, CHO = gia("trang_moi"), gia("cho_dung")
class M(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "application/javascript", ".webp": "image/webp", ".woff2": "font/woff2"}
    def __init__(s, *a): super().__init__(*a, directory=str(R/"site"))
    def end_headers(s):
        for a, b in DAU: s.send_header(a, b)
        s.send_header("Cache-Control", "no-store"); super().end_headers()
    def do_GET(s):
        u = urllib.parse.urlsplit(s.path); k = next((b for r, b in CU if r.search(urllib.parse.unquote(u.path))), "")
        if k:
            s.send_response(301); s.send_header("Location", TRANG[k] + ("?" + u.query if u.query else "") + CHO.get(k, "")); s.send_header("Content-Length", "0"); return s.end_headers()
        if re.match(r"/(en/)?blog/", u.path) and (R/"site"/(u.path[1:] + ".html")).is_file(): s.path = u.path + ".html"
        super().do_GET()
    def send_error(s, code, *a):
        if code not in (403, 404): return super().send_error(code, *a)
        b = (R/("site/en/404.html" if s.path.startswith("/en/") else "site/404.html")).read_bytes(); s.send_response(404); s.send_header("Content-Type", "text/html; charset=utf-8"); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer.request_queue_size = 128  # trang nhiều ảnh, mặc định chỉ nhận 5 kết nối chờ
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 5199), M).serve_forever()
