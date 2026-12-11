# -*- coding: utf-8 -*-
"""Dựng ảnh slide cho trang Giảng slide (bài 4 của cô Linh, "Mạng thông tin quang").
pptx (bản 21/11/2026 trong thư mục tài liệu của cô) -> PDF bằng LibreOffice (bỏ 13 slide cô ẩn) -> PNG 1440x1080 đặt tên theo SỐ SLIDE GỐC
-> WebP 1200x900 cho mọi slide có trong build/lectures/L04_mang_quang.py (đủ 166, kể cả 13 slide cô ẩn).  Tệp trung gian nằm cạnh bản pptx (render-L04/lo/), không vào repo.
Chạy: python3 render_L04.py   (cần soffice, pdftoppm, python-pptx, Pillow)"""
import os, pathlib, shutil, subprocess, sys
from PIL import Image, ImageChops
from pptx import Presentation
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
SRC = HERE.parents[2] / "02_Tai-lieu-mon-hoc/De-bai-va-tai-lieu-co-Linh"
PPTX = SRC / "04-Mang thong tin quang.pptx"; WORK = SRC / "render-L04/lo"
OUT = ROOT / "vi/giang-slide/img/L04"
sys.path.insert(0, str(HERE)); from lectures.L04_mang_quang import SLIDES

def render():
    """Bỏ ẩn mọi slide trong một bản sao rồi chuyển đổi, để có đủ 166 trang khớp 1:1 với số slide gốc (LibreOffice bỏ qua slide ẩn)."""
    WORK.mkdir(parents=True, exist_ok=True); pptx = WORK / "L04_all.pptx"
    prs = Presentation(str(PPTX)); n = len(prs.slides)
    for s in prs.slides:
        if s._element.get("show") == "0": del s._element.attrib["show"]
    prs.save(str(pptx))
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", str(pptx), "--outdir", str(WORK)], check=True, capture_output=True)
    png = WORK / "png"; shutil.rmtree(png, ignore_errors=True); png.mkdir()
    subprocess.run(["pdftoppm", "-r", "144", "-png", str(WORK / "L04_all.pdf"), str(png / "p")], check=True)
    files = sorted(png.iterdir()); assert len(files) == n, (len(files), n)
    shutil.rmtree(WORK / "slides", ignore_errors=True); (WORK / "slides").mkdir()
    for k, f in enumerate(files, 1): os.replace(f, WORK / "slides" / ("%03d.png" % k))

# ---- vá ảnh EMF+ thuần: LibreOffice không vẽ được, để trống; trích bitmap trong bản ghi EMF+ rồi dán đúng ô của hình ----
import io, struct
from pptx.enum.shapes import MSO_SHAPE_TYPE
def _records(b):
    off = 0
    while off + 8 <= len(b):
        t, sz = struct.unpack_from("<II", b, off)
        if sz < 8: break
        yield t, off, sz; off += sz
def _emfplus_only(b):                                 # chỉ có header (1), comment (70), EOF (14)
    return {t for t, _, _ in _records(b)} <= {1, 70, 14} and b.find(b"EMF+") > 0
def _bitmap(b):
    """Ảnh nhúng trong EMF+: JPEG/PNG nén, hoặc bitmap thô 32 bit PARGB (ghép lên nền trắng)."""
    objs = {}
    for t, off, sz in _records(b):
        if t != 70 or b[off + 12:off + 16] != b"EMF+": continue
        ds = struct.unpack_from("<I", b, off + 8)[0]; d = b[off + 16:off + 12 + ds]; o = 0
        while o + 12 <= len(d):
            rt, fl, rsz, rds = struct.unpack_from("<HHII", d, o)
            if rsz < 12: break
            if rt == 0x4008 and (fl >> 8) & 0x7f == 5:
                objs.setdefault(fl & 0xff, bytearray()).extend(d[o + 12 + (4 if fl & 0x8000 else 0):o + 12 + rds])
            o += rsz
    for data in objs.values():
        ver, itype = struct.unpack_from("<II", data, 0)
        if itype != 1: continue
        w, h, stride, pf, btype = struct.unpack_from("<IIiII", data, 8); px = bytes(data[28:])
        if btype == 1: im = Image.open(io.BytesIO(px)); im.load(); return im.convert("RGB")
        if pf in (0x000E200B, 0x0026200A, 0x00022009):       # 32 bit: PARGB, ARGB, RGB
            im = Image.frombuffer("RGBA", (w, h), px, "raw", "BGRA", abs(stride), 1 if stride > 0 else -1)
            if pf == 0x00022009: return im.convert("RGB")
            white = Image.new("RGB", im.size, "white")
            if pf == 0x000E200B: return _pargb_on_white(im)      # alpha đã nhân sẵn: C + (1 - a)·255
            white.paste(im, mask=im.split()[3]); return white   # ARGB thường: ghép theo alpha
    return None
def _pargb_on_white(im):
    import numpy as np
    a = np.asarray(im, dtype=np.float32); rgb = a[..., :3] + (255.0 - a[..., 3:4])
    return Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"), "RGB")
def patch_emfplus(prs_path, slides_dir):
    prs = Presentation(str(prs_path)); W, H = prs.slide_width, prs.slide_height; fixed = []
    for k, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.shape_type != MSO_SHAPE_TYPE.PICTURE: continue
            part = s.part.related_part(sh._element.blipFill.blip.rEmbed)
            if part.partname.ext != "emf" or not _emfplus_only(part.blob): continue
            bm = _bitmap(part.blob)
            if bm is None: continue
            l, t_, r, b = (getattr(sh, a) for a in ("crop_left", "crop_top", "crop_right", "crop_bottom"))
            if any((l, t_, r, b)): bm = bm.crop((round(l * bm.width), round(t_ * bm.height), round(bm.width * (1 - r)), round(bm.height * (1 - b))))
            f = slides_dir / ("%03d.png" % k); page = Image.open(f).convert("RGB"); sx, sy = page.width / W, page.height / H
            box = (round(sh.left * sx), round(sh.top * sy), max(1, round(sh.width * sx)), max(1, round(sh.height * sy)))
            region = page.crop((box[0], box[1], box[0] + box[2], box[1] + box[3]))                    # multiply: nền trắng của ảnh không che chữ bên dưới
            page.paste(ImageChops.multiply(region, bm.resize(box[2:], Image.LANCZOS)), box[:2]); page.save(f); fixed.append(k)
    return fixed

if __name__ == "__main__":
    if "--skip-render" not in sys.argv or not (WORK / "slides").exists():
        render(); print("vá ảnh EMF+ ở slide", patch_emfplus(PPTX, WORK / "slides"))
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.webp"): old.unlink()
    total = 0
    for s in SLIDES:
        im = Image.open(WORK / "slides" / ("%03d.png" % s["n"])).convert("RGB").resize((1200, 900), Image.LANCZOS)
        out = OUT / ("%03d.webp" % s["n"]); im.save(out, "WEBP", quality=80, method=6); total += out.stat().st_size
    print(f"{len(SLIDES)} ảnh WebP, tổng {total / 1e6:.2f} MB -> {OUT.relative_to(ROOT)}")
