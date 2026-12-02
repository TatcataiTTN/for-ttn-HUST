# -*- coding: utf-8 -*-
"""Dựng slide HUST 1280x720. Quy ước: tiêu đề là cụm danh từ; chữ >= 20 px (CSS _shared/deck.css); không thuyết minh quy trình lên slide.
Đường dẫn ảnh tính từ trang vi/modules/NN-slug/index.html (ba cấp lên tới gốc site)."""
import re
ROOT = "../../../"

def slide(title, body):
    return f'<div class="mdeck-slide"><h2>{title}</h2>{body}</div>'
def cover(title, sub, meta):
    return f'<div class="mdeck-slide"><h2>{title}</h2><div class="cover-sub">{sub}</div><div class="cover-meta">{meta}</div></div>'
def endcard(title, body):
    return f'<div class="mdeck-slide"><h2>{title}</h2>{body}</div>'
def divider(num, title, items=()):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="mdeck-slide part-divider"><div style="font-size:24px;opacity:.85">PHẦN {num}</div><h2>{title}</h2><ul>{li}</ul></div>'
def ul(items, xl=False):
    return f'<ul class="{"xl" if xl else ""}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def tbl(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{r}</table>'
def callout(kind, label, text):
    return f'<div class="callout {kind}"><div class="lbl">{label}</div>{text}</div>'
def cols(*parts, flex=None):
    fl = flex or [1] * len(parts)
    return '<div class="cols">' + "".join(f'<div style="flex:{f}">{p}</div>' for p, f in zip(parts, fl)) + "</div>"
def card(h, t): return f'<div class="card"><div class="card-h">{h}</div><div class="card-t">{t}</div></div>'
def cards(items, ncols=3):
    return f'<div class="cards" style="grid-template-columns:repeat({ncols},1fr)">' + "".join(card(h, t) for h, t in items) + "</div>"
def fig(file, w=None, cap=None, folder="assets/diagrams/"):
    st = f"width:{w}px;" if w else "max-width:100%;"
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<figure class="fig"><img src="{ROOT}{folder}{file}" alt="{cap or file}" style="{st}">{c}</figure>'
def eqn(tex): return f'<div class="eqn">$${tex}$$</div>'
def kv(pairs): return '<div class="kv">' + "".join(f"<b>{k}</b><span>{v}</span>" for k, v in pairs) + "</div>"
def bigq(t): return f'<div class="bigq">{t}</div>'
def tag(t, cls=""): return f'<span class="tag {cls}">{t}</span>'

def apply_theme(slides):
    """slides[0] = bìa, slides[-1] = slide kết; còn lại xoay nền th0..th3 mỗi 3 slide, thêm huy hiệu HUST vào băng tiêu đề."""
    out = []; n = len(slides); k = -1
    for i, s in enumerate(slides):
        if i == 0: cls = "cover"
        elif i == n - 1: cls = "endcard"
        elif "part-divider" in s[:90]: out.append(s); continue
        else: k += 1; cls = f"th{(k // 3) % 4}"
        s = s.replace('<div class="mdeck-slide', f'<div class="mdeck-slide {cls}', 1) if 'class="mdeck-slide"' not in s else s.replace('class="mdeck-slide"', f'class="mdeck-slide {cls}"', 1)
        if cls.startswith("th"): s = s.replace("</h2>", f'</h2><img class="hust-emblem" src="{ROOT}assets/images/hust_logo.png" alt="HUST">', 1)
        out.append(s)
    return out

def deck_html(slides):
    sl = apply_theme(slides)
    return ('<div class="mdeck"><div class="mdeck-canvas-wrap"><div class="mdeck-viewport">' + "".join(sl) + '</div></div>'
            '<div class="mdeck-bar"><button class="mdeck-prev">◀ Trước</button><button class="mdeck-next">Sau ▶</button><span class="mdeck-count"></span>'
            '<div class="mdeck-dots"></div><button class="mdeck-fs">⛶ Toàn màn hình</button></div></div>')
