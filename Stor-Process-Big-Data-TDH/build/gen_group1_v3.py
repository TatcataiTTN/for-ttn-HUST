# -*- coding: utf-8 -*-
"""Slide Nhóm 1 (bản v3): 'Hệ sinh thái Hadoop' (Chương 2 giáo trình) và ba bài báo của giảng viên, 45 phút.
Dựng lại theo nhận xét: mỗi slide một ý và không quá 60 chữ, tiêu đề là câu kết luận ngắn, một kiểu chân trang có số slide,
chữ từ 20 px trở lên trên canvas 1280 x 720 (thân 28, bảng 24, hình 20-22), hình vẽ lại có chữ lớn, thêm phần kết quả của nhóm
và ứng dụng thực tế. Nội dung bám báo cáo LaTeX (latex/sections) và giáo trình IT4931 Chương 2; số liệu của nhóm lấy từ latex/demo."""
import pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from gen_site import HEAD_THEME_SCRIPT, KATEX, topbar, footer
from timeline_svg import tech_timeline_svg

ROOT = pathlib.Path(__file__).parent.parent
MEMBERS = ["Trương Tuấn Nghĩa (20251196M)", "Nguyễn Vũ Việt Hoàng (20252091M)", "Nguyễn Thế Hoàng (20251228M)"]
NAVY, RED, GREEN, ORANGE, GRAY = "#003366", "#ce1628", "#1f9d55", "#e08a00", "#7a8499"

# ------------------------------------------------------------------ thành phần HTML
SL = []          # (phần, html)
LONG = []

def slide(title, body, sect, smax=None):
    if len(title) > 50: LONG.append((len(title), title))
    assert "?" not in title, title
    ds = f' data-smax="{smax}"' if smax else ""
    SL.append((sect, f'<div class="mdeck-slide th0"{ds}><h2>{title}</h2>{body}</div>'))

def tbl(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{r}</table>'

def callout(kind, label, text):
    return f'<div class="callout {kind}"><div class="lbl">{label}</div>{text}</div>'

def src(text):
    return f'<p class="src">{text}</p>'

def code(text):
    return f'<pre class="code">{text}</pre>'

def img(name, w=1100):
    return f'<img class="chart" src="../assets/images/group1/{name}" style="width:{w}px" alt="">'

def cols(a, b, ratio="1fr 1fr"):
    return f'<div style="display:grid;grid-template-columns:{ratio};gap:30px;align-items:start">{a}<div>{b}</div></div>'

# ------------------------------------------------------------------ SVG
def svg(w, h, inner):
    mk = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
                 for c in (NAVY, RED, GRAY, GREEN, ORANGE, "#000000"))
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" style="display:block;margin:0 auto;font-family:inherit"><defs>{mk}</defs>{inner}</svg>'

