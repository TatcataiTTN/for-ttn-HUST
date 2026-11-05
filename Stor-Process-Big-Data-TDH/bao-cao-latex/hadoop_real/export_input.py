# -*- coding: utf-8 -*-
"""Xuất 20 Newsgroups (tập train, đã bỏ phần đầu, chân và trích dẫn) thành 16 tệp và 4 tệp văn bản, mỗi bài đăng một dòng.
Mỗi tệp nhỏ hơn 128 MB nên cho đúng một map task: 16 tệp = 16 mapper, 4 tệp = 4 mapper."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "demo"))
import datasets as D
lines = [l for l in (" ".join(t.split()) for t in D.load_text()) if l]
print("bài:", len(lines), "từ (cắt theo khoảng trắng):", sum(len(l.split()) for l in lines))
for n in (16, 4):
    d = os.path.join(HERE, "input", f"in{n}"); os.makedirs(d, exist_ok=True)
    per = (len(lines) + n - 1) // n
    for i in range(n):
        with open(os.path.join(d, f"part{i:02d}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines[i * per:(i + 1) * per]) + "\n")
print("dung lượng:", round(sum(os.path.getsize(os.path.join(HERE, "input", "in16", f)) for f in os.listdir(os.path.join(HERE, "input", "in16"))) / 1e6, 2), "MB")
