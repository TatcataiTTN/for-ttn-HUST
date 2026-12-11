# -*- coding: utf-8 -*-
"""Dựng ảnh slide cho trang Giảng slide (bài 4 của cô Linh, "Mạng thông tin quang").
pptx (bản 21/11/2026 trong thư mục tài liệu của cô) -> PDF bằng LibreOffice (bỏ 13 slide cô ẩn) -> PNG 1440x1080 đặt tên theo SỐ SLIDE GỐC
-> WebP cho các slide có trong build/lectures/L04_mang_quang.py.  Tệp trung gian nằm cạnh bản pptx (render-L04/lo/), không vào repo.
Chạy: python3 render_L04.py   (cần soffice, pdftoppm, python-pptx, Pillow)"""
import os, pathlib, shutil, subprocess, sys
from PIL import Image
from pptx import Presentation
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
SRC = HERE.parents[2] / "02_Tai-lieu-mon-hoc/De-bai-va-tai-lieu-co-Linh"
PPTX = SRC / "04-Mang thong tin quang.pptx"; WORK = SRC / "render-L04/lo"
OUT = ROOT / "vi/giang-slide/img/L04"
sys.path.insert(0, str(HERE)); from lectures.L04_mang_quang import SLIDES

def render():
    WORK.mkdir(parents=True, exist_ok=True); pptx = WORK / "L04.pptx"; shutil.copy2(PPTX, pptx)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", str(pptx), "--outdir", str(WORK)], check=True, capture_output=True)
    png = WORK / "png"; shutil.rmtree(png, ignore_errors=True); png.mkdir()
    subprocess.run(["pdftoppm", "-r", "144", "-png", str(WORK / "L04.pdf"), str(png / "p")], check=True)
    shown = [i for i, s in enumerate(Presentation(str(pptx)).slides, 1) if s._element.get("show") != "0"]   # LibreOffice bỏ slide ẩn
    files = sorted(png.iterdir()); assert len(files) == len(shown), (len(files), len(shown))
    (WORK / "slides").mkdir(exist_ok=True)
    for f, n in zip(files, shown): os.replace(f, WORK / "slides" / ("%03d.png" % n))

if __name__ == "__main__":
    if "--skip-render" not in sys.argv or not (WORK / "slides").exists(): render()
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.webp"): old.unlink()
    total = 0
    for s in SLIDES:
        im = Image.open(WORK / "slides" / ("%03d.png" % s["n"])).convert("RGB")
        out = OUT / ("%03d.webp" % s["n"]); im.save(out, "WEBP", quality=82, method=6); total += out.stat().st_size
    print(f"{len(SLIDES)} ảnh WebP, tổng {total / 1e6:.2f} MB -> {OUT.relative_to(ROOT)}")
