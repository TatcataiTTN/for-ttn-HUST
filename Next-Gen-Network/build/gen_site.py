# -*- coding: utf-8 -*-
"""Sinh toàn bộ site: vi/index.html, vi/modules/*/index.html, ngân hàng câu hỏi, thuật ngữ, tài liệu tham khảo.
Chạy: python3 gen_site.py  (sau gen_drawio.py, gen_charts.py).  Không gõ tay số liệu: mọi số đi qua phys.py."""
import importlib, json, pathlib, re, sys, html
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; VI = ROOT / "vi"
sys.path.insert(0, str(HERE))
import deck_lib as D, site_lib as S, glossary as GL

MODS = []
for name in ("content_a", "content_b", "content_c", "content_d"):
    try: MODS += importlib.import_module(name).MODS
    except ModuleNotFoundError as e:
        if e.name != name: raise
MODS.sort(key=lambda m: (m["id"] == "13", m["id"]))   # module 13 (ôn tập) học sau cùng, sau 14-17
REF_SLUG = "99-tai-lieu-tham-khao"
CITED = {}                                           # mã -> tập trang, gộp toàn site
def add_cites(d):
    for k, v in d.items(): CITED.setdefault(k, set()).update(v)
def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(text, encoding="utf-8")
def slug_of(i): return next(m["slug"] for m in MODS if m["id"] == i)

SEC = lambda n, ident, title: f'<h2 class="sec" id="{ident}"><span class="n">{n}</span>{title}</h2>'

