# -*- coding: utf-8 -*-
"""Giảng slide theo slide gốc (lecture walkthrough), theo chuẩn skill build-complete-self-study-system (references/22, templates/ustm-suite/lecture-walkthrough),
dựng trong khung trang HUST của site. Ghi vi/giang-slide/index.html và vi/giang-slide/<ID>.html.
Kiểm: slide đúng thứ tự, không trùng, nằm trong deck, không phải slide ẩn; đủ ảnh; mọi bài tập có chk đúng; $ và ** cân; không có chữ Việt dấu chồng trong $...$.
Chạy: python3 lecture_pages.py   (sau render_L04.py)"""
import html, importlib, pathlib, re, sys, unicodedata
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; OUT = ROOT / "vi" / "giang-slide"
sys.path.insert(0, str(HERE))
import site_lib as S
from lec_lib import fmt, run_check, LEVELS

COURSE_PAGE = "https://users.soict.hust.edu.vn/linhtd/courses/AdvancedNet/"
# id -> (mô-đun nội dung, số slide của deck gốc, slide cô ẩn khi trình chiếu, PDF của cô trên trang môn học)
CATALOGUE = {"L04": ("L04_mang_quang", 166, {61, 75, 76, 104, 105, 106, 107, 134, 151, 158, 159, 160, 161}, COURSE_PAGE + "04-Mang%20thong%20tin%20quang.pdf")}
OTHER = [("L01", "Cơ bản về mạng máy tính"), ("L02", "IP và các giao thức chọn đường; BGP"), ("L03", "Tầng giao vận, quản lý tắc nghẽn"), ("L05", "Mạng SDN")]
REF = "../modules/99-tai-lieu-tham-khao/index.html"
PDFNAME = {"L04": "L04-Mang-thong-tin-quang"}      # bản in do build/script_pdf.py tạo
esc = lambda s: html.escape(s, quote=False)

LANG_HEAD = ("<script>(function(){var d=document.documentElement;try{var l=JSON.parse(localStorage.getItem('ngn-lang')||'null');"
             "d.setAttribute('data-lang',(l==='en'||l==='vi')?l:'both')}catch(e){d.setAttribute('data-lang','both')}})();</script>")
CSS = '<link rel="stylesheet" href="../../_shared/lectures.css"><style>.wrap{max-width:1320px}</style>' + LANG_HEAD
JS = '<script src="../../_shared/lectures.js"></script>'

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

def check(lid, mod, pages, hidden):
    nums = [s["n"] for s in mod.SLIDES]
    assert nums == sorted(set(nums)), f"{lid}: slide phải đúng thứ tự, không trùng"
    assert all(1 <= n <= pages for n in nums), f"{lid}: slide ngoài deck"
    assert not set(nums) & hidden, f"{lid}: có slide cô ẩn: {sorted(set(nums) & hidden)}"
    assert mod.LECTURE["pages"] == pages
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
    return done, todo

def slide_card(lid, s):
    n = s["n"]; img = "img/%s/%03d.webp" % (lid, n)
    with Image.open(OUT / img) as im: w, h = im.size
    en, vi = s["t"]
    out = ['<section class="lslide" id="s%d"><div class="lhead"><span class="num">Slide %d</span><h3>%s</h3><span class="lvl v%d">%s %s</span></div>' % (n, n, bi(esc(en), esc(vi)), s["v"], "★" * s["v"], bi(*LEVELS[s["v"]]))]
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

def lecture_page(lid, mod, pages, hidden, pdf):
    L = mod.LECTURE; en, vi = L["title"]; nex = sum(len(s["ex"]) for s in mod.SLIDES)
    toc = "".join('<a class="v%d" href="#s%d"><b>%d</b> %s</a>' % (s["v"], s["n"], s["n"], bi(esc(s["t"][0]), esc(s["t"][1]))) for s in mod.SLIDES)
    cnt = {v: sum(1 for s in mod.SLIDES if s["v"] == v) for v in (3, 2, 1)}
    body = ('<p class="simd"><a href="index.html">%s</a> › %s</p><div class="hero"><div class="kicker">%s</div><h1>%s</h1></div>%s'
            '<div class="callout info"><div class="lbl">%s</div>%s</div>'
            '<div class="legend"><span class="lvl v3">★★★ %s</span> %d <span class="lvl v2">★★ %s</span> %d <span class="lvl v1">★ %s</span> %d <span class="simd">· %d %s</span></div>'
            '<details class="toc" open><summary>%s (%d / %d)</summary><div class="tocgrid">%s</div></details>%s%s') % (
        bi("Lecture walkthrough", "Giảng slide"), lid, bi("Ms Truong Dieu Linh · Lecture %s of the course" % lid[1:].lstrip("0"), "Cô Trương Diệu Linh · Bài %s của học phần Mạng thế hệ sau" % lid[1:].lstrip("0")), bi(esc(en), esc(vi), False), scripts(*L["intro"]),
        bi("Original slides", "Slide gốc"),
        bi('Ms Linh posts her slides on <a href="%s" target="_blank" rel="noopener">her course page</a> (<a href="%s" target="_blank" rel="noopener">PDF of this lecture</a>, 2024 version). The pictures here are rendered from the newer deck she shared on 21/11/2026: %d slides, of which %d are hidden when she presents. Slide numbers are hers. Textbooks: %s. <b><a href="../../data/lecture-scripts/%s.pdf">Printable PDF</a></b> (A4 landscape, slide left, script right).' % (COURSE_PAGE, pdf, pages, len(hidden), esc(L["books"]), PDFNAME[lid]),
           'Cô đăng slide ở <a href="%s" target="_blank" rel="noopener">trang môn học của cô</a> (<a href="%s" target="_blank" rel="noopener">PDF bài này</a>, bản 2024). Ảnh ở đây dựng từ bộ slide mới hơn cô chia sẻ, sửa 21/11/2026: %d slide, trong đó %d slide cô ẩn khi trình chiếu. Số slide giữ đúng số của cô. Giáo trình: %s. <b><a href="../../data/lecture-scripts/%s.pdf">Bản in PDF</a></b> (A4 ngang, slide trái, lời giảng phải).' % (COURSE_PAGE, pdf, pages, len(hidden), esc(L["books"]), PDFNAME[lid])),
        bi("Core", "Cốt lõi"), cnt[3], bi("Important", "Quan trọng"), cnt[2], bi("Context", "Bổ trợ"), cnt[1], nex, bi("exercises, answers checked by computer algebra", "bài tập, đáp số kiểm bằng máy"),
        bi("Important slides", "Slide quan trọng"), len(mod.SLIDES), pages, toc, "".join(slide_card(lid, s) for s in mod.SLIDES), FAB)
    body = S.link_cites(body, REF)
    page = S.page_shell(f"{lid} · Mạng thông tin quang · Giảng slide cô Linh", "../../", "../", body, JS, CSS)
    (OUT / f"{lid}.html").write_text(page, encoding="utf-8")

