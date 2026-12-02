# -*- coding: utf-8 -*-
"""Chụp từng slide của một module bằng CDP (đúng vùng .mdeck-canvas-wrap, kể cả khi ngoài khung nhìn) và ghép bảng xem nhanh.
Dùng: python3 shoot_slides.py URL thư_mục_ra [chỉ_số_slide,...]   (chỉ số bắt đầu từ 1)"""
import base64, os, sys, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
url, out = sys.argv[1], sys.argv[2]; pick = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
os.makedirs(out, exist_ok=True)
o = Options(); o.add_argument("--headless=new"); o.add_argument("--window-size=1500,1000"); o.add_argument("--hide-scrollbars")
d = webdriver.Chrome(options=o); d.get(url); time.sleep(2.5)
n = d.execute_script("return document.querySelectorAll('.mdeck-slide').length"); files = []
for i in range(1, n + 1):
    if pick and i not in pick: continue
    d.execute_script("document.querySelectorAll('.mdeck-slide').forEach(function(s,k){s.classList.toggle('active',k==%d)});var w=document.querySelector('.mdeck-canvas-wrap');w.scrollIntoView({block:'center'});" % (i - 1)); time.sleep(0.35)
    r = d.execute_script("var r=document.querySelector('.mdeck-canvas-wrap').getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]")
    png = d.execute_cdp_cmd("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True, "clip": {"x": r[0], "y": r[1], "width": r[2], "height": r[3], "scale": 1280 / r[2]}})["data"]
    f = os.path.join(out, "s%02d.png" % i); open(f, "wb").write(base64.b64decode(png)); files.append(f)
d.quit()
from PIL import Image, ImageDraw
ims = [Image.open(f).convert("RGB") for f in files]; w = 760; ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
cols = 2; h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
c = Image.new("RGB", (cols * w + 8, rows * h + (rows - 1) * 8), (70, 70, 70))
for k, im in enumerate(ims): ImageDraw.Draw(im).text((6, 4), os.path.basename(files[k]), fill=(255, 0, 0)); c.paste(im, ((k % cols) * (w + 8), (k // cols) * (h + 8)))
c.save(os.path.join(out, "sheet.png")); print(os.path.join(out, "sheet.png"), c.size, len(files), "slide")
