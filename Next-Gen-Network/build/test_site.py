# -*- coding: utf-8 -*-
"""Kiểm thử toàn site. Cần server cục bộ: python3 -m http.server 8761 (chạy ở thư mục Next-Gen-Network). Dùng: python3 test_site.py [BASE_URL]
Phần A (tĩnh): HTML parse, liên kết tương đối tồn tại, neo trích dẫn #ref-Sxx có ở trang tham khảo.
Phần B (Chrome): console sạch, ảnh không hỏng, KaTeX hiển thị, tám công cụ khớp Python, quiz, ngân hàng, thuật ngữ, bảng nắm vững."""
import html.parser, json, math, pathlib, re, sys, time, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import phys as P
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8761").rstrip("/")
fails, passes = [], 0
def ok(cond, msg):
    global passes
    if cond: passes += 1
    else: fails.append(msg); print("  LỖI:", msg)
pages = sorted(set(ROOT.glob("vi/**/index.html")) | set(ROOT.glob("vi/giang-slide/*.html"))) + [ROOT / "index.html"]
# ---------- A. tĩnh ----------
class L(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.links, s.ids = [], set()
    def handle_starttag(s, t, a):
        d = dict(a)
        for k in ("href", "src"):
            if d.get(k): s.links.append((t, d[k]))
        if d.get("id"): s.ids.add(d["id"])
ids_by_page, links_by_page = {}, {}
for pg in pages:
    p = L()
    try: p.feed(pg.read_text(encoding="utf-8")); ok(True, "")
    except Exception as e: ok(False, f"HTML không parse {pg}: {e}")
    ids_by_page[pg], links_by_page[pg] = p.ids, p.links
n_links = 0
for pg, links in links_by_page.items():
    for t, u in links:
        if re.match(r"(https?:|mailto:|data:|javascript:|//)", u): continue
        n_links += 1; path, _, frag = u.partition("#"); path = path.split("?")[0]
        tgt = pg if not path else (pg.parent / urllib.parse.unquote(path)).resolve()
        if tgt.is_dir(): tgt = tgt / "index.html"
        if not tgt.exists(): ok(False, f"{pg.relative_to(ROOT)}: {t} trỏ tới tệp không có: {u}"); continue
        if frag and tgt.suffix == ".html":
            if tgt not in ids_by_page:
                q = L(); q.feed(tgt.read_text(encoding="utf-8")); ids_by_page[tgt] = q.ids
            ok(frag in ids_by_page[tgt], f"{pg.relative_to(ROOT)}: neo #{frag} không có trong {tgt.relative_to(ROOT)}")
print(f"A. {len(pages)} trang, {n_links} liên kết/tài nguyên tương đối đã kiểm")
refs = ROOT / "vi/modules/99-tai-lieu-tham-khao/index.html"
cites = set(); 
for pg in pages:
    cites |= set(re.findall(r'class="cite" href="[^"]*#ref-(S\d{2})"', pg.read_text(encoding="utf-8")))
ok(all(f"ref-{c}" in ids_by_page[refs] for c in cites), "có trích dẫn trỏ tới nguồn không có ở trang tham khảo")
print(f"   {len(cites)} nguồn được trích, tất cả có mục ở trang tham khảo")
# ---------- B. Chrome ----------
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
o = Options(); o.add_argument("--headless=new"); o.add_argument("--window-size=1400,1000"); o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
d = webdriver.Chrome(options=o)
def load(url, wait=2.0): d.get(url); time.sleep(wait)
def setv(i, v): d.execute_script("var e=arguments[0];e.value=arguments[1];e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));", d.find_element("css selector", i), str(v))
def raw(rid, scope=".sim"): return float(d.execute_script("return document.querySelector(arguments[0]+' #'+arguments[1]).dataset.raw", scope, rid))
def close(a, b, tol=1e-6): return abs(a - b) <= tol * max(1, abs(b))
slugs = sorted(p.parent.name for p in (ROOT / "vi/modules").glob("*/index.html"))
for pg in pages:
    rel = pg.relative_to(ROOT).as_posix(); url = f"{BASE}/{rel}" if rel != "index.html" else f"{BASE}/"
    load(url, 2.5)
    logs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    ok(not logs, f"{rel}: console có lỗi: {[l['message'][:160] for l in logs][:2]}")
    d.execute_script("[].forEach.call(document.images,function(i){i.loading='eager';})"); time.sleep(1.2)
    broken = d.execute_script("return [].filter.call(document.images,function(i){return !i.complete||i.naturalWidth===0}).map(function(i){return i.src})")
    ok(not broken, f"{rel}: ảnh hỏng {broken[:2]}")
    ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, f"{rel}: có .katex-error")
    if rel.startswith("vi/modules/") and "99-" not in rel:
        ok(d.execute_script("return document.querySelectorAll('.katex').length") > 0, f"{rel}: KaTeX chưa hiển thị công thức")
