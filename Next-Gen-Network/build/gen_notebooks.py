# -*- coding: utf-8 -*-
"""Sinh và CHẠY sáu notebook kiểm chứng số liệu (mỗi module có tính toán). Mỗi notebook: mục tiêu, công thức, mã chạy được,
kết quả có assert đối chiếu số in trong nguồn, và cách đọc kết quả. Chạy: python3 gen_notebooks.py"""
import pathlib, sys
import nbformat as nbf
from nbconvert.preprocessors import ExecutePreprocessor
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE.parent / "data" / "notebooks"; OUT.mkdir(parents=True, exist_ok=True)
MD = nbf.v4.new_markdown_cell; CODE = nbf.v4.new_code_cell
BOOT = "import sys, math\nsys.path.insert(0, '../../build')\nimport phys as P\nfm = P.fmt\nprint('R =', P.R, 'km; mu =', P.MU, 'km^3/s^2; c =', P.C, 'km/s')"
NB = {}

NB["02_quy_dao.ipynb"] = ("Module 02: Quỹ đạo và chuyển động", [
 MD("# Module 02: Quỹ đạo và chuyển động\n\n**Mục tiêu.** Tính tốc độ, chu kỳ, thời gian nhìn thấy và cận dưới độ trễ từ các công thức ở trang module, rồi đối chiếu với số in trong nguồn.\n\n**Giả định.** Quỹ đạo tròn, Trái Đất cầu bán kính 6.378,137 km, bỏ qua Trái Đất tự quay và nhiễu loạn J2.\n\n**Công thức.** $v=\\sqrt{\\mu/r}$, $T=2\\pi\\sqrt{r^3/\\mu}$, $t=(\\lambda/\\pi)T$ với $\\lambda=\\arccos\\frac{R\\cos e}{R+h}-e$, $\\mathrm{RTT}\\ge 4h/c$."),
 CODE(BOOT),
 MD("## 1. Tốc độ và chu kỳ theo độ cao"),
 CODE("print(f\"{'h (km)':>8} {'v (km/s)':>10} {'T (phút)':>10} {'vòng/ngày':>10}\")\nfor h in (340, 485, 550, 1150, 35786):\n    print(f\"{h:>8} {P.v_circ(h):>10.3f} {P.period_min(h):>10.2f} {P.orbits_per_day(h):>10.2f}\")\nassert abs(P.v_circ(485) - 7.621) < 5e-4 and abs(P.period_min(485) - 94.31) < 5e-3\nassert abs(P.period_min(35786) / 60 - 23.93) < 5e-3   # địa tĩnh: một vòng gần đúng một ngày thiên văn\nprint('Đạt: khớp các số ở trang module.')"),
 MD("**Cách đọc.** Bay càng cao tốc độ càng giảm và một vòng càng dài. Ở 35.786 km một vòng gần 24 giờ: đó là lý do quỹ đạo địa tĩnh chỉ ở một độ cao."),
 MD("## 2. Thời gian nhìn thấy khi qua đỉnh đầu"),
 CODE("for e in (30, 25, 20):\n    print(f'485 km, e = {e}°: lambda = {math.degrees(P.lam(485, e)):.2f}°, t = {P.visible_s(485, e):.0f} s')\nassert round(P.visible_s(485, 30)) == 201 and round(P.visible_s(485, 25)) == 240 and round(P.visible_s(485, 20)) == 288\nprint('Đạt: 201, 240, 288 giây như trên slide.')"),
 MD("**Cách đọc.** Hạ góc ngẩng tối thiểu thì chỏm phủ rộng hơn và vệ tinh ở trong tầm lâu hơn. Đây là lượt qua đúng đỉnh đầu, lượt lệch thì ngắn hơn."),
 MD("## 3. Cận dưới độ trễ khứ hồi 4h/c và đối chiếu 3GPP"),
 CODE("print('550 km  :', round(P.rtt_lb_ms(550), 2), 'ms')\nprint('35786 km:', round(P.rtt_lb_ms(35786), 1), 'ms')\nassert abs(P.rtt_lb_ms(550) - 7.34) < 5e-3 and abs(P.rtt_lb_ms(35786) - 477.5) < 5e-2\n# 3GPP TR 38.811 bảng 5.3.2.1-1: RTT địa tĩnh kiểu chuyển tiếp 544,751 ms (góc 10° và 5°, c = 3e5 km/s)\nd_ue, d_gw = P.slant_range(35786, 10), P.slant_range(35786, 5)\nprint('cự ly xiên 10°/5°:', round(d_ue, 1), round(d_gw, 1), 'km')\nrtt3gpp = 2 * (d_ue + d_gw) / 3e5 * 1000\nprint('RTT theo hình học xiên (c = 3e5):', round(rtt3gpp, 1), 'ms; bảng 3GPP: 544,751 ms')\nassert abs(rtt3gpp - 544.751) < 0.5"),
 MD("**Cách đọc.** 4h/c là cận dưới vì vệ tinh ngay trên đầu và bỏ mọi xử lý. Số của 3GPP lớn hơn do đường chéo (góc ngẩng 10° và 5°) dài hơn. Cả hai đều chưa phải độ trễ đo được."),
])

