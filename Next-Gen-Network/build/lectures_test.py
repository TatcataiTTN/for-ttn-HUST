# -*- coding: utf-8 -*-
"""Kiểm trang Giảng slide (lecture walkthrough) bằng Chrome thật, theo bộ test của skill build-complete-self-study-system.
Dùng: python3 lectures_test.py [BASE_URL] [thư_mục_ảnh_chụp]   (mặc định http://127.0.0.1:8761, cần server ở thư mục Next-Gen-Network)"""
import base64, os, sys, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8761").rstrip("/")
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
fails, passes = [], 0
def ok(c, msg):
    global passes
    if c: passes += 1
    else: fails.append(msg); print("  LỖI:", msg)
def drv(w, h, mobile=False):
    o = Options(); o.add_argument("--headless=new"); o.add_argument(f"--window-size={w},{h}"); o.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    if mobile: o.add_experimental_option("mobileEmulation", {"deviceMetrics": {"width": w, "height": h, "pixelRatio": 2}})
    return webdriver.Chrome(options=o)
def shot(d, name, full=False):
    if not SHOTS: return
    os.makedirs(SHOTS, exist_ok=True)
    if full:
        hgt = d.execute_script("return Math.min(document.documentElement.scrollHeight, 6000)"); w = d.execute_script("return window.innerWidth")
        d.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", dict(width=w, height=hgt, deviceScaleFactor=1, mobile=False))
    open(os.path.join(SHOTS, name), "wb").write(base64.b64decode(d.execute_cdp_cmd("Page.captureScreenshot", {"format": "png"})["data"]))
    if full: d.execute_cdp_cmd("Emulation.clearDeviceMetricsOverride", {})
L04 = f"{BASE}/vi/giang-slide/L04.html"
import urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lecture_pages as LP                                  # số kỳ vọng lấy từ chính nguồn nội dung
from lectures.dao_sau import DEEP, QX, PARTS

d = drv(1400, 1000)
d.get(f"{BASE}/vi/giang-slide/index.html"); time.sleep(1.5)
for lid in LP.CATALOGUE:
    ok(d.execute_script(f"return !!document.querySelector('a.mod-card[href=\"{lid}.html\"]')"), f"trang mục lục: thiếu thẻ {lid}")
ok(d.execute_script("return !!document.querySelector('a.mod-card[href=\"dao-sau.html\"]')"), "trang mục lục: thiếu thẻ Câu hỏi đào sâu")