print(f"B1. {len(pages)} trang: console, ảnh, KaTeX đã kiểm")
# công cụ tương tác so với Python
def mod(s): return f"{BASE}/vi/modules/{s}/index.html"
load(mod("01-bai-toan-goc")); setv("#hm", 100); setv("#hk", 550)
ok(close(raw("d1"), P.horizon_km(100)) and close(raw("d3"), P.max_ground_range(550)), "widget horizon lệch Python")
load(mod("02-quy-dao-chuyen-dong"))
for h, e in ((550, 25), (340, 20), (1150, 30)):
    setv("#h", h); setv("#e", e)
    ok(all(close(raw(k), v) for k, v in (("v", P.v_circ(h)), ("T", P.period_min(h)), ("cap", P.cap_radius(h, e)), ("vis", P.visible_s(h, e)), ("nmin", P.n_min(h, e)), ("rtt", P.rtt_lb_ms(h)), ("opd", P.orbits_per_day(h)))), f"widget orbit lệch Python ở h={h}, e={e}")
load(mod("04-song-tan-so-suy-hao"))
setv("#f", 12); setv("#d", 550); setv("#R", 50); setv("#pol", "H"); setv("#el", 45); setv("#L", 3)
k, a = P.rain_kalpha(12, "H", 45)
ok(close(raw("fs"), P.fspl_db(12, 550)) and close(raw("g"), k * 50 ** a) and close(raw("tot"), k * 50 ** a * 3) and close(raw("k"), k), "widget link lệch Python (H)")
setv("#pol", "C"); k, a = P.rain_kalpha(12, "C", 45)
ok(close(raw("g"), k * 50 ** a), "widget link lệch Python (phân cực tròn)")
setv("#f", 20); ok(close(raw("fs"), P.fspl_db(20, 550)), "widget link lệch Python ở 20 GHz")
load(mod("05-mang-pha-da-truy-nhap"))
for n_, dl, dp in ((16, 0.5, 60), (8, 0.75, -90), (32, 1.0, 60)):
    setv("#n", n_); setv("#dl", dl); setv("#dp", dp); st = P.steer_deg(dp, dl)
    ok(close(raw("st"), st) and close(raw("bw"), 0.886 / (n_ * dl * math.cos(math.radians(st))) * 180 / math.pi), f"widget array lệch Python ở N={n_}, d={dl}, dphi={dp}")
setv("#n", 16); setv("#dl", 1.0); setv("#dp", 60); ok(raw("gl") >= 1, "widget array: d = 1,0 lẽ ra có búp phụ")
setv("#dl", 0.5); setv("#dp", 60); ok(raw("gl") == 0, "widget array: d = 0,5 không được có búp phụ")
load(mod("06-doppler-chuyen-giao"))
for f_, h, e in ((12, 550, 25), (20, 600, 0), (2, 340, 30)):
    setv("#f", f_); setv("#h", h); setv("#e", e)
    ok(close(raw("dm"), P.doppler_hz(f_ * 1e9, h, e) / 1e3) and close(raw("d0"), P.doppler_hz(f_ * 1e9, h, 0) / 1e3) and close(raw("tp"), P.visible_s(h, e)), f"widget doppler lệch Python ở {f_} GHz, {h} km, {e}°")
load(mod("07-duong-di-laser"))
for dd, h, sf, ss in ((3000, 550, 1, 1), (3000, 550, 1.3, 1.1), (5000, 800, 1, 1.3)):
    setv("#d", dd); setv("#h", h); setv("#sf", sf); setv("#ss", ss); den = 1.47 * sf - ss
    ok(close(raw("tf"), dd * sf * 1.47 / P.C * 1000) and close(raw("ts"), (dd * ss + 2 * h) / P.C * 1000) and (close(raw("dstar"), 2 * h / den) if den > 0 else True), f"widget latency lệch Python ở d={dd}, sf={sf}, ss={ss}")
load(mod("08-nang-luong"))
for h, b in ((485, 0), (485, 60), (1150, 30), (485, 75)):
    setv("#h", h); setv("#b", b)
    ok(all(close(raw(k), v) for k, v in (("df", P.dark_fraction(h, b) * 100), ("dm", P.dark_minutes(h, b)), ("kwh", P.battery_kwh_per_kw(h, b)), ("bc", P.beta_crit_deg(h)))), f"widget eclipse lệch Python ở h={h}, β={b}")
