# -*- coding: utf-8 -*-
"""Hậu xử lý deck: đo từng slide bằng Chrome, slide nào tràn khung 1280x720 thì tách làm hai (giữ cỡ chữ >= 20 px, không thu nhỏ chữ).
Chạy sau gen_group1.py:  python3 build/fit_slides.py vi/group-1-slides.html"""
import sys, re, pathlib, copy
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LIMIT = 640          # đáy vùng nội dung (chân trang HUST chiếm ~64 px cuối)
JS = """()=>[...document.querySelectorAll('.mdeck-slide')].map(s=>{s.classList.add('active');s.style.visibility='hidden';
 const st=s.getBoundingClientRect(),sc=st.height/720;
 const kids=[...s.children].map(e=>{const r=e.getBoundingClientRect();return {tag:e.tagName,cls:e.className,bottom:(r.bottom-st.top)/sc,h:r.height/sc}});
 s.classList.remove('active');s.style.visibility='';return kids;})"""
SKIP = lambda c: c["tag"] == "H2" or c["tag"] == "IMG" or "kicker" in c["cls"] or "tech-logo" in c["cls"]

def measure(html_path):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={"width": 1400, "height": 900})
        pg.goto(html_path.resolve().as_uri(), wait_until="networkidle"); pg.wait_for_timeout(1200)
        r = pg.evaluate(JS); b.close(); return r

def split_table(tbl):
    rows = tbl.find_all("tr", recursive=False) or tbl.find_all("tr")
    if len(rows) < 4: return None
    head, body = rows[0], rows[1:]
    k = (len(body) + 1) // 2
    t2 = copy.copy(tbl)
    for r in t2.find_all("tr"): r.decompose()
    t2.append(copy.copy(head))
    for r in body[k:]: t2.append(copy.copy(r)); r.decompose()
    return t2

def main(path):
    path = pathlib.Path(path); soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    tmp = path.with_name("_fit_tmp.html")
    for rnd in range(10):
        slides = soup.select(".mdeck-slide"); tmp.write_text(str(soup), encoding="utf-8"); M = measure(tmp)
        assert len(M) == len(slides), (len(M), len(slides))
        changed = 0
        for s, kids in zip(slides, M):
            cls = s.get("class", [])
            if any(c in cls for c in ("cover", "part-divider", "endcard")): continue
            idx = [i for i, c in enumerate(kids) if not SKIP(c)]
            if not idx or max(kids[i]["bottom"] for i in idx) <= LIMIT: continue
            kk = float(re.search(r"--k:([\d.]+)", s.get("style", "") or "").group(1)) if re.search(r"--k:([\d.]+)", s.get("style", "") or "") else 1.0
            if kk > 0.80:
                nk = round(kk - 0.07, 2); s["style"] = (s.get("style", "") or "") .split("--k")[0] + f"--k:{nk};"; changed += 1; continue
            els = list(s.children); els = [e for e in els if getattr(e, "name", None)]
            body = [els[i] for i in idx]
            k = sum(1 for i in idx if kids[i]["bottom"] <= LIMIT)
            tb_done = False
            tb = [(e, i) for e, i in zip(body, idx) if "tblock" in (e.get("class") or []) and kids[i]["bottom"] > LIMIT and len(e.find_all("li")) >= 3]
            if tb:
                e = tb[0][0]; lis = e.find_all("li"); h = len(lis) // 2 + len(lis) % 2
                t2 = copy.copy(e)
                for li in t2.find_all("li"): li.decompose()
                ol = t2.find("ol")
                for li in lis[h:]: ol.append(copy.copy(li)); li.decompose()
                rest = [t2]; tb_done = True
            if tb_done: pass
            elif False:
                lis = body[0].find_all("li"); h = len(lis) // 2 + len(lis) % 2
                t2 = copy.copy(body[0])
                for li in t2.find_all("li"): li.decompose()
                ol = t2.find("ol")
                for li in lis[h:]: ol.append(copy.copy(li)); li.decompose()
                rest = [t2]
            elif k == 0 and len(body) == 1 and body[0].name == "table":
                t2 = split_table(body[0]); rest = [t2] if t2 else []
            elif k == 0 or k == len(body):
                if len(body) >= 2: k = max(1, len(body) // 2); rest = body[k:]
                else: rest = []
            else:
                rest = body[k:]
            if not rest: continue
            s2 = copy.copy(s)
            for c in list(s2.children):
                if getattr(c, "name", None) and c.name not in ("h2", "img"): c.decompose()
            for e in s2.select(".kicker"): e.decompose()
            h2 = s2.find("h2")
            if h2 and "(tiếp)" not in h2.get_text(): h2.append(" (tiếp)")
            for r in rest:
                s2.append(r.extract() if r.parent else r)
            s.insert_after(s2); changed += 1
        print("vòng", rnd + 1, "tách", changed)
        if not changed: break
    for h in soup.select(".mdeck-slide h2"):
        n = len(h.get_text())
        if n > 46 and not h.find_parent(class_="part-divider"): h["style"] = "font-size:%dpx" % max(24, int(34 * 46 / n))
    tmp.unlink(missing_ok=True)
    n = len(soup.select(".mdeck-slide"))
    out = re.sub(r"\d+ slide</p>", f"{n} slide</p>", str(soup)); path.write_text(out, encoding="utf-8")
    print("tổng slide", n)

if __name__ == "__main__": main(sys.argv[1])
