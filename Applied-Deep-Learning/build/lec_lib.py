# -*- coding: utf-8 -*-
"""Thư viện cho trang giảng bài theo slide gốc (Applied Deep Learning, IT4653).

Mỗi bài là một file build/lectures/Lxx.py gồm:
    LECTURE = dict(id="L03", title="...", en_title="...", note="HocSau_Chuong04_...pdf", note_pages="...", intro="...")
    SLIDES  = [S(n, "tiêu đề", "lời giảng", v=1|2|3, why="giá trị (chỉ slide ★★★)"), ...]   # đủ mọi slide của deck gốc
    QUESTIONS = [Q("câu hỏi", "đáp án đúng", ["nhiễu 1", "nhiễu 2", "nhiễu 3"], "giải thích", slide=12, chk="biểu thức"), ...]
Lời giảng dùng markdown nhẹ: dòng trống = đoạn mới, "- " = gạch đầu dòng, **đậm**, *nghiêng*, `mã`, $...$ / $$...$$ cho KaTeX.
"""
import html, math, re

LEVELS = {3: "Cốt lõi", 2: "Quan trọng", 1: "Bổ trợ"}


def S(n, title, script, v=2, why=None):
    return dict(n=n, t=title.strip(), s=script.strip(), v=v, why=why.strip() if why else None)


def Q(q, correct, wrong, expl, slide=None, chk=None):
    """Câu trắc nghiệm một đáp án: correct là chuỗi đáp án đúng, wrong là 2-3 phương án nhiễu.
    chk: biểu thức Python (math, sum, max...) phải ra True khi câu có tính toán, để đáp án không bao giờ gõ sai."""
    return dict(q=q.strip(), a=correct.strip(), w=[w.strip() for w in wrong], e=expl.strip(), slide=slide, chk=chk)


_MATH = re.compile(r"\$\$.*?\$\$|\$.*?\$", re.S)


def fmt(text, inline=False):
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return "\x00%d\x00" % (len(keep) - 1)
    t = html.escape(_MATH.sub(hold, text), quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    if inline:
        h = t.replace("\n", " ")
    else:
        out = []
        for block in re.split(r"\n\s*\n", t.strip()):
            lines = [l for l in block.split("\n") if l.strip()]
            head = [l for l in lines if not l.lstrip().startswith("- ")]
            items = [l.lstrip()[2:] for l in lines if l.lstrip().startswith("- ")]
            if head:
                out.append("<p>%s</p>" % " ".join(head))
            if items:
                out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
        h = "".join(out)
    return re.sub("\x00(\\d+)\x00", lambda m: html.escape(keep[int(m.group(1))], quote=False), h)


def run_chk(expr):
    ns = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
    ns.update(abs=abs, round=round, min=min, max=max, sum=sum, len=len, range=range, int=int, float=float, pow=pow)
    return bool(eval(expr, {"__builtins__": {}}, ns))


def problems(mod, pages, img_exists):
    """Danh sách lỗi của một bài (rỗng = đạt)."""
    P = []
    L, SL, QS = mod.LECTURE, mod.SLIDES, getattr(mod, "QUESTIONS", [])
    for k in ("id", "title", "en_title", "note", "intro"):
        if not L.get(k):
            P.append("LECTURE thiếu %s" % k)
    nums = [s["n"] for s in SL]
    if nums != list(range(1, pages + 1)):
        miss = sorted(set(range(1, pages + 1)) - set(nums)); dup = sorted({n for n in nums if nums.count(n) > 1})
        extra = sorted(set(nums) - set(range(1, pages + 1)))
        P.append("slide phải đủ 1..%d đúng thứ tự: thiếu %s, lặp %s, thừa %s" % (pages, miss, dup, extra))
    for s in SL:
        w = "slide %d" % s["n"]
        if s["v"] not in LEVELS:
            P.append(w + ": v phải là 1, 2 hoặc 3")
        if not s["t"] or not s["s"]:
            P.append(w + ": thiếu tiêu đề hoặc lời giảng")
        if s["v"] == 3 and not s["why"]:
            P.append(w + ": slide ★★★ cần why")
        if s["v"] == 3 and len(s["s"]) < 200:
            P.append(w + ": slide ★★★ lời giảng quá ngắn (< 200 ký tự)")
        if not img_exists(s["n"]):
            P.append(w + ": không có ảnh")
        for txt in (s["s"], s["why"] or ""):
            bare = _MATH.sub("", txt)
            if bare.count("$") % 2:
                P.append(w + ": dấu $ không cân")
            if bare.count("**") % 2:
                P.append(w + ": dấu ** không cân")
            for m in _MATH.finditer(txt):
                if re.search(r"[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđơưăâêô]", m.group(0), re.I) and "\\text" not in m.group(0):
                    P.append(w + ": chữ Việt có dấu trong công thức $...$ (KaTeX không có font): " + m.group(0)[:40])
    if not 5 <= len(QS) <= 12:
        P.append("cần 5 đến 12 câu hỏi, đang có %d" % len(QS))
    for i, q in enumerate(QS, 1):
        w = "câu %d" % i
        opts = [q["a"]] + q["w"]
        if not 3 <= len(opts) <= 4:
            P.append(w + ": cần 3 hoặc 4 phương án")
        if len(set(o.lower() for o in opts)) != len(opts):
            P.append(w + ": phương án trùng nhau")
        if not q["e"]:
            P.append(w + ": thiếu giải thích")
        if q["slide"] and not 1 <= q["slide"] <= pages:
            P.append(w + ": slide tham chiếu ngoài 1..%d" % pages)
        if q["chk"]:
            try:
                if not run_chk(q["chk"]):
                    P.append(w + ": chk SAI: " + q["chk"])
            except Exception as ex:
                P.append(w + ": chk lỗi %s: %s" % (type(ex).__name__, q["chk"]))
    if QS:
        longest = sum(1 for q in QS if len(q["a"]) >= max(len(x) for x in q["w"]) + 15)
        if longest > len(QS) / 2:
            P.append("lệch độ dài: đáp án đúng dài hơn hẳn nhiễu ở %d/%d câu, viết nhiễu dài tương đương" % (longest, len(QS)))
    return P