NB["03_chom_sao.ipynb"] = ("Module 03: Chòm sao và vùng phủ", [
 MD("# Module 03: Chòm sao và vùng phủ\n\n**Mục tiêu.** Tính cận dưới số vệ tinh để chỏm phủ ghép khít Trái Đất, và kiểm bán kính vùng phủ với hồ sơ SpaceX.\n\n**Công thức.** $N\\ge \\frac{2}{1-\\cos\\lambda}$; bán kính vùng phủ $R\\lambda$."),
 CODE(BOOT),
 MD("## 1. Cận dưới số vệ tinh theo độ cao và góc ngẩng"),
 CODE("print(f\"{'h':>6}\" + ''.join(f'  e={e}°' .rjust(10) for e in (20, 25, 30)))\nfor h in (340, 485, 550, 1150):\n    print(f'{h:>6}' + ''.join(f'{P.n_min(h, e):>10.0f}' for e in (20, 25, 30)))\nassert round(P.n_min(550, 25)) == 184 and round(P.n_min(485, 25)) == 226 and round(P.n_min(340, 25)) == 414"),
 MD("**Cách đọc.** Thấp hơn và đòi góc ngẩng lớn hơn thì cần nhiều vệ tinh hơn. Đây là **cận dưới**: các chỏm tròn không ghép khít trên mặt cầu, nên số thật lớn hơn."),
 MD("## 2. Kiểm bán kính vùng phủ với hồ sơ SpaceX"),
 CODE("r = P.cap_radius(485, 25)\nprint('bán kính vùng phủ 485 km, 25° =', round(r, 1), 'km; phụ lục kỹ thuật MOD của S17 ghi 848,3 km')\nassert abs(r - 848.3) < 0.1"),
 MD("**Cách đọc.** Công thức hình học của nhóm và số SpaceX nêu trong hồ sơ trùng đến hàng thập phân: một phép kiểm độc lập cho công thức."),
 MD("## 3. Chỉ số nhạy: nếu phủ chồng lấn thì sao"),
 CODE("# Giả định dạy học: mỗi điểm trên Trái Đất được k vệ tinh phủ cùng lúc thì số vệ tinh tối thiểu nhân k\nfor k in (1, 2, 3):\n    print(f'phủ chồng {k} lớp: >= {k * P.n_min(550, 25):.0f} vệ tinh (550 km, 25°)')"),
 MD("**Cách đọc.** Dung lượng và dự phòng đòi phủ chồng nhiều lớp, nên số vệ tinh thật vượt xa cận dưới. Không có công thức dung lượng chính xác trong bộ nguồn, nên đây chỉ là minh họa bậc độ lớn."),
])