def index_page(cards):
    others = "".join('<div class="mod-card" style="opacity:.7"><div class="no">BÀI %s</div><h3>%s</h3><p>%s</p></div>' % (
        lid[1:], esc(t), bi('Not on this site yet: see <a href="%s" target="_blank" rel="noopener">the course page</a>.' % COURSE_PAGE, 'Chưa có trên site: xem <a href="%s" target="_blank" rel="noopener">trang môn học của cô</a>.' % COURSE_PAGE)) for lid, t in OTHER)
    body = ('<div class="hero"><div class="kicker">%s</div><h1>%s</h1><p>%s</p></div>%s<h2 class="sec">%s</h2><div class="grid">%s</div><h2 class="sec">%s</h2><div class="grid">%s</div>%s') % (
        bi("Ms Linh's lectures", "Bài giảng của cô Linh"), bi("Lecture walkthrough", "Giảng slide theo slide gốc", False),
        bi("Each card is one original slide with what to say, why it matters for our Starlink topic and exercises with hidden solutions. Click a slide picture for full-screen viewing (← → to move, Esc to close, F for full screen).",
           "Mỗi thẻ là một slide gốc kèm lời giảng, giá trị đối với đề tài Starlink và bài tập có lời giải ẩn. Bấm ảnh slide để xem toàn màn hình (← → để chuyển, Esc để đóng, F để toàn màn hình)."),
        '<div class="callout warn"><div class="lbl">%s</div>%s</div>' % (bi("Read first", "Đọc trước"), bi("Slides are Ms Linh's; the teaching script is written by an AI tool from the slides and our verified sources. Check the slide itself before quoting it in class.",
           "Slide là của cô Linh; lời giảng do công cụ AI soạn từ chính slide và các nguồn đã kiểm của nhóm. Hãy tự xem lại slide trước khi dẫn lại trên lớp.")),
        bi("Available", "Đã có"), cards, bi("Other lectures of the course", "Các bài khác của học phần"), others, FAB)
    body = S.link_cites(body, REF)
    (OUT / "index.html").write_text(S.page_shell("Giảng slide cô Linh · Mạng thế hệ sau", "../../", "../", body, JS, CSS), encoding="utf-8")

if __name__ == "__main__":
    cards = ""; tot_d = tot_t = 0
    for lid, (modname, pages, hidden, pdf) in CATALOGUE.items():
        mod = importlib.import_module("lectures." + modname)
        d, t = check(lid, mod, pages, hidden); tot_d += d; tot_t += t
        lecture_page(lid, mod, pages, hidden, pdf)
        en, vi = mod.LECTURE["title"]; nex = sum(len(s["ex"]) for s in mod.SLIDES)
        cards += '<a class="mod-card" href="%s.html"><div class="no">BÀI %s · %d / %d SLIDE · %d BÀI TẬP</div><h3>%s</h3><p>%s</p><div class="go">%s →</div></a>' % (
            lid, lid[1:], len(mod.SLIDES), pages, nex, bi(esc(en), esc(vi), False), bi("Fibre, FSO and HAPs, SONET, WDM, RWA, availability and protection, optical access.", "Sợi quang, FSO và HAP, SONET, WDM, RWA, tính sẵn sàng và dự phòng, truy nhập quang."), bi("Open", "Mở"))
        print(f"{lid}: {len(mod.SLIDES)} slide, {d} bài tập kiểm bằng máy, {t} bài khái niệm")
    index_page(cards)
    print(f"Xong: {tot_d} đáp số đã kiểm bằng sympy, 0 sai")
