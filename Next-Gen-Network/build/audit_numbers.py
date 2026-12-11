# -*- coding: utf-8 -*-
"""Rà mọi con số trên site: mỗi số phải (a) do code tính (fm), hoặc (b) có trong tài liệu nguồn đã kiểm (build/study_md) hoặc sổ cái,
hoặc (c) là hằng số/giả định đã nêu. Số còn lại in ra kèm ngữ cảnh để rà bằng tay. Chạy: python3 audit_numbers.py [--all]"""
import html, importlib, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import site_lib as S
for m in ("content_a", "content_b", "content_c", "content_d"): importlib.import_module(m)   # nạp để fm() ghi lại số tính bằng code
NUM = re.compile(r"\d+(?:[.,]\d+)*")
def canon(t):
    out = set()
    for c in (t.replace(".", "").replace(",", "."), t.replace(",", "")):
        try: out.add(f"{float(c):.9g}")
        except ValueError: pass
    return out
allowed = set()
def feed(text):
    for t in NUM.findall(text): allowed.update(canon(t))
feed(" ".join(S.COMPUTED))
for f in (HERE / "study_md").glob("*.md"): feed(f.read_text(encoding="utf-8"))
led = ROOT.parents[1] / "starlink-technical-study/sources/so-cai"
for f in led.glob("E*.jsonl") if led.exists() else []:
    for ln in f.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln); feed(" ".join(str(r.get(k, "")) for k in ("value", "claim", "quote", "scope", "note", "locator")))
# câu trích đã kiểm đúng trang bằng verify_claims.py (ví dụ 65.535 byte / 560 ms của RFC 2488)
import ast
_vc = (HERE / "verify_claims.py").read_text(encoding="utf-8")
for c in ast.literal_eval(_vc[_vc.index("CLAIMS = [") + 9:_vc.index("\nnorm =")]): feed(c[3])
# hằng số, giả định và dữ kiện đã nêu ở bài (kèm nguồn tại chỗ dùng)
feed("6.863,137 1.932,24 2.329,01 38.811 38.821 650 3,01 12,04 32,4 32,448 81,58 1,0472 3,1416 1,911 6.978,137 6.378,137 398.600,4418 299.792,458 1,361 0,886 1,47 22 90 234,375 35.786 1.440 365,25 360 180 100 1.000 4.000 10.000 24 60 3.600")
def visible(path):
    t = path.read_text(encoding="utf-8")
    js = " ".join(m for m in re.findall(r'<script type="application/json">(.*?)</script>', t, re.S))
    try: js = " ".join(" ".join([i["q"], *i["opts"], i["explain"]]) for i in json.loads(js.replace("<\\/", "</"))["items"])
    except Exception: js = ""
    t = re.sub(r'(?s)<ol class="reflist">.*?</ol>', " ", t)          # danh mục nguồn: dữ liệu từ papers.csv, không phải khẳng định
    t = re.sub(r"(?s)<(script|style|svg).*?</\1>", " ", t)
    return html.unescape(re.sub(r"<[^>]+>", " ", t + " " + js))
skip = [r"\[S\d{2}[^\]]*\]", r"[Mm]odule \d+(\.\d+)?", r"Câu \d+\.\d+", r"mục \d+(, \d+)*", r"truy cập \d{1,2}/\d{1,2}/\d{4}", r"\bS\d{2}\b", r"\d{1,2}/\d{1,2}/\d{4}", r"\b(19|20)\d\d\b", r"(?<![\d,.])\d{1,2}/\d{1,2}(?![\d,.])", r"\b\d+ (slide|ví dụ|câu|module|phút|giờ|nguồn)"]
unexpl = {}
for f in sorted((ROOT / "vi/modules").glob("*/index.html")):
    if "99-" in f.parent.name: continue
    t = visible(f)
    for pat in skip: t = re.sub(pat, " ", t)
    for m in NUM.finditer(t):
        tok = m.group(0)
        if canon(tok) & allowed: continue
        if re.fullmatch(r"\d{1,2}", tok) and "--all" not in sys.argv: continue    # số đếm nhỏ
        unexpl.setdefault((f.parent.name[:2], tok), t[max(0, m.start() - 45):m.end() + 35].replace("\n", " "))
print(f"{len(allowed)} giá trị có căn cứ; {len(unexpl)} số chưa có căn cứ tự động cần rà tay:")
for (mod, tok), ctx in sorted(unexpl.items()): print(f"  M{mod} {tok:>10} | …{re.sub(chr(32)+'+', ' ', ctx)}…")
