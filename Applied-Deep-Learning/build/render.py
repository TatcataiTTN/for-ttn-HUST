# -*- coding: utf-8 -*-
"""Render từng trang slide gốc (L1-L11) thành WebP cho site và PNG + chữ cho người soạn lời giảng.

    python3 build/render.py            # từ thư mục Applied-Deep-Learning

Nguồn: thư mục "Slides " và "lecture note" của môn (ngoài repo). Ảnh site: lectures/img/Lxx/NNN.webp (1200x900),
bản PDF gốc chép vào lectures/pdf/ với tên sạch. Ảnh cho người soạn: ../../Work_site/slides/Lxx/NNN.png + NNN.txt (không đẩy lên git).
"""
import os, shutil, sys
import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)
SRC = os.path.abspath(os.path.join(SITE, "..", ".."))            # thư mục môn "HUST - Học sâu và ứng dụng"
WORK = os.path.join(SRC, "Work_site")
DECKS = {"L01": "L1_Intro_to_Deep Learning.pdf", "L02": "L2_ConvNet.pdf", "L03": "L3_Training_neural_networks.pdf",
         "L04": "L4_Training_neural_networks_part_2.pdf", "L05": "L5_Hardware_and_software_for_DL.pdf", "L06": "L6_Object_detection_en.pdf",
         "L07": "L7_RNN_en.pdf", "L08": "L8_NMT_en.pdf", "L09": "L9_Semantic_segmentation_en.pdf", "L10": "L10_NLP_word_embeddings_en.pdf",
         "L11": "L11_Generative_models_en_v2.pdf"}

def deck_name(lid):
    return "%s_%s" % (lid, os.path.splitext(DECKS[lid])[0].split("_", 1)[1].replace(" ", "_")) + ".pdf"

def render(lid):
    src = os.path.join(SRC, "Slides ", DECKS[lid])
    img_dir = os.path.join(SITE, "lectures", "img", lid); os.makedirs(img_dir, exist_ok=True)
    work = os.path.join(WORK, "slides", lid); os.makedirs(work, exist_ok=True)
    os.makedirs(os.path.join(SITE, "lectures", "pdf"), exist_ok=True)
    shutil.copyfile(src, os.path.join(SITE, "lectures", "pdf", deck_name(lid)))
    doc = fitz.open(src)
    for i, pg in enumerate(doc, 1):
        pix = pg.get_pixmap(matrix=fitz.Matrix(1200 / pg.rect.width, 1200 / pg.rect.width), alpha=False)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        im.save(os.path.join(img_dir, "%03d.webp" % i), "WEBP", quality=78, method=6)
        im.resize((960, round(960 * im.height / im.width)), Image.LANCZOS).save(os.path.join(work, "%03d.png" % i), optimize=True)
        open(os.path.join(work, "%03d.txt" % i), "w", encoding="utf-8").write(pg.get_text())
    return len(doc)

if __name__ == "__main__":
    ids = sys.argv[1:] or list(DECKS)
    for lid in ids:
        print(lid, render(lid), "slides")
    # lecture note: chép PDF lên site, chữ cho người soạn
    nd = os.path.join(SITE, "lectures", "notes"); os.makedirs(nd, exist_ok=True); os.makedirs(os.path.join(WORK, "notes"), exist_ok=True)
    for f in sorted(os.listdir(os.path.join(SRC, "lecture note"))):
        if f.endswith(".pdf"):
            p = os.path.join(SRC, "lecture note", f); shutil.copyfile(p, os.path.join(nd, f))
            open(os.path.join(WORK, "notes", f[:-4] + ".txt"), "w", encoding="utf-8").write("\n\n".join("=== trang %d ===\n%s" % (k, pg.get_text()) for k, pg in enumerate(fitz.open(p), 1)))