def module_page(m, idx):
    root, vi, ref = "../../../", "../../", f"../{REF_SLUG}/index.html"
    mid = int(m["id"]); parts = []
    pre = " · ".join(f'<a href="../{slug_of(p)}/index.html">module {p}</a>' for p in m["prereq"]) or "không cần"
    parts.append(f'<div class="hero"><div class="kicker">Module {m["id"]}</div><h1>{m["title"]}</h1><p>{m["blurb"]}</p>'
                 f'<div class="meta-row"><span class="chip">⏱ khoảng {m["minutes"]} phút</span><span class="chip">Ý của đề: {m["items"]}</span><span class="chip">Học trước: {pre}</span></div></div>')
    parts.append('<div class="obj" data-mod="' + m["id"] + '"><h4>Sau module này bạn làm được <small style="font-weight:400;color:var(--muted)">(tích khi bạn tự giải thích được, không nhìn tài liệu)</small></h4><ul style="list-style:none;padding-left:4px">' + "".join(f'<li><label><input type="checkbox" data-obj="{i}"> {o}</label></li>' for i, o in enumerate(m["objectives"])) + "</ul></div>")
    nav = [("slides", "Slide"), ("nom-na", "Giải thích nôm na"), ("cong-thuc", "Công thức"), ("vi-du", "Ví dụ có lời giải")] + ([("thu-tay", "Thử tay")] if m.get("widget") else []) + [("bai-giang", "Bài giảng theo câu hỏi gốc"), ("quiz", "Tự kiểm tra"), ("nguon", "Nguồn")]
    parts.append('<div class="meta-row">' + "".join(f'<a class="chip" href="#{a}">{t}</a>' for a, t in nav) + "</div>")
    sec = 0
    def nxt(): nonlocal sec; sec += 1; return sec
    parts.append(SEC(nxt(), "slides", "Slide bài giảng") + f'<p class="simd">Bấm ◀ ▶ hoặc phím mũi tên; nút ⛶ để chiếu toàn màn hình. {len(m["slides"])} slide.</p>' + D.deck_html(m["slides"]))
    parts.append(SEC(nxt(), "nom-na", "Giải thích nôm na") + f'<div class="callout info"><div class="lbl">Nói giản dị</div>{m["plain"]}</div>')
    parts.append(SEC(nxt(), "cong-thuc", "Công thức cần nhớ") + "".join(m["formulas"]))
    parts.append(SEC(nxt(), "vi-du", "Ví dụ có lời giải từng bước") + '<p class="simd">Mỗi con số trong các ví dụ do chương trình tính từ công thức (build/phys.py) rồi được kiểm lại bằng bản JavaScript độc lập.</p>' + "".join(m["examples"]))
    if m.get("widget"): parts.append(SEC(nxt(), "thu-tay", "Thử tay: công cụ tương tác") + S.widget(m["widget"]))
    if m.get("figs"):
        figs = "".join(S.figure(f, c, folder="assets/figures/" if f.startswith("h") else "assets/diagrams/") for f, c in m["figs"])
        parts.append(f'<h3>Hình minh họa</h3>{figs}')
    lesson = S.lesson_html(m["study"], mid, ref)
    parts.append(SEC(nxt(), "bai-giang", "Bài giảng theo câu hỏi gốc") + '<p class="simd">Mỗi mục đi từ một câu hỏi: tự nghĩ trước, rồi mở lời giải. Khối xanh dương là lập luận từ nguyên lý gốc, xanh lá là điều nguồn nói, tím là số, vàng là chỗ chưa biết, đỏ là bẫy.</p>'
                 '<div class="tools"><button type="button" data-expand="open">Mở tất cả lời giải</button><button type="button" data-expand="close">Đóng tất cả</button></div><div class="lesson">' + lesson + "</div>")
    items = S.build_quiz(m["id"], m["quiz"], seed=1000 + mid)
    m["_quiz_items"] = items
    parts.append(SEC(nxt(), "quiz", "Tự kiểm tra") + f'<p class="simd">{len(items)} câu; đáp án sai có giải thích. Tiến độ lưu trong trình duyệt của bạn.</p>' + S.quiz_html(m["id"], items, ref))
    if m.get("terms"):
        tl = "".join(f'<li><b>{GL.GLOSS[t]["vi"]}</b> <span class="chip">{GL.GLOSS[t]["en"]}</span><br>{GL.GLOSS[t]["def"]}</li>' for t in m["terms"])
        parts.append(f'<h3>Thuật ngữ của module</h3><ul>{S.link_cites(tl, ref)}</ul><p class="simd"><a href="{vi}thuat-ngu/index.html">Mở từ điển thuật ngữ có tìm kiếm →</a></p>')
    body_so_far = S.link_cites_outside_json("\n".join(parts), ref)
    cites = S.cited_in(body_so_far); add_cites(cites)
    nb = ""
    if m.get("notebook"):
        nb = (f'<p>Notebook kiểm chứng số liệu của module (chạy thật, có giải thích): <a href="{root}data/notebooks/{m["notebook"]}">{m["notebook"]}</a> · '
              f'<a href="https://github.com/TatcataiTTN/for-ttn-HUST/blob/master/Next-Gen-Network/data/notebooks/{m["notebook"]}">mở trên GitHub</a></p>')
    src = "".join(S.ref_entry(k, cites[k]) for k in sorted(cites))
    tail = SEC(nxt(), "nguon", "Nguồn của module") + nb + f'<p class="simd">Số trang là số trang của tệp PDF (không phải số in trên trang). Bấm vào trích dẫn trong bài để tới mục tương ứng ở trang <a href="{ref}">Tài liệu tham khảo</a>.</p><ol class="reflist">{src}</ol>'
    prev_m = MODS[idx - 1] if idx > 0 else None; next_m = MODS[idx + 1] if idx + 1 < len(MODS) else None
    pager = '<div class="pager">' + (f'<a href="../{prev_m["slug"]}/index.html"><small>◀ Module trước</small>{prev_m["id"]}. {prev_m["title"]}</a>' if prev_m else '<span></span>') + \
            (f'<a class="nx" href="../{next_m["slug"]}/index.html"><small>Module tiếp ▶</small>{next_m["id"]}. {next_m["title"]}</a>' if next_m else f'<a class="nx" href="{ref}"><small>Cuối cùng ▶</small>Tài liệu tham khảo</a>') + "</div>"
    scripts = f'<script src="{root}_shared/physics.js"></script><script src="{root}_shared/widgets.js"></script><script src="{root}_shared/deck.js"></script><script src="{root}_shared/quiz.js"></script>' \
              "<script>(function(){var box=document.querySelector('.obj[data-mod]');if(!box)return;var key='ngn-obj-'+box.dataset.mod,st={};try{st=JSON.parse(localStorage.getItem(key)||'{}');}catch(e){}box.querySelectorAll('input[data-obj]').forEach(function(c){c.checked=!!st[c.dataset.obj];c.addEventListener('change',function(){st[c.dataset.obj]=c.checked;try{localStorage.setItem(key,JSON.stringify(st));}catch(e){}});});})();</script>" \
              "<script>document.querySelectorAll('[data-expand]').forEach(function(b){b.onclick=function(){var o=b.dataset.expand==='open';document.querySelectorAll('.lesson details').forEach(function(d){d.open=o;});};});</script>"
    page = S.page_shell(f'Module {m["id"]}: {m["title"]} · Mạng thế hệ sau', root, vi, body_so_far + tail + pager, scripts)
    write(VI / "modules" / m["slug"] / "index.html", page)

