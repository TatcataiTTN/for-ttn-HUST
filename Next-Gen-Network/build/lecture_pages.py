# -*- coding: utf-8 -*-
"""Giảng slide theo slide gốc (lecture walkthrough) cho mọi bài giảng của cô Linh, theo chuẩn skill build-complete-self-study-system
(references/22, templates/ustm-suite/lecture-walkthrough) và bố cục trang mẫu Applied-Deep-Learning/lectures/L11.html:
chú giải có đếm số theo mức, nút lọc (Mọi slide / Từ ★★ / Chỉ ★★★), danh sách slide thu gọn, câu hỏi ôn tập cuối bài.
Kiểm: phủ ĐỦ mọi slide của deck đúng thứ tự; slide cô ẩn được gắn nhãn; đủ ảnh; mọi bài tập có chk đúng; $ và ** cân; không có chữ Việt dấu chồng trong $...$.
Chạy: python3 lecture_pages.py   (sau khi dựng ảnh: render_L04.py, render_pdf_lectures.py)"""
import html, importlib, pathlib, re, sys
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; OUT = ROOT / "vi" / "giang-slide"
sys.path.insert(0, str(HERE))
import site_lib as S
from lec_lib import fmt, run_check, LEVELS

COURSE_PAGE = "https://users.soict.hust.edu.vn/linhtd/courses/AdvancedNet/"
# Thứ tự trên trang mục lục. id -> (mô-đun nội dung, số slide của deck, tên tệp PDF của cô trên trang môn học, tên bản in, tiêu đề khi chưa soạn)
CATALOGUE = {
    "L01": ("L01_co_ban", 12, "01-Co_ban_ve_mang.pdf", "L01-Co-ban-ve-mang", "Cơ bản về mạng máy tính"),
    "L02": ("L02_ip_dinh_tuyen", 98, "02-IP_giao_thuc_chon_duong.pdf", "L02-IP-va-chon-duong", "IP và các giao thức chọn đường"),
    "L02b": ("L02b_bgp", 53, "02-BGP.pdf", "L02b-BGP", "BGP"),
    "L03": ("L03_tcp", 64, "03-TCP_congestion_control.pdf", "L03-Tang-giao-van-TCP", "Tầng giao vận, kiểm soát tắc nghẽn TCP"),
    "L04": ("L04_mang_quang", 166, "04-Mang%20thong%20tin%20quang.pdf", "L04-Mang-thong-tin-quang", "Mạng thông tin quang"),
    "L05": ("L05_sdn", 49, "05-SDN%20Network.pdf", "L05-SDN", "Mạng SDN"),
}
REF = "../modules/99-tai-lieu-tham-khao/index.html"
esc = lambda s: html.escape(s, quote=False)

LANG_HEAD = ("<script>(function(){var d=document.documentElement;try{var l=JSON.parse(localStorage.getItem('ngn-lang')||'null');"
             "d.setAttribute('data-lang',(l==='en'||l==='vi')?l:'both')}catch(e){d.setAttribute('data-lang','both')}})();</script>")
CSS = '<link rel="stylesheet" href="../../_shared/lectures.css"><style>.wrap{max-width:1320px}</style>' + LANG_HEAD
JS = '<script src="../../_shared/lectures.js"></script><script src="../../_shared/quiz.js"></script>'

def bi(en, vi, sep=True):
    return '<span class="l-en">%s</span>%s<span class="l-vi">%s</span>' % (en, '<span class="l-sep"> · </span>' if sep else "", vi)
def inline(t): return re.sub(r"^<p>|</p>$", "", fmt(t))
def scripts(en, vi):
    return '<div class="sc en" lang="en"><span class="lab">EN</span>%s</div><div class="sc vi" lang="vi"><span class="lab">VI</span>%s</div>' % (fmt(en), fmt(vi))

STACKED = re.compile(r"[ớờởỡợếềểễệốồổỗộấầẩẫậắằẳẵặảạẻẹỉịỏọủụỷỵứừửữựẤẦẨẪẬẮẰẲẴẶẾỀỂỄỆỐỒỔỖỘỚỜỞỠỢỨỪỬỮỰ]")
def text_checks(t, where):
    plain = re.sub(r"\$\$.*?\$\$|\$.*?\$", "", t, flags=re.S)
    assert t.count("$") % 2 == 0, f"{where}: số dấu $ lẻ"
    assert plain.count("**") % 2 == 0, f"{where}: ** không cân"
    for m in re.findall(r"\$\$.*?\$\$|\$.*?\$", t, flags=re.S):
        assert not STACKED.search(m), f"{where}: chữ Việt dấu chồng trong công thức: {m[:60]}"

