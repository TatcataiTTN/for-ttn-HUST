# -*- coding: utf-8 -*-
"""Phóng chữ từng slide v3 lên tới khi nội dung lấp đầy khung (chạm y ~ 636 px, không tràn), theo quy tắc 'không để trống quá 15%'.
Đo bằng Chrome thật; ghi hệ số --s vào thuộc tính style của từng slide trong vi/group-1-slides.html. Chạy sau gen_group1_v3.py."""
import pathlib, re, sys
from playwright.sync_api import sync_playwright
HTML = pathlib.Path(__file__).parent.parent / "vi" / "group-1-slides.html"
MAXS, TARGET = 1.4, 630
JS = """([i, v]) => {const s=document.querySelectorAll('.mdeck-slide')[i];s.classList.add('active');s.style.setProperty('--s',v);
 const st=s.getBoundingClientRect();let low=0;
 s.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height)return;
  if(e.closest('h2')||e.classList.contains('snum')||e.classList.contains('ssect'))return;const b=r.bottom-st.top;if(b>low)low=b;});
 const ov=s.scrollHeight-s.clientHeight;const wov=s.scrollWidth-s.clientWidth;s.classList.remove('active');return [low,ov,wov];}"""
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    pg = b.new_page(viewport={"width": 1400, "height": 900}); pg.goto(HTML.resolve().as_uri(), wait_until="networkidle"); pg.wait_for_timeout(1200)
    pg.add_style_tag(content=".topbar,.mdeck-bar,header,footer{display:none!important}.mdeck-canvas-wrap{max-height:none!important;overflow:visible!important}")
    pg.evaluate("()=>{const v=document.querySelector('.mdeck-viewport');v.style.transform='none';v.style.position='fixed';v.style.top='0';v.style.left='0';}")
    n = pg.evaluate("document.querySelectorAll('.mdeck-slide').length")
    for i in range(n):
        cls = pg.evaluate("i=>document.querySelectorAll('.mdeck-slide')[i].className", i)
        if "th0" not in cls:
            continue
        sm = pg.evaluate("i=>parseFloat(document.querySelectorAll('.mdeck-slide')[i].dataset.smax||0)", i)
        lo, hi = 1.0, (sm if sm else MAXS)
        low, ov, wov = pg.evaluate(JS, [i, 1.0])
        if low > TARGET or ov > 2:
            res[i] = 1.0; print(i + 1, "đã đầy ở s=1:", round(low), ov); continue
        for _ in range(9):
            mid = (lo + hi) / 2
            low, ov, wov = pg.evaluate(JS, [i, mid])
            if low <= TARGET and ov <= 2: lo = mid
            else: hi = mid
        res[i] = max(1.0, int(lo * 100) / 100 - 0.02); print(i + 1, "s =", res[i])
    b.close()
txt = HTML.read_text(encoding="utf-8")
idx = [-1]
def sub(m):
    idx[0] += 1
    k = idx[0]
    return m.group(0)
# gán theo thứ tự các slide trong deck (chỉ th0)
parts = re.split(r'(<div class="mdeck-slide[^"]*"[^>]*>)', txt)
out = []; k = -1
for part in parts:
    if part.startswith('<div class="mdeck-slide'):
        k += 1
        if "th0" in part and k in res and res[k] != 1.0:
            part = part[:-1] + f' style="--s:{res[k]}">'
    out.append(part)
HTML.write_text("".join(out), encoding="utf-8")
print("đã ghi hệ số phóng vào", HTML)