def index_page():
    root, vi = "../", "./"
    cards = "".join(f'<a class="mod-card" href="modules/{m["slug"]}/index.html"><div class="no">MODULE {m["id"]} · {m["minutes"]} PHÚT</div><h3>{m["title"]}</h3><p>{m["blurb"]}</p><span class="tag">{m["items"]}</span><div class="go">Mở bài giảng →</div></a>' for m in MODS)
    total = sum(m["minutes"] for m in MODS); nq = sum(len(m["quiz"]) for m in MODS); ns = sum(len(m["slides"]) for m in MODS); nex = sum(len(m["examples"]) for m in MODS)
    mods_json = json.dumps([dict(id=m["id"], slug=m["slug"], title=m["title"], obj=len(m["objectives"]), nq=len(m["quiz"])) for m in MODS], ensure_ascii=False).replace("'", "&#39;")
    mapping = S.table(["Ý của đề của cô", "Học ở module"], [
        ["1. Vệ tinh, thông số triển khai (tần số, độ cao, chuyển động, năng lượng, khả năng vận hành, thời gian duy trì), mô hình triển khai", "02, 03, 04, 08, 09"],
        ["2. Giao tiếp giữa vệ tinh", "07"], ["3. Giao tiếp vệ tinh với mặt đất, vấn đề khi vệ tinh chuyển động", "04, 05, 06, 15"],
        ["4. Thiết bị thu phát mặt đất", "10"], ["5. Hạn chế, vấn đề tồn tại, đánh giá chất lượng", "11, 17"], ["Bổ sung của nhóm: Starlink tại Việt Nam", "16, 17"],
        ["Nền, mở rộng: bài toán gốc, 5G, lịch sử và so sánh chòm sao, ôn tập từ gốc", "01, 12, 14, 13"]])
    slide_map = S.table(["Slide bản nộp (43 trang)", "Nội dung", "Học ở module"], [
        ["1, 2", "mở đầu, cách đọc số liệu", "01"], ["3, 4", "lộ trình ý tưởng, các luồng phát triển, lệnh FCC 25/11/2026", "14, 12"],
        ["5", "mô hình triển khai ba phân đoạn", "01, 10"], ["6", "so sánh với Amazon Leo, Iridium, OneWeb", "14"],
        ["7, 8", "số vệ tinh và độ cao, các nhóm quỹ đạo", "03, 14"], ["9 đến 11", "vận tốc, chu kỳ, thời gian ở trên đầu", "02"],
        ["12", "demo: vệ tinh nhìn từ Hà Nội", "03"], ["13, 14", "băng tần, lý do chọn băng, mưa", "04"],
        ["15, 16", "nguồn điện, bóng Trái Đất, nạp xả", "08, 09"], ["17", "liên kết laser", "07"],
        ["18 đến 20", "Doppler, chu kỳ chuyển vệ tinh", "06"], ["21 đến 24", "giao thức: yêu cầu, năm tầng, TCP, PEP, DTN, tầng ứng dụng", "15"],
        ["25", "đường đi gói tin, thiết bị người dùng", "05, 07, 10"], ["26 đến 28", "độ trễ, hạn chế và chất lượng", "02, 11"],
        ["29 đến 33", "Việt Nam: kênh bán, mốc, điểm triển khai, mục tiêu và hiện trạng", "16"],
        ["34, 35", "mô hình vùng phủ, độ sẵn sàng cho Việt Nam", "17"], ["36", "tổng kết", "13"],
        ["D1; D2", "công bố, đo, tự tính; ngân sách đường truyền Ku", "11, 13; 17"]])
    body = f"""<div class="hero"><div class="kicker">Học phần Mạng thế hệ sau · HUST · Đề tài 7</div><h1>Starlink từ câu hỏi gốc</h1>
<p>Đi từ một câu hỏi đơn giản: <b>làm sao đưa Internet tới nơi không có cáp?</b> Mỗi câu trả lời làm nảy ra câu hỏi tiếp theo. Đi hết chuỗi, bạn gặp đủ năm ý trong đề của cô và hiểu vì sao Starlink làm như vậy, chứ không chỉ nhớ nó làm gì.</p>
<div class="meta-row"><span class="chip">{len(MODS)} module</span><span class="chip">{ns} slide HUST</span><span class="chip">{nex} ví dụ có lời giải</span><span class="chip">{nq} câu quiz</span><span class="chip">khoảng {total // 60} giờ {total % 60} phút</span></div></div>
<div class="callout warn"><div class="lbl">Đọc trước khi dùng</div>Tài liệu do công cụ AI soạn để học, không phải bài nộp. Máy đã đối chiếu số và số trang trích dẫn với sổ cái nguồn và kiểm chéo công thức bằng hai cài đặt độc lập; máy không kiểm được lập luận. Mỗi con số ghi rõ là <b>công bố</b>, <b>đo</b> hay <b>tự tính</b>. Trước khi nói với cô, hãy tự mở đúng trang nguồn.</div>
<h2 class="sec" id="cach-hoc">Cách học</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr))">
<div class="obj"><h4>Lộ trình nhanh (khoảng 2 giờ)</h4><p>Xem slide từng module, làm quiz. Dành thời gian cho module 02, 06, 08, 15, 17 và 13.</p></div>
<div class="obj"><h4>Lộ trình đầy đủ</h4><p>Đi tuần tự 01 → 12, rồi 14 → 17, cuối cùng ôn tập ở 13: slide, nôm na, công thức, ví dụ, công cụ tương tác, bài giảng theo câu hỏi, quiz.</p></div>
<div class="obj"><h4>Ôn trước buổi hỏi đáp</h4><p>Module 13, <a href="ngan-hang/index.html">ngân hàng câu hỏi</a>, rồi tập mở nguồn đúng trang cho từng con số.</p></div></div>
<h2 class="sec" id="modules">{len(MODS)} module</h2><div class="grid">{cards}</div>
<h2 class="sec" id="nam-vung">Bảng theo dõi nắm vững</h2>
<p class="simd">Tự cập nhật từ trình duyệt của bạn: mục tiêu đã tích ở từng module và điểm quiz lần hoàn thành gần nhất. Một module được coi là nắm vững khi tích đủ mục tiêu và quiz từ 75% trở lên. Bảng này không thay việc tự mở nguồn đúng trang.</p>
<div id="mastery" data-mods='{mods_json}'></div>
<h2 class="sec" id="ban-do">Bản đồ theo đề của cô</h2>{mapping}
<h2 class="sec" id="theo-slide">Học theo bộ slide bản nộp</h2><p class="simd">Bộ slide nộp có 43 trang; bảng cho biết mỗi slide được giảng kỹ ở module nào, để ôn đúng phần mình nói.</p>{slide_map}
<h2 class="sec" id="cong-cu">Công cụ và tài liệu</h2>
<div class="grid"><a class="mod-card" href="ngan-hang/index.html"><div class="no">LUYỆN TẬP</div><h3>Ngân hàng câu hỏi</h3><p>{nq} câu trắc nghiệm, lọc theo module và loại câu, có giải thích, lưu tiến độ.</p><div class="go">Mở →</div></a>
<a class="mod-card" href="giang-slide/index.html"><div class="no">BÀI GIẢNG CỦA CÔ</div><h3>Giảng slide cô Linh</h3><p>50 slide quan trọng của bài 4 "Mạng thông tin quang", lời giảng Việt và Anh, nối với đề tài Starlink, 15 bài tập kiểm bằng máy, xem toàn màn hình.</p><div class="go">Mở →</div></a>
<a class="mod-card" href="thuat-ngu/index.html"><div class="no">TRA CỨU</div><h3>Thuật ngữ</h3><p>{len(GL.GLOSS)} thuật ngữ có định nghĩa, tìm không dấu.</p><div class="go">Mở →</div></a>
<a class="mod-card" href="modules/{REF_SLUG}/index.html"><div class="no">NGUỒN</div><h3>Tài liệu tham khảo</h3><p>Mọi nguồn được trích, mỗi nguồn có liên kết thật và liên kết mở đúng trang.</p><div class="go">Mở →</div></a></div>"""
    mastery_js = """<script>(function(){var el=document.getElementById('mastery');if(!el)return;var M=JSON.parse(el.dataset.mods),rows='',ok=0;
M.forEach(function(m){var o={},q=null;try{o=JSON.parse(localStorage.getItem('ngn-obj-'+m.id)||'{}');q=localStorage.getItem('ngn-quiz-'+m.id);}catch(e){}
var done=Object.keys(o).filter(function(k){return o[k];}).length,qs=q===null?null:+q,pass=done>=m.obj&&qs!==null&&qs/m.nq>=0.75;if(pass)ok++;
rows+='<tr><td><a href="modules/'+m.slug+'/index.html">'+m.id+'. '+m.title+'</a></td><td>'+done+'/'+m.obj+'</td><td>'+(qs===null?'chưa làm':qs+'/'+m.nq)+'</td><td>'+(pass?'✅ nắm vững':'⬜ đang học')+'</td></tr>';});
el.innerHTML='<p><b>Đã nắm vững '+ok+'/'+M.length+' module.</b></p><div class="tw"><table><tr><th>Module</th><th>Mục tiêu đã tích</th><th>Quiz gần nhất</th><th>Trạng thái</th></tr>'+rows+'</table></div><button class="quiz-restart" id="reset-m" type="button">Xóa tiến độ trên trình duyệt này</button>';
document.getElementById('reset-m').onclick=function(){if(!confirm('Xóa toàn bộ tiến độ (mục tiêu, quiz, ngân hàng câu hỏi)?'))return;try{Object.keys(localStorage).filter(function(k){return k.indexOf('ngn-')===0&&k!=='ngn-theme'&&k!=='ngn-font';}).forEach(function(k){localStorage.removeItem(k);});}catch(e){}location.reload();};})();</script>"""
    write(VI / "index.html", S.page_shell("Starlink từ câu hỏi gốc · Mạng thế hệ sau (HUST)", root, vi, body, f'<script src="{root}_shared/theme.js"></script>' + mastery_js))
    write(ROOT / "index.html", '<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=vi/index.html"><title>Starlink từ câu hỏi gốc</title></head><body><p><a href="vi/index.html">Mở trang chủ</a></p></body></html>')