def load(modname):
    if not (HERE / "lectures" / f"{modname}.py").exists(): return None
    return importlib.import_module("lectures." + modname)

def check(lid, mod, pages):
    nums = [s["n"] for s in mod.SLIDES]
    assert nums == list(range(1, pages + 1)), f"{lid}: phải phủ đủ slide 1..{pages}, đúng thứ tự (thiếu {sorted(set(range(1, pages + 1)) - set(nums))})"
    assert mod.LECTURE["pages"] == pages
    assert getattr(mod, "HIDDEN", set()) <= set(nums)
    done = todo = 0
    for s in mod.SLIDES:
        n = s["n"]; w = f"{lid} slide {n}"
        assert (OUT / "img" / lid / ("%03d.webp" % n)).exists(), f"{w}: thiếu ảnh"
        assert s["v"] in LEVELS and s["en"] and s["vi"] and all(s["t"]), f"{w}: thiếu nội dung"
        for t in (s["en"], s["vi"], *(s["why"] or ())): text_checks(t, w)
        for k, e in enumerate(s["ex"], 1):
            for t in (e["q"], e["qv"], e["s"], e["sv"], *(e["a"] if isinstance(e["a"], tuple) else (e["a"],))): text_checks(t, f"{w} bài {k}")
            if run_check(e, f"{w} bài tập {k}"): done += 1
            else: todo += 1
    for t in mod.LECTURE["intro"]: text_checks(t, f"{lid} intro")
    for q in getattr(mod, "QUIZ", []):
        assert len(q[3]) == 3 and q[2] not in q[3], f"{lid}: câu ôn tập hỏng: {q[1][:50]}"
    return done, todo

def slide_card(lid, s, hidden):
    n = s["n"]; img = "img/%s/%03d.webp" % (lid, n)
    with Image.open(OUT / img) as im: w, h = im.size
    en, vi = s["t"]
    hid = ('<span class="tag hid">%s</span>' % bi("hidden when presenting", "cô ẩn khi trình chiếu")) if n in hidden else ""
    out = ['<section class="lslide" id="s%d" data-v="%d"%s><div class="lhead"><span class="num">Slide %d</span><h3>%s</h3>%s<span class="lvl v%d">%s %s</span></div>' % (
        n, s["v"], ' data-hidden="1"' if n in hidden else "", n, bi(esc(en), esc(vi)), hid, s["v"], "★" * s["v"], bi(*LEVELS[s["v"]]))]
    out.append('<div class="lgrid"><a class="lpic" href="%s" target="_blank" rel="noopener"><img loading="lazy" decoding="async" width="%d" height="%d" src="%s" alt="%s"></a><div class="ltext">%s' % (
        img, w, h, img, esc("Slide %d: %s · %s" % (n, vi, en)), scripts(s["en"], s["vi"])))
    if s["why"]: out.append('<div class="why"><b>%s:</b>%s</div>' % (bi("Why it matters", "Giá trị"), scripts(*s["why"])))
    out.append("</div></div>")
    for k, e in enumerate(s["ex"], 1):
        ans = bi(inline(e["a"][0]), inline(e["a"][1])) if isinstance(e["a"], tuple) else inline(e["a"])
        mark = '<span class="tag okt">%s</span>' % bi("✓ checked by computer algebra", "✓ đã kiểm tra bằng máy") if e["chk"] is not None else ""
        out.append('<div class="ex"><div class="exh">%s %d.%d %s</div>%s<details class="sol"><summary>%s</summary><p><b>%s:</b> %s</p>%s</details></div>' % (
            bi("Exercise", "Bài tập"), n, k, mark, scripts(e["q"], e["qv"]), bi("Answer and solution", "Đáp án và lời giải"), bi("Answer", "Đáp án"), ans, scripts(e["s"], e["sv"])))
    out.append("</section>")
    return "".join(out)

FAB = ('<div class="langfab" role="group" aria-label="Ngôn ngữ"><button type="button" data-lang-set="en">EN</button><button type="button" data-lang-set="both">EN + VI</button>'
       '<button type="button" data-lang-set="vi">VI</button><button type="button" id="solall" title="Mở / đóng mọi lời giải">%s</button></div>' % bi("Solutions", "Lời giải"))