def box(x, y, w, h, lines, fill="#e8f0fb", stroke=NAVY, fs=26, bold=True, color="#1b2433", sw=2.5):
    lh = fs * 1.28; y0 = y + h / 2 - (len(lines) - 1) * lh / 2 + fs * 0.34
    t = "".join(f'<text x="{x + w / 2}" y="{y0 + i * lh:.1f}" text-anchor="middle" font-size="{fs}" fill="{color}" font-weight="{700 if (i == 0 and bold) else 400}">{l}</text>'
                for i, l in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>{t}'

def arrow(x1, y1, x2, y2, color=GRAY, w=3, dash=False):
    d = ' stroke-dasharray="8,6"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} marker-end="url(#a{color[1:]})"/>'

def txt(x, y, s, fs=24, color="#1b2433", anchor="middle", bold=False, bg=True):
    wd = len(s) * fs * 0.5 + 10
    x0 = x - wd / 2 if anchor == "middle" else (x - 5 if anchor == "start" else x - wd + 5)
    r = f'<rect x="{x0:.0f}" y="{y - fs}" width="{wd:.0f}" height="{fs + 8}" fill="#fff" opacity=".88"/>' if bg else ""
    return f'{r}<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" fill="{color}" font-weight="{700 if bold else 400}">{s}</text>'

def svg_hdfs():
    s = box(10, 60, 260, 100, ["HDFS client", "(ứng dụng)"], "#fff3dc", ORANGE, 28)
    s += box(600, 10, 550, 190, ["NameNode", "metadata trong RAM:", "cây thư mục, tệp → block,", "vị trí các block"], fs=26)
    for i, (x, t) in enumerate([(10, "block A, block B"), (410, "block A, block C"), (810, "block B, block C")]):
        s += box(x, 330, 340, 100, [f"DataNode {i + 1}", t], "#ffffff", fs=26)
    for (x1, x2) in ((650, 300), (780, 580), (950, 980)):
        s += f'<line x1="{x1}" y1="200" x2="{x2}" y2="330" stroke="{GRAY}" stroke-width="2.5" stroke-dasharray="8,6"/>'
    s += txt(870, 275, "heartbeat, lệnh nhân bản", 24)
    s += arrow(270, 95, 600, 95, GRAY) + txt(435, 80, "(1) tên tệp, số block", 24)
    s += arrow(600, 150, 270, 150, GRAY) + txt(435, 188, "(2) vị trí các block", 24)
    s += arrow(120, 330, 120, 168, RED, 9) + txt(150, 258, "(3) đọc block trực tiếp", 24, RED, "start", True)
    return svg(1160, 440, s)

def svg_mr():
    s = txt(580, 30, "Master giao việc: (1) fork, (2) giao map và reduce", 24, NAVY, "middle", True, False)
    for i, y in enumerate((60, 160, 260)):
        s += box(10, y, 150, 70, [f"split {i}"], "#eceff5", GRAY, 26, False)
        s += box(250, y, 140, 70, ["map"], "#fff", NAVY, 26)
        s += box(480, y - 4, 230, 78, ["tệp trung gian", "(đĩa cục bộ)"], "#eceff5", GRAY, 24, False)
        s += arrow(160, y + 35, 250, y + 35, GRAY, 3)
        s += arrow(390, y + 35, 480, y + 35, RED, 5)
    s += box(810, 100, 140, 70, ["reduce"], "#fff", NAVY, 26) + box(810, 220, 140, 70, ["reduce"], "#fff", NAVY, 26)
    for y in (95, 195, 295):
        for ry in (135, 255):
            s += f'<line x1="710" y1="{y}" x2="810" y2="{ry}" stroke="{GRAY}" stroke-width="2.2" opacity=".8"/>'
    s += box(1010, 100, 140, 70, ["tệp ra 0"], "#eceff5", GRAY, 26, False) + box(1010, 220, 140, 70, ["tệp ra 1"], "#eceff5", GRAY, 26, False)
    s += arrow(950, 135, 1010, 135, GRAY, 3) + arrow(950, 255, 1010, 255, GRAY, 3)
    s += txt(205, 90, "(3) đọc", 24, RED, "middle", True, False) + txt(435, 90, "(4) ghi", 24, RED, "middle", True, False)
    s += txt(760, 345, "(5) đọc từ xa", 24, RED, "middle", True) + txt(980, 95, "(6) ghi", 24, RED, "middle", True, False)
    for x, t in [(85, "đầu vào"), (320, "pha map"), (595, "kết quả map"), (880, "pha reduce"), (1080, "đầu ra")]:
        s += f'<text x="{x}" y="388" text-anchor="middle" font-size="24" fill="{GRAY}" font-style="italic">{t}</text>'
    return svg(1160, 400, s)

def svg_yarn():
    s = box(10, 20, 200, 90, ["Client"], "#fff3dc", ORANGE, 28)
    s += box(420, 10, 460, 110, ["ResourceManager", "cấp CPU, bộ nhớ toàn cụm"], fs=26)
    s += box(10, 200, 540, 70, ["NodeManager (node 1)"], "#ffffff", fs=26) + box(610, 200, 540, 70, ["NodeManager (node 2)"], "#ffffff", fs=26)
    s += box(30, 290, 500, 60, ["container: ApplicationMaster"], "#fde8ea", RED, 24, False)
    s += box(30, 360, 500, 60, ["container: task"], "#fde8ea", RED, 24, False)
    s += box(630, 290, 500, 60, ["container: task"], "#fde8ea", RED, 24, False) + box(630, 360, 500, 60, ["container: task"], "#fde8ea", RED, 24, False)
    s += arrow(210, 65, 420, 65, GRAY) + txt(315, 50, "(1) nộp ứng dụng", 24)
    s += arrow(470, 120, 300, 200, GRAY) + txt(240, 168, "(2) cấp container", 24, anchor="end")
    s += arrow(430, 200, 550, 120, RED, 3, True) + txt(610, 175, "(3) xin thêm", 24, RED, "middle", True)
    s += arrow(790, 120, 880, 200, GRAY) + txt(1000, 168, "(4) cấp cho các task", 24)
    return svg(1160, 430, s)

def svg_kafka():
    s = txt(580, 30, "một partition là một log, ghi nối vào cuối", 24, NAVY, "middle", True, False)
    for i in range(10):
        s += box(10 + i * 100, 60, 94, 80, [str(i)], "#e8f0fb", NAVY, 30, True)
    s += box(1010, 60, 140, 80, ["..."], "#ffffff", GRAY, 30, False, 2)
    s += arrow(1080, 200, 1080, 144, RED, 5) + txt(1030, 240, "producer ghi nối", 24, RED, "middle", True, False)
    xa, xb = 10 + 6 * 100 + 47, 10 + 3 * 100 + 47
    s += arrow(xa, 215, xa, 144, GREEN, 5) + txt(xa, 252, "nhóm A: đã đọc tới offset 6", 24, GREEN, "middle", True, False)
    s += arrow(xb, 295, xb, 144, ORANGE, 5) + txt(xb, 332, "nhóm B: đã đọc tới offset 3", 24, ORANGE, "middle", True, False)
    return svg(1160, 345, s)

def svg_oozie():
    nodes = [("Sqoop import", "OK", "#e6f5ec", GREEN), ("Hive làm sạch", "FAILED", "#fde8ea", RED),
             ("MapReduce tổng hợp", "SKIPPED", "#eceff5", GRAY), ("Gửi email", "SKIPPED", "#eceff5", GRAY)]
    s = ""
    for i, (n, st, f, c) in enumerate(nodes):
        x = 8 + i * 295
        s += box(x, 50, 264, 130, [n, st], f, c, 24)
        if i:
            s += arrow(x - 31, 115, x, 115, c if i == 1 else GRAY, 5)
    s += txt(580, 240, "nút Hive lỗi thì hai nút phụ thuộc bị bỏ qua", 28, RED, "middle", True, False)
    return svg(1160, 270, s)

# ------------------------------------------------------------------ nội dung
P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11 = (
    "Mở đầu", "Vì sao có Hadoop", "HDFS", "MapReduce, YARN", "Hive, Pig", "HBase, Sqoop", "Kafka, Oozie, ZooKeeper",
    "Tổng kết Phần I", "Ba bài báo", "Kết quả của nhóm", "Kết luận")

# bìa
SL.append((P1, f"""<div class="mdeck-slide cover"><div class="kicker">IT4931: Lưu trữ và xử lý dữ liệu lớn · Bài tập lớn</div>
<h2>Hệ sinh thái Hadoop và chọn ngưỡng chia cây quyết định</h2>
<p>Chương 2 giáo trình và ba bài báo của giảng viên, kèm thí nghiệm trên sáu luồng dữ liệu thật</p>
<p><b>Nhóm 1</b>: {"; ".join(MEMBERS)}</p>
<p class="src">Giảng viên: Tạ Duy Hoàng · __SLIDE_COUNT__ slide · 45 phút</p></div>"""))

slide("Mục tiêu: hiểu hệ sinh thái Hadoop và kiểm ba bài báo", f"""<ul>
<li><b>Phần I</b>: Chương 2 giáo trình, từ HDFS tới ZooKeeper, kèm nguồn gốc và ứng dụng thực tế</li>
<li><b>Phần II</b>: ba bài báo của giảng viên về chọn ngưỡng chia cây quyết định</li>
<li><b>Phần của nhóm</b>: thí nghiệm trên sáu luồng thật, từ 20 nghìn đến 581 nghìn bản ghi</li></ul>
{callout('good', 'Kết quả chính', 'Thuật toán hai lượt dùng ít bộ nhớ hơn bộ đếm chính xác từ 10 đến hơn 250 lần (trung vị 10 lần chạy).')}""", P1)

# ---- Vì sao có Hadoop
slide("Hadoop mở rộng bằng cách thêm máy, không nâng cấp máy", tbl(
    ["Tiêu chí", "Scale-up", "Scale-out (Hadoop)"],
    [["Cách mở rộng", "Nâng cấp một máy chủ", "Thêm máy thường vào cụm"],
     ["Khi một máy hỏng", "Cả hệ thống dừng", "Phần mềm tự chạy lại việc"],
     ["Chi phí", "Tăng phi tuyến theo cấu hình", "Tăng gần tuyến tính theo số máy"]])
    + callout('info', 'Quy mô thực tế', 'Yahoo! năm 2010: khoảng 25 000 máy chủ, 25 PB dữ liệu, cụm lớn nhất 3 500 máy [12].'), P2)

slide("Hadoop ra đời từ hai bài báo của Google", tbl(
    ["Bài báo của Google", "Trở thành trong Hadoop"],
    [["The Google File System (SOSP 2003)", "HDFS"], ["MapReduce (OSDI 2004)", "Hadoop MapReduce"]])
    + """<ul><li>2002: Cutting và Cafarella xây công cụ tìm kiếm Nutch</li>
<li>Google công bố ý tưởng, không công bố mã nguồn; nhóm Nutch viết lại</li>
<li>1/2006: tách thành dự án Hadoop khi Cutting vào Yahoo!</li></ul>""", P2)

slide("Bốn thành phần lõi, mỗi thành phần một việc", tbl(
    ["Thành phần", "Việc đảm nhận"],
    [["<b>HDFS</b>", "Lưu dữ liệu lớn trên cụm máy"], ["<b>MapReduce</b>", "Mô hình lập trình xử lý song song kiểu batch"],
     ["<b>YARN</b>", "Chia tài nguyên, cho nhiều ứng dụng chạy chung"], ["<b>Hadoop Common</b>", "Thư viện và tiện ích dùng chung"]])
    + callout('info', 'Các tầng quanh lõi', 'Thu thập (Kafka), NoSQL (HBase), phân tích (Hive, Pig), nhập xuất (Sqoop), luồng việc (Oozie), điều phối (ZooKeeper).'), P2)

# ---- HDFS
slide("HDFS đổi độ trễ thấp lấy thông lượng cao", """<ul>
<li>Ghi một lần, đọc nhiều lần; tệp từ trăm MB tới TB</li>
<li>Chạy trên máy thường; lỗi phần cứng xử lý bằng phần mềm</li>
<li>Hợp xử lý batch, không hợp truy vấn cần phản hồi tức thì</li></ul>"""
    + tbl(["", "Hệ tập tin UNIX", "HDFS"], [["Block", "4 KB", "64 hoặc 128 MB"], ["Sửa nội dung", "Tại chỗ", "Chỉ nối thêm"], ["Chịu lỗi", "RAID, phần cứng", "Nhân bản 3, phần mềm"]]), P3)

slide("Client hỏi NameNode vị trí block rồi đọc thẳng DataNode", svg_hdfs() + src("Vẽ lại theo Ghemawat và cộng sự [1], Figure 1: master tương ứng NameNode, chunkserver tương ứng DataNode."), P3)

slide("1 TB dữ liệu chiếm 3 TB trên cụm", tbl(
    ["Tệp", "Số block (128 MB)", "Số bản sao (r = 3)", "Dung lượng vật lý"],
    [["1 TB", "8 192", "24 576", "3 TB"], ["300 MB", "3 (128 + 128 + 44 MB)", "9", "900 MB"]])
    + callout('info', 'Công thức', 'Số block = ⌈S / B⌉; dung lượng vật lý ≈ r · S.')
    + callout('warn', 'Cái giá của độ tin cậy', 'Gấp ba lần dung lượng; đổi lại, mất một node không mất dữ liệu.'), P3)

slide("Mất một DataNode không làm mất block nào khi r = 3", img("hdfs_loss.png", 1020)
    + callout('good', 'Mô phỏng 6 DataNode, 8 block', 'DN2 hỏng, năm block thiếu bản sao và được chép sang node khác. Heartbeat 3 giây; khoảng 10,5 phút không nghe tin thì coi là hỏng.')
    + src("Số liệu: công thức tổ hợp C(f, r) / C(n, r), 200 node; mô phỏng khớp trong 3%."), P3)

slide("Secondary NameNode chỉ là điểm khôi phục", tbl(
    ["", "Secondary NameNode", "Standby NameNode"],
    [["Việc làm", "Gộp edit log vào fsimage định kỳ", "Chạy song song, thay ngay khi NameNode hỏng"],
     ["Vai trò", "Điểm khôi phục (checkpoint)", "Chuyển đổi dự phòng (HA), có ZooKeeper giám sát"]])
    + callout('warn', 'Ba hạn chế có chủ ý', 'Độ trễ cao · tệp nhỏ làm đầy RAM của NameNode · chỉ nối thêm ở cuối tệp'), P3)

slide("HDFS hay object storage: chọn theo nơi đặt tính toán", tbl(
    ["Tiêu chí", "HDFS", "Object storage (S3, MinIO)"],
    [["Data locality", "Có: tác vụ chạy ở node giữ block", "Không: mọi lần đọc qua mạng"],
     ["Độ bền", "Chép ba bản: 1 TB chiếm 3 TB", "Nhà cung cấp lo; MinIO dùng erasure coding"],
     ["Đổi tên tệp", "Sửa metadata, nhanh", "S3: chép rồi xoá"],
     ["Nên chọn khi", "Cụm tự quản, tải batch lớn", "Tính toán tách khỏi lưu trữ"]]) + src("So sánh của nhóm từ mô tả hai loại hệ thống, không phải kết quả đo."), P3)

# ---- MapReduce, YARN
slide("WordCount: map ra cặp, shuffle gom khoá, reduce cộng", tbl(
    ["Bước", "Kết quả"],
    [["Map, split 1 \"hadoop hdfs hadoop\"", "(hadoop,1) (hdfs,1) (hadoop,1)"], ["Map, split 2 \"hdfs yarn hadoop\"", "(hdfs,1) (yarn,1) (hadoop,1)"],
     ["Shuffle và sort", "hadoop [1,1,1] · hdfs [1,1] · yarn [1]"], ["Reduce", "(hadoop,3) (hdfs,2) (yarn,1)"]])
    + callout('info', 'Combiner', 'Map 1 chỉ gửi (hadoop,2) (hdfs,1) thay vì ba cặp.'), P4)

slide("Kết quả map nằm trên đĩa cục bộ, reducer đọc từ xa", svg_mr()
    + callout('warn', 'Shuffle là bước tốn kém nhất', 'Mỗi reducer kéo phần của mình qua mạng từ mọi mapper.')
    + src("Vẽ lại theo Dean và Ghemawat [2], Figure 1."), P4)

slide("Backup task cứu job khỏi máy chậm: 1 283 s thành 933 s", tbl(
    ["Lần chạy sắp xếp 1 TB", "Thời gian", "So với bình thường"],
    [["Bình thường", "891 s", "1,00"], ["Giết 200 trong 1 746 worker", "933 s", "1,05"], ["Tắt backup task", "1 283 s", "1,44"]])
    + callout('good', 'Máy chậm nguy hiểm hơn máy chết', 'Mất 11% worker chỉ chậm 5% vì tác vụ được chạy lại; vài task cuối kéo dài thêm 300 giây khi không có backup.')
    + src("Số liệu: Dean và Ghemawat [2], Figure 3."), P4)

slide("Combiner giảm lưu lượng còn 5,9% trên 20 Newsgroups", img("combiner_20news.png", 1080)
    + callout('info', 'Điều kiện dùng', 'Phép toán phải có tính kết hợp: tổng, đếm, max.')
    + src("Thí nghiệm của nhóm: 2,3 triệu từ; 4 mapper; từ \"the\" làm reducer nặng nhất gấp 12,2 lần trung bình ở 256 reducer."), P4)

slide("Hadoop thật: Combiner giảm số cặp tới reducer còn 22%", tbl(
    ["Cấu hình", "Cặp tới reducer", "Shuffle", "Thời gian"],
    [["16 mapper, có Combiner", "462 144 (22,0%)", "6,49 MB", "54 đến 63 s"], ["16 mapper, không Combiner", "2 102 451", "21,64 MB", "39 đến 91 s"],
     ["4 mapper, có Combiner", "318 191 (15,1%)", "4,80 MB", "34 đến 48 s"], ["4 mapper, không Combiner", "2 102 451", "21,64 MB", "31 đến 39 s"]], "dense")
    + callout('good', 'Số đo thật, khớp mô phỏng', 'Số cặp sau Combiner khớp số từ khác nhau trong từng tệp (462 613) trong 0,1%. Thời gian không giảm vì một node không có mạng thật.')
    + src("WordCount bằng Hadoop Streaming trên Hadoop 3.3.6 một node, 20 Newsgroups, 3 lần mỗi cấu hình (Bảng 12.4 báo cáo)."), P4)

slide("YARN tách việc chia tài nguyên khỏi việc tính toán", svg_yarn()
    + '<p style="margin:6px 0 0">Hadoop 1.x: JobTracker vừa nghẽn vừa là điểm lỗi duy nhất. Hadoop 2.x (2012-2013): Spark, Flink, Tez chạy chung cụm.</p>', P4, smax=1.0)

slide("Max-min chia 30 container cho (8, 14, 20) thành (8, 11, 11)", """<ol>
<li>Chia đều 30 / 3 = 10; job 1 chỉ cần 8, dư 2</li>
<li>Còn 22 container cho hai job: 22 / 2 = 11, nhỏ hơn cả 14 và 20</li>
<li>Kết quả: 8 + 11 + 11 = 30</li></ol>""" + tbl(
    ["Tổng", "Yêu cầu", "Max-min"], [["30", "8; 14; 20", "8; 11; 11"], ["10", "20; 20; 20", "3,33; 3,33; 3,33"], ["100", "10; 20", "10; 20"]], "dense"), P4)

# ---- Hive, Pig
slide("Hive dịch SQL thành job: Facebook lưu hơn 700 TB", """<ul>
<li>HiveQL gần SQL; Hive dịch sang MapReduce, Tez hoặc Spark</li>
<li>Schema-on-read: dữ liệu thô nằm trên HDFS, schema áp khi đọc</li>
<li>Độ trễ cỡ phút, hợp báo cáo và phân tích batch</li>
<li>Facebook mở mã nguồn 8/2008; dự án Apache cấp cao 10/2010</li></ul>"""
    + callout('info', 'Ứng dụng', 'Báo cáo và phân tích ad hoc trên kho 700 TB của Facebook [13]; Hive Metastore về sau được nhiều công cụ SQL khác dùng chung.'), P5)

slide("Một bài toán, hai ngôn ngữ, một job MapReduce", cols(
    "<div><p><b>HiveQL</b></p>" + code("SELECT customer_id,\n       SUM(amount) AS total\nFROM orders\nGROUP BY customer_id;") + "</div>",
    "<p><b>Pig Latin</b></p>" + code("orders = LOAD '/data/orders.csv'\n  USING PigStorage(',') AS (...);\ngrp = GROUP orders BY customer_id;\ntotal = FOREACH grp GENERATE\n  group, SUM(orders.amount);"), "1fr 1.25fr")
    + '<p style="margin-top:14px">Map xuất (customer_id, amount); shuffle gom theo khoá; reduce cộng.</p>'
    + callout('good', 'Pig multi-query', 'Nhiều lệnh STORE dùng chung một lần đọc dữ liệu.'), P5, smax=1.22)

slide("Quen SQL thì chọn Hive, nhiều bước biến đổi thì chọn Pig", tbl(
    ["", "Hive (Facebook)", "Pig (Yahoo!)"],
    [["Ngôn ngữ", "HiveQL, khai báo", "Pig Latin, luồng dữ liệu"], ["Hợp với", "Báo cáo, tích hợp công cụ BI", "ETL nhiều bước, join phức tạp"],
     ["Mở rộng", "Metastore dùng chung cho công cụ khác", "UDF bằng Java hoặc Python"]]) + src("Nguồn: giáo trình [9] tr.28-30; Hive [13]; Pig tại Yahoo! [21]."), P5)

# ---- HBase, Sqoop
slide("HBase lưu một ô theo hàng, cột và thời gian", tbl(
    ["Row key", "contents:", "anchor:cnnsi.com", "anchor:my.look.ca"],
    [["com.cnn.www", "\"&lt;html&gt;...\" tại t3, t5, t6", "\"CNN\" tại t9", "\"CNN.com\" tại t8"]], "dense")
    + """<ul style="margin-top:14px"><li>Hàng sắp theo row key; column family nhóm các cột</li>
<li>Google: hơn 60 sản phẩm dùng Bigtable, như Analytics (bảng 200 TB), Earth (70 TB) [3]</li>
<li>Facebook Messages lưu tin nhắn trên HBase [14]</li></ul>"""
    + callout('info', 'Hàng thưa', 'Ô không có giá trị thì không tốn chỗ; mỗi ô có thể giữ nhiều phiên bản gắn nhãn thời gian.'), P6)

slide("Khoá tăng dần dồn mọi lần ghi vào một region", tbl(
    ["Thiết kế row key (750 lần ghi)", "R0", "R1", "R2", "R3"],
    [["timestamp_userid", "0", "0", "0", "750"], ["salt + timestamp (K = 4)", "191", "191", "168", "200"]])
    + callout('info', 'Salting', 'Salt = hash(userid) mod K. Ví dụ u8842: 331 mod 4 = 3, row key là 3_20260115103000_u8842.')
    + callout('warn', 'Cái giá', 'Truy vấn quét theo thời gian phải gửi tới K tiền tố rồi gộp kết quả.')
    + src("Số liệu: mô phỏng của nhóm, Bảng 11.8 báo cáo."), P6)

slide("HBase đọc ghi theo khoá nhanh nhưng không có join", tbl(
    ["", "HBase", "Cassandra"],
    [["Kiến trúc", "Master, RegionServer; dữ liệu trên HDFS; cần ZooKeeper", "Node ngang hàng; không cần HDFS, ZooKeeper"],
     ["Nhất quán", "Mạnh trên từng hàng", "Chỉnh theo từng truy vấn"],
     ["Phù hợp", "Tra cứu và quét khoảng trên dữ liệu ở HDFS", "Nhiều trung tâm dữ liệu, ghi nhiều"]])
    + src("Facebook Messages chọn HBase thay vì Cassandra [14]. Bảng so sánh là của nhóm."), P6)

slide("Sqoop chia theo khoảng khoá: một mapper nhận 86% số dòng", tbl(
    ["Mapper", "Khoảng khoá", "Số dòng", "Nếu chia theo số dòng"],
    [["Map-1", "[1 000; 16 000)", "3 423", "1 000"], ["Map-2", "[16 000; 31 000)", "222", "1 000"], ["Map-3", "[31 000; 46 000)", "80", "1 000"], ["Map-4", "[46 000; 61 000)", "275", "1 000"]], "dense")
    + callout('warn', 'Trạng thái', 'Sqoop vào Apache Attic tháng 6/2021. Ứng dụng: nhập bảng đơn hàng vào HDFS cho Hive, xuất kết quả ngược lại.'), P6)

# ---- Kafka, Oozie, ZooKeeper
slide("Kafka giữ thứ tự trong từng partition", svg_kafka()
    + '<p style="margin:10px 0 0">Consumer tự nhớ offset đã đọc; mỗi nhóm đọc độc lập, tua lại được.</p>' + src("Vẽ lại theo Kreps và cộng sự [5], Figure 2."), P7)

slide("Consumer đọc chậm hơn producer thì lag tăng đều", tbl(
    ["Batch", "Log-end offset", "Offset đã commit", "Lag"],
    [["1", "10", "7", "3"], ["3", "30", "21", "9"], ["6", "60", "42", "18"]], "dense")
    + callout('info', 'Ứng dụng tại LinkedIn', 'Dữ liệu hoạt động người dùng và số đo vận hành; năm 2011 nhận gần một tỉ thông điệp, hàng trăm GB mỗi ngày [5].')
    + callout('good', 'Đọc lại được', 'Dữ liệu giữ theo thời gian cấu hình (điển hình 7 ngày); consumer tua lại offset cũ.')
    + src("Mô phỏng của nhóm: producer ghi 10 bản ghi mỗi batch, consumer đọc 7. Kafka 4.0 (3/2025) bỏ ZooKeeper."), P7)

slide("Oozie bỏ qua các nút phụ thuộc khi một nút lỗi", svg_oozie()
    + '<p style="margin:10px 0 0">Workflow là đồ thị không chu trình; Coordinator lên lịch theo thời gian hoặc dữ liệu.</p>'
    + callout('warn', 'Trạng thái', 'Oozie ngừng phát triển (retired) từ tháng 2/2025.'), P7)

slide("ZooKeeper cần đa số server còn sống để phục vụ", """<ul>
<li>Chubby cell có 5 server; hoạt động khi còn 3 trong 5</li>
<li>ZooKeeper dùng giao thức ZAB: giống Paxos ở chỗ cần đa số server đồng ý, thiết kế cho mô hình primary-backup [16]</li></ul>"""
    + tbl(["Thành phần", "ZooKeeper dùng để"], [["HDFS HA", "Giám sát NameNode, kích hoạt failover"], ["YARN", "Lưu ResourceManager đang là chủ"],
                                                 ["HBase", "Theo dõi RegionServer, bầu Master dự phòng"], ["Kafka (bản cũ)", "Quản lý broker, topic, partition"]], "dense")
    + src("Chubby dùng Paxos [4]; GFS và Bigtable dùng Chubby để chọn master."), P7)

slide("Bầu leader: znode có số nhỏ nhất thắng", tbl(
    ["Bước", "znode tuần tự còn sống", "Leader"],
    [["Ban đầu", "A:7, B:5, C:9, D:11", "<b>B</b>"], ["B chết", "A:7, C:9, D:11", "<b>A</b>"], ["A chết", "C:9, D:11", "<b>C</b>"]])
    + '<p style="margin-top:20px">Mỗi ứng viên tạo một znode ephemeral và sequential; znode biến mất khi ứng viên chết.</p>'
    + callout('info', 'Năm chức năng của ZooKeeper', 'Quản lý cấu hình, đặt tên, đồng bộ hoá, dịch vụ nhóm, bầu leader.'), P7)

# ---- Tổng kết Phần I
slide("Lộ trình: từ bốn bài báo của Google tới hệ sinh thái", '<div style="background:#fff;margin:0 -22px">' + tech_timeline_svg().replace('width="100%"', 'width="1204"') + '</div>'
    + src("Nét đứt: ý tưởng từ bài báo; nét liền: phụ thuộc lúc chạy. Hive: mở mã 8/2008, Apache cấp cao 10/2010."), P8)

slide("Mỗi công nghệ giải một bài toán của một công ty", tbl(
    ["Công nghệ", "Ra đời tại", "Bài toán"],
    [["Hadoop, Pig, ZooKeeper, Oozie", "Yahoo!", "Lập chỉ mục web, ETL, điều phối"], ["Hive", "Facebook", "SQL trên kho dữ liệu cỡ PB"],
     ["HBase", "Powerset", "Đọc ghi ngẫu nhiên theo Bigtable"], ["Kafka", "LinkedIn", "Thu thập luồng sự kiện"],
     ["Spark, Flink, Tez", "AMPLab, Stratosphere, Hortonworks", "Thay MapReduce cho tác vụ lặp"]], "dense")
    + src("Nguồn: giáo trình [9]; Spark [18], Stratosphere [22]."), P8)

slide("Ứng dụng thực tế: Google, Yahoo!, Facebook, LinkedIn", tbl(
    ["Công nghệ", "Ứng dụng đã công bố"],
    [["MapReduce", "Đánh chỉ mục web của Google: trên 20 TB đầu vào, 5 đến 10 job nối tiếp [2]"],
     ["HDFS", "Yahoo! 2010: 25 000 máy, 25 PB [12]"], ["Pig, Oozie", "Yahoo!: ETL và chuỗi job trên Hadoop [9], [21]"], ["Hive", "Facebook: kho dữ liệu trên 700 TB [13]"],
     ["HBase", "Facebook Messages [14]; Bigtable: Analytics, Earth, Personalized Search [3]"],
     ["Kafka", "LinkedIn: gần một tỉ thông điệp mỗi ngày [5]"], ["ZooKeeper", "Chọn master của GFS và Bigtable (Chubby) [4]"]], "dense"), P8)

# ---- Ba bài báo
slide("Chọn ngưỡng chia chỉ cần ba con số cộng được", """<ul>
<li>Tại mỗi nút cây hỏi: x ≤ j? Ngưỡng tốt làm hai nhóm đồng nhất nhất</li>
<li>Mỗi đoạn chỉ cần (n, s, q): số điểm, tổng nhãn, tổng bình phương nhãn</li>
<li>Sai số một nhóm: SSE = q − s²/n</li>
<li>Ba số này cộng được giữa các máy, nên luồng và cụm đều tính được</li></ul>"""
    + callout('info', 'Ba hàm lỗi', 'MSE cho hồi quy, tỉ lệ phân loại sai và Gini cho phân loại; Gini = 2 × MSE khi nhãn là 0 và 1.'), P9)

slide("Ví dụ 8 điểm: ngưỡng j = 4 cho lỗi 0,5, không chia là 6,75", img("toy8.png", 1000)
    + callout('info', 'Tính tay', 'Nhóm trái (x = 1 đến 4): trung bình 7, SSE = 2. Nhóm phải (x = 5 đến 8): trung bình 2, SSE = 2. L(4) = (2 + 2) / 8 = 0,5.')
    + src("Bảng 10.1 báo cáo; nhãn y = (6, 8, 7, 7, 2, 3, 2, 1). Ví dụ giả định của nhóm."), P9)

slide("Hai lượt: mẫu chọn ứng viên, lượt hai đếm chính xác", """<ol>
<li><b>Lượt 1</b>: lấy mẫu reservoir; giá trị trong mẫu là ứng viên</li>
<li><b>Lượt 2</b>: đếm (n, s, q) từng đoạn giữa hai ứng viên, chọn ngưỡng tốt nhất</li></ol>"""
    + callout('good', 'Đã chứng minh', 'Bộ nhớ Õ(1/ε), không phụ thuộc số giá trị khác nhau D; L(j) ≤ OPT + ε.')
    + callout('info', 'Đổi lượt lấy bộ nhớ', 'N = 2²⁰, β = 1/4: bộ nhớ cỡ 32 ô nhưng 4 đợt, tổng 8 lượt.'), P9)

slide("Một lượt dùng Count-Min, và không thể ít hơn Ω(1/ε)", tbl(
    ["Hàm lỗi", "Cận trên (1 lượt)", "Cận dưới"],
    [["Hồi quy", "Õ(M²/ε) [8]", "Ω(M²/ε) [8]"], ["Phân loại sai", "Õ(1/ε) [7]", "Ω(1/ε) [8]"], ["Gini", "Õ(1/ε) [8], trước đó Õ(1/ε²) [7]", "Ω(1/ε) [8]"]])
    + '<p style="margin-top:16px">Count-Min chỉ đếm dư, không đếm thiếu: f ≤ f̂ ≤ f + W/k.</p>'
    + callout('good', 'Khớp nhau', 'Cận trên và cận dưới khớp đến thừa số log: một lượt không thể dùng ít bộ nhớ hơn.'), P9)

slide("Một vòng MPC là một lần shuffle của MapReduce", """<ol>
<li>Sắp xếp phân tán các điểm theo x</li>
<li>Mỗi máy lấy mẫu, gửi về máy trung tâm</li>
<li>Trung tâm chọn ứng viên và phát cho mọi máy</li>
<li>Mỗi máy đếm (n, s, q) cục bộ, trung tâm cộng lại</li></ol>"""
    + callout('warn', 'Suy luận của nhóm', 'Bài báo coi MPC là trừu tượng của MapReduce. Liên hệ vòng với job, và Count-Min với Combiner, là của nhóm.'), P9)

slide("Streaming có cận dưới khớp, MPC thì chưa", tbl(
    ["Mô hình", "Cận trên", "Cận dưới", "Trạng thái"],
    [["Streaming", "Có (bài [7], [8])", "Có (bài [8])", "Khớp"], ["MPC", "Có (bài [6], [7])", "Chưa có", "Còn mở"]])
    + callout('good', 'Đã chứng minh (bài [8])', 'Một lượt: hồi quy cần Ω(M²/ε) bộ nhớ, khớp thuật toán Õ(M²/ε); phân loại và Gini cần Ω(1/ε), khớp Õ(1/ε).')
    + callout('warn', 'Còn mở', 'Bài [8] không xét MPC. Chưa rõ thuật toán một lượt có chuyển sang MPC với ít vòng hơn hay không.'), P9)

# ---- Kết quả của nhóm
slide("Sáu luồng thật, từ 20 nghìn đến 581 nghìn bản ghi", tbl(
    ["Luồng", "Số bản ghi", "Bài toán ứng dụng"],
    [["KDD Cup 99 (10%)", "494 021", "Phát hiện tấn công mạng"], ["Covertype (2 thuộc tính)", "581 012", "Phân loại lớp phủ rừng"], ["Electricity", "45 312", "Giá điện tăng hay giảm"],
     ["Airlines", "539 383", "Dự đoán chuyến bay trễ"], ["California Housing", "20 640", "Dự đoán giá nhà"]], "dense")
    + callout('info', 'Khác nhau ở đúng chỗ làm thuật toán thắng hoặc thua', 'Miền giá trị từ 2¹¹ đến 2³⁰; số giá trị khác nhau từ 1 131 đến 12 928; lợi ích của phép chia từ 1,7% đến 31%.')
    + src("Nguồn: scikit-learn và OpenML, Bảng 12.1 báo cáo; thứ tự bản ghi giữ như nguồn."), P10)

slide("Hai lượt dùng ít bộ nhớ hơn 10 đến hơn 250 lần", img("m1_bars.png", 980)
    + callout('warn', 'M1 đạt ở 4 trong 6 luồng', 'Không đạt ở Cov. điểm cháy (7,5%) và Airlines (9,6%). Nếu cả 10 lần chạy phải mất ≤ 1% thì chỉ KDD99 và California đạt.')
    + src("Số ô nhớ nhỏ nhất để trung vị 10 lần chạy mất không quá 1% lợi ích; nhãn: tỉ lệ so với bộ đếm chính xác."), P10)

slide("Count-Min một lượt đắt hơn bộ đếm chính xác ở bốn luồng", img("countmin_bars.png", 980)
    + callout('info', 'Vì sao', 'Một khoảng ghép từ tới 2 log₂N khối nên sai số lớn hơn sai số điểm cỡ log N lần.')
    + src("Chỉ rẻ hơn ở KDD99; không đạt ở Covertype điểm cháy."), P10)

slide("Reservoir ổn định, lấy đầu luồng mất 81% ở Airlines", img("reservoir_bars.png", 1040)
    + callout('good', 'Reservoir mất không quá 0,4% ở cả sáu luồng', 'Lấy 200 bản ghi đầu luồng may rủi: các chuyến bay đầu tệp không đại diện cả ngày.')
    + src("Lợi ích bị mất khi chọn ngưỡng từ 200 bản ghi đầu luồng và từ reservoir 200 điểm (trung bình 10 lần)."), P10)

slide("Ngưỡng tối ưu trôi theo thời gian", img("drift_elec.png", 1040)
    + callout('warn', 'Hệ quả', 'Ngưỡng toàn luồng mất trung bình 26% lợi ích trong từng cửa sổ ở Electricity, 40% ở Covertype độ cao. Hai lượt cho ngưỡng cả luồng, chưa cho cửa sổ trượt.'), P10)

slide("Thêm máy thì bộ nhớ một máy giảm gần tỉ lệ nghịch", img("mpc_scaling.png", 1040)
    + callout('warn', 'Chi phí không đo ở đây', 'Số máy và băng thông shuffle cho bước sắp xếp; chất lượng ngưỡng không đổi khi tăng máy.')
    + src("KDD99: từ 51 276 (10 máy) xuống 186 (3 000 máy). Mô phỏng một máy."), P10)

# ---- Kết luận
slide("Kết luận: M1 đạt ở 4 trong 6 luồng, M2 và M3 đạt", tbl(
    ["Mục tiêu", "Kết quả đo", "Đạt"],
    [["M1: hai lượt mất ≤ 1% với bộ nhớ ≤ 5%", "39 đến 1 317 ô, 0,4% đến 9,6% bộ đếm chính xác", "4/6 luồng"],
     ["M2: bộ đếm chính xác trùng vét cạn", "Cùng ngưỡng ở cả sáu luồng", "Đạt"],
     ["M3: sai số Count-Min dưới W log₂N / w", "Đúng ở mọi w từ 16 đến 2 048", "Đạt"]], "dense")
    + callout('info', 'Chọn thuật toán', 'Đọc được hai lần thì dùng hai lượt; chỉ đọc một lần và có nhiều giá trị khác nhau thì mới cần Count-Min.')
    + src("Ngưỡng 1% và 5% do nhóm đặt sau lần chạy thử đầu tiên."), P11)

slide("Hạn chế và hướng phát triển", """<ul>
<li>Sáu luồng đều có D nhỏ so với RAM một máy; chưa thử vùng D hàng trăm triệu</li>
<li>Tham số Count-Min do nhóm chọn; mô phỏng và Hadoop thật đều chỉ một máy</li>
<li>Kế tiếp: KDD99 bản đầy đủ 4,9 triệu bản ghi; cửa sổ trượt; Hadoop thật trên nhiều máy</li></ul>"""
    + callout('good', 'Kiểm lý thuyết trên số liệu', 'Gini = 2 × MSE tại mọi ngưỡng (sai lệch 2,2 × 10⁻¹⁶); chênh lỗi của dựng Index giảm đúng theo 1/n.'), P11)

REFS = [
    ("[1]", "Ghemawat, Gobioff, Leung. The Google File System. SOSP 2003"), ("[2]", "Dean, Ghemawat. MapReduce. OSDI 2004"),
    ("[3]", "Chang et al. Bigtable. OSDI 2006"), ("[4]", "Burrows. The Chubby lock service. OSDI 2006"),
    ("[5]", "Kreps, Narkhede, Rao. Kafka. NetDB 2011"), ("[6]", "Pham, Ta, Vu. Finding Decision Tree Splits in Streaming and Massively Parallel Models. arXiv:2403.19867v1"),
    ("[7]", "Pham, Ta, Vu. Constructing Decision Trees from Data Streams. ISIT 2025 (arXiv:2403.19867v4)"), ("[8]", "Ta, Vu. Nearly Optimal Bounds for Computing Decision Tree Splits in Data Streams. ESA 2026 (arXiv:2604.20394v2)"),
    ("[9]", "Đặng, Đức, Minh, Trung. Lưu trữ và Xử lý Dữ liệu Lớn, Chương 2, tr.23-36. ĐH Bách khoa Hà Nội, 2024"),
    ("[10]", "Domingos, Hulten. Mining High-Speed Data Streams. KDD 2000"), ("[11]", "Hulten, Spencer, Domingos. Mining Time-Changing Data Streams. KDD 2001"),
    ("[12]", "Shvachko et al. The Hadoop Distributed File System. MSST 2010"), ("[13]", "Thusoo et al. Hive: a Petabyte Scale Data Warehouse Using Hadoop. ICDE 2010"),
    ("[14]", "Borthakur et al. Apache Hadoop Goes Realtime at Facebook. SIGMOD 2011"), ("[15]", "Vavilapalli et al. Apache Hadoop YARN. SoCC 2013"),
    ("[16]", "Junqueira, Reed, Serafini. Zab. DSN 2011"), ("[17]", "Hunt et al. ZooKeeper: Wait-free Coordination. USENIX ATC 2010"),
    ("[18]", "Zaharia et al. Spark: Cluster Computing with Working Sets. HotCloud 2010"), ("[19]", "Panda et al. PLANET. PVLDB 2009"),
    ("[20]", "Chen, Guestrin. XGBoost. KDD 2016"), ("[21]", "Gates et al. Building a High-Level Dataflow System on top of Map-Reduce: the Pig Experience. PVLDB 2009"),
    ("[22]", "Alexandrov et al. The Stratosphere Platform for Big Data Analytics. VLDB Journal 2014")]
for k, (a, b) in enumerate([(0, 8), (8, 15), (15, 22)]):
    slide(f"Tài liệu tham khảo ({k + 1}/3)", tbl(["#", "Trích dẫn"], [list(r) for r in REFS[a:b]], "refs"), P11, smax=1.45)

# kết
SL.append((P11, f"""<div class="mdeck-slide endcard"><div class="kicker">Cảm ơn đã theo dõi</div>
<h2>Nhóm 1: Hệ sinh thái Hadoop</h2><p>{"<br>".join(MEMBERS)}</p>
<p class="src">Môn Lưu trữ và xử lý dữ liệu lớn, giảng viên Tạ Duy Hoàng. Hỏi đáp.</p></div>"""))

# ------------------------------------------------------------------ gắn số slide, tên phần
N = len(SL)
out = []
for i, (sect, h) in enumerate(SL):
    if i == 0:
        out.append(h.replace("__SLIDE_COUNT__", str(N)))
    else:
        tag = f'<div class="ssect">{sect}</div><div class="snum">{i + 1}/{N}</div>' if "endcard" not in h[:60] else ""
        out.append(h[: h.rindex("</div>")] + tag + "</div>")

DECK = f"""<div class="mdeck"><div class="mdeck-canvas-wrap"><div class="mdeck-viewport">{''.join(out)}</div></div>
<div class="mdeck-bar">
  <button class="mdeck-prev">◀ Trước</button><button class="mdeck-next">Sau ▶</button>
  <span class="mdeck-count"></span><div class="mdeck-dots"></div>
  <button class="mdeck-fs">⛶ Toàn màn hình</button>
</div></div>"""

HUST_THEME = """<style>
:root{--accent:#ce1628;--accent2:#8a0f1f}
:root[data-theme="dark"]{--accent:#ff5a68;--accent2:#ffb3b8}
.hust-logo-row{display:flex;align-items:center;gap:16px;margin-bottom:8px}.hust-logo-row img{height:56px;width:auto}
.mdeck-slide{--text:#1b2433;--muted:#566074;--panel:#fff;--border:#d5dae6;--code:#eef2fa;--hred:#ce1628;--hnavy:#003366;
  color:var(--text);background-color:#fff;background-size:100% 100%;background-repeat:no-repeat;padding:98px 60px 70px}
.mdeck-slide.active{justify-content:flex-start}
.mdeck-slide>*{flex-shrink:0}
.mdeck-slide.th0{background-image:url(../assets/images/hust-theme/content-full.png)}
.mdeck-slide.th0 h2{position:absolute;left:60px;right:60px;top:0;height:68px;margin:0;display:flex;align-items:center;color:#fff;font-size:38px;line-height:1.1;white-space:nowrap}
.mdeck-slide .snum{position:absolute;right:28px;bottom:10px;font-size:22px;font-weight:800;color:var(--hnavy)}
.mdeck-slide .ssect{position:absolute;right:140px;bottom:11px;font-size:20px;color:var(--muted)}
.mdeck-slide.cover{background-image:url(../assets/images/hust-theme/title.png);padding:150px 560px 70px 70px;align-items:flex-start}
.mdeck-slide.cover h2{font-size:46px;line-height:1.15}
.mdeck-slide.cover p,.mdeck-slide.cover div{font-size:24px}
.mdeck-slide.endcard{background-image:url(../assets/images/hust-theme/end-empty.png);padding:150px 60px 70px 540px;align-items:flex-start}
.mdeck-slide.endcard h2{font-size:44px}.mdeck-slide.endcard p,.mdeck-slide.endcard div{font-size:26px}
.mdeck-slide b,.mdeck-slide strong{color:var(--hred)}
.mdeck-slide p,.mdeck-slide li{font-size:calc(28px*var(--s,1));line-height:1.34;margin:6px 0}
.mdeck-slide li{margin:calc(9px*var(--s,1)) 0}
.mdeck-slide ul,.mdeck-slide ol{padding-left:36px;margin:8px 0}
.mdeck-slide li::marker{color:var(--hred);font-weight:800}
.mdeck-slide p.src{font-size:20px;color:var(--muted);margin:8px 0 0;line-height:1.25}
.mdeck-slide sub,.mdeck-slide sup{font-size:20px}
.mdeck-slide table{font-size:calc(25px*var(--s,1));border-radius:10px;overflow:hidden;width:100%;margin:6px 0 4px}
.mdeck-slide table.dense{font-size:calc(24px*var(--s,1))}
.mdeck-slide table.refs{font-size:calc(22px*var(--s,1))}
.mdeck-slide th{background:var(--hnavy);color:#fff;font-weight:700;border-color:var(--hnavy)}
.mdeck-slide tr:nth-child(even) td{background:#eef3fb}
.mdeck-slide td,.mdeck-slide th{padding:calc(9px*var(--s,1)) calc(14px*var(--s,1));vertical-align:middle;line-height:1.25}
.mdeck-slide .callout{border-width:0 0 0 8px;border-style:solid;border-radius:10px;padding:10px 20px;margin:calc(14px*var(--s,1)) 0 6px;box-shadow:0 2px 6px rgba(0,30,80,.10);font-size:calc(26px*var(--s,1));line-height:1.3}
.mdeck-slide .callout .lbl{font-size:calc(22px*var(--s,1));font-weight:800;letter-spacing:.03em;margin-bottom:2px}
.mdeck-slide .callout.info{background:#e8f0fb;border-color:var(--hnavy)}.mdeck-slide .callout.info .lbl{color:var(--hnavy)}
.mdeck-slide .callout.good{background:#e6f5ec;border-color:#1f9d55}.mdeck-slide .callout.good .lbl{color:#13763e}
.mdeck-slide .callout.warn{background:#fff3dc;border-color:#e08a00}.mdeck-slide .callout.warn .lbl{color:#a85f00}
.mdeck-slide .kicker{font-size:22px;font-weight:800;color:var(--hred);text-transform:uppercase;letter-spacing:.05em}
.mdeck-slide pre.code{font-family:ui-monospace,Menlo,monospace;font-size:calc(22px*var(--s,1));line-height:1.3;background:var(--code);border-radius:10px;padding:12px 16px;margin:8px 0;overflow:hidden;white-space:pre}
.mdeck-slide img.chart{display:block;margin:2px auto;border-radius:8px}
</style>"""

hero_refs = "".join(f"<li>{b}</li>" for _, b in REFS)
body = f"""<div class="hero"><div class="hust-logo-row"><img src="../assets/images/hust_logo.png" alt="Logo Đại học Bách Khoa Hà Nội"></div>
<div class="kicker">Bài tập lớn · Nhóm 1</div>
<h1>Hệ sinh thái Hadoop và chọn ngưỡng chia cây quyết định</h1>
<p>Slide thuyết trình môn <b>Lưu trữ &amp; xử lý dữ liệu lớn</b> (giảng viên Tạ Duy Hoàng), nhóm {", ".join(MEMBERS)}. <a href="group-1-slides-QA.html">Trả lời câu hỏi ôn tập Chương 2 →</a></p></div>
{DECK}
<div class="callout info" style="margin-top:20px"><div class="lbl">Nguồn</div>
Trần Văn Đặng, Nguyễn Hữu Đức, Nguyễn Bình Minh, Trần Việt Trung. <i>Lưu trữ và Xử lý Dữ liệu Lớn</i>, Chương 2: Hệ sinh thái Hadoop, tr.23–36. Trường CNTT&amp;TT, ĐH Bách Khoa Hà Nội, 2024.
&nbsp;·&nbsp; <a href="../data/source/IT4931_lecture_notes.pdf" target="_blank">📄 Xem giáo trình gốc (PDF)</a>
<div style="margin-top:10px"><b>Tài liệu tham khảo của bộ slide:</b><ol style="margin:6px 0 0;padding-left:22px;line-height:1.5;font-size:.9rem">{hero_refs}</ol></div></div>
"""
html = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{HEAD_THEME_SCRIPT}
<title>Nhóm 1: Hệ sinh thái Hadoop (Chương 2)</title>
<link rel="stylesheet" href="../_shared/common.css">
<link rel="stylesheet" href="../_shared/deck.css">
<link rel="stylesheet" href="../_shared/glossary.css">
{KATEX}
{HUST_THEME}
</head>
<body>
{topbar("", "../")}
<div class="wrap">
{body}
</div>
{footer("../")}
<script src="../_shared/deck.js"></script>
<script src="../_shared/glossary.js"></script>
</body></html>"""
out_path = ROOT / "vi" / "group-1-slides.html"
out_path.write_text(html, encoding="utf-8")
print(f"Đã sinh {out_path} ({N} slide)")
for n_, t_ in LONG: print("tiêu đề dài", n_, t_)
