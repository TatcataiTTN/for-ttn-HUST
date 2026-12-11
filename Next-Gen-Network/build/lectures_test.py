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

d = drv(1400, 1000)
d.get(f"{BASE}/vi/giang-slide/index.html"); time.sleep(1.5)
ok(d.execute_script("return !!document.querySelector('a.mod-card[href=\"L04.html\"]')"), "trang mục lục: thiếu thẻ L04")
d.get(L04); time.sleep(2.5)
logs = [l for l in d.get_log("browser") if l["level"] == "SEVERE" and "favicon" not in l["message"]]
ok(not logs, f"console có lỗi: {[l['message'][:150] for l in logs][:2]}")
n = d.execute_script("return document.querySelectorAll('.lslide').length"); ok(n == 50, f"kỳ vọng 50 thẻ slide, có {n}")
d.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'})")
for _ in range(60):
    if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"): break
    time.sleep(0.5)
ok(d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"), "có ảnh slide không tải được")
ok(d.execute_script("return document.querySelectorAll('.katex-error').length") == 0, "có .katex-error")
ok(d.execute_script("return document.querySelectorAll('.lslide .katex').length") > 10, "KaTeX chưa dựng công thức")
ok(d.execute_script("return [].every.call(document.querySelectorAll('.tocgrid a'),function(a){return !!document.querySelector(a.getAttribute('href'))})"), "mục lục trỏ tới thẻ không có")
ok(d.execute_script("return document.querySelectorAll('.lslide .tag.okt').length") == 15, "kỳ vọng 15 nhãn đã kiểm bằng máy")
ok(d.execute_script("return document.querySelectorAll('a.cite').length") > 20, "trích dẫn [Sxx] chưa thành liên kết")
shot(d, "01-dau-trang.png")
import urllib.request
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
ok(box() and cnt() == "1 / 50", f"lightbox không mở ở 1 / 50 ({cnt()})")
ok(d.execute_script("return document.body.style.overflow") == "hidden", "lightbox không khóa cuộn nền")
img_fit = d.execute_script("var i=document.querySelector('.lbx-img').getBoundingClientRect();return i.bottom<=innerHeight+1&&i.right<=innerWidth+1")
ok(img_fit, "ảnh trong lightbox tràn màn hình")
shot(d, "03-lightbox.png")
act = webdriver.ActionChains(d)
act.send_keys(Keys.ARROW_RIGHT).perform(); time.sleep(0.3); ok(cnt() == "2 / 50", f"→ không sang slide 2 ({cnt()})")
act.send_keys(Keys.END).perform(); time.sleep(0.3); ok(cnt() == "50 / 50", f"End không tới slide cuối ({cnt()})")
act.send_keys(Keys.ARROW_LEFT).perform(); time.sleep(0.3); ok(cnt() == "49 / 50", f"← không lùi ({cnt()})")
d.execute_script("document.querySelector('.lbx-prev').click()"); time.sleep(0.3); ok(cnt() == "48 / 50", "nút ‹ không lùi")
act.send_keys(Keys.HOME).perform(); time.sleep(0.3); ok(cnt() == "1 / 50", "Home không về slide đầu")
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
