# -*- coding: utf-8 -*-
"""Kiểm lệch ngân hàng câu hỏi: vị trí đáp án đúng (chi bình phương), độ dài đáp án đúng, câu có đáp án đúng dài nhất.
Chạy: python3 audit_bank.py"""
import json, pathlib, re, sys, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = json.loads((ROOT / "data/bank/bank.json").read_text(encoding="utf-8"))
plain = lambda s: re.sub(r"<[^>]+>", "", s)
pos = collections.Counter(q["correct"] for q in B); n = len(B); k = 4
exp = n / k; chi = sum((pos[i] - exp) ** 2 / exp for i in range(k))
def stand_out(q):    # đáp án đúng dài hơn đáp án dài nhì ít nhất 15%: đủ để người học đoán theo độ dài
    L = sorted((len(plain(o)) for i, o in enumerate(q["opts"]) if i != q["correct"]), reverse=True)
    return len(plain(q["opts"][q["correct"]])) > 1.15 * L[0]
longest = [q for q in B if stand_out(q)]
ratio = sum(len(plain(q["opts"][q["correct"]])) / (sum(len(plain(o)) for o in q["opts"]) / k) for q in B) / n
print(f"{n} câu; vị trí đúng A/B/C/D = {[pos[i] for i in range(k)]}; chi bình phương = {chi:.2f} (ngưỡng 7,81 ở p = 0,05, bậc tự do 3)")
print(f"đáp án đúng nổi bật vì dài (hơn đáp án dài nhì ≥ 15%) ở {len(longest)}/{n} câu ({len(longest) / n:.0%}; ngẫu nhiên kỳ vọng khoảng 10 đến 15%); độ dài đáp án đúng / trung bình các đáp án = {ratio:.2f}")
bad = chi > 7.81 or len(longest) / n > 0.25 or ratio > 1.25
if "--list" in sys.argv:
    for q in longest: print(round(len(plain(q["opts"][q["correct"]])) / (sum(len(plain(o)) for o in q["opts"]) / 4), 2), q["topic"][:9], "|", plain(q["q"])[:70])
byk = collections.defaultdict(lambda: [0, 0])
for q in B: byk[q["kind"]][0] += 1; byk[q["kind"]][1] += q in longest
print("theo loại câu (số câu, số câu đúng dài nhất):", {a: tuple(b) for a, b in sorted(byk.items())})
mods = collections.Counter(q["topic"] for q in B); print("câu mỗi module:", dict(mods))
sys.exit(1 if bad else 0)
