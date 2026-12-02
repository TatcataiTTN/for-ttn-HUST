# -*- coding: utf-8 -*-
"""Sinh 7 sơ đồ draw.io (theme sáng, bảng màu thống nhất của skill drawio-architecture-diagrams), kích thước 1160x530 vừa khung slide.
Số trong hình lấy từ phys.py. Xuất .drawio, .svg (gỡ light-dark) và .png (scale 2).  Chạy: python3 gen_drawio.py"""
import pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import drawio_lib as L, phys as P
from drawio_lib import Page, write
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "diagrams"; OUT.mkdir(parents=True, exist_ok=True)
fm = P.fmt
def page(name, legend=True):
    p = Page(name, name, w=1160, h=545); p.cells.pop(0); p.W, p.H, p.fixed = 1160, 545, True   # bỏ thanh tiêu đề: slide đã có băng tiêu đề
    if not legend: p.legend = lambda: None
    return p
FILES = []
def save(p, name): write(p, OUT / f"{name}.drawio"); FILES.append(name)

# D01 toàn cảnh
p = page("Toàn cảnh một gói tin")
user = p.box(20, 330, 190, 100, "Thiết bị\nngười dùng\n(mục 10)", 'blue', 17)
s1 = p.box(120, 70, 250, 100, "Vệ tinh phục vụ\ncao 340–550 km\n(mục 2, 3)", 'yellow', 17)
s2 = p.box(560, 70, 250, 100, "Vệ tinh khác\n(mục 7)", 'yellow', 17)
gw = p.box(560, 330, 250, 100, "Trạm cổng\n(mục 10)", 'green', 17)
pop = p.box(850, 330, 130, 100, "PoP\n(mục 10)", 'green', 17)
net = p.box(1010, 330, 130, 100, "Internet", 'purple', 17)
p.arrow(user, s1, "Ku (mục 4–6)", [(115, 250), (200, 250)], exit=(0.5, 0), entry=(0.32, 1), size=14)
p.arrow(s1, s2, "laser (mục 7)", color='#7557B0', dashed=True, exit=(1, 0.5), entry=(0, 0.5), size=15)
p.arrow(s2, gw, "Ka, E", exit=(0.5, 1), entry=(0.5, 0), size=14)
p.arrow(gw, pop, exit=(1, 0.5), entry=(0, 0.5)); p.arrow(pop, net, exit=(1, 0.5), entry=(0, 0.5))
p.box(20, 440, 1120, 46, "Một chặng (bent-pipe): thiết bị và trạm cổng cùng trong vùng phủ của một vệ tinh thì không cần laser [S04, tr. 2]", 'orange', 16)
save(p, "d01-toan-canh")

# D02 lập lịch hai tầng
p = page("Lập lịch hai tầng")
top = p.box(300, 14, 560, 84, "Bộ điều khiển toàn cầu\ngán vệ tinh cho từng thiết bị, mỗi 15 s", 'blue', 17)
a = p.box(110, 170, 360, 96, "Vệ tinh A: bộ lập lịch trên vệ tinh\ncấp khung vô tuyến cho thiết bị", 'yellow', 16)
b = p.box(690, 170, 360, 96, "Vệ tinh B: bộ lập lịch trên vệ tinh\ncấp khung vô tuyến cho thiết bị", 'yellow', 16)
p.arrow(top, a, dashed=True, exit=(0.25, 1), entry=(0.5, 0)); p.arrow(top, b, dashed=True, exit=(0.75, 1), entry=(0.5, 0))
for k, x in enumerate((20, 215, 410)):
    t = p.box(x, 320, 170, 70, f"Thiết bị {k+1}", 'green', 17); p.arrow(a, t, exit=(0.15 + 0.35 * k, 1), entry=(0.5, 0))
for k, x in enumerate((700, 900)):
    t = p.box(x, 320, 170, 70, f"Thiết bị {k+4}", 'green', 17); p.arrow(b, t, exit=(0.3 + 0.4 * k, 1), entry=(0.5, 0))
p.box(20, 410, 1120, 62, "Theo bài đo S31 (suy ra từ phép đo bốn thiết bị, bản arXiv) [S31, tr. 1, 2]; SpaceX không công bố thuật toán", 'orange', 16)
save(p, "d02-lap-lich")