def bank_page():
    root, vi = "../../", "../"
    items = []
    for m in MODS:
        for i, q in enumerate(m["_quiz_items"], 1):
            items.append(dict(id=f"m{m['id']}-{i:02d}", topic=f"Module {m['id']}: {m['short']}", kind=q["kind"], q=q["q"], opts=q["opts"], correct=q["correct"], explain=S.link_cites(q["explain"], f"../modules/{REF_SLUG}/index.html")))
    js = json.dumps(items, ensure_ascii=False)
    write(ROOT / "data/bank/bank.json", js)
    body = f'<div class="hero"><div class="kicker">Luyện tập</div><h1>Ngân hàng câu hỏi</h1><p>{len(items)} câu trắc nghiệm của cả {len(MODS)} module. Chọn đáp án để chấm ngay, đọc giải thích, làm lại câu sai. Đáp án đúng đã được xáo vị trí khi dựng và kiểm lệch vị trí, lệch độ dài (build/audit_bank.py).</p></div><div id="bank"></div>'
    scripts = f'<script src="{root}_shared/bank.js"></script><script>BankUI.init({{mount:"#bank",dataUrl:"{root}data/bank/bank.json",storageKey:"ngn-bank"}});</script>'
    write(VI / "ngan-hang" / "index.html", S.page_shell("Ngân hàng câu hỏi · Starlink", root, vi, body, scripts))
    return len(items)

