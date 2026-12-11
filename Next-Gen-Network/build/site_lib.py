# -*- coding: utf-8 -*-
import csv, html, json, pathlib, random, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
import phys

COMPUTED = set()          # mọi số do fm() sinh ra (tính bằng code), audit_numbers.py đối chiếu
def fm(x, nd=2):
    t = phys.fmt(x, nd); COMPUTED.add(t); return t

KATEX = """<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script>window.KATEX_DELIMS=[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}];window.KATEX_MACROS={};</script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body,{delimiters:window.KATEX_DELIMS,macros:window.KATEX_MACROS,throwOnError:false});"></script>"""
THEME_BOOT = """<script>(function(){try{var t=localStorage.getItem('ngn-theme');if(t&&t!=='light')document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"""

def topbar(vi):   # vi = đường dẫn tương đối tới thư mục vi/
    return f"""<div class="topbar">
  <a class="brand" href="{vi}index.html"><img src="{vi}../assets/images/hust_logo.png" alt="HUST"><span>Mạng thế hệ sau<small>Starlink từ nguyên lý gốc</small></span></a>
  <nav><a href="{vi}index.html#modules">Module</a><a href="{vi}ngan-hang/index.html">Ngân hàng câu hỏi</a><a href="{vi}thuat-ngu/index.html">Thuật ngữ</a><a href="{vi}giang-slide/index.html">Giảng slide cô Linh</a><a href="{vi}modules/99-tai-lieu-tham-khao/index.html">Tài liệu tham khảo</a></nav>
  <details class="switcher"><summary>🎨 Giao diện</summary><div class="menu"><button data-theme-set="light">☀️ Sáng</button><button data-theme-set="dark">🌙 Tối</button>
  <button data-font-set="Georgia, serif">Font có chân</button><button data-font-set="">Font mặc định</button></div></details></div>"""

def footer(root):
    return f"""<footer><div class="wrap">Đề tài 7 của học phần Mạng thế hệ sau (HUST, cô Trương Thị Diệu Linh): giải pháp kỹ thuật của hệ thống Starlink.<br>
Tài liệu học do công cụ AI soạn, <b>không phải bài nộp</b>. Máy đã đối chiếu số và số trang trích dẫn với sổ cái nguồn; máy không kiểm được lập luận. Hãy tự mở nguồn trước khi dùng làm căn cứ.</div></footer>
<button class="fab" data-open-info title="Về trang này">ℹ️</button>
<div id="info-modal" hidden><div class="box"><button class="close">✕</button><h3>Về trang này</h3>
<p>Hệ thống tự học mở về <b>Starlink</b>, đi từ câu hỏi gốc “làm sao đưa Internet tới nơi không có cáp?” tới đủ năm ý của đề: vệ tinh và thông số, liên kết giữa vệ tinh, vệ tinh với mặt đất, thiết bị mặt đất, chất lượng và hạn chế.</p>
<p>Mọi tính toán chạy trong trình duyệt, không backend; tiến độ quiz lưu trong trình duyệt của bạn. Số nào cũng ghi rõ là <b>công bố</b>, <b>đo</b> hay <b>tự tính</b>.</p></div></div>
<script src="{root}_shared/theme.js"></script><script src="{root}_shared/info.js"></script>"""