NB["04_song_suy_hao.ipynb"] = ("Module 04: Sóng, tần số và suy hao", [
 MD("# Module 04: Sóng, tần số và suy hao\n\n**Mục tiêu.** Tính suy hao không gian tự do (ITU-R P.525, dạng 6) và suy hao riêng do mưa (ITU-R P.838-3), và kiểm cài đặt mưa với Bảng 5 của khuyến nghị.\n\n**Công thức.** $L=32{,}4+20\\log f_{MHz}+20\\log d_{km}$; $\\gamma=kR^{\\alpha}$."),
 CODE(BOOT),
 MD("## 1. Suy hao không gian tự do"),
 CODE("for h in (340, 550, 35786):\n    print(f'12 GHz, {h:>6} km: {P.fspl_db(12, h):7.2f} dB')\nprint('chênh LEO-GEO:', round(P.fspl_db(12, 35786) - P.fspl_db(12, 550), 1), 'dB')\nprint('cự ly gấp đôi thêm', round(20 * math.log10(2), 2), 'dB')\nprint('dạng chính xác (5) lệch dạng (6):', round(P.fspl_exact_db(12, 550) - P.fspl_db(12, 550), 4), 'dB (hằng số 32,4 làm tròn)')\nassert abs(P.fspl_db(12, 550) - 168.8) < 0.05 and abs(P.fspl_db(12, 35786) - 205.1) < 0.05"),
 MD("**Cách đọc.** Địa tĩnh mất thêm khoảng 36 dB, tức công suất thu yếu hơn khoảng bốn nghìn lần. Độ lệch giữa dạng (5) và (6) chỉ do hằng số 32,4 là số làm tròn."),
 MD("## 2. Hệ số mưa: kiểm với Bảng 5 của ITU-R P.838-3\n\nBảng 5 của khuyến nghị ghi $k_H, \\alpha_H, k_V, \\alpha_V$ tại các tần số. Hàm trong `phys.py` tính từ Bảng 1 đến 4 rồi đối chiếu."),
 CODE("table5 = {12: (0.02386, 1.1825, 0.02455, 1.1216), 20: (0.09164, 1.0568, 0.09611, 0.9847)}\nfor f, (kh, ah, kv, av) in table5.items():\n    k1, a1 = P.rain_kalpha(f, 'H'); k2, a2 = P.rain_kalpha(f, 'V')\n    print(f'{f} GHz  kH {k1:.5f} (bảng {kh})  aH {a1:.4f} ({ah})  kV {k2:.5f} ({kv})  aV {a2:.4f} ({av})')\n    assert abs(k1 - kh) < 6e-6 and abs(a1 - ah) < 6e-5 and abs(k2 - kv) < 6e-6 and abs(a2 - av) < 6e-5\nprint('Đạt: trùng Bảng 5 đến chữ số công bố.')"),
 MD("## 3. Suy hao do mưa"),
 CODE("for R in (5, 25, 50, 100):\n    print(f'R = {R:>3} mm/h:  12 GHz {P.rain_db_per_km(12, R):6.3f} dB/km   20 GHz {P.rain_db_per_km(20, R):6.3f} dB/km')\nprint('50 mm/h, 3 km trong mưa:', round(P.rain_db_per_km(12, 50) * 3, 1), 'dB (12 GHz),', round(P.rain_db_per_km(20, 50) * 3, 1), 'dB (20 GHz)')"),
 MD("**Cách đọc.** Tần số cao hơn mất nhiều hơn khi mưa. Đây là mô hình chung của ITU, **không phải số đo trên Starlink**; số đo thật nằm ở module 11."),
])