# ---- mọi bài: đủ thẻ, đếm đúng, ảnh tải được, không lỗi công thức, đủ câu ôn và câu đào sâu, PDF bản in có
for lid, c in LP.CATALOGUE.items():
    mod = LP.load(c[0]); pages = c[1]
    d.get(f"{BASE}/vi/giang-slide/{lid}.html"); time.sleep(2)
    logs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
    ok(not logs, f"{lid}: console có lỗi: {[l['message'][:150] for l in logs][:2]}")
    ok(d.execute_script("return document.querySelectorAll('.lslide').length") == pages, f"{lid}: kỳ vọng {pages} thẻ slide")
    cnt_l = d.execute_script("var c={};[].forEach.call(document.querySelectorAll('.lslide'),function(s){c[s.dataset.v]=(c[s.dataset.v]||0)+1});return c")
    want = {str(v): sum(1 for s in mod.SLIDES if s["v"] == v) for v in (1, 2, 3)}
    ok(all(cnt_l.get(k, 0) == want[k] for k in want), f"{lid}: đếm mức sai {cnt_l} so với {want}")
    ok(d.execute_script("return document.querySelectorAll('.quiz .qitem').length") == len(mod.QUIZ) + len(QX.get(lid, [])), f"{lid}: số câu ôn tập sai")
    ok(d.execute_script("return document.querySelectorAll('.dq').length") == len(DEEP.get(lid, [])), f"{lid}: số câu đào sâu sai")
    ok(d.execute_script("return document.querySelectorAll('.lslide .tag.okt').length") == sum(len(s["ex"]) for s in mod.SLIDES), f"{lid}: số nhãn đã kiểm bằng máy sai")
    ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, f"{lid}: có .katex-error")
    ok(d.execute_script("return [].every.call(document.querySelectorAll('.tocgrid a'),function(a){return !!document.querySelector(a.getAttribute('href'))})"), f"{lid}: mục lục trỏ tới thẻ không có")
    ok(d.execute_script("return [].every.call(document.querySelectorAll('.dq a[href^=\"#s\"]'),function(a){return !!document.querySelector(a.getAttribute('href'))})"), f"{lid}: câu đào sâu trỏ tới slide không có")
    d.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'})")
    for _ in range(80):
        if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"): break
        time.sleep(0.5)
    ok(d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"), f"{lid}: có ảnh slide không tải được")
    pdf = d.execute_script("var a=[].find.call(document.querySelectorAll('a'),function(x){return /lecture-scripts\\/.*\\.pdf$/.test(x.getAttribute('href')||'')});return a?a.href:''")
    try: st = urllib.request.urlopen(urllib.request.Request(pdf, method="HEAD"), timeout=30).status
    except Exception as e: st = repr(e)
    ok(st == 200, f"{lid}: bản in PDF không tải được: {pdf} ({st})")
    print(f"  {lid}: đã kiểm")

# ---- trang tổng hợp câu hỏi đào sâu: đủ câu, lọc theo bộ phận và theo bài
d.get(f"{BASE}/vi/giang-slide/dao-sau.html"); time.sleep(1.5)
allq = [(lid, dd) for lid in LP.CATALOGUE for dd in DEEP.get(lid, [])]
ok(d.execute_script("return document.querySelectorAll('.dq').length") == len(allq), "dao-sau: số câu sai")
vis = lambda: d.execute_script("return [].filter.call(document.querySelectorAll('.dq'),function(e){return e.style.display!=='none'}).length")
for part in PARTS:
    d.execute_script(f"document.querySelector('#dpart [data-p=\"{part}\"]').click()"); time.sleep(0.15)
    ok(vis() == sum(1 for _, dd in allq if dd["part"] == part), f"dao-sau: lọc bộ phận {part} sai ({vis()})")
d.execute_script("document.querySelector('#dpart [data-p=\"tram-cong\"]').click()"); d.execute_script("document.querySelector('#dlid [data-l=\"L04\"]').click()"); time.sleep(0.15)
ok(vis() == sum(1 for lid, dd in allq if lid == "L04" and dd["part"] == "tram-cong"), "dao-sau: lọc kết hợp bộ phận + bài sai")
ok(d.execute_script("return [].filter.call(document.querySelectorAll('.dgh'),function(h){return h.style.display!=='none'}).length") == 1, "dao-sau: tiêu đề nhóm không ẩn theo bộ lọc")
d.execute_script("document.querySelector('#dpart [data-p=\"\"]').click()"); d.execute_script("document.querySelector('#dlid [data-l=\"\"]').click()"); time.sleep(0.15)
ok(vis() == len(allq), "dao-sau: bỏ lọc không hiện lại đủ")
ok(d.execute_script("return document.querySelectorAll('.dq a.cite').length") > 40, "dao-sau: trích dẫn chưa thành liên kết")
ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, "dao-sau: có .katex-error")
d.execute_script("document.querySelectorAll('.dq details').forEach(function(x){x.open=true})"); time.sleep(0.5)
shot(d, "05-dao-sau.png")
d.get(L04); time.sleep(2.5)
logs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
ok(not logs, f"console có lỗi: {[l['message'][:150] for l in logs][:2]}")
n = d.execute_script("return document.querySelectorAll('.lslide').length"); ok(n == 166, f"kỳ vọng 166 thẻ slide, có {n}")
cnt = d.execute_script("var c={};[].forEach.call(document.querySelectorAll('.lslide'),function(s){c[s.dataset.v]=(c[s.dataset.v]||0)+1});return c")
leg = d.find_element("css selector", ".legend").text
ok(all(f": {cnt[k]}" in leg for k in ("1", "2", "3")), f"chú giải đếm sai: {leg[:120]} so với {cnt}")
ok(d.execute_script("return document.querySelectorAll('.tag.hid').length") == 13, "kỳ vọng 13 nhãn slide cô ẩn")
ok(d.execute_script("return document.querySelectorAll('.quiz .qitem').length") == len(LP.load("L04_mang_quang").QUIZ) + len(QX["L04"]), "L04: số câu ôn tập sai")
def shown(): return d.execute_script("return [].filter.call(document.querySelectorAll('.lslide'),function(s){return s.style.display!=='none'}).length")
d.execute_script("document.querySelector('#filt [data-m=\"2\"]').click()"); time.sleep(0.2); ok(shown() == cnt["2"] + cnt["3"], f"lọc Từ ★★: {shown()}")
d.execute_script("document.querySelector('#filt [data-m=\"3\"]').click()"); time.sleep(0.2); ok(shown() == cnt["3"], f"lọc Chỉ ★★★: {shown()}")
shot(d, "00-loc-3sao.png")
first3 = d.execute_script("return [].find.call(document.querySelectorAll('.lslide'),function(s){return s.style.display!=='none'}).id")
d.execute_script("arguments[0].click()", d.find_element("css selector", "#" + first3 + " a.lpic")); time.sleep(0.6)
ok(d.execute_script("return document.querySelector('.lbx-cnt').textContent") == f"1 / {cnt['3']}", "lightbox không chỉ chạy qua slide đang lọc")
d.execute_script("document.querySelector('.lbx-x').click()"); time.sleep(0.3)
d.execute_script("document.querySelector('#filt [data-m=\"1\"]').click()"); time.sleep(0.2); ok(shown() == 166, "bỏ lọc không hiện lại đủ 166")
d.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'})")
for _ in range(60):
    if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"): break
    time.sleep(0.5)
