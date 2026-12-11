# -*- coding: utf-8 -*-
"""Dựng ảnh slide cho các bài giảng PDF của cô Linh (bài 1, 2, 2b, 3, 5; tải từ trang môn học ngày 11/12/2026).
Mỗi trang PDF -> PNG (thư mục làm việc cạnh bản PDF, không vào repo) + lớp chữ để soạn lời giảng + WebP 1200 px cho site.
Chạy: python3 render_pdf_lectures.py [L01 L02 ...]"""
import pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
SRC = HERE.parents[2] / "02_Tai-lieu-mon-hoc/De-bai-va-tai-lieu-co-Linh/Bai-giang-trang-mon-hoc"
WORK = SRC.parent / "render-pdf"
DECKS = {"L01": "01-Co_ban_ve_mang.pdf", "L02": "02-IP_giao_thuc_chon_duong.pdf", "L02b": "02-BGP.pdf",
         "L03": "03-TCP_congestion_control.pdf", "L05": "05-SDN Network.pdf"}
def pages(pdf): return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
for lid in (sys.argv[1:] or DECKS):
    pdf = SRC / DECKS[lid]; n = pages(pdf); w = WORK / lid; (w / "png").mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "144", "-png", str(pdf), str(w / "png" / "p")], check=True)
    files = sorted((w / "png").glob("p-*.png")); assert len(files) == n, (lid, len(files), n)
    out = ROOT / "vi/giang-slide/img" / lid; out.mkdir(parents=True, exist_ok=True); total = 0; texts = []
    for k, f in enumerate(files, 1):
        im = Image.open(f).convert("RGB"); im.thumbnail((1200, 1200), Image.LANCZOS)
        o = out / ("%03d.webp" % k); im.save(o, "WEBP", quality=80, method=6); total += o.stat().st_size
        t = subprocess.run(["pdftotext", "-f", str(k), "-l", str(k), "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
        texts.append(f"[{k}] " + re.sub(r"\s+", " ", t).strip())
    (w / "text.txt").write_text("\n".join(texts), encoding="utf-8")
    fnt = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 20); (w / "sheets").mkdir(exist_ok=True)
    for s in range(0, n, 12):                                    # bảng xem nhanh 12 slide
        nums = list(range(s + 1, min(n, s + 12) + 1)); tw, th = 480, 360
        S = Image.new("RGB", (4 * tw, ((len(nums) + 3) // 4) * (th + 24)), "white"); d = ImageDraw.Draw(S)
        for i, k in enumerate(nums):
            im = Image.open(files[k - 1]).convert("RGB"); im.thumbnail((tw, th)); x, y = (i % 4) * tw, (i // 4) * (th + 24)
            S.paste(im, (x, y + 24)); d.text((x + 4, y + 2), f"slide {k}", fill="red", font=fnt)
        S.save(w / "sheets" / f"s{s // 12:02d}.png")
    print(f"{lid}: {n} trang -> {n} WebP, {total / 1e6:.2f} MB; cỡ trang {Image.open(files[0]).size}")