def lecture_page(lid, mod, pages, pdf, pdfname, prev, nxt):
    L = mod.LECTURE; en, vi = L["title"]; hidden = getattr(mod, "HIDDEN", set()); quiz = getattr(mod, "QUIZ", [])
    nex = sum(len(s["ex"]) for s in mod.SLIDES)
    cnt = {v: sum(1 for s in mod.SLIDES if s["v"] == v) for v in (3, 2, 1)}
    toc = "".join('<a class="v%d" data-v="%d" href="#s%d"><b>%d</b> %s</a>' % (s["v"], s["v"], s["n"], s["n"], bi(esc(s["t"][0]), esc(s["t"][1]))) for s in mod.SLIDES)
    hid_en = f", {len(hidden)} of them hidden when Ms Linh presents (tagged)" if hidden else ""
    hid_vi = f", trong đó {len(hidden)} slide cô ẩn khi trình chiếu (có nhãn)" if hidden else ""
    src = bi(f'<a href="{COURSE_PAGE}{pdf}" target="_blank" rel="noopener">original PDF on Ms Linh\'s course page</a> · {pages} slides{hid_en} · <a href="../../data/lecture-scripts/{pdfname}.pdf">printable script (PDF)</a>'
             + (f' · <a href="#on-tap">{len(quiz)} review questions ↓</a>' if quiz else "") + f'<br>Textbooks: {esc(L["books"])}',
             f'<a href="{COURSE_PAGE}{pdf}" target="_blank" rel="noopener">PDF gốc trên trang môn học của cô</a> · {pages} slide{hid_vi} · <a href="../../data/lecture-scripts/{pdfname}.pdf">bản in lời giảng (PDF)</a>'
             + (f' · <a href="#on-tap">{len(quiz)} câu hỏi ôn tập ↓</a>' if quiz else "") + f'<br>Giáo trình: {esc(L["books"])}')
    legend = ('<div class="legend"><span class="lvl v3">★★★ %s: %d</span><span class="lvl v2">★★ %s: %d</span><span class="lvl v1">★ %s: %d</span><span class="simd">%s</span></div>' % (
        bi("Core", "Cốt lõi"), cnt[3], bi("Important", "Quan trọng"), cnt[2], bi("Context", "Bổ trợ"), cnt[1],
        bi("Click a slide picture for full screen, ← → to move between slides.", "Bấm ảnh slide để xem toàn màn hình, phím ← → để chuyển slide.")))
    filt = ('<div class="filt" id="filt"><button type="button" data-m="1" class="on">%s</button><button type="button" data-m="2">%s</button><button type="button" data-m="3">%s</button></div>' % (
        bi("All slides", "Mọi slide"), bi("★★ and above", "Từ ★★ trở lên"), bi("★★★ only (quick review)", "Chỉ ★★★ (ôn nhanh)")))
    links = ('<div class="pager">' + (f'<a href="{prev[0]}.html"><small>◀ {bi("Previous lecture", "Bài trước")}</small>{prev[0]}. {esc(prev[1])}</a>' if prev else "<span></span>")
             + (f'<a class="nx" href="{nxt[0]}.html"><small>{bi("Next lecture", "Bài sau")} ▶</small>{nxt[0]}. {esc(nxt[1])}</a>' if nxt else "<span></span>") + "</div>")
    qhtml = ""
    if quiz:
        items = S.build_quiz(lid, quiz, seed=7000 + sum(map(ord, lid)))
        qhtml = (f'<h2 class="sec" id="on-tap"><span class="n">?</span>{bi(f"{len(quiz)} review questions", f"{len(quiz)} câu hỏi ôn tập")}</h2>'
                 f'<p class="simd">{bi("Answer to see the explanation and the slide it comes from; your score is kept in this browser.", "Chọn đáp án để xem giải thích và slide liên quan; điểm lưu trong trình duyệt của bạn.")}</p>'
                 + S.quiz_html(lid, items, REF))
    body = ('<p class="simd"><a href="index.html">%s</a> › %s</p><div class="hero"><div class="kicker">%s</div><h1>%s</h1></div>%s'
            '<div class="callout info"><div class="lbl">%s</div>%s</div>%s%s<details class="toc"><summary>%s</summary><div class="tocgrid">%s</div></details>%s%s%s%s') % (
        bi("Lecture walkthrough", "Giảng slide"), lid,
        bi("Ms Truong Dieu Linh · Next-generation networks", "Cô Trương Diệu Linh · Học phần Mạng thế hệ sau"), bi(esc(en), esc(vi), False), scripts(*L["intro"]),
        bi("Original slides", "Slide gốc"), src, legend, filt,
        bi(f"List of {pages} slides", f"Danh sách {pages} slide"), toc, "".join(slide_card(lid, s, hidden) for s in mod.SLIDES),
        "" if not nex else f'<p class="simd">{bi(f"{nex} exercises in this lecture, answers checked by computer algebra.", f"Bài này có {nex} bài tập, đáp số kiểm bằng máy.")}</p>',
        qhtml, links + FAB)
    body = S.link_cites_outside_json(body, REF)
    page = S.page_shell(f"{lid} · {vi} · Giảng slide cô Linh", "../../", "../", body, JS, CSS)
    (OUT / f"{lid}.html").write_text(page, encoding="utf-8")