ok(d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"), "có ảnh slide không tải được")
ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, "có .katex-error")
ok(d.execute_script("return document.querySelectorAll('.lslide .katex').length") > 10, "KaTeX chưa dựng công thức")
ok(d.execute_script("return [].every.call(document.querySelectorAll('.tocgrid a'),function(a){return !!document.querySelector(a.getAttribute('href'))})"), "mục lục trỏ tới thẻ không có")
ok(d.execute_script("return document.querySelectorAll('.lslide .tag.okt').length") == 22, "kỳ vọng 22 nhãn đã kiểm bằng máy")
ok(d.execute_script("return document.querySelectorAll('a.cite').length") > 20, "trích dẫn [Sxx] chưa thành liên kết")
shot(d, "01-dau-trang.png")
pdf = d.execute_script("var a=[].find.call(document.querySelectorAll('a'),function(x){return /lecture-scripts\\/.*\\.pdf$/.test(x.getAttribute('href')||'')});return a?a.href:''")
ok(bool(pdf) and urllib.request.urlopen(urllib.request.Request(pdf, method="HEAD"), timeout=30).status == 200, f"bản in PDF không tải được: {pdf}")
# ngôn ngữ
d.execute_script("document.querySelector('[data-lang-set=en]').click()"); time.sleep(0.2)
ok(d.execute_script("return document.documentElement.getAttribute('data-lang')") == "en" and not d.find_element("css selector", ".sc.vi").is_displayed(), "nút EN không ẩn tiếng Việt")
d.get(L04); time.sleep(1.5)
ok(d.execute_script("return document.documentElement.getAttribute('data-lang')") == "en", "không nhớ lựa chọn EN sau khi tải lại")
d.execute_script("document.querySelector('[data-lang-set=vi]').click()"); time.sleep(0.2)
ok(not d.find_element("css selector", ".sc.en").is_displayed() and d.find_element("css selector", ".sc.vi").is_displayed(), "nút VI không đúng")
d.execute_script("document.querySelector('[data-lang-set=both]').click()"); time.sleep(0.2)
# lời giải
d.execute_script("document.getElementById('solall').click()"); time.sleep(0.2)
ok(d.execute_script("return [].every.call(document.querySelectorAll('details.sol'),function(x){return x.open})"), "nút Lời giải không mở hết")
d.execute_script("document.getElementById('solall').click()"); time.sleep(0.2)
ok(d.execute_script("return [].every.call(document.querySelectorAll('details.sol'),function(x){return !x.open})"), "nút Lời giải không đóng hết")
# một thẻ nặng: slide 57 có hai bài tập, mở lời giải
d.execute_script("document.querySelectorAll('#s57 details.sol').forEach(function(x){x.open=true});document.getElementById('s57').scrollIntoView()"); time.sleep(0.8)
shot(d, "02-the-slide57.png")
# trình chiếu ảnh
d.execute_script("document.getElementById('s2').scrollIntoView()"); time.sleep(0.3)
d.execute_script("arguments[0].click()", d.find_element("css selector", "#s2 a.lpic")); time.sleep(0.6)   # ảnh sticky: Selenium tính sai tọa độ, bấm bằng element.click()
box = lambda: d.execute_script("var b=document.querySelector('.lbx');return b&&!b.hidden")
cnt = lambda: d.execute_script("var c=document.querySelector('.lbx-cnt');return c?c.textContent:''")
ok(box() and cnt() == "2 / 166", f"lightbox không mở ở 2 / 166 ({cnt()})")
ok(d.execute_script("return document.body.style.overflow") == "hidden", "lightbox không khóa cuộn nền")
img_fit = d.execute_script("var i=document.querySelector('.lbx-img').getBoundingClientRect();return i.bottom<=innerHeight+1&&i.right<=innerWidth+1")
ok(img_fit, "ảnh trong lightbox tràn màn hình")
shot(d, "03-lightbox.png")
act = webdriver.ActionChains(d)
act.send_keys(Keys.ARROW_RIGHT).perform(); time.sleep(0.3); ok(cnt() == "3 / 166", f"→ không sang slide 3 ({cnt()})")
act.send_keys(Keys.END).perform(); time.sleep(0.3); ok(cnt() == "166 / 166", f"End không tới slide cuối ({cnt()})")
act.send_keys(Keys.ARROW_LEFT).perform(); time.sleep(0.3); ok(cnt() == "165 / 166", f"← không lùi ({cnt()})")
d.execute_script("document.querySelector('.lbx-prev').click()"); time.sleep(0.3); ok(cnt() == "164 / 166", "nút ‹ không lùi")
act.send_keys(Keys.HOME).perform(); time.sleep(0.3); ok(cnt() == "1 / 166", "Home không về slide đầu")
act.send_keys(Keys.ESCAPE).perform(); time.sleep(0.3); ok(not box() and d.execute_script("return document.body.style.overflow") == "", "Esc không đóng lightbox hoặc không mở lại cuộn")
d.quit()
# điện thoại
m = drv(390, 844, mobile=True)
m.get(L04); time.sleep(2.5)
ok(m.execute_script("return document.documentElement.scrollWidth <= window.innerWidth + 1"), "điện thoại: tràn ngang")
m.execute_script("document.getElementById('s125').scrollIntoView()"); time.sleep(0.8)
shot(m, "04-dien-thoai-s125.png")
m.quit()
print(f"\nTrang Giảng slide: {passes} phép kiểm đạt, {len(fails)} lỗi")
for f in fails: print(" -", f)
sys.exit(1 if fails else 0)