# D03 vòng đời
p = page("Vòng đời vệ tinh")
steps = [("Phóng, chèn thấp\ndưới 400 km", 'blue'), ("Kiểm tra\nban đầu", 'yellow'), ("Nâng quỹ đạo\nvài ngày sau tách", 'yellow'), ("Vận hành\nđốt giữ chỗ\nhằng ngày", 'green'), ("Hạ, tái nhập\nnên chủ động", 'purple')]
ids = [p.box(20 + k * 228, 90, 200, 120, t, r, 17) for k, (t, r) in enumerate(steps)]
for u, v in zip(ids, ids[1:]): p.arrow(u, v, exit=(1, 0.5), entry=(0, 0.5))
bad = p.box(300, 290, 560, 64, "Không qua kiểm tra ban đầu: hạ nhanh [S01, tr. 2]", 'red', 17)
p.arrow(ids[1], bad, "không đạt", exit=(0.5, 1), entry=(0.2, 0), size=14); p.arrow(bad, ids[4], dashed=True, exit=(1, 0.5), entry=(0.5, 1))
p.box(20, 385, 1120, 90, "Ba phát biểu tuổi thọ của SpaceX, không gộp: từ 5 năm trở lên tính từ khi tới độ cao vận hành [S20]; 5 năm từ ngày phóng, hồ sơ xin [S17]; 3 đến 5 năm, hồ sơ SEC [S28]", 'orange', 16)
save(p, "d03-vong-doi")

# D04 gói tin
p = page("Gói tin qua các tầng")
nodes = [("Máy\ncủa bạn", 'white'), ("Router\nWi-Fi", 'white'), ("Thiết bị\nngười dùng", 'white'), ("Vệ tinh\n(một hay\nnhiều)", 'grey'), ("Trạm cổng\n100.64.0.1\n(CGNAT)", 'blue'), ("PoP,\nIPv4 công\ncộng", 'blue'), ("Internet", 'purple')]
ids = [p.box(13 + k * 163, 70, 140, 130, t, r, 17) for k, (t, r) in enumerate(nodes)]
for u, v in zip(ids, ids[1:]): p.arrow(u, v, exit=(1, 0.5), entry=(0, 0.5))
p.box(13 + 3 * 163 - 6, 230, 152, 80, "không hiện ở\ntầng IP", 'grey', 16)
p.box(13 + 4 * 163 - 6, 230, 314, 80, "thấy được từ phía người dùng, theo S05", 'blue', 16)
p.box(20, 335, 1120, 130, "Theo S05 (bản tiền in): nhìn từ người dùng, trạm cổng ở địa chỉ 100.64.0.1, đó cũng là điểm NAT cấp nhà mạng (CGNAT) rồi đổi sang địa chỉ IPv4 công cộng gắn với PoP; vệ tinh không hiện ra ở tầng IP nên traceroute không cho thấy trực tiếp chặng vệ tinh [S05, tr. 2, 3]. Ba ô trắng bên trái: bộ nguồn không nói chúng có hiện ở tầng IP hay không.", 'orange', 16, False, 'rounded', 'left')
save(p, "d04-goi-tin-tang-ip")

# D05 sổ thu chi đường truyền
p = page("Sổ thu chi đường truyền")
items = [("Công suất phát\n(+)", 'green'), ("Độ lợi ăng-ten\nphát (+)", 'green'), ("Suy hao không gian\ntự do (−)", 'red'), ("Suy hao khí quyển,\nmưa (−)", 'red'), ("Độ lợi ăng-ten\nthu (+)", 'green'), ("Còn lại phải lớn\nhơn nhiễu", 'purple')]
ids = [p.box(10 + k * 190, 60, 170, 120, t, r, 17) for k, (t, r) in enumerate(items)]
for u, v in zip(ids, ids[1:]): p.arrow(u, v, exit=(1, 0.5), entry=(0, 0.5))
fs1, fs2 = P.fspl_db(12, 550), P.fspl_db(12, 35786)
p.box(10, 220, 560, 120, f"Suy hao tự do ở 12 GHz, vệ tinh ngay trên đầu:\n{fm(fs1, 1)} dB ở 550 km\n{fm(fs2, 1)} dB ở 35.786 km (chênh {fm(fs2 - fs1, 1)} dB)", 'yellow', 17)
p.box(590, 220, 550, 120, f"Suy hao riêng do mưa ở 12 GHz, phân cực ngang:\n{fm(P.rain_db_per_km(12, 5), 3)} dB/km khi mưa 5 mm/h\n{fm(P.rain_db_per_km(12, 50), 2)} dB/km khi mưa 50 mm/h", 'yellow', 17)
p.box(10, 365, 1130, 105, "Mất ở một khoản thì phải bù ở khoản khác: tăng công suất, dùng ăng-ten lợi hơn, hoặc gửi chậm lại bằng kiểu điều chế chắc hơn. Phiếu thông số thiết bị người dùng không nêu độ lợi và công suất phát nên chưa dựng được sổ thu chi thật của Starlink [S16].", 'orange', 16)
save(p, "d05-so-thu-chi")