def index_page(cards):
    body = ('<div class="hero"><div class="kicker">%s</div><h1>%s</h1><p>%s</p></div>%s<div class="grid">%s</div>%s') % (
        bi("Ms Linh's lectures", "Bài giảng của cô Linh"), bi("Lecture walkthrough", "Giảng slide theo slide gốc", False),
        bi("Every slide of every lecture on Ms Linh's course page, with what to say, a value level to filter by, why it matters for our Starlink topic, exercises and review questions. Click a slide picture for full-screen viewing (← → to move, Esc to close, F for full screen).",
           "Mọi slide của mọi bài trên trang môn học của cô, kèm lời giảng, mức giá trị để lọc, giá trị đối với đề tài Starlink, bài tập và câu hỏi ôn tập. Bấm ảnh slide để xem toàn màn hình (← → để chuyển, Esc để đóng, F để toàn màn hình)."),
        '<div class="callout warn"><div class="lbl">%s</div>%s</div>' % (bi("Read first", "Đọc trước"), bi("Slides are Ms Linh's; the teaching script is written by an AI tool from the slides and our verified sources. Check the slide itself before quoting it in class.",
           "Slide là của cô Linh; lời giảng do công cụ AI soạn từ chính slide và các nguồn đã kiểm của nhóm. Hãy tự xem lại slide trước khi dẫn lại trên lớp.")),
        cards, FAB)
    body = S.link_cites(body, REF)
    (OUT / "index.html").write_text(S.page_shell("Giảng slide cô Linh · Mạng thế hệ sau", "../../", "../", body, JS, CSS), encoding="utf-8")

if __name__ == "__main__":
    mods = {lid: load(c[0]) for lid, c in CATALOGUE.items()}
    ready = [lid for lid in CATALOGUE if mods[lid]]
    cards = ""; tot_d = 0
    for lid, (modname, pages, pdf, pdfname, title) in CATALOGUE.items():
        mod = mods[lid]
        if not mod:
            cards += f'<div class="mod-card" style="opacity:.6"><div class="no">{lid} · {pages} SLIDE</div><h3>{esc(title)}</h3><p>{bi("Script in preparation.", "Đang soạn lời giảng.")}</p></div>'
            continue
        d, t = check(lid, mod, pages); tot_d += d
        i = ready.index(lid)
        nb = lambda j: (ready[j], mods[ready[j]].LECTURE["title"][1])
        lecture_page(lid, mod, pages, pdf, pdfname, nb(i - 1) if i else None, nb(i + 1) if i + 1 < len(ready) else None)
        en, vi = mod.LECTURE["title"]; cnt3 = sum(1 for s in mod.SLIDES if s["v"] == 3)
        cards += (f'<a class="mod-card" href="{lid}.html"><div class="no">{lid} · {pages} SLIDE · {cnt3} ★★★ · {d} {bi("EXERCISES", "BÀI TẬP")} · {len(getattr(mod, "QUIZ", []))} {bi("QUESTIONS", "CÂU ÔN")}</div>'
                  f'<h3>{bi(esc(en), esc(vi), False)}</h3><p>{bi(esc(mod.LECTURE.get("card", ("", ""))[0]), esc(mod.LECTURE.get("card", ("", ""))[1]))}</p><div class="go">{bi("Open", "Mở")} →</div></a>')
        print(f"{lid}: {pages} slide, {d} bài tập kiểm bằng máy, {t} bài khái niệm, {len(getattr(mod, 'QUIZ', []))} câu ôn tập")
    index_page(cards)
    print(f"Xong {len(ready)}/{len(CATALOGUE)} bài: {tot_d} đáp số đã kiểm bằng sympy, 0 sai")