def glossary_page():
    root, vi = "../../", "../"
    ref = f"../modules/{REF_SLUG}/index.html"
    data = [dict(vi=g["vi"], en=g["en"], **{"def": S.link_cites(g["def"], ref)}, mod=g["mod"]) for g in GL.GLOSS.values()]
    for g in GL.GLOSS.values(): add_cites(S.cited_in(g["def"]))
    data.sort(key=lambda g: g["vi"].lower())
    write(ROOT / "data/glossary.json", json.dumps(data, ensure_ascii=False))
    body = f'<div class="hero"><div class="kicker">Tra cứu</div><h1>Thuật ngữ</h1><p>Gõ không dấu cũng tìm được (ví dụ “doppler”, “ac quy”).</p></div><input class="gl-search" id="gq" type="search" placeholder="Tìm thuật ngữ…" autofocus><p id="gl-count" class="simd"></p><div id="gl"><div id="gl-list"></div></div>'
    write(VI / "thuat-ngu" / "index.html", S.page_shell("Thuật ngữ · Starlink", root, vi, body, f'<script src="{root}_shared/glossary.js"></script>'))

def refs_page():
    root, vi = "../../../", "../../"
    missing = sorted(set(CITED) - set(S.PAPERS)); assert not missing, f"trích nguồn chưa có trong danh mục: {missing}"
    entries = "".join(S.ref_entry(k, CITED[k]) for k in sorted(CITED))
    body = f"""<div class="hero"><div class="kicker">Nguồn</div><h1>Tài liệu tham khảo</h1><p>{len(CITED)} nguồn được trích trong site. Số trang là số trang của tệp PDF, không phải số in trên trang; liên kết “tr. n” mở đúng trang ở bản trên mạng khi bản đó trùng với tệp nhóm đã đọc.</p></div>
<div class="callout info"><div class="lbl">Cách mở nguồn khi được hỏi</div>Từ trích dẫn trong bài (ví dụ [S12, tr. 15]) bấm tới mục tương ứng ở đây, rồi bấm “tr. 15” để mở đúng trang. Với trang web, ghi ngày truy cập; nội dung trang sống có thể đã đổi.</div>
<div class="callout warn"><div class="lbl">Giới hạn</div>S13 chỉ đọc được tóm tắt công khai. S17 là đơn xin của SpaceX, không phải quyết định của FCC; phần được cấp xem S12. Một số bài (S05 đến S09, S29 đến S31) là bản tiền in chưa bình duyệt. Các nguồn do nhóm khác đo chỉ đúng cho nơi, thời gian và cách đo của chúng.</div>
<ol class="reflist">{entries}</ol>"""
    write(VI / "modules" / REF_SLUG / "index.html", S.page_shell("Tài liệu tham khảo · Starlink", root, vi, body))

