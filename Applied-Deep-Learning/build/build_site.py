# -*- coding: utf-8 -*-
"""Dựng toàn bộ site Applied Deep Learning (IT4653) từ build/lectures/*.py, build/project/*.py.

    python3 build/build_site.py          # từ thư mục Applied-Deep-Learning

Ghi: index.html, lectures/index.html, lectures/Lxx.html, quiz/index.html, data/questions.json, project/index.html, project/slides.html.
Dừng (mã thoát 1) nếu một bài có lỗi theo lec_lib.problems (thiếu slide, ảnh, câu hỏi chk sai...).
Bài chưa có file lời giảng thì hiện "Đang soạn".
"""
import html, importlib.util, json, os, random, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from lec_lib import fmt, problems, LEVELS  # noqa: E402
from catalogue import LECTURES, PAGES  # noqa: E402

esc = html.escape
COURSE = "Học sâu và ứng dụng"
KATEX = ('<link rel="stylesheet" href="{b}vendor/katex/katex.min.css"><script defer src="{b}vendor/katex/katex.min.js"></script>'
         '<script defer src="{b}vendor/katex/auto-render.min.js"></script>')
NAV = [("index.html", "Trang chủ", "home"), ("lectures/index.html", "Bài giảng", "lectures"), ("quiz/index.html", "Câu hỏi và thi thử", "quiz"), ("cong-thuc/index.html", "Công thức", "formulas"),
       ("project/index.html", "Đồ án nhóm", "project")]


def page(path, title, body, active, desc="", scripts=()):
    depth = path.count("/")
    b = "../" * depth
    nav = "".join('<a href="%s%s"%s>%s</a>' % (b, href, ' class="on"' if key == active else "", lab) for href, lab, key in NAV)
    extra = "".join('<script defer src="%sassets/%s"></script>' % (b, s) for s in scripts)
    h = ('<!DOCTYPE html><html lang="vi" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>%s · %s</title><meta name="description" content="%s"><link rel="stylesheet" href="%sassets/site.css">%s'
         '<script>window.ADL_BASE="%s";try{document.documentElement.setAttribute("data-theme",JSON.parse(localStorage.getItem("adl:theme")||\'"light"\'))}catch(e){}</script>'
         '<script defer src="%sassets/site.js"></script>%s</head><body>'
         '<header class="top"><a class="brand" href="%sindex.html"><img src="%sassets/hust_logo.png" alt="HUST"><span>Applied Deep Learning<small>IT4653 · %s</small></span></a>'
         '<nav>%s</nav><button id="theme" type="button" title="Sáng / tối">◐</button></header><main class="wrap">%s</main>'
         '<footer class="foot">Tài liệu tự học không chính thức cho môn IT4653, Đại học Bách khoa Hà Nội. Slide gốc và lecture note thuộc về giảng viên môn học. '
         'Tiến độ làm bài chỉ lưu trong trình duyệt của bạn.</footer></body></html>') % (
        esc(title), COURSE, esc(desc or title), b, KATEX.format(b=b), b, b, extra, b, b, COURSE, nav, body)
    p = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(h)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_SLOT = 0


def questions(lid, mod):
    """Câu hỏi của một bài, đáp án đúng xáo vị trí bằng seed cố định theo mã câu (không phụ thuộc lần build)."""
    out = []
    QS = getattr(mod, "QUESTIONS", [])
    global _SLOT
    slots = [(_SLOT + k) % 4 for k in range(len(QS))]   # vị trí đáp án đúng chia đều A-D, nối tiếp qua các bài; thứ tự xáo theo seed của bài
    _SLOT += len(QS)
    random.Random(lid).shuffle(slots)
    for i, q in enumerate(QS, 1):
        qid = "%s-%d" % (lid, i)
        opts = [q["a"]] + q["w"]
        rest = list(range(1, len(opts)))
        random.Random(qid).shuffle(rest)
        pos = slots[i - 1] % len(opts)
        order = rest[:pos] + [0] + rest[pos:]
        out.append(dict(id=qid, lec=lid, q=fmt(q["q"], inline=True), opts=[fmt(opts[k], inline=True) for k in order],
                        ans=order.index(0), e=fmt(q["e"], inline=True), slide=q["slide"]))
    return out