NB["06_doppler.ipynb"] = ("Module 06: Doppler", [
 MD("# Module 06: Doppler\n\n**Mục tiêu.** Tính dịch tần do vệ tinh bay, so với khoảng cách sóng mang con và đối chiếu với bảng của 3GPP.\n\n**Công thức.** $f_d=\\frac{f_0}{c}\\,v\\,\\frac{R}{R+h}\\cos e$ (dạng đóng 3GPP TR 38.811, tr. 41 đến 42)."),
 CODE(BOOT),
 MD("## 1. Doppler ở 12 GHz, 550 km"),
 CODE("for e in (0, 25, 30):\n    print(f'e = {e:>2}°: {P.doppler_hz(12e9, 550, e) / 1e3:7.1f} kHz')\nd25 = P.doppler_hz(12e9, 550, 25) / 1e3\nassert abs(d25 - 253.3) < 0.1\nprint('so với khoảng cách sóng mang con 234,375 kHz:', round(d25 / 234.375, 3), 'lần;', round(d25 * 1e3 / 12e9 * 1e6, 1), 'phần triệu của tần số mang')"),
 MD("**Cách đọc.** Nhỏ so với tần số mang nhưng gần bằng một khoảng cách sóng mang con: với OFDM, điều quan trọng là so với khoảng cách giữa các sóng mang. 234,375 kHz do nhóm UT Austin suy ra từ tín hiệu thu, không phải SpaceX công bố."),
 MD("## 2. Hai cách tính độc lập: hình học và công thức đóng\n\nHàm `pass` của bản JavaScript dùng đạo hàm khoảng cách theo hình học; ở đây làm lại bằng Python rồi so với công thức đóng."),
 CODE("h, f0 = 550, 12e9\nrs = P.R + h; w = math.sqrt(P.MU / rs ** 3); th0 = math.acos(P.R / rs)\nbest = None\nfor i in range(0, 4001):\n    th = -th0 + 2 * th0 * i / 4000\n    rho = math.sqrt(P.R ** 2 + rs ** 2 - 2 * P.R * rs * math.cos(th))\n    rdot = P.R * rs * math.sin(th) * w / rho\n    el = math.degrees(math.asin((rs * math.cos(th) - P.R) / rho))\n    fd = -f0 * rdot / P.C                 # Hz (rdot km/s, c km/s), dương khi lại gần\n    if fd > 0 and (best is None or abs(el - 25) < abs(best[0] - 25)): best = (el, fd)\nel, fd = best\nclosed = P.doppler_hz(f0, h, el)\nprint(f'góc {el:.2f}°: hình học {fd:.1f} Hz, công thức đóng {closed:.1f} Hz, lệch {abs(fd - closed) / closed:.1e}')\nassert abs(fd - closed) / closed < 1e-3"),
 MD("**Cách đọc.** Hai cách tính độc lập cho cùng kết quả, nên công thức đóng của 3GPP đúng với giả định của nhóm."),
 MD("## 3. Đối chiếu với bảng của 3GPP (vệ tinh 600 km, 20 GHz)"),
 CODE("ours = P.doppler_hz(20e9, 600, 0) / 1e3\nprint('nhóm:', round(ours, 1), 'kHz; 3GPP: 480 kHz; chênh', round((480 - ours) / 480 * 100, 1), '%')\nassert 3 < (480 - ours) / 480 * 100 < 6"),
 MD("**Cách đọc.** Cùng cỡ độ lớn nhưng chưa khớp tuyệt đối (khoảng 4%). Nhóm chưa xác định nguyên nhân: 3GPP có thể dùng hình học và làm tròn tốc độ khác. Dùng làm đối chiếu về cỡ độ lớn, không dùng để khẳng định điều khác."),
])

NB["07_duong_di_laser.ipynb"] = ("Module 07: Đường đi, laser", [
 MD("# Module 07: Đường đi và laser\n\n**Mục tiêu.** Khảo sát mô hình đồ chơi so thời gian qua sợi quang và qua vệ tinh, tìm quãng đường hòa vốn, và thấy nó nhạy với giả định thế nào.\n\n**Mô hình.** $t_{quang}=1{,}47\\,s_f d/c$, $t_{vệ\\ tinh}=(s_s d+2h)/c$; hòa vốn $d^*=2h/(1{,}47 s_f-s_s)$. Hệ số 1,47 vì ánh sáng trong chân không nhanh hơn trong thủy tinh khoảng 47% (Handley, tr. 1)."),
 CODE(BOOT),
 MD("## 1. 3.000 km trong chân không và trong sợi quang"),
 CODE("t_vac = P.oneway_ms(3000); t_fib = t_vac * 1.47\nprint(f'chân không {t_vac:.2f} ms; sợi quang {t_fib:.2f} ms; chênh {t_fib - t_vac:.2f} ms')\nassert abs(t_vac - 10.01) < 0.01 and abs(t_fib - 14.71) < 0.01"),
 MD("## 2. Quãng đường hòa vốn d* theo giả định"),
 CODE("h = 550\nprint(f\"{'s_f':>5} {'s_s':>5} {'d* (km)':>10}\")\nfor sf, ss in ((1.0, 1.0), (1.3, 1.1), (1.0, 1.3), (1.5, 1.2), (1.0, 1.5)):\n    den = 1.47 * sf - ss\n    print(f'{sf:>5} {ss:>5} ' + (f'{2 * h / den:>10.0f}' if den > 0 else '  không có (cáp luôn nhanh hơn)'))\nassert round(2 * h / (1.47 - 1)) == 2340 and round(2 * h / (1.47 * 1.3 - 1.1)) == 1356"),
 MD("**Cách đọc.** Kết quả đổi từ khoảng một nghìn tới hơn sáu nghìn km chỉ nhờ đổi hệ số ngoằn ngoèo. Vì vậy không có con số “vệ tinh nhanh hơn từ X km” nếu không nêu giả định. Handley nêu khoảng 3.000 km từ mô phỏng của ông; đo thật ở Vancouver 2022 cho trễ cao hơn cáp 10%."),
 MD("## 3. Địa tĩnh: cận dưới truyền sóng"),
 CODE("print('RTT địa tĩnh 4h/c:', round(P.rtt_lb_ms(35786), 1), 'ms; RTT LEO 550 km:', round(P.rtt_lb_ms(550), 2), 'ms')"),
])