def lecture_cites():
    """Trích dẫn trong trang Giảng slide và câu hỏi đào sâu cũng phải có mục ở trang tham khảo."""
    import lecture_pages as LP
    from lectures.dao_sau import DEEP, QX
    for lid, c in LP.CATALOGUE.items():
        mod = LP.load(c[0])
        if not mod: continue
        texts = list(mod.LECTURE["intro"]) + [q[4] for q in list(getattr(mod, "QUIZ", [])) + QX.get(lid, [])]
        for s in mod.SLIDES:
            texts += [s["en"], s["vi"], *(s["why"] or ())] + [x for e in s["ex"] for x in (e["q"], e["qv"], e["s"], e["sv"])]
        texts += [d["q"] + " " + d["a"] for d in DEEP.get(lid, [])]
        for x in texts: add_cites(S.cited_in(x))

if __name__ == "__main__":
    for i, m in enumerate(MODS): module_page(m, i)
    nb = bank_page(); glossary_page(); index_page(); lecture_cites(); refs_page()
    print(f"{len(MODS)} module, {sum(len(m['slides']) for m in MODS)} slide, {sum(len(m['examples']) for m in MODS)} ví dụ, {nb} câu hỏi, {len(GL.GLOSS)} thuật ngữ, {len(CITED)} nguồn được trích")