def slide_card(imgdir_rel, lid, s, imgsize):
    n = s["n"]; img = "%s/%03d.webp" % (imgdir_rel, n)
    w, h = imgsize
    why = '<div class="why"><b>Vì sao quan trọng:</b> %s</div>' % fmt(s["why"], inline=True) if s["why"] else ""
    return ('<section class="lslide" id="s%d" data-v="%d"><div class="lhead"><span class="num">Slide %d</span><h3>%s</h3><span class="lvl v%d">%s %s</span></div>'
            '<div class="lgrid"><a class="lpic" href="%s" target="_blank" rel="noopener"><img loading="lazy" decoding="async" width="%d" height="%d" src="%s" alt="%s"></a>'
            '<div class="ltext">%s%s</div></div></section>') % (
        n, s["v"], n, esc(s["t"]), s["v"], "★" * s["v"], LEVELS[s["v"]], img, w, h, img, esc("Slide %d (%s): %s" % (n, lid, s["t"])), fmt(s["s"]), why)


FILTER_JS = ("<script>document.addEventListener('DOMContentLoaded',function(){var f=document.getElementById('filt');if(!f)return;"
             "f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var m=+b.getAttribute('data-m');"
             "[].forEach.call(f.querySelectorAll('button'),function(x){x.classList.toggle('on',x===b)});"
             "[].forEach.call(document.querySelectorAll('.lslide'),function(s){s.style.display=(+s.getAttribute('data-v')>=m)?'':'none'})})});</script>")


def walkthrough(path, lid, mod, imgdir_rel, imgdir_abs, header_html, qs, prevnext=""):
    sl = mod.SLIDES
    toc = "".join('<a class="v%d" href="#s%d"><b>%d</b> %s</a>' % (s["v"], s["n"], s["n"], esc(s["t"])) for s in sl)
    sizes = {}
    for s in sl:
        with Image.open(os.path.join(imgdir_abs, "%03d.webp" % s["n"])) as im:
            sizes[s["n"]] = im.size
    cnt = {v: sum(1 for s in sl if s["v"] == v) for v in (3, 2, 1)}
    legend = ('<div class="legend"><span class="lvl v3">★★★ Cốt lõi: %d</span><span class="lvl v2">★★ Quan trọng: %d</span><span class="lvl v1">★ Bổ trợ: %d</span>'
              '<span class="muted">Bấm ảnh slide để xem toàn màn hình, phím ← → để chuyển slide.</span></div>'
              '<div class="filt" id="filt"><button type="button" data-m="1" class="on">Mọi slide</button><button type="button" data-m="2">Từ ★★ trở lên</button>'
              '<button type="button" data-m="3">Chỉ ★★★ (ôn nhanh)</button></div>') % (cnt[3], cnt[2], cnt[1])
    quiz = ""
    if qs:
        quiz = ('<h2 id="quiz-h">Câu hỏi ôn tập (%d câu)</h2><div class="score"><span id="qscore"></span><button type="button" class="btn alt" id="qreset">Làm lại</button>'
                '<a class="btn alt" href="%squiz/index.html#%s">Thi thử bài này</a></div><div id="quiz"></div><script type="application/json" id="qdata">%s</script>') % (
            len(qs), "../" * path.count("/"), lid, json.dumps(qs, ensure_ascii=False).replace("</", "<\\/"))
    body = (header_html + legend + '<details class="toc"><summary>Danh sách %d slide</summary><div class="tocgrid">%s</div></details>' % (len(sl), toc)
            + "".join(slide_card(imgdir_rel, lid, s, sizes[s["n"]]) for s in sl) + quiz + prevnext + FILTER_JS)
    return body