ok(close(raw("pk"), P.solar_kw(104.96, 0.22, 0.9)), "widget eclipse: công suất pin lệch Python")
load(mod("17-vung-phu-san-sang"))
for h, e, fg, b, s, a in ((485, 40, 12, 240, 10, 99.9), (550, 40, 12, 240, 18.7, 96.37), (340, 25, 20, 480, 3, 99.99), (1200, 90, 2, 60, 0, 90)):
    setv("#h", h); setv("#e", e); setv("#f", fg); setv("#b", b); setv("#s", s); setv("#a", a); dd = P.slant_range(h, e)
    ok(all(close(raw(k), v) for k, v in (("d", dd), ("fs", P.fspl_db(fg, dd)), ("fx", P.fspl_exact_db(fg, dd)), ("c", P.shannon_mbps(b, s)), ("n9", P.nines(a)), ("dt", P.downtime_min_year(a)))), f"widget budget lệch Python ở h={h}, e={e}, f={fg}, B={b}, SNR={s}, A={a}")
setv("#h", 485); setv("#e", 40); setv("#f", 12); setv("#b", 240); setv("#s", 10)
ok(d.find_element("css selector", ".sim #fx").text == "171,18" and d.find_element("css selector", ".sim #c").text == "830,3", "widget budget: không ra 171,18 dB và 830,3 Mbit/s như slide D2")
print("B2. 8 công cụ tương tác khớp Python ở nhiều bộ đầu vào")
# quiz, deck, bank, glossary, mastery
load(mod("02-quy-dao-chuyen-dong"))
q = d.execute_script("return JSON.parse(document.querySelector('.quiz script').textContent).items[0]")
opts = d.find_elements("css selector", ".quiz .qitem:first-child .opt")
wrong_i = (q["correct"] + 1) % len(opts); d.execute_script("arguments[0].click()", opts[wrong_i]); time.sleep(0.2)
cls = [e.get_attribute("class") for e in d.find_elements("css selector", ".quiz .qitem:first-child .opt")]
ok("wrong" in cls[wrong_i] and "correct" in cls[q["correct"]], "quiz: chọn sai không tô đúng đáp án")
ok(d.execute_script("return document.querySelector('.quiz .qitem:first-child .explain').classList.contains('show')"), "quiz: không hiện giải thích")
n_items = d.execute_script("return JSON.parse(document.querySelector('.quiz script').textContent).items.length")
for it in range(1, n_items):
    sel = f".quiz .qitem:nth-child({it + 1}) .opt"; items = d.execute_script("return JSON.parse(document.querySelector('.quiz script').textContent).items")
    d.execute_script("document.querySelectorAll(arguments[0])[arguments[1]].click()", sel, items[it]["correct"])
time.sleep(0.2); ok("hoàn thành" in d.find_element("css selector", ".quiz-score").text, "quiz: không báo hoàn thành")
ok(d.execute_script("return localStorage.getItem('ngn-quiz-02')") == str(n_items - 1), "quiz: điểm lưu không đúng (7/8 kỳ vọng)")
# deck
d.execute_script("document.querySelector('.mdeck-next').click()"); time.sleep(0.2)
ok(d.find_element("css selector", ".mdeck-count").text.startswith("2/"), "deck: nút Sau không chuyển slide")
# mục tiêu có ô tích và lưu
d.execute_script("document.querySelector('.obj input[data-obj=\"0\"]').click()"); time.sleep(0.1)
ok("true" in d.execute_script("return localStorage.getItem('ngn-obj-02')"), "mục tiêu: không lưu ô tích")
load(f"{BASE}/vi/index.html", 2.0)
nmods = len(d.execute_script("return JSON.parse(document.getElementById('mastery').dataset.mods)"))
ok(nmods == 17 and d.execute_script("return document.querySelectorAll('#mastery tr').length") == nmods + 1, f"bảng nắm vững: kỳ vọng 17 module, có {nmods}")
ok("1/4" in d.find_element("css selector", "#mastery").text and "7/8" in d.find_element("css selector", "#mastery").text, "bảng nắm vững: không phản ánh tiến độ đã lưu")
load(f"{BASE}/vi/ngan-hang/index.html", 2.5)
ok(d.execute_script("return document.querySelectorAll('#bank .qitem').length") == 10, "ngân hàng: trang đầu không có 10 câu")
d.execute_script("document.querySelector('#bank .qitem .opt').click()"); time.sleep(0.3)
ok(d.execute_script("return Object.keys(JSON.parse(localStorage.getItem('ngn-bank')||'{}')).length") == 1, "ngân hàng: không lưu tiến độ")
load(f"{BASE}/vi/thuat-ngu/index.html", 2.0)
for term, expect in (("ac quy", "Ắc quy"), ("doppler", "Doppler"), ("đề-xi-ben", "dB")):
    setv("#gq", term); time.sleep(0.2); ok(expect in d.find_element("css selector", "#gl-list").text, f"thuật ngữ: tìm “{term}” không ra “{expect}”")
d.quit()
print(f"\nTổng: {passes} phép kiểm đạt, {len(fails)} lỗi")
for f in fails: print(" -", f)
sys.exit(1 if fails else 0)