# D06 bản đồ chuỗi suy luận
p = page("Chuỗi suy luận từ gốc", legend=False)
M = [("01", "Bài toán\ngốc", 'blue'), ("02", "Quỹ đạo", 'yellow'), ("03", "Chòm sao,\nvùng phủ", 'yellow'), ("04", "Sóng và\nsuy hao", 'green'), ("05", "Mảng pha,\nđa truy nhập", 'green'), ("06", "Doppler,\nchuyển vệ tinh", 'green'), ("07", "Gói tin,\nlaser", 'purple'),
     ("08", "Năng\nlượng", 'yellow'), ("09", "Vận hành,\ntuổi thọ", 'yellow'), ("10", "Thiết bị\nmặt đất", 'orange'), ("11", "Chất lượng,\nhạn chế", 'red'), ("12", "NTN, 5G,\nlịch sử", 'grey'), ("13", "Ôn tập\ntừ gốc", 'grey')]
ids = []
for k, (n, t, r) in enumerate(M):
    row, col = (0, k) if k < 7 else (1, k - 7); x = 12 + col * 164 + (0 if row == 0 else 82)
    ids.append(p.box(x, 40 + row * 190, 144, 120, f"{n}\n{t}", r, 17))
for k in range(len(ids) - 1):
    if k == 6: p.arrow(ids[6], ids[7], exit=(0.5, 1), entry=(0.5, 0), pts=[(12 + 6 * 164 + 72, 200), (12 + 82 + 72, 200)])
    else: p.arrow(ids[k], ids[k + 1], exit=(1, 0.5), entry=(0, 0.5))
for k, (t, r) in enumerate([("vệ tinh, thông số, triển khai", 'yellow'), ("vệ tinh với mặt đất", 'green'), ("giữa các vệ tinh", 'purple'), ("thiết bị mặt đất", 'orange'), ("chất lượng, hạn chế", 'red'), ("nền, mở rộng", 'grey')]):
    p.box(12 + k * 188, 420, 176, 66, t, r, 14, False, 'rounded')
p.text(12, 385, 1136, 30, "Màu theo năm ý của đề (màu xanh dương: bài toán gốc)", 13, align='left')
save(p, "d06-chuoi-suy-luan")

# D07 chu kỳ năng lượng
dm, T = P.dark_minutes(485), P.period_min(485)
p = page("Chu kỳ năng lượng")
sun = p.box(20, 40, 200, 100, f"Mặt Trời\n{fm(P.SOLAR_FLUX, 3)} kW/m²", 'yellow', 17)
pan = p.box(300, 40, 260, 100, "Hai tấm pin\nđang được chiếu sáng", 'blue', 17)
load = p.box(690, 40, 440, 100, "Tải điện: ăng-ten vô tuyến, laser,\ntính toán, giữ tư thế, động cơ", 'green', 17)
bat = p.box(300, 215, 260, 100, "Ắc quy\nsạc khi sáng", 'blue', 17)
dark = p.box(20, 215, 220, 100, "Trong bóng tối\nkhông có điện\nmặt trời", 'red', 17)
p.arrow(sun, pan, exit=(1, 0.5), entry=(0, 0.5)); p.arrow(pan, load, "cấp điện", exit=(1, 0.5), entry=(0, 0.5), size=14)
p.arrow(pan, bat, "sạc", exit=(0.5, 1), entry=(0.5, 0), size=14)
p.arrow(bat, load, "xả khi tối", dashed=True, exit=(1, 0.5), entry=(0.5, 1), pts=[(910, 265)], size=14)
p.arrow(dark, bat, "chỉ còn ắc quy", exit=(1, 0.5), entry=(0, 0.5), size=14)
p.box(20, 345, 1120, 60, f"Ở 485 km, β = 0: tối nhất {fm(dm, 1)} phút trong mỗi vòng {fm(T, 2)} phút (tự tính, bóng trụ)", 'orange', 17)
p.box(20, 420, 1120, 62, "Công suất pin V2 Mini khoảng 28 kW là ước tính của bên khác, không phải số SpaceX [S29, tr. 12]", 'orange', 16)
save(p, "d07-chu-ky-nang-luong")

# ---- xuất ----
for n in FILES:
    src = OUT / f"{n}.drawio"
    subprocess.run(["python3", "-c", f"import xml.etree.ElementTree as ET; ET.parse('{src}')"], check=True)
    subprocess.run(["drawio", "--export", "--format", "svg", "--scale", "1", "--output", str(OUT / f"{n}.svg"), str(src)], capture_output=True)
    c = (OUT / f"{n}.svg").read_text(encoding="utf-8")
    c = re.sub(r'color-scheme:\s*light dark\s*;?', 'color-scheme: light;', c); c = re.sub(r'light-dark\(([^,]+),\s*[^)]+\)', r'\1', c)
    (OUT / f"{n}.svg").write_text(c, encoding="utf-8")
    subprocess.run(["drawio", "--export", "--format", "png", "--scale", "2", "--output", str(OUT / f"{n}.png"), str(src)], capture_output=True)
    print(f"{n}: png {(OUT / f'{n}.png').stat().st_size // 1024} KB, light-dark còn {c.count('light-dark')}")
