# -*- coding: utf-8 -*-
"""Kiểm MỘT bài giảng, không ghi file nào (an toàn khi nhiều người soạn song song).

    python3 build/check_lecture.py L03          # từ thư mục Applied-Deep-Learning
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from lec_lib import problems, fmt  # noqa: E402
from catalogue import PAGES  # noqa: E402


def load(lid, folder="lectures"):
    p = os.path.join(HERE, folder, lid + ".py")
    spec = importlib.util.spec_from_file_location(lid, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


if __name__ == "__main__":
    lid = sys.argv[1]
    proj = lid.startswith("P")
    m = load(lid, "project" if proj else "lectures")
    imgdir = os.path.join(SITE, "project", "img") if proj else os.path.join(SITE, "lectures", "img", lid)
    P = problems(m, PAGES[lid], lambda n: os.path.exists(os.path.join(imgdir, "%03d.webp" % n)))
    for s in m.SLIDES:
        fmt(s["s"]); fmt(s["why"] or "")
    lv = {v: sum(1 for s in m.SLIDES if s["v"] == v) for v in (3, 2, 1)}
    print("%s: %d slide (★★★ %d, ★★ %d, ★ %d), %d câu hỏi, %d câu có chk" % (lid, len(m.SLIDES), lv[3], lv[2], lv[1],
          len(m.QUESTIONS), sum(1 for q in m.QUESTIONS if q["chk"])))
    for p in P:
        print("  LỖI:", p)
    print("0 problems" if not P else "%d problems" % len(P))
    sys.exit(1 if P else 0)
