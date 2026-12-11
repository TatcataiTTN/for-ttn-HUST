# -*- coding: utf-8 -*-
"""In trang Giảng slide ra PDF A4 ngang "slide trái, lời giảng phải" (giao diện sáng, EN + VI, mọi lời giải mở), theo script_pdf.py của skill
build-complete-self-study-system. Cần server: python3 -m http.server 8761 (ở thư mục Next-Gen-Network). Dùng: python3 build/script_pdf.py [L04 ...]"""
import base64, pathlib, shutil, subprocess, sys, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
ROOT = pathlib.Path(__file__).resolve().parents[1]; OUT = ROOT / "data" / "lecture-scripts"; BASE = "http://127.0.0.1:8761/vi/giang-slide/"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import lecture_pages as LP
NAMES = {lid: c[3] for lid, c in LP.CATALOGUE.items() if LP.load(c[0])}   # mọi bài đã soạn
FOOT = '<div style="font:8px Arial;width:100%;text-align:center;color:#666"><span class="title"></span> &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>'
o = Options()
for a in ("--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=1400,1000"): o.add_argument(a)
d = webdriver.Chrome(options=o); OUT.mkdir(parents=True, exist_ok=True)
d.get(BASE + "index.html"); d.execute_script("localStorage.setItem('ngn-theme','light');localStorage.setItem('ngn-lang','\"both\"')")
for lid in (sys.argv[1:] or list(NAMES)):
    d.get(BASE + lid + ".html"); time.sleep(1.5)
    d.execute_script("document.querySelectorAll('img[loading=lazy]').forEach(function(i){i.loading='eager'});document.querySelectorAll('details').forEach(function(x){x.open=true})")
    for _ in range(80):
        if d.execute_script("return [].every.call(document.querySelectorAll('.lpic img'),function(i){return i.complete&&i.naturalWidth>0})"): break
        time.sleep(0.5)
    r = d.execute_cdp_cmd("Page.printToPDF", dict(landscape=False, printBackground=True, paperWidth=11.69, paperHeight=8.27, marginTop=0.35, marginBottom=0.5, marginLeft=0.4, marginRight=0.4,
                                                  displayHeaderFooter=True, headerTemplate="<span></span>", footerTemplate=FOOT))
    out = OUT / (NAMES[lid] + ".pdf"); raw = out.with_suffix(".raw.pdf"); raw.write_bytes(base64.b64decode(r["data"]))
    if shutil.which("gs"):                                    # nén ảnh bằng ghostscript (150 dpi) cho repo nhẹ
        subprocess.run(["gs", "-q", "-sDEVICE=pdfwrite", "-dPDFSETTINGS=/ebook", "-dNOPAUSE", "-dBATCH", "-o", str(out), str(raw)], check=True); raw.unlink()
    else: raw.rename(out)
    print(out.relative_to(ROOT), f"{out.stat().st_size / 1e6:.1f} MB")
d.quit()