def page_shell(title, root, vi, body, scripts="", css_extra=""):
    return f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">{THEME_BOOT}
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{root}_shared/common.css"><link rel="stylesheet" href="{root}_shared/deck.css">{css_extra}
{KATEX}</head><body>
{topbar(vi)}
<div class="wrap">{body}</div>
{footer(root)}
{scripts}
</body></html>"""

# ---------- tham khảo ----------
def load_refs():
    papers = {}
    for f in ("papers.csv", "tai-lieu-them.csv"):
        for r in csv.DictReader(open(ROOT / "data/refs" / f, encoding="utf-8-sig")): papers[r["ma"].strip()] = r
    link = json.loads((ROOT / "data/refs/kiem-link.json").read_text(encoding="utf-8"))
    dates = json.loads((ROOT / "data/refs/access-dates.json").read_text(encoding="utf-8"))
    return papers, link, dates
PAPERS, LINK, DATES = load_refs()

CITE = re.compile(r"(?<![\\\w])\[(S\d{2}[^\[\]]*)\](?!\()")
def link_cites(text, refpath):
    return CITE.sub(lambda m: f'<a class="cite" href="{refpath}#ref-{re.search(r"S" + chr(92) + "d{2}", m.group(1)).group(0)}">[{m.group(1)}]</a>', text)
def link_cites_outside_json(text, refpath):
    """Liên kết hóa trích dẫn ở mọi nơi TRỪ trong khối <script type="application/json"> (đã được liên kết và thoát ký tự khi json.dumps)."""
    parts = re.split(r'(<script type="application/json">.*?</script>)', text, flags=re.S)
    return "".join(p if p.startswith('<script type="application/json">') else link_cites(p, refpath) for p in parts)
def cited_in(text):
    """{mã: tập trang PDF đã trích} từ mọi [Sxx, tr. n]."""
    d = {}
    for m in CITE.finditer(text):
        for seg in re.split(r";\s*(?=S\d{2})", m.group(1)):
            ids = re.findall(r"S\d{2}", seg)
            pages = [int(n) for g in re.findall(r"tr\.\s*([\d\s,và đến-]+)", seg) for n in re.findall(r"\d+", g)]
            for i in ids: d.setdefault(i, set()).update(pages if len(ids) == 1 else [])
    return d

def ref_entry(sid, pages, anchor=True):
    r = PAPERS[sid]
    venue = re.sub(r"\s*\([^)]*chưa kiểm chứng[^)]*\)", "", r["noi_dang_hoac_ma"]).replace("chưa kiểm chứng", "").strip()
    bits = [html.escape(r["tac_gia_hoac_to_chuc"].rstrip(".")), f"<em>{html.escape(r['ten'])}</em>", html.escape(venue)]
    if re.fullmatch(r"\d{4}", r["nam"].strip()): bits.append(r["nam"].strip())
    s = (f'<li id="ref-{sid}"><b>[{sid}]</b> ' if anchor else f'<li><b>[{sid}]</b> ') + ". ".join(b for b in bits if b) + "."
    if "tiền in" in r["tinh_trang"]: s += " <em>Bản tiền in.</em>"
    page_url = LINK.get(sid, {}).get("page_url", ""); main = r["doi_hoac_url"].strip() or page_url
    if main:
        short = re.sub(r"^https?://(www\.)?", "", main); short = short[:58] + "…" if len(short) > 58 else short
        s += f' <a href="{html.escape(main)}">{html.escape(short)}</a>.'
    if sid in DATES: s += " Truy cập " + "/".join(reversed(DATES[sid].split("-"))) + "."
    if page_url and pages: s += " Mở đúng trang: " + ", ".join(f'<a href="{html.escape(page_url)}#page={n}">tr. {n}</a>' for n in sorted(pages)) + "."
    return s + "</li>"

# ---------- khối nội dung ----------
def formula(label, tex, legend=()):
    lg = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in legend)
    return f'<div class="formula"><div class="fl">{label}</div><div class="fm">$${tex}$$</div>' + (f'<ul class="legend">{lg}</ul>' if lg else "") + "</div>"
def example(n, title, given, steps, result, why=""):
    li = "".join(f'<li>{t}' + (f'<br><span class="calc">{c}</span>' if c else "") + "</li>" for t, c in steps)
    return (f'<div class="vd"><div class="vh">Ví dụ {n}<small>{title}</small></div><div class="vb"><p><b>Đề:</b> {given}</p><ol class="steps">{li}</ol>'
            f'<div class="res">Kết quả: {result}</div>' + (f'<p class="why">{why}</p>' if why else "") + "</div></div>")
def callout(kind, label, text): return f'<div class="callout {kind}"><div class="lbl">{label}</div>{text}</div>'
def table(head, rows, wrap=True):
    h = "".join(f"<th>{x}</th>" for x in head); r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    t = f"<table><tr>{h}</tr>{r}</table>"; return f'<div class="tw">{t}</div>' if wrap else t
def figure(src, cap, folder="assets/diagrams/", root="../../../"):
    return f'<figure class="fg"><img src="{root}{folder}{src}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def widget(name): return f'<div class="sim" data-widget="{name}"></div>'

# ---------- câu hỏi trắc nghiệm ----------
from quiz_overrides import OV as QOV
def _plain(t): return re.sub(r"<[^>]+>", "", t)
def _balance(ok, wrongs, ex):
    """Chống lệch độ dài: nếu đáp án đúng dài hơn hẳn các đáp án sai, rút về mệnh đề chính (cắt ở dấu ; : hoặc ,) và đưa phần còn lại vào lời giải."""
    lw = sum(len(_plain(w)) for w in wrongs) / len(wrongs)
    if len(_plain(ok)) <= 1.25 * lw: return ok, ex
    for sep in ("; ", ": ", ", ", " nhưng "):
        a = ok.split(sep, 1)
        if len(a) == 2 and 0.55 * lw <= len(_plain(a[0])) <= 1.25 * lw:
            return a[0], f"<b>Đáp án đầy đủ:</b> {ok}. " + ex
    return ok, ex
def build_quiz(mod_id, specs, seed):
    """specs = [(kind, q, correct, [3 phương án sai], explain)]. Vị trí đáp án đúng được cân bằng; độ dài được cân bằng bằng _balance."""
    n = len(specs); rng = random.Random(seed)
    pos = [i % 4 for i in range(n)]; rng.shuffle(pos)
    items = []
    for (kind, q, ok, wrongs, ex), p in zip(specs, pos):
        for key, ok2, w2 in QOV:                      # đáp án đã viết lại cho cân độ dài (quiz_overrides.py)
            if key in _plain(q): ok, wrongs = ok2, list(w2); break
        assert len(wrongs) == 3 and ok not in wrongs, (q, wrongs)
        ok, ex = _balance(ok, wrongs, ex)
        w = wrongs[:]; rng.shuffle(w); opts = w[:p] + [ok] + w[p:]
        items.append(dict(kind=kind, q=q, opts=opts, correct=p, explain=ex))
    return items
def quiz_html(mod_id, items, refpath):
    data = [dict(i, q=link_cites(i["q"], refpath), opts=[link_cites(o, refpath) for o in i["opts"]], explain=link_cites(i["explain"], refpath)) for i in items]
    js = json.dumps({"items": data}, ensure_ascii=False).replace("</", "<\\/")
    return f'<div class="quiz" data-id="{mod_id}"><div class="quiz-root"></div><script type="application/json">{js}</script></div>'

# ---------- bài giảng theo câu hỏi gốc (từ tu-hoc/nhap/*.md) ----------
def lesson_html(files, modno, refpath, fig_root="../../../assets/figures/"):
    out, k = [], 0
    for fn in files:
        md = (HERE / "study_md" / fn).read_text(encoding="utf-8")
        md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
        md = re.sub(r"^# .*$", "", md, count=1, flags=re.M)               # bỏ tiêu đề chương, giữ ## mục con
        md = re.sub(r"\]\(\.\./hinh/", "](" + fig_root, md)
        md = re.sub(r"\]\(\.\./diagrams/", "](" + fig_root.replace("figures/", "diagrams/"), md)
        md = link_cites(md, refpath)
        h = subprocess.run(["pandoc", "-f", "markdown+pipe_tables+fenced_divs+raw_html-implicit_figures", "-t", "html5", "--wrap=none"], input=md, capture_output=True, text=True, check=True).stdout
        h = re.sub(r'<p><img src="([^"]+)" alt="([^"]*)"\s*/></p>', lambda m: f'<figure class="fg"><img src="{m.group(1)}" alt="{m.group(2)}" loading="lazy"><figcaption>{m.group(2)}</figcaption></figure>', h)
        h = re.sub(r"<h2[^>]*>(.*?)</h2>", r"<h3>\1</h3>", h)
        def card(m):
            nonlocal k
            inner = m.group(1).strip(); j = inner.index("</p>") + 4; q, rest = inner[:j], inner[j:].strip()
            if "<strong>" in q and not re.match(r"<p><strong>[A-F]\d\.", q): k += 1; q = q.replace("<strong>", f'<strong><span class="so">Câu {modno}.{k}</span> ', 1)
            elif "<strong>" not in q: q = q.replace("<p>", "<p><strong>").replace("</p>", "</strong></p>")
            return f'<section class="cau"><div class="hoi">{q}</div><details><summary>Mở lời giải</summary>{rest}</details></section>'
        h = re.sub(r'<div class="cau">(.*?)\n?</div>', card, h, flags=re.S)
        for word, cls in (("Nghĩ từ gốc", "goc"), ("Suy luận", "goc"), ("Starlink", "sl"), ("Chuẩn", "sl"), ("Nguồn", "sl"), ("Số", "so-do"), ("Công thức", "so-do"), ("Mô hình", "so-do"), ("Chưa biết", "cb"), ("Chỗ phải", "bay"), ("Bẫy", "bay")):
            h = re.sub(rf"<p>(<strong>{word})", rf'<p class="{cls}">\1', h)
        h = h.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
        out.append(h)
    return "\n".join(out)