NB["08_nang_luong.ipynb"] = ("Module 08: Năng lượng", [
 MD("# Module 08: Năng lượng\n\n**Mục tiêu.** Ước tính công suất pin, tính phần vòng trong bóng tối theo độ cao và góc β, số chu kỳ sạc xả và điện ắc quy, rồi đối chiếu đồ thị của NASA.\n\n**Nguồn công thức.** Bóng tối: bài giảng NASA (S33, tr. 137 đến 139). Công suất pin: giả định của nhóm Google (S29, tr. 12), **không phải số của SpaceX**."),
 CODE(BOOT),
 MD("## 1. Công suất pin V2 Mini (ước tính của bên ngoài)"),
 CODE("A = 2 * 4.1 * 12.8\nprint('diện tích hai tấm =', round(A, 2), 'm²')\nprint('công suất =', round(P.solar_kw(A, 0.22, 0.9), 2), 'kW  (1,361 kW/m², hiệu suất 22%, hệ số lấp 90%)')\nassert abs(P.solar_kw(A, 0.22, 0.9) - 28.28) < 0.01"),
 MD("**Cách đọc.** Khoảng 28 kW là ước tính khi tấm pin được chiếu sáng theo giả định, không phải điện tiêu thụ, không phải công suất phát vô tuyến và không áp cho V3."),
 MD("## 2. Bóng tối theo góc β, độ cao 485 km"),
 CODE("T = P.period_min(485)\nprint(f'một vòng {T:.2f} phút; beta* = {P.beta_crit_deg(485):.1f}°')\nfor b in (0, 30, 60, 68, 70):\n    print(f'beta = {b:>2}°: tối {P.dark_fraction(485, b) * 100:5.2f}%  = {P.dark_minutes(485, b):5.1f} phút')\nassert abs(P.dark_minutes(485) - 35.8) < 0.05 and abs(P.dark_fraction(485, 60) * 100 - 23.55) < 0.01"),
 MD("## 3. Kiểm với đồ thị của NASA\n\nĐồ thị NASA (S33, tr. 139) vẽ quỹ đạo tròn 408 km; ở β = 0 phần tối đọc được khoảng 0,39."),
 CODE("print('408 km, beta = 0:', round(P.dark_fraction(408), 3))\nassert abs(P.dark_fraction(408) - 0.389) < 0.001"),
 MD("**Cách đọc.** Công thức khớp đồ thị NASA đã in, nên cài đặt đúng."),
 MD("## 4. Ắc quy và số chu kỳ"),
 CODE("per_kw = P.battery_kwh_per_kw(485)\nprint('điện ắc quy cấp cho 1 kW tải:', round(per_kw, 3), 'kWh')\nprint('dung lượng nếu chỉ xả 20% (giả định dạy học):', round(per_kw / 0.2, 2), 'kWh')\ncycles = P.orbits_per_day(485) * 365.25 * 5\nprint('số vòng trong 5 năm (cận trên chu kỳ sạc xả):', round(cycles))\nassert round(cycles) == 27886"),
 MD("**Cách đọc.** Xả nông thì ắc quy bền hơn nhưng phải to hơn nhiều. Nguồn của nhóm không cho biết loại, dung lượng hay độ xả sâu của ắc quy Starlink; mọi số ở đây là minh họa dạy học."),
])

ep = ExecutePreprocessor(timeout=180, kernel_name="python3")
for fn, (title, cells) in NB.items():
    nb = nbf.v4.new_notebook(); nb.cells = cells; nb.metadata["title"] = title; nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    ep.preprocess(nb, {"metadata": {"path": str(OUT)}})
    nbf.write(nb, str(OUT / fn)); print("đã chạy", fn, f"({len(cells)} ô)")