def build():
    bad = False; allq = []; cards = []; built = []
    for lid, pages, pdf, vi, en, notes in LECTURES:
        p = os.path.join(HERE, "lectures", lid + ".py")
        if not os.path.exists(p):
            cards.append('<div class="card" style="opacity:.6"><span class="id">%s</span><b>%s</b><span>%s · %d slide · đang soạn lời giảng</span></div>' % (lid, esc(vi), esc(en), pages))
            continue
        mod = load(p, lid)
        P = problems(mod, pages, lambda n: os.path.exists(os.path.join(SITE, "lectures", "img", lid, "%03d.webp" % n)))
        if P:
            bad = True
            print("%s: %d lỗi, ví dụ: %s" % (lid, len(P), P[:3]))
            continue
        built.append((lid, pages, pdf, vi, en, notes, mod))
    for k, (lid, pages, pdf, vi, en, notes, mod) in enumerate(built):
        qs = questions(lid, mod); allq += qs
        L = mod.LECTURE
        prev = built[k - 1] if k else None; nxt = built[k + 1] if k + 1 < len(built) else None
        pn = '<div class="row">%s<a class="btn alt" href="index.html">Mọi bài giảng</a>%s</div>' % (
            '<a class="btn alt" href="%s.html">◀ %s %s</a>' % (prev[0], prev[0], esc(prev[3])) if prev else "",
            '<a class="btn" href="%s.html">%s %s ▶</a>' % (nxt[0], nxt[0], esc(nxt[3])) if nxt else "")
        notelinks = " · ".join('<a href="notes/%s">%s</a>' % (n, esc(n.replace("HocSau_", "").replace(".pdf", "").replace("_", " "))) for n in notes)
        head = ('<p class="crumb muted"><a href="index.html">Bài giảng</a> › %s</p><h1>%s · %s<small>%s</small></h1>'
                '<div class="callout">%s</div><div class="callout red"><b>Slide gốc:</b> <a href="pdf/%s">%s</a> (%d slide) · <b>Lecture note:</b> %s'
                '%s</div>') % (lid, lid, esc(vi), esc(en), fmt(L["intro"]), pdf, pdf, pages, notelinks,
                               " · <a href=\"#quiz-h\">%d câu hỏi ôn tập ↓</a>" % len(qs) if qs else "")
        body = walkthrough("lectures/%s.html" % lid, lid, mod, "img/" + lid, os.path.join(SITE, "lectures", "img", lid), head, qs, pn)
        page("lectures/%s.html" % lid, "%s %s" % (lid, vi), body, "lectures", "%s: %s (%s), giảng từng slide" % (lid, vi, en), scripts=["lightbox.js"])
        v3 = sum(1 for s in mod.SLIDES if s["v"] == 3)
        cards.append('<a class="card" href="%s.html"><span class="id">%s</span><b>%s</b><span>%s · %d slide (%d cốt lõi) · %d câu hỏi</span><div class="bar" data-qids="%s"></div></a>' % (
            lid, lid, esc(vi), esc(en), pages, v3, len(qs), ",".join(q["id"] for q in qs)))
    page("lectures/index.html", "Bài giảng", '<h1>Bài giảng theo slide gốc<small>11 bài, %d slide, lời giảng tiếng Việt từng slide</small></h1>'
         '<div class="callout">Mỗi bài là bộ slide gốc của giảng viên, từng slide có lời giảng, mức độ quan trọng (★★★ cốt lõi, ★★ quan trọng, ★ bổ trợ) và cuối bài có câu hỏi ôn tập. '
         'Ôn nhanh trước thi: mở bài rồi chọn "Chỉ ★★★".</div><div class="cards">%s</div>' % (sum(l[1] for l in LECTURES), "".join(cards)), "lectures")

    # ---- đồ án ----
    pq = []
    pp = os.path.join(HERE, "project", "P01.py")
    if os.path.exists(pp):
        mod = load(pp, "P01")
        P = problems(mod, PAGES["P01"], lambda n: os.path.exists(os.path.join(SITE, "project", "img", "%03d.webp" % n)))
        if P:
            bad = True; print("P01: %d lỗi, ví dụ: %s" % (len(P), P[:3]))
        else:
            pq = questions("P01", mod); allq += pq
            head = ('<p class="crumb muted"><a href="index.html">Đồ án nhóm</a> › Slide bảo vệ</p><h1>Giải thích từng slide bảo vệ<small>%s</small></h1><div class="callout">%s</div>'
                    '<div class="callout red"><a href="index.html">← Đọc trước: đồ án từng bước</a> · <a href="#quiz-h">%d câu hỏi ↓</a></div>') % (
                esc(mod.LECTURE["title"]), fmt(mod.LECTURE["intro"]), len(pq))
            body = walkthrough("project/slides.html", "P01", mod, "img", os.path.join(SITE, "project", "img"), head, pq,
                               '<div class="row"><a class="btn alt" href="index.html">◀ Đồ án từng bước</a></div>')
            page("project/slides.html", "Slide bảo vệ đồ án", body, "project", "Giải thích sâu 44 slide bảo vệ đồ án AE, VAE, DCGAN", scripts=["lightbox.js"])
    sp = os.path.join(HERE, "project", "steps.py")
    if os.path.exists(sp):
        st = load(sp, "steps")
        page("project/index.html", "Đồ án nhóm từng bước", st.BODY, "project", "Đồ án AE, VAE, DCGAN trên MNIST: từng bước đã làm gì và làm ra sao")

    # ---- câu hỏi ----
    os.makedirs(os.path.join(SITE, "data"), exist_ok=True)
    json.dump(allq, open(os.path.join(SITE, "data", "questions.json"), "w", encoding="utf-8"), ensure_ascii=False)
    pos = [0] * 4
    for q in allq:
        pos[q["ans"]] += 1
    page("quiz/index.html", "Câu hỏi và thi thử", (
        '<h1>Câu hỏi và thi thử<small>%d câu từ %d bài, mỗi câu có giải thích và link về slide</small></h1><div id="quizapp">'
        '<div class="callout"><b>Chọn bài:</b> <span class="filt" id="lecs"></span> <span class="muted">(<span id="nsel">0</span> câu)</span><br>'
        '<button type="button" class="btn" id="bprac">Luyện tập</button><button type="button" class="btn alt" id="bwrong">Chỉ câu đã làm sai</button>'
        ' · <b>Thi thử:</b> <input id="nq" type="number" min="5" max="100" value="20" style="width:4.5em"> câu trong <input id="mins" type="number" min="1" max="120" value="20" style="width:4.5em"> phút '
        '<button type="button" class="btn red" id="bexam">Bắt đầu thi</button> <button type="button" class="btn alt" id="breset">Xoá tiến độ</button>'
        '<div id="hist" class="muted"></div></div><div id="out"></div></div>') % (len(allq), len({q["lec"] for q in allq})), "quiz", "Luyện tập và thi thử trắc nghiệm IT4653")

    # ---- bảng công thức ----
    import formulas
    titles = {l[0]: l[3] for l in LECTURES}
    secs = []; nf = 0
    for lid, items in formulas.F.items():
        rows = []
        for sl, name, tex, note in items:
            nf += 1
            link = '<a href="../lectures/%s.html#s%d">slide %d</a>' % (lid, sl, sl) if sl else '<span class="muted">bổ sung</span>'
            rows.append('<div class="fm"><div class="fh"><b>%s</b> <span class="muted">· %s</span></div><div class="ftex">$$%s$$</div>%s</div>' % (
                esc(name), link, esc(tex, quote=False), '<div class="fn">%s</div>' % fmt(note, inline=True) if note else ""))
        secs.append('<section class="step" id="%s"><h2 class="nf">%s · %s</h2>%s</section>' % (lid, lid, esc(titles[lid]), "".join(rows)))
    import notation
    nsec = []; nn = 0
    for gi, (grp, rows) in enumerate(notation.N, 1):
        nn += len(rows)
        tr = "".join('<tr><td class="sym">$%s$</td><td>%s</td><td class="muted">%s</td></tr>' % (esc(t, quote=False), fmt(m, inline=True), fmt(n, inline=True)) for t, m, n in rows)
        nsec.append('<h3 id="kh%d">%s</h3><div class="tw"><table class="t nt"><tr><th>Ký hiệu</th><th>Ý nghĩa</th><th>Ghi chú, ví dụ</th></tr>%s</table></div>' % (gi, esc(grp), tr))
    notes_html = ('<section class="step" id="ky-hieu"><h2 class="nf">Ký hiệu dùng chung (%d ký hiệu)</h2><p class="muted">%s</p>%s</section>') % (
        nn, " · ".join('<a href="#kh%d">%s</a>' % (i, esc(g)) for i, (g, _) in enumerate(notation.N, 1)), "".join(nsec))
    toc = '<a href="#ky-hieu"><b>Ký hiệu dùng chung</b></a> · ' + " · ".join('<a href="#%s">%s %s</a>' % (l, l, esc(titles[l])) for l in formulas.F)
    page("cong-thuc/index.html", "Công thức", ('<h1>Tổng hợp công thức và ký hiệu<small>%d công thức của 11 bài, mỗi công thức có link về slide gốc; bảng ký hiệu dùng chung ở đầu trang</small></h1>'
         '<div class="callout">%s</div><div class="callout warn">Ký hiệu theo slide của môn. Mục ghi "bổ sung" là công thức chuẩn nhắc trong lời giảng, không có riêng trên slide. '
         'Chỗ slide gốc ghi nhầm (Focal loss $\\gamma$, BLEU, GRU) có ghi chú ngay dưới công thức.</div>%s%s') % (nf, toc, notes_html, "".join(secs)), "formulas",
         "Tổng hợp công thức môn Học sâu và ứng dụng IT4653 theo từng bài")

    # ---- trang chủ ----
    nslide = sum(l[1] for l in LECTURES)
    home = ('<h1>Học sâu và ứng dụng (IT4653)<small>Tự học theo slide gốc, ôn thi trắc nghiệm, và đồ án nhóm AE, VAE, DCGAN</small></h1>'
            '<div class="cards">'
            '<a class="card" href="lectures/index.html"><span class="id">Bài giảng</span><b>11 bài, %d slide</b><span>Ảnh từng slide gốc và lời giảng tiếng Việt, đánh dấu slide cốt lõi để ôn nhanh</span></a>'
            '<a class="card" href="quiz/index.html"><span class="id">Câu hỏi</span><b>%d câu trắc nghiệm</b><span>Luyện tập có giải thích ngay, hoặc thi thử có đồng hồ và chấm điểm</span></a>'
            '<a class="card" href="cong-thuc/index.html"><span class="id">Công thức</span><b>Tổng hợp công thức</b><span>Mọi công thức của 11 bài, gom theo bài, có link về slide</span></a>'
            '<a class="card" href="project/index.html"><span class="id">Đồ án nhóm</span><b>AE → VAE → DCGAN trên MNIST</b><span>Từng bước đã làm gì, làm ra sao; giải thích sâu 44 slide bảo vệ</span></a></div>'
            '<h2>Các bài giảng</h2><div class="cards">%s</div>'
            '<h2>Nguồn</h2><div class="callout">Slide gốc tiếng Anh của giảng viên (11 bộ, xem ở từng bài) và lecture note tiếng Việt 10 chương '
            '(<a href="lectures/notes/">thư mục lecture note</a>). Lời giảng và câu hỏi do nhóm tự soạn từ hai nguồn này; '
            'câu có tính toán được kiểm bằng máy khi dựng site.</div>') % (nslide, len(allq), "".join(cards))
    page("index.html", "Trang chủ", home, "home", "Tự học IT4653 Học sâu và ứng dụng: bài giảng từng slide, câu hỏi ôn thi, đồ án AE VAE DCGAN")
    # danh mục lecture note
    notes = sorted(f for f in os.listdir(os.path.join(SITE, "lectures", "notes")) if f.endswith(".pdf"))
    page("lectures/notes/index.html", "Lecture note", '<h1>Lecture note (10 chương)</h1><ul>%s</ul>' % "".join(
        '<li><a href="%s">%s</a></li>' % (f, esc(f.replace("HocSau_", "").replace(".pdf", "").replace("_", " "))) for f in notes), "lectures")
    print("bài đã dựng: %s; câu hỏi: %d; vị trí đáp án A-D: %s" % ([b[0] for b in built] + (["P01"] if pq else []), len(allq), pos))
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    build()
