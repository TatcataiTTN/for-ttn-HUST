# -*- coding: utf-8 -*-
"""Chụp các vùng của một trang (cuộn tới neo) để xem thiết kế. Dùng: python3 shoot_page.py URL thư_mục neo1,neo2,... [rộng]"""
import os, sys, time, base64
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
url, out, anchors = sys.argv[1], sys.argv[2], sys.argv[3].split(","); W = int(sys.argv[4]) if len(sys.argv) > 4 else 1280
os.makedirs(out, exist_ok=True)
o = Options(); o.add_argument("--headless=new"); o.add_argument(f"--window-size={W},900"); o.add_argument("--hide-scrollbars")
d = webdriver.Chrome(options=o); d.get(url); time.sleep(3)
d.execute_script("document.documentElement.style.scrollBehavior='auto';[].forEach.call(document.images,function(i){i.loading='eager'})"); time.sleep(1)
files = []
for a in anchors:
    d.execute_script("var e=document.getElementById(arguments[0]);if(e)e.scrollIntoView({block:'start'});else window.scrollTo(0,0);window.scrollBy(0,-70)", a); time.sleep(0.5)
    f = os.path.join(out, f"{a or 'top'}.png"); d.save_screenshot(f); files.append(f)
d.quit()
from PIL import Image, ImageDraw
ims = [Image.open(f).convert("RGB") for f in files]; w = 700; ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
cols = 2; h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
c = Image.new("RGB", (cols * w + 8, rows * h + (rows - 1) * 8), (70, 70, 70))
for k, im in enumerate(ims): ImageDraw.Draw(im).text((6, 4), os.path.basename(files[k]), fill=(255, 0, 0)); c.paste(im, ((k % cols) * (w + 8), (k // cols) * (h + 8)))
c.save(os.path.join(out, "sheet.png")); print(os.path.join(out, "sheet.png"), c.size)
