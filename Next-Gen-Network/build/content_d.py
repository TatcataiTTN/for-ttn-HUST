# -*- coding: utf-8 -*-
"""Module 14-17: phần bộ slide bản nộp 43 trang có mà 13 module đầu chưa dạy
(lịch sử và so sánh chòm sao, giao thức, Việt Nam, độ sẵn sàng và ngân sách đường truyền).
Mọi số tự tính đi qua phys.py (fm); mọi phát biểu lấy từ sổ cái E10-E17 hoặc câu trích trong verify_claims.py."""
import math
import phys as P
import deck_lib as D
import site_lib as S
n = S.fm
def Q(kind, q, ok, wrongs, ex): return (kind, q, ok, wrongs, ex)
MODS = []

# ===================================================== M14
SYS = [("Starlink", 485, "450 đến 490, mục tiêu [S20]", "Gen2 được cấp 15.000 [S12, tr. 15]", "Ku [S02, tr. 1]"),
       ("Amazon Leo (Kuiper)", 630, "590, 610, 630 [S72, tr. 2]", "3.236, FCC 2020 [S72, tr. 2]", "Ka [S72, tr. 1]"),
       ("Iridium", 780, "780 [S44]", "mỗi vệ tinh nối 4 vệ tinh khác [S44]", "L [S44]"),
       ("OneWeb", 1200, "1.200 [S71, tr. 2]", "720, FCC 2017 [S71, tr. 1]", "Ku [S71, tr. 2]")]
rtt = {s[0]: P.rtt_lb_ms(s[1]) for s in SYS}; cap = {s[0]: P.cap_radius(s[1], 25) for s in SYS}; nm = {s[0]: P.n_min(s[1], 25) for s in SYS}
vis485 = P.visible_s(485, 25)
share_wrong = 11181 / 15000 * 100
MODS.append(dict(
 id="14", slug="14-lich-su-so-sanh-chom-sao", title="Lịch sử ý tưởng, các luồng phát triển và so sánh chòm sao", short="Lịch sử, so sánh",
 blurb="Bốn dòng ý tưởng dẫn tới Starlink, năm luồng phát triển tới lệnh FCC 25/11/2026, so Starlink với Amazon Leo, Iridium, OneWeb bằng hai công thức, và ba nghĩa của “số vệ tinh”.",
 items="Ý 1: mô hình triển khai; bối cảnh (slide 3 đến 8)", minutes=50, prereq=["02", "03", "12"],
 objectives=["Kể bốn dòng ý tưởng (địa tĩnh, quỹ đạo thấp một lớp, mảng pha và laser, Internet quỹ đạo thấp nhiều lớp) với mốc có nguồn, và nói rõ mạch nối là do nhóm sắp xếp.",
             "Đọc đúng lệnh FCC ngày 25/11/2026: cấp một phần, hoãn một phần, có điều kiện; được cấp những gì.",
             "Tự tính trễ tối thiểu 4h/c và bán kính phủ ở góc ngẩng 25° cho bốn chòm sao, rồi giải thích đổi chác giữa độ cao và số vệ tinh.",
             "Phân biệt ba nghĩa của “số vệ tinh” (được cấp, mục tiêu, đang hoạt động) và đọc bảng bốn nhóm quỹ đạo theo độ nghiêng."],
 plain="Starlink không xuất hiện từ hư không. Năm 1945 Clarke đề xuất vệ tinh địa tĩnh: đứng yên trên trời nhưng rất xa. Telstar năm 1962 bay thấp nên mỗi lượt chỉ phát được khoảng 18 phút. Iridium cuối thập niên 1990 dùng nhiều vệ tinh thấp nối nhau để luôn có một chiếc trên đầu. Starlink đẩy ý đó lên hàng nghìn vệ tinh, ăng-ten mảng pha và laser giữa vệ tinh. Đổi chác cốt lõi chỉ cần hai công thức: bay càng thấp thì trễ càng nhỏ nhưng mỗi vệ tinh phủ càng hẹp, nên càng cần nhiều vệ tinh. Còn “Starlink có bao nhiêu vệ tinh” có ít nhất ba câu trả lời đúng, tùy hỏi số được cấp phép, số mục tiêu hay số đang hoạt động.",
 formulas=[S.formula("Trễ khứ hồi tối thiểu qua một vệ tinh ngay trên đầu", r"\mathrm{RTT}_{\min}=\frac{4h}{c}", [("4h", "người dùng lên vệ tinh, xuống trạm cổng, rồi chiều về: bốn đoạn dài h"), ("c", "tốc độ ánh sáng, 299.792,458 km/s")]),
           S.formula("Bán kính vùng phủ trên mặt đất ở góc ngẩng tối thiểu e", r"r=R\,\lambda,\qquad \lambda=\arccos\!\Big(\frac{R\cos e}{R+h}\Big)-e", [("R", "bán kính Trái Đất, 6.378,137 km [S42]"), ("λ", "góc ở tâm Trái Đất, tính bằng radian"), ("e", "góc ngẩng tối thiểu; bảng so sánh dùng chung 25° cho cả bốn hệ")])],
 slides=[
  D.cover("Lịch sử ý tưởng, các luồng phát triển và so sánh chòm sao", "Starlink đứng ở đâu trong lịch sử truyền thông vệ tinh.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 14"),
  D.slide("Bốn dòng ý tưởng", D.tbl(["Mốc", "Ý tưởng", "Nguồn"], [
      ["1945", "Clarke đề xuất vệ tinh địa tĩnh", "[S43]"],
      ["10/7/1962", "Telstar 1: truyền hình châu Âu sang Bắc Mỹ; mỗi lượt khoảng 18 phút", "[S43]"],
      ["1997; 1998", "Iridium: vệ tinh đầu; vận hành đầy đủ; 780 km, mỗi vệ tinh nối 4 vệ tinh", "[S44]"],
      ["2018", "Hồ sơ FCC của SpaceX: 4.425 vệ tinh, 1.600 đầu tiên ở 1.150 km; mảng pha và laser", "[S03, tr. 1, 2]"],
      ["2022; 9/1/2026", "FCC cấp Gen2 tối đa 7.500, rồi tổng 15.000", "[S12, tr. 3, 15]"]], "compact")
      + D.callout("warn", "Mạch nối do nhóm dựng", "Không nguồn nào nói SpaceX kế thừa Telstar hay Iridium; nguồn chỉ cho các mốc.")),
  D.slide("Bay thấp: vệ tinh chỉ ở trên đầu vài phút", D.kv([("Telstar, 1962", "mỗi lượt phát được khoảng 18 phút [S43]"),
      ("Ăng-ten thu Andover", "cao bảy tầng, nặng 340 tấn; nay ăng-ten truyền hình vệ tinh cỡ cái ô [S43]"),
      ("Starlink, 485 km", f"từ góc ngẩng 25°, một lượt qua đỉnh đầu tối đa khoảng {n(vis485, 0)} giây (tự tính, module 02)"),
      ("Hệ quả", "muốn liên lạc liên tục thì vệ tinh khác phải vào thế chỗ: cần cả một chòm sao")])
      + D.callout("good", "Kết luận", "Bay thấp đổi trễ nhỏ lấy thời gian ở trên đầu ngắn; vì thế Starlink phải là một chòm sao lớn, không thể là vài vệ tinh.")),
  D.slide("Năm luồng phát triển", D.tbl(["Luồng", "Mốc có nguồn"], [
      ["Chòm sao", "Gen2: 7.500 năm 2022, tổng 15.000 từ 9/1/2026 [S12, tr. 3, 15]"],
      ["Laser giữa vệ tinh", "hơn 23.000 laser trong chòm sao, theo hồ sơ SEC [S28]"],
      ["Tính toán trên quỹ đạo", "SEC: sớm nhất 2028 [S28]; FCC cấp có điều kiện ngày 25/11/2026 [S61, tr. 2]"],
      ["Tần số, dung lượng", "trạm cổng ở Anh thêm băng E [S14, tr. 1]; V3 thiết kế 1 Tbit/s đường xuống [S26]"],
      ["Dịch vụ", "10,3 triệu thuê bao ngày 31/3/2026, số công ty tự báo [S28]"]], "mid")),
  D.slide("Lệnh FCC ngày 25/11/2026", D.kv([("Hồ sơ", "SpaceX nộp 30/1/2026 xin tối đa một triệu vệ tinh, 500 đến 2.000 km; FCC nhận ngày 4/2/2026 [S60, tr. 1]"),
      ("Kết quả", "cấp một phần, hoãn một phần, kèm điều kiện [S61, tr. 2]"),
      ("Phần được cấp", "liên lạc vô tuyến dự phòng và khẩn cấp (TT&amp;C); lớp dày 50 km, 500 đến 1.002 km [S61, tr. 2]"),
      ("Liên lạc chính", "liên kết quang với chòm Starlink [S61, tr. 8]"),
      ("Hạn", "vệ tinh đầu chậm nhất 25/11/2033, hoàn tất chậm nhất 25/11/2040; giấy phép 15 năm [S61, tr. 5]")])
      + D.callout("warn", "Đừng nói quá", "Không nói “FCC cho phóng một triệu vệ tinh trung tâm dữ liệu”: phần được cấp hẹp, nhiều phần bị hoãn.")),
  D.slide("So sánh bốn chòm sao", D.tbl(["Chòm sao", "Độ cao (km)", "Số vệ tinh", "Băng", "4h/c (ms)", "Bán kính phủ (km)"],
      [[s[0], s[2], s[3], s[4], n(rtt[s[0]], 2), n(cap[s[0]], 0)] for s in SYS], "compact")
      + D.callout("info", "Nhóm tự tính", "Hai cột cuối tính với Starlink 485 km, Amazon Leo 630 km, Iridium 780 km, OneWeb 1.200 km, góc ngẩng 25° cho cả bốn hệ. Số vệ tinh là số xin hoặc được cấp, không phải số đang bay.")),
  D.slide("Đổi chác giữa độ cao và số vệ tinh", D.fig("chart-nmin.png", 1000, "Cận dưới số vệ tinh để các chỏm phủ ghép khít Trái Đất, N ≥ 2/(1 − cos λ) (tự tính, module 03)")
      + D.tbl(["", "Starlink 485", "Amazon Leo 630", "Iridium 780", "OneWeb 1.200"], [["Cận dưới N ở 25°"] + [n(nm[s[0]], 0) for s in SYS]], "compact")),
  D.slide("Ba nghĩa của “số vệ tinh”", D.kv([("15.000", "được cấp phép: trần Gen2 sau quyết định FCC ngày 9/1/2026 [S12, tr. 15]"),
      ("450 đến 490 km", "mục tiêu của SpaceX cho vệ tinh băng rộng V1, V2 vào cuối 2026 [S20]"),
      ("11.181", "đang hoạt động theo McDowell ngày 26/11/2026, gồm cả Gen1 [S15, tr. 4]"),
      ("11.156", "cùng thống kê, ngày 8/12/2026 [S59]")])
      + D.callout("warn", "Không chia cho nhau", "11.181 gồm cả Gen1, còn 15.000 là trần riêng của Gen2: chia hai số này không ra “tỉ lệ đã triển khai”.")),
  D.slide("Bốn nhóm quỹ đạo theo độ nghiêng", D.tbl(["Độ nghiêng", "Số vệ tinh, TLE 17/8/2026", "Độ cao mục tiêu (km)", "Trung vị từ TLE (km)"], [
      ["43°", "3.623", "485", "483,1"], ["53°", "5.049", "463", "462,7"], ["70°", "710", "472,5", "572,0"], ["97 đến 98°", "1.370", "462,5", "465,6"]], "xl")
      + '<p style="font-size:22px">Độ cao mục tiêu của SpaceX [S20]. Số vệ tinh và trung vị là nhóm tự tính từ TLE [S21]; trung vị tách riêng vệ tinh nối thẳng điện thoại. Toàn chòm: 9,3% dưới 450 km, 57,4% dưới 480 km, 88,3% dưới 500 km.</p>'),
  D.endcard("Tự kiểm tra", D.ul(["Telstar mỗi lượt phát bao lâu, và điều đó dẫn tới ý tưởng gì?", "FCC đã cấp gì cho chòm một triệu vệ tinh?", "Vì sao OneWeb cần ít vệ tinh hơn Starlink?", "Có được chia 11.181 cho 15.000 không?"])),
 ],
 examples=[
  S.example(1, "Trễ tối thiểu và bán kính phủ của Starlink và OneWeb", "Starlink ở 485 km, OneWeb ở 1.200 km. Tính trễ khứ hồi tối thiểu 4h/c và bán kính phủ ở góc ngẩng 25°.", [
      ("Trễ Starlink.", f"4 × 485 / 299.792,458 × 1000 = {n(rtt['Starlink'], 2)} ms"),
      ("Trễ OneWeb.", f"4 × 1.200 / 299.792,458 × 1000 = {n(rtt['OneWeb'], 2)} ms"),
      ("Góc ở tâm của Starlink.", f"λ = arccos(6.378,137 · cos25° / 6.863,137) − 25° = {n(math.degrees(P.lam(485, 25)), 2)}°"),
      ("Bán kính phủ.", f"Starlink {n(cap['Starlink'], 0)} km; OneWeb {n(cap['OneWeb'], 0)} km")],
      f"Starlink trễ tối thiểu <b>{n(rtt['Starlink'], 2)} ms</b>, phủ bán kính <b>{n(cap['Starlink'], 0)} km</b>; OneWeb <b>{n(rtt['OneWeb'], 2)} ms</b> và <b>{n(cap['OneWeb'], 0)} km</b>.", "Đây là cận dưới hình học (vệ tinh ngay trên đầu, bỏ xử lý và mạng mặt đất), không phải số đo. Độ cao lấy từ S20 và quyết định FCC 17-77 [S71, tr. 2]."),
  S.example(2, "Cần ít nhất bao nhiêu vệ tinh để phủ kín", "Dùng cận dưới N ≥ 2/(1 − cos λ) của module 03 ở góc ngẩng 25°. So Starlink (485 km) với OneWeb (1.200 km).", [
      ("Starlink: λ ở trên, rồi N.", f"N ≥ 2 / (1 − cos {n(math.degrees(P.lam(485, 25)), 2)}°) = {n(nm['Starlink'], 1)}"),
      ("OneWeb.", f"λ = {n(math.degrees(P.lam(1200, 25)), 2)}° → N ≥ {n(nm['OneWeb'], 1)}"),
      ("Tỉ số.", f"{n(nm['Starlink'], 1)} / {n(nm['OneWeb'], 1)} = {n(nm['Starlink'] / nm['OneWeb'], 2)} lần")],
      f"Starlink cần ít nhất khoảng <b>{n(nm['Starlink'], 0)}</b> vệ tinh, OneWeb <b>{n(nm['OneWeb'], 0)}</b>: bay thấp cần gấp khoảng <b>{n(nm['Starlink'] / nm['OneWeb'], 1)}</b> lần.", "Cận dưới này coi các chỏm phủ ghép khít, không tính chồng lấn, độ nghiêng quỹ đạo, dung lượng hay dự phòng; số thật lớn hơn nhiều. Nó chỉ cho thấy chiều của đổi chác."),
  S.example(3, "Đọc hạn trong lệnh FCC", "Lệnh DA 26-1273 đòi vệ tinh đầu tiên chậm nhất 25/11/2033, hoàn tất chòm sao chậm nhất 25/11/2040; giấy phép 15 năm tính từ khi vệ tinh đầu lên quỹ đạo [S61, tr. 5]. Nếu vệ tinh đầu lên đúng hạn chót thì giấy phép hết năm nào, và có bao nhiêu năm để hoàn tất?", [
      ("Giấy phép.", "2033 + 15 = 2048"),
      ("Từ vệ tinh đầu tới hạn hoàn tất.", "2040 − 2033 = 7 năm")],
      "giấy phép hết năm <b>2048</b>; có <b>7 năm</b> để hoàn tất kể từ hạn vệ tinh đầu.", "Phép cộng trừ là của nhóm. Lệnh chỉ cấp phần liên lạc dự phòng và khẩn cấp; nhiều phần khác bị hoãn [S61, tr. 2]."),
 ],
 widget="orbit", study=["16-lich-su-so-sanh.md"], figs=[], notebook=None,
 quiz=[
  Q("Đọc nguồn", "Theo NASA, mỗi lượt Telstar 1 (1962) phát được khoảng bao lâu?", "Khoảng 18 phút", ["Khoảng 18 giờ", "Cả ngày, vì đứng yên trên trời", "Khoảng 18 giây"], "Telstar bay thấp nên chỉ ở trong tầm một lúc [S43]; địa tĩnh mới đứng yên trên trời."),
  Q("Tính", "Trễ khứ hồi tối thiểu 4h/c của OneWeb ở 1.200 km là khoảng?", f"{n(rtt['OneWeb'], 2)} ms", [f"{n(rtt['OneWeb'] / 2, 2)} ms", f"{n(rtt['Starlink'], 2)} ms", f"{n(P.rtt_lb_ms(35786), 1)} ms"], f"4 × 1.200 / c = {n(rtt['OneWeb'], 2)} ms; Starlink ở 485 km là {n(rtt['Starlink'], 2)} ms."),
  Q("Khái niệm", "Vì sao Starlink cần nhiều vệ tinh hơn OneWeb?", "Bay thấp hơn nên mỗi vệ tinh phủ vùng hẹp hơn", ["Vì vệ tinh Starlink nhỏ hơn nên phát yếu", "Vì Starlink dùng băng L", "Vì OneWeb dùng laser giữa vệ tinh"], f"Ở 25°, bán kính phủ {n(cap['Starlink'], 0)} km so với {n(cap['OneWeb'], 0)} km; cận dưới số vệ tinh {n(nm['Starlink'], 0)} so với {n(nm['OneWeb'], 0)}."),
  Q("Đọc nguồn", "Lệnh FCC ngày 25/11/2026 về chòm một triệu vệ tinh có kết quả gì?", "Cấp một phần, hoãn một phần, kèm điều kiện", ["Cấp toàn bộ một triệu vệ tinh, không điều kiện", "Bác toàn bộ hồ sơ vì lo ngại rác vũ trụ", "Chỉ nhận hồ sơ xin ý kiến, chưa quyết định"], "[S61, tr. 2]: phần được cấp là liên lạc vô tuyến dự phòng và khẩn cấp (TT&amp;C), lớp 500 đến 1.002 km."),
  Q("Đọc nguồn", "Theo lệnh FCC, vệ tinh trung tâm dữ liệu liên lạc chính bằng gì?", "Liên kết quang với chòm Starlink", ["Băng Ku với thiết bị người dùng", "Băng L như Iridium", "Cáp quang dưới biển"], "[S61, tr. 8]; phần vô tuyến được cấp chỉ là dự phòng và khẩn cấp [S61, tr. 2]."),
  Q("Phân loại", f"Có được nói “Starlink đã triển khai {n(share_wrong, 1)}% Gen2” bằng phép chia 11.181 / 15.000 không?", "Không: 11.181 gồm cả Gen1, còn 15.000 là trần riêng Gen2", ["Có: hai số cùng nguồn", "Có, nếu làm tròn còn 75%", "Không: phải chia cho 4.425"], "Ba nghĩa của số vệ tinh khác phạm vi nên không chia cho nhau [S12, tr. 15; S15, tr. 4]."),
  Q("Đọc nguồn", "Nhóm quỹ đạo nào có trung vị độ cao từ TLE 17/8/2026 lệch xa mục tiêu nhất?", "Nhóm 70°: 572,0 km so với mục tiêu 472,5 km", ["Nhóm 43°: 483,1 so với 485 km", "Nhóm 53°: 462,7 so với 463 km", "Nhóm 97 đến 98°: 465,6 so với 462,5 km"], "Tự tính từ TLE [S21]; McDowell lưu ý độ cao thực không phải lúc nào cũng trùng độ cao được cấp. Nhóm không đoán lý do."),
  Q("Đọc nguồn", "Hồ sơ FCC năm 2018 mà Handley dựng mô phỏng nêu gì?", "4.425 vệ tinh; 1.600 đầu tiên ở 1.150 km", ["15.000 vệ tinh ở 480 km", "720 vệ tinh ở 1.200 km", "3.236 vệ tinh ở 630 km"], "[S03, tr. 1, 2]; 720 là OneWeb [S71, tr. 1], 3.236 là Amazon Leo [S72, tr. 2]."),
 ], terms=["shell", "do-nghieng", "fcc", "ttc"]))

# ===================================================== M15
cap_geo = P.tcp_cap_bps(65535, 560); cap_sl = P.tcp_cap_bps(65535, 50)
bdp_sl = P.bdp_bytes(178, 50); bdp_geo = P.bdp_bytes(178, 560)
SEG = 1460
seg_sl, seg_geo = bdp_sl / SEG, bdp_geo / SEG
rd_sl, rd_geo = math.ceil(math.log2(seg_sl)), math.ceil(math.log2(seg_geo))
MODS.append(dict(
 id="15", slug="15-giao-thuc-ve-tinh", title="Giao thức trên đường vệ tinh: từ tầng vật lý tới ứng dụng", short="Giao thức",
 blurb="Sáu đặc điểm của đường vệ tinh và yêu cầu đặt lên giao thức, năm tầng của Starlink so với GEO, trần thông lượng TCP, PEP và DTN, QUIC, MQTT, CoAP.",
 items="Ý 3: vấn đề khi vệ tinh chuyển động, nhìn từ giao thức (slide 21 đến 24)", minutes=60, prereq=["06", "07", "11"],
 objectives=["Nêu sáu đặc điểm của đường vệ tinh và yêu cầu mỗi đặc điểm đặt lên giao thức, kèm số và nguồn.",
             "Đặt Starlink vào năm tầng mạng, tách điều đo được, điều SpaceX nói và chỗ chưa có nguồn.",
             "Tính trần thông lượng TCP bằng cửa sổ chia RTT và tích trễ × băng thông; giải thích vì sao GEO cần PEP hoặc mở rộng cửa sổ.",
             "So sánh QUIC, MQTT, CoAP khi chạy qua vệ tinh và biết DTN dùng khi nào."],
 plain="Giao thức Internet được thiết kế cho cáp: trễ nhỏ, ít lỗi, đường đi ít đổi. Đường vệ tinh phá cả ba. Trễ dài làm TCP chậm “khởi động”, vì mỗi vòng tăng tốc phải chờ một RTT. TCP lại coi mọi gói mất là do nghẽn nên tự giảm tốc, kể cả khi gói mất vì mưa hay vì đổi vệ tinh. Với GEO, người ta đặt proxy (PEP) ở giữa để cắt TCP làm đôi. Với Starlink, các phép đo không thấy PEP: trễ LEO đủ ngắn để TCP chạy thẳng đầu cuối, dù vẫn chỉ đạt khoảng một nửa đường truyền. Ở tầng ứng dụng, giao thức nào chịu được mất gói và đổi đường (QUIC, CoAP) thì hợp hơn.",
 formulas=[S.formula("Trần thông lượng của một kết nối TCP", r"\text{thông lượng}\le\frac{W}{\mathrm{RTT}}", [("W", "cửa sổ: lượng dữ liệu được gửi mà chưa cần xác nhận; tối đa chuẩn 65.535 byte [S63, tr. 12]"), ("RTT", "thời gian khứ hồi")]),
           S.formula("Tích trễ × băng thông (lượng dữ liệu phải “đang bay” để lấp đầy đường truyền)", r"\mathrm{BDP}=B\times\mathrm{RTT}", [("B", "băng thông của chặng nghẽn"), ("BDP", "định nghĩa theo RFC 2488 [S63, tr. 4]; nếu W < BDP thì đường truyền bị bỏ trống")])],
 slides=[
  D.cover("Giao thức trên đường vệ tinh", "Từ tầng vật lý tới ứng dụng: cái gì phải đổi, cái gì giữ nguyên.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 15"),
  D.slide("Sáu đặc điểm của đường vệ tinh", D.tbl(["Đặc điểm", "Con số", "Giao thức phải"], [
      ["Trễ dài hoặc thay đổi", "GEO ≈ 544,751 ms [S35, tr. 28]; Starlink 40 đến 50 ms, tăng 2 đến 4 lần khi tải [S04, tr. 3, 4]", "chịu trễ, quản hàng đợi"],
      ["Doppler lớn", f"≈ {n(P.doppler_hz(12e9, 550, 25) / 1e3, 0)} kHz ở 12 GHz, 550 km, 25° (tự tính)", "bù trước tần số, định thời"],
      ["Đổi vệ tinh dày", f"trên đầu tối đa ≈ {n(P.visible_s(485, 30), 0)} s (485 km, 30°); nhịp 15 s [S04, tr. 7]", "chuyển giao nhanh, giữ phiên"],
      ["Mất gói không do nghẽn", "tới 50% ở vài lần đo [S11, tr. 5]", "không coi mọi mất gói là nghẽn"],
      ["Mưa, che khuất", "181,52 so với 218,12 Mbit/s [S07, tr. 8]", "điều chế, mã hóa thích nghi"],
      ["Đứt quãng", "thung lũng: mất kết nối mỗi 1 đến 3 phút [S06, tr. 9]", "lưu rồi chuyển tiếp"]], "compact")),
  D.slide("Chuẩn 5G qua vệ tinh nói gì", D.kv([("HARQ", "mạng có thể tắt phản hồi HARQ để chịu trễ lan truyền dài [S34, tr. 86]"),
      ("Truy nhập ngẫu nhiên", "dùng lại được thủ tục Rel-15 nếu thiết bị bù trước sai lệch định thời và tần số [S34, tr. 67]"),
      ("Chuyển giao", "cần cơ chế cho chuyển giao dày, tốc độ chuyển giao cao do vệ tinh LEO chuyển động [S34, tr. 137]"),
      ("Điều chế thích nghi", "DVB-S2 tối ưu mã và điều chế theo từng khung (ACM), mã LDPC nối BCH [S70, tr. 7]")])
      + D.callout("warn", "Không phải chuẩn của Starlink", "S34 là chuẩn 5G qua vệ tinh, DVB-S2 là chuẩn của GEO; Starlink dùng giao diện vô tuyến riêng.")),
  D.slide("Năm tầng: GEO truyền thống và Starlink", D.tbl(["Tầng", "GEO băng rộng", "Starlink: đo được hoặc SpaceX nêu"], [
      ["Vật lý", "LDPC, BCH, điều chế thích nghi [S70, tr. 7]", "OFDM, 4QAM và 16QAM, kênh 240 MHz [S02, tr. 8, 11]"],
      ["Liên kết dữ liệu", "khung DVB-S2 [S70, tr. 7]", "lập lịch toàn cầu và trên vệ tinh [S31, tr. 1]; vệ tinh hỏi vòng [S05, tr. 3]"],
      ["Mạng", "IP", "IPv4 qua CGNAT ở trạm cổng [S05, tr. 3]; định tuyến qua laser [S22, tr. 2]"],
      ["Giao vận", "TCP qua PEP chia kết nối [S64, mục 2.4]", "không thấy PEP [S10, tr. 6]; BBR tốt nhất, vẫn ≈ một nửa [S11, tr. 6]"],
      ["Ứng dụng", "web, truyền hình", "Zoom đường lên 52 ms, mặt đất 27 ms [S04, tr. 5]"]], "compact")
      + '<p style="font-size:21px">Starlink không công bố đầy đủ chồng giao thức; ô nào không có nguồn thì không ghi.</p>'),
  D.slide("Trần thông lượng TCP", D.eqn(r"\text{thông lượng}\le\frac{W}{\mathrm{RTT}}")
      + D.kv([("GEO, RFC 2488", f"65.535 byte / 560 ms = {n(cap_geo, 0)} byte/s ≈ {n(cap_geo * 8 / 1e6, 2)} Mbit/s [S63, tr. 12]"),
              ("Starlink, RTT 50 ms", f"65.535 byte / 50 ms = {n(cap_sl, 0)} byte/s ≈ {n(cap_sl * 8 / 1e6, 1)} Mbit/s (tự tính)"),
              ("Cách gỡ", "dùng tùy chọn mở rộng cửa sổ (window scaling), RFC 2488 khuyến nghị [S63, tr. 12]")])
      + D.callout("info", "Ý nghĩa", "Cửa sổ chuẩn chặn cả Starlink ở khoảng 10 Mbit/s; trễ càng dài thì càng phải mở rộng cửa sổ.")),
  D.slide("Ba cách cho TCP qua vệ tinh", D.cards([
      ("TCP đầu cuối", "Starlink: các phép đo không phát hiện PEP [S10, tr. 6]"),
      ("PEP chia kết nối", "kết thúc TCP ở một đầu rồi mở TCP mới tới đầu kia [S64, mục 2.4]; GEO chờ rỗi ≈ 500 ms sau gói đầu [S63, tr. 9]"),
      ("DTN", "lưu rồi chuyển tiếp cho mạng kết nối theo chu kỳ [S65, mục 1, 2]; Bundle Protocol 7 [S66]. Chưa thấy nguồn nói Starlink dùng")], 3)),
  D.slide("Mất gói không phải lúc nào cũng do nghẽn", D.kv([("TCP truyền thống", "coi mọi gói mất là dấu hiệu nghẽn và giảm cửa sổ [S63, tr. 4]"),
      ("Starlink", "mất gói tới 50% ở vài lần đo [S11, tr. 5]"),
      ("BBR", "thông lượng cao hơn hẳn các thuật toán còn lại trên Starlink [S11, tr. 6]"),
      ("Kể cả BBR", "chỉ đạt khoảng một nửa mức tối đa của đường truyền; qua Wi-Fi hơn 90% [S11, tr. 6]")])
      + D.callout("good", "Kết luận", "Trên Starlink, điều khiển nghẽn dựa vào mất gói đánh giá sai đường truyền; BBR đỡ hơn nhưng vẫn để phí khoảng một nửa dung lượng.")),
  D.slide("Giao thức tầng ứng dụng", D.tbl(["Giao thức", "Chạy trên", "Hợp đường vệ tinh vì", "Chỗ yếu"], [
      ["HTTP/3 (QUIC)", "UDP [S67]", "đổi sang đường mạng mới vẫn giữ kết nối [S67, mục 1]", "đo trên Starlink mất 1,56% gói [S10, tr. 4]"],
      ["MQTT", "TCP/IP [S69]", "xuất bản và đăng ký, gọn cho cảm biến [S69]", "phải giữ kết nối (Keep Alive) [S69]; chịu trễ của TCP"],
      ["CoAP", "UDP [S68, mục 3]", "tiêu đề cố định 4 byte, cho mạng hay mất gói [S68]", "muốn tin cậy phải đánh dấu CON [S68, mục 4]"]], "mid")
      + D.callout("info", "Nhận định của nhóm", "MQTT, CoAP hợp khi Starlink làm đường truyền cho cảm biến; Starlink không phải mạng IoT chuyên dụng.")),
  D.endcard("Tự kiểm tra", D.ul(["Vì sao TCP qua GEO chậm khởi động?", "PEP làm gì, và Starlink có PEP không?", "Trần thông lượng của cửa sổ 65.535 byte ở RTT 50 ms?", "QUIC hơn TCP ở chỗ nào khi đổi vệ tinh?"])),
 ],
 examples=[
  S.example(1, "Trần thông lượng TCP qua GEO", "RFC 2488 lấy cửa sổ tối đa 65.535 byte và RTT 560 ms qua vệ tinh địa tĩnh. Thông lượng tối đa là bao nhiêu? Với Starlink ở RTT 50 ms thì sao?", [
      ("GEO.", f"65.535 / 0,56 = {n(cap_geo, 0)} byte/s"),
      ("Đổi sang Mbit/s.", f"{n(cap_geo, 0)} × 8 / 10⁶ = {n(cap_geo * 8 / 1e6, 2)} Mbit/s"),
      ("Starlink, cùng cửa sổ.", f"65.535 / 0,05 = {n(cap_sl, 0)} byte/s ≈ {n(cap_sl * 8 / 1e6, 1)} Mbit/s")],
      f"GEO bị chặn ở <b>{n(cap_geo, 0)} byte/s</b> (khớp RFC 2488 [S63, tr. 12]); Starlink ở khoảng <b>{n(cap_sl * 8 / 1e6, 1)} Mbit/s</b> nếu không mở rộng cửa sổ.", "RTT 50 ms lấy ở đầu trên của khoảng 40 đến 50 ms [S04, tr. 3]. Hệ điều hành ngày nay mặc định mở rộng cửa sổ; ví dụ chỉ cho thấy vì sao cần."),
  S.example(2, "Cửa sổ cần để lấp đầy đường Starlink", "S10 đo trung vị tải xuống 178 Mbit/s [S10, tr. 5]. Với RTT 50 ms, phải có bao nhiêu dữ liệu “đang bay”? Gấp bao nhiêu lần cửa sổ chuẩn?", [
      ("BDP = B × RTT.", f"178 × 10⁶ / 8 × 0,05 = {n(bdp_sl, 0)} byte"),
      ("So với 65.535 byte.", f"{n(bdp_sl, 0)} / 65.535 = {n(bdp_sl / 65535, 1)} lần"),
      ("Nếu là GEO, RTT 560 ms, cùng 178 Mbit/s.", f"BDP = {n(bdp_geo, 0)} byte, gấp {n(bdp_geo / 65535, 0)} lần")],
      f"Starlink cần khoảng <b>{n(bdp_sl / 1e6, 2)} MB</b> đang bay, gấp <b>{n(bdp_sl / 65535, 1)}</b> lần cửa sổ chuẩn; GEO gấp <b>{n(bdp_geo / 65535, 0)}</b> lần.", "Định nghĩa BDP theo RFC 2488 [S63, tr. 4]; ghép 178 Mbit/s của S10 với RTT 50 ms là giả định của nhóm để minh họa."),
  S.example(3, "Khởi động chậm mất bao lâu", f"Khởi động chậm bắt đầu với cửa sổ 1 đoạn và mỗi ACK tăng thêm 1 đoạn [S63, tr. 9], nên cửa sổ gấp đôi sau mỗi RTT. Giả định đoạn {n(SEG, 0)} byte. Mất bao nhiêu RTT để cửa sổ đạt BDP của ví dụ 2, với Starlink và với GEO?", [
      ("Số đoạn cần, Starlink.", f"{n(bdp_sl, 0)} / {n(SEG, 0)} = {n(seg_sl, 1)} đoạn → log₂ = {n(math.log2(seg_sl), 2)} → {rd_sl} vòng"),
      ("Thời gian, Starlink.", f"{rd_sl} × 50 ms = {n(rd_sl * 0.05, 2)} s"),
      ("GEO.", f"{n(seg_geo, 0)} đoạn → {rd_geo} vòng × 560 ms = {n(rd_geo * 0.56, 2)} s")],
      f"Starlink khoảng <b>{n(rd_sl * 0.05, 1)} s</b>, GEO khoảng <b>{n(rd_geo * 0.56, 1)} s</b> mới tăng tốc xong.", "Mô hình đơn giản do nhóm dựng (bỏ mất gói, cửa sổ đầu lớn hơn, ssthresh). Nó gợi ý vì sao GEO cần PEP còn Starlink chạy được TCP đầu cuối; nguồn không nói thẳng điều này, nên chỉ là suy luận."),
 ],
 widget=None, study=["17-giao-thuc.md"], figs=[], notebook=None,
 quiz=[
  Q("Khái niệm", "Vì sao mất gói trên đường vệ tinh làm TCP truyền thống chậm lại?", "Vì TCP coi mọi gói mất là nghẽn nên giảm cửa sổ", ["Vì TCP không gửi xác nhận cho gói qua vệ tinh", "Vì vệ tinh tự xóa mọi gói tin có lỗi bit", "Vì TCP chỉ được thiết kế cho cáp quang"], "[S63, tr. 4]: TCP dùng mọi lần mất gói như tín hiệu nghẽn. Trên vệ tinh, gói còn mất vì lỗi đường truyền, mưa, đổi vệ tinh."),
  Q("Tính", "Cửa sổ 65.535 byte, RTT 560 ms. Thông lượng TCP tối đa khoảng?", f"{n(cap_geo, 0)} byte/s", [f"{n(cap_sl, 0)} byte/s", f"{n(65535 * 0.56, 0)} byte/s", "65.535 byte/s"], f"W / RTT = 65.535 / 0,56 = {n(cap_geo, 0)} byte/s [S63, tr. 12]."),
  Q("Khái niệm", "PEP chia kết nối làm gì?", "Kết thúc TCP ở một đầu rồi mở TCP mới tới đầu kia", ["Nén mọi gói tin bằng mã LDPC trước khi gửi lên", "Chia mỗi gói TCP thành nhiều luồng QUIC song song", "Chuyển gói sang laser giữa vệ tinh để giảm trễ"], "[S64, mục 2.4]; PEP được dùng để cải thiện TCP bị suy giảm do đường vệ tinh [S64]."),
  Q("Đọc nguồn", "Các phép đo có thấy PEP trên đường Starlink không?", "Không: S10 không phát hiện PEP", ["Có: mọi trạm cổng đều có PEP", "Có: PEP đặt trên vệ tinh", "Không đo được vì có CGNAT"], "[S10, tr. 6]. Vì sao không cần thì nguồn không nói; suy luận của nhóm là trễ LEO đủ ngắn."),
  Q("Đọc nguồn", "Theo chuẩn 5G qua vệ tinh, có thể làm gì với phản hồi HARQ để chịu trễ dài?", "Tắt phản hồi HARQ", ["Gửi phản hồi qua laser", "Tăng công suất phát", "Đổi sang băng L"], "[S34, tr. 86]. Đây là chuẩn 5G NTN, không phải giao diện của Starlink."),
  Q("Khái niệm", "QUIC hợp đường vệ tinh hơn TCP ở điểm nào khi đường đi đổi?", "Đổi sang đường mạng mới vẫn giữ kết nối", ["Không cần mã hóa nên tiêu đề gói ngắn hơn", "Chạy trên TCP nên được xác nhận từng gói", "Không bao giờ mất gói trên đường vệ tinh"], "QUIC chạy trên UDP và có di chuyển kết nối [S67, mục 1]; trên Starlink vẫn đo được mất 1,56% gói [S10, tr. 4]."),
  Q("Khái niệm", "DTN dùng cho loại mạng nào?", "Mạng đứt quãng, kết nối theo chu kỳ, lưu rồi chuyển tiếp", ["Mạng cáp quang tốc độ cao", "Mạng Wi-Fi trong nhà", "Mạng 5G mặt đất trễ thấp"], "[S65, mục 1, 2]; chưa thấy nguồn nói Starlink dùng DTN."),
  Q("Tính", "Đường 178 Mbit/s, RTT 50 ms. Tích trễ × băng thông khoảng?", f"{n(bdp_sl, 0)} byte", [f"{n(bdp_sl * 8, 0)} byte", f"{n(bdp_geo, 0)} byte", "65.535 byte"], f"178 × 10⁶ / 8 × 0,05 = {n(bdp_sl, 0)} byte, gấp {n(bdp_sl / 65535, 1)} lần cửa sổ chuẩn."),
 ], terms=["harq", "pep", "dtn", "quic", "mqtt", "coap", "acm", "bdp", "khoi-dong-cham"]))

# ===================================================== M16
down = 20 + 181 + 1595 + 155; inorb = 13122 - down; work = 348 + 1295 + 0 + 25 + 0 + 109 + 101 + 9278
d_op, d_out = 9643 - 9278, 1295 - 927
fpt_gb = 1.76e6 / 50
MODS.append(dict(
 id="16", slug="16-starlink-viet-nam", title="Starlink tại Việt Nam: kênh bán, mốc, điểm triển khai", short="Việt Nam",
 blurb="Bốn kênh bán và căn cứ, trục mốc từ thí điểm 4/2025 tới các đơn vị bán lại cuối 2026, bốn trạm cổng, điểm triển khai (Hải Phòng, 13 tỉnh, Thanh Hóa, Vietjet), và cách đọc bảng thống kê McDowell.",
 items="Bổ sung của nhóm: triển khai thực tế tại Việt Nam (slide 29 đến 33)", minutes=40, prereq=["10", "14"],
 objectives=["Nêu bốn kênh bán và căn cứ của từng kênh; tách giá công bố khỏi số đo.",
             "Dựng trục mốc từ giấy phép thí điểm 4/2025 tới các đơn vị bán lại trong quý 4/2026.",
             "Kể các điểm triển khai và nói rõ điều nguồn chưa có (số thuê bao đang dùng).",
             "Đọc hàng Total trong bảng McDowell: cộng đúng các cột, hiểu “quỹ đạo vận hành” và “ngoài chòm sao”."],
 plain="Ở Việt Nam, Starlink đi theo lộ trình pháp lý: giấy phép thí điểm (4/2025), lập pháp nhân (9/2025), giấy phép viễn thông và bốn trạm cổng (2/2026), rồi mới mở bán (13/8/2026). Sau đó ba đơn vị bán lại (Saigontel, Viettel, FPT) vào cuộc. Mọi giá và tốc độ trong phần này là lời của đơn vị bán, đăng lại trên báo, không phải số đo. Các điểm lắp đầu tiên là vùng lõm sóng, đảo và máy bay. Còn một điều nguồn chưa có: số thuê bao đang dùng; chỉ có mức trần 600.000 thiết bị của thí điểm.",
 formulas=[S.formula("Cân đối hàng Total trong bảng McDowell", r"\text{đã phóng}-\text{đã rơi}=\text{còn trên quỹ đạo};\qquad \text{đang hoạt động}=\sum\text{các trạng thái quỹ đạo}", [("đã rơi", "hỏng khi lên, hạ sớm, hủy xong, rơi sau hỏng"), ("trạng thái quỹ đạo", "đang hủy, ngoài chòm sao, bất thường, dự phòng, đặc biệt, trôi, đang nâng, quỹ đạo vận hành [S59]")])],
 slides=[
  D.cover("Starlink tại Việt Nam", "Kênh bán, mốc triển khai, điểm lắp đặt và hiện trạng.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 16"),
  D.slide("Bốn kênh bán", D.tbl(["Kênh", "Căn cứ và mốc", "Chào bán (công bố)"], [
      ["Trực tiếp: Starlink Services Việt Nam", "pháp nhân từ 9/2025 [S54]; mở đặt hàng 13/8/2026 [S52]", "100 Mbit/s ≈ 1,1 triệu đồng/tháng; trên 400 Mbit/s ≈ 1,7 triệu [S52]"],
      ["FPT Telecom", "bán cho doanh nghiệp từ 25/11/2026 [S49]; FPT Telecom International là đại lý ủy quyền [S45]", "từ 1,76 triệu đồng/tháng cho 50 GB [S49]"],
      ["Viettel Telecom", "hợp đồng 9/2026; giấy phép bán lại 16/11/2026 [S49]; công bố 27/11/2026 [S50]", "từ 1,59 triệu đồng/tháng; bộ khởi đầu 9,3 triệu [S49]"],
      ["Saigontel", "giấy phép 11042/GP-SKHCN ngày 8/10/2026, hiệu lực đến 31/12/2030 [S51]", "doanh nghiệp, khu công nghiệp, hàng hải [S51]"]], "compact")
      + '<p style="font-size:21px">Giá và tốc độ là lời đơn vị bán, không phải số đo độc lập.</p>'),
  D.slide("Trục mốc", D.tbl(["Thời điểm", "Mốc", "Nguồn"], [
      ["4/2025", "giấy phép thí điểm", "[S55]"], ["9/2025", "pháp nhân Starlink Services Việt Nam, vốn 30 tỷ đồng, Hà Nội", "[S54]"],
      ["2/2026", "giấy phép viễn thông (cố định và di động); bốn trạm cổng", "[S55]; [S53]"], ["13/8/2026", "mở đặt hàng", "[S52]"],
      ["11/9/2026", "bàn giao 254 bộ cho 13 tỉnh, thành", "[S56]"], ["8/10/2026", "giấy phép của Saigontel", "[S51]"],
      ["16/11 đến 8/12/2026", "Viettel, FPT Telecom, FPT Telecom International", "[S49]; [S50]; [S45]"]], "compact")
      + D.callout("good", "Kết luận", "Thứ tự là thí điểm, pháp nhân, giấy phép và trạm cổng, rồi mới bán; ba đơn vị bán lại vào cuộc trong quý 4/2026.")),
  D.slide("Bốn trạm cổng và mức trần", D.kv([("TP. Hồ Chí Minh", "Tăng Nhơn Phú, Tân Thuận [S53]"), ("Phú Thọ; Đà Nẵng", "xã Bình Nguyên; phường Liên Chiểu [S53]"),
      ("Băng tần", "trạm cổng được cấp phép băng E và Ka [S53]"), ("Trạm đầu tiên", "đặt ở trung tâm dữ liệu FPT Fornix HCM02 [S49]"),
      ("Mức trần", "giai đoạn đầu 4 trạm cổng, tối đa 600.000 thiết bị đầu cuối [S52]; thí điểm đến hết 2030 [S49]")])
      + D.callout("good", "Kết luận", "Trạm cổng đặt trong nước ở ba miền và dùng băng E, Ka như trạm cổng ở nơi khác; thiết bị người dùng vẫn ở băng Ku.")),
  D.slide("Điểm triển khai đầu tiên", D.cards([("Hải Phòng: 10 bộ", "6 ở Cát Hải, 4 ở Bạch Long Vĩ; nghiệm thu 9/10/2026 [S47]"),
      ("13 tỉnh, thành: 254 bộ", "Standard 4X, bàn giao 11/9/2026, tối đa 400 Mbit/s, miễn phí 6 tháng [S56]"),
      ("Thanh Hóa: 9 bộ", "lắp ngày 28 và 29/9/2026 ở thôn, bản, trường học [S57]"),
      ("Vietjet: 120 máy bay", "giai đoạn đầu: 100 máy bay A321, Boeing 737 và 20 máy bay A330 [S58]")], 2)
      + D.callout("warn", "Chưa có", "Các nguồn đã đọc chưa nêu số thuê bao đang dùng; chỉ có mức trần 600.000 [S49].")),
  D.slide("Hải Phòng: Cát Hải và Bạch Long Vĩ", D.tbl(["Điểm lắp", "Số bộ"], [["Cát Hải: UBND đặc khu, bến Việt Hải, bến Gia Luận, trạm Quai Tơ, Vạn Tả, Trà Báu [S47]", "6"], ["Bạch Long Vĩ [S47]", "4"]], "mid")
      + D.kv([("Standard 4X", "nặng 2,9 kg, điện trung bình 75 đến 100 W, chịu gió trên 96 km/h, chống nước [S48]"),
              ("Trình diễn 8/12/2026", "ba điểm cầu: tàu Tân Cảng ngoài khơi, Lâm Đồng, đặc khu Cát Hải [S45]")])),
  D.slide("Mục tiêu và hiện trạng", D.tbl(["", "Mục tiêu hoặc giới hạn", "Hiện trạng"], [
      ["Độ cao", "cuối 2026: 450 đến 490 km (V1, V2) [S20]", "nhóm 70°: trung vị 572,0 km, cao hơn mục tiêu 472,5 km (TLE 17/8/2026) [S21]"],
      ["Số vệ tinh", "Gen2 tối đa 15.000 [S12, tr. 15]", "8/12/2026: 11.156 đang hoạt động; 9.278 ở quỹ đạo vận hành [S59]"],
      ["Việt Nam", "tối đa 600.000 thiết bị, 4 trạm cổng [S52]", "số thuê bao: chưa có trong nguồn đã đọc [S49]"]], "mid")
      + D.callout("good", "Kết luận", "Mục tiêu và hiện trạng phải đọc riêng: số đã phóng lớn hơn số đang hoạt động, và số đang hoạt động lớn hơn số ở quỹ đạo vận hành.")),
  D.slide("Đọc bảng McDowell", D.kv([("Đã phóng 13.122", f"đã rơi {n(down, 0)} → còn trên quỹ đạo {n(inorb, 0)} [S59]"),
      ("Đang hoạt động 11.156", "tổng các trạng thái quỹ đạo; 9.278 ở quỹ đạo vận hành, 1.295 ngoài chòm sao [S59]"),
      ("“Ngoài chòm sao”", "vệ tinh đã rời lớp vận hành nhưng vẫn đang điều khiển [S59]"),
      ("26/11 → 8/12/2026", f"quỹ đạo vận hành −{n(d_op, 0)}, ngoài chòm sao +{n(d_out, 0)}")])
      + D.callout("warn", "Đừng đoán nguyên nhân", "McDowell ghi vệ tinh ngoài quỹ đạo vận hành vẫn có thể đang phục vụ, và không nêu vì sao số chuyển [S59]. Nối với việc hạ độ cao là suy luận, phải nói rõ.")),
  D.endcard("Tự kiểm tra", D.ul(["Bốn kênh bán là gì, giá trong bảng là loại số nào?", "Hải Phòng nhận bao nhiêu bộ, ở đâu?", "Vì sao 11.156 khác 11.181?", "Có số thuê bao Starlink ở Việt Nam không?"])),
 ],
 examples=[
  S.example(1, "Cân đối hàng Total của bảng McDowell ngày 8/12/2026", "Hàng Total ghi: đã phóng 13.122; hỏng khi lên 20, hạ sớm 181, hủy xong 1.595, rơi sau hỏng 155; đang hoạt động 11.156 gồm đang hủy 348, ngoài chòm sao 1.295, dự phòng 25, trôi 109, đang nâng 101, quỹ đạo vận hành 9.278 [S59]. Các số có khớp nhau không?", [
      ("Đã rơi.", f"20 + 181 + 1.595 + 155 = {n(down, 0)} (bảng: 1.951)"),
      ("Còn trên quỹ đạo.", f"13.122 − {n(down, 0)} = {n(inorb, 0)} (bảng: 11.171)"),
      ("Đang hoạt động là tổng các trạng thái.", f"348 + 1.295 + 25 + 109 + 101 + 9.278 = {n(work, 0)} (bảng: 11.156)"),
      ("Không hoạt động nhưng còn trên quỹ đạo.", f"{n(inorb, 0)} − 11.156 = {n(inorb - 11156, 0)}")],
      f"các cột cộng khớp: <b>{n(inorb, 0)}</b> còn trên quỹ đạo, <b>{n(work, 0)}</b> đang hoạt động, trong đó <b>9.278</b> ở quỹ đạo vận hành.", "Ý nghĩa từng cột theo phần định nghĩa trên cùng trang McDowell [S59]. Số 11.156 là “đang hoạt động”, không phải “ở quỹ đạo vận hành”."),
  S.example(2, "Giá mỗi GB của gói doanh nghiệp FPT Telecom", "Gói từ 1,76 triệu đồng mỗi tháng cho 50 GB ưu tiên [S49]. Mỗi GB ưu tiên giá bao nhiêu?", [
      ("Chia.", f"1,76 triệu đồng / 50 GB = {n(fpt_gb, 0)} đồng/GB")],
      f"khoảng <b>{n(fpt_gb, 0)} đồng</b> mỗi GB ưu tiên.", "Giá là số công bố của đơn vị bán, đăng lại trên báo; không so trực tiếp với gói hộ gia đình tính theo tốc độ [S52]."),
  S.example(3, "Nhóm 70° bay cao hơn mục tiêu thì sao", "Trung vị nhóm 70° từ TLE là 572,0 km, mục tiêu 472,5 km. Chênh bao nhiêu, và trễ tối thiểu, chu kỳ đổi thế nào?", [
      ("Chênh độ cao.", f"572,0 − 472,5 = {n(572.0 - 472.5, 1)} km"),
      ("Trễ tối thiểu 4h/c.", f"{n(P.rtt_lb_ms(472.5), 2)} → {n(P.rtt_lb_ms(572.0), 2)} ms (+{n(P.rtt_lb_ms(572.0) - P.rtt_lb_ms(472.5), 2)} ms)"),
      ("Chu kỳ.", f"{n(P.period_min(472.5), 2)} → {n(P.period_min(572.0), 2)} phút")],
      f"cao hơn <b>{n(572.0 - 472.5, 1)} km</b>: trễ tối thiểu thêm khoảng <b>{n(P.rtt_lb_ms(572.0) - P.rtt_lb_ms(472.5), 2)} ms</b>, chu kỳ dài thêm <b>{n(P.period_min(572.0) - P.period_min(472.5), 2)} phút</b>.", "Hai độ cao: mục tiêu của SpaceX [S20] và trung vị tự tính từ TLE [S21]. Chênh lệch nhỏ về trễ; nguồn không giải thích vì sao nhóm 70° cao hơn."),
 ],
 widget=None, study=["18-viet-nam.md"], figs=[], notebook=None,
 quiz=[
  Q("Đọc nguồn", "Starlink mở đặt hàng trực tiếp ở Việt Nam từ ngày nào?", "13/8/2026", ["11/9/2026", "4/2025", "25/11/2026"], "[S52]; 4/2025 là giấy phép thí điểm [S55], 11/9/2026 là bàn giao 254 bộ [S56], 25/11/2026 FPT Telecom bắt đầu bán [S49]."),
  Q("Phân loại", "Giá 1,59 triệu đồng mỗi tháng của Viettel là loại số nào?", "Số công bố của đơn vị bán, đăng lại trên báo", ["Số đo độc lập của Ookla", "Số tự tính của nhóm", "Số quy định của FCC"], "[S49]; giá và tốc độ trong phần này đều là lời của đơn vị bán."),
  Q("Đọc nguồn", "Giai đoạn đầu ở Việt Nam chạy trên bao nhiêu trạm cổng và tối đa bao nhiêu thiết bị?", "4 trạm cổng, tối đa 600.000 thiết bị", ["13 trạm cổng, 254 thiết bị", "1 trạm cổng, 600.000 thiết bị", "4 trạm cổng, 10,3 triệu thiết bị"], "[S52]; 254 là số bộ bàn giao cho 13 tỉnh [S56], 10,3 triệu là thuê bao toàn cầu [S28]."),
  Q("Đọc nguồn", "Hải Phòng triển khai bao nhiêu bộ Starlink, ở đâu?", "10 bộ: 6 ở Cát Hải, 4 ở Bạch Long Vĩ", ["254 bộ ở 13 xã đảo", "9 bộ ở Cát Hải", "120 bộ trên tàu của Tân Cảng"], "[S47]; 9 bộ là Thanh Hóa [S57], 120 là số máy bay của Vietjet [S58]."),
  Q("Đọc nguồn", "Trạm cổng Starlink ở Việt Nam được cấp phép băng nào?", "Băng E và Ka", ["Băng Ku và L", "Chỉ băng Ku", "Băng S và C"], "[S53]; thiết bị người dùng mới dùng Ku (module 04)."),
  Q("Đọc nguồn", "Các nguồn nhóm đã đọc có số thuê bao Starlink đang dùng ở Việt Nam không?", "Không; chỉ có mức trần 600.000 của thí điểm", ["Có: 254 thuê bao, bằng số bộ bàn giao cho 13 tỉnh", "Có: đúng 600.000 thuê bao đang dùng", "Có: 10,3 triệu thuê bao như hồ sơ SEC"], "Sổ cái có dòng “không nói” cho S45 đến S58 [S49]. Trả lời: nhóm chưa thấy số này."),
  Q("Tính", "Bảng McDowell 8/12/2026: đã phóng 13.122, đã rơi 1.951. Còn trên quỹ đạo bao nhiêu?", f"{n(inorb, 0)}", ["11.156", "9.278", n(13122 + 1951, 0)], f"13.122 − 1.951 = {n(inorb, 0)}; 11.156 là số đang hoạt động, 9.278 là số ở quỹ đạo vận hành [S59]."),
  Q("Khái niệm", "Theo định nghĩa của McDowell, vệ tinh “ngoài chòm sao” là gì?", "Đã rời lớp vận hành nhưng vẫn đang điều khiển", ["Đã rơi vào khí quyển", "Đã hỏng, trôi tự do", "Chưa được phóng"], "[S59]; McDowell lưu ý vệ tinh ngoài quỹ đạo vận hành vẫn có thể đang phục vụ."),
 ], terms=["tram-cong", "terminal", "tle"]))

# ===================================================== M17
AV = [(90, "1"), (99, "2"), (99.9, "3"), (99.99, "4")]
a_tree = (1 - 654.25 / 18000) * 100; a_car = (1 - 490.099 / 18000) * 100
d485, d550 = P.slant_range(485, 40), P.slant_range(550, 40)
sh10, sh187 = P.shannon_mbps(240, 10), P.shannon_mbps(240, 18.7)
raw = P.raw_rate_mbps(1020, 4, 298, 750)
demand_t, supply_t = 600000 * 100 / 1e6, 21.8 * 1
MODS.append(dict(
 id="17", slug="17-vung-phu-san-sang", title="Vùng phủ, độ sẵn sàng và ngân sách đường truyền", short="Độ sẵn sàng",
 blurb="Đọc đúng dữ liệu Ookla, số vệ tinh trong tầm nhìn từ Việt Nam, cung và cầu dung lượng, số chữ số 9, độ sẵn sàng do mưa và do che khuất, ngân sách đường truyền băng Ku.",
 items="Ý 5: đánh giá chất lượng; mô hình của nhóm cho Việt Nam (slide 34, 35, D2)", minutes=60, prereq=["04", "11", "16"],
 objectives=["Đọc đúng dữ liệu Ookla: ô có phép đo không phải bản đồ phủ sóng.",
             "Đổi độ sẵn sàng sang số chữ số 9 và thời gian mất mỗi năm, và ngược lại.",
             "Giải thích vì sao dự trữ đường truyền quyết định độ sẵn sàng do mưa, còn phần bầu trời bị che quyết định độ sẵn sàng do che khuất.",
             "Tính ngân sách đường truyền băng Ku (cự ly xiên, suy hao không gian tự do, giới hạn Shannon, tốc độ thô 16QAM) và so với số quảng cáo, số đo."],
 plain="“Có sóng” và “dùng tốt” là hai câu hỏi khác nhau. Về hình học, từ mọi điểm đất liền Việt Nam lúc nào cũng thấy nhiều vệ tinh Starlink. Nhưng dung lượng phải chia: nếu cả 600.000 thiết bị cùng đòi 100 Mbit/s thì cầu gấp gần ba lần cung tối đa. Độ tin cậy đo bằng “số chữ số 9”: 99,9% là ba chữ số 9, tức mất khoảng 8,76 giờ mỗi năm. Mưa làm suy hao tín hiệu; nếu thiết kế dư ra M dB thì chỉ những trận mưa làm suy hao quá M mới làm đứt. Che khuất thì khác: nếu chỉ còn thấy một mẩu trời, có lúc không vệ tinh nào nằm trong mẩu đó. Mọi số ở đây là mô hình của nhóm, không phải số đo ở Việt Nam.",
 formulas=[S.formula("Số chữ số 9 của độ sẵn sàng A", r"n_9=-\log_{10}(1-A),\qquad t_{\text{mất}}=(1-A)\times 365\times 24\ \text{giờ}", [("A", "tỉ lệ thời gian còn liên lạc, ví dụ 0,999"), ("n₉", "3 nghĩa là 99,9%; 2,6 nghĩa là khoảng 99,75%")]),
           S.formula("Giới hạn Shannon của một kênh", r"C=B\log_2(1+\mathrm{SNR})", [("B", "băng thông kênh; một kênh Ku của Starlink rộng 240 MHz [S02, tr. 11]"), ("SNR", "tỉ số tín hiệu trên nhiễu, đổi từ dB: 10^(dB/10); với Starlink là giả định")]),
           S.formula("Suy hao không gian tự do (ITU-R P.525)", r"L=32{,}4+20\lg f_{\mathrm{MHz}}+20\lg d_{\mathrm{km}}", [("32,4", "hằng số làm tròn trong P.525 [S36, tr. 5]; hằng số chính xác 32,448"), ("d", "cự ly xiên ở góc ngẩng e, công thức của module 12")])],
 slides=[
  D.cover("Vùng phủ, độ sẵn sàng và ngân sách đường truyền", "Có sóng chưa đủ: dung lượng, mưa, che khuất và giới hạn vật lý.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 17"),
  D.slide("Ô Ookla không phải bản đồ phủ sóng", D.kv([("15,03% đất liền", "có ít nhất một ô đo quý 3/2026 (cố định 13,95%, di động 4,92%) [S62]"),
      ("84,97% không có ô", "nhưng chỉ 6 trong 453 điểm lưới cách ô đo gần nhất hơn 15 km [S62]"),
      ("Tốc độ trung vị", "ô cố định 247,6 Mbit/s, ô di động 149,3 Mbit/s [S62]"),
      ("Độ trễ trung vị", "ô cố định 5,0 ms, ô di động 21,0 ms [S62]")])
      + D.callout("warn", "Đọc đúng", "Ô chỉ cho biết có người chạy Speedtest ở đó; vùng trống có thể là nơi ít dân. Số là nhóm tự tính từ dữ liệu Ookla (CC BY-NC-SA 4.0).")),
  D.slide("Vệ tinh trong tầm nhìn từ Việt Nam", D.kv([("Góc ngẩng 35°", "nón nhìn 110° của thiết bị: 90° − 110°/2 = 35° [S16]"),
      ("Ở 35°", "trung bình 21,8 vệ tinh trong tầm, ít nhất 8 ở mọi thời điểm của mẫu 4 giờ [S21]"),
      ("Ở 20° (nón 140°)", "trung bình 62,8, ít nhất 34 [S21]"),
      ("Có cả trạm cổng", "100% thời gian có vệ tinh vừa thấy người dùng vừa thấy một trong 4 trạm cổng (giả định 25°) [S21]")])
      + '<p style="font-size:22px">Nhóm tự tính từ 10.752 vệ tinh trong TLE 17/8/2026, 453 điểm lưới 0,25° trên đất liền.</p>'),
  D.slide("Cung và cầu dung lượng", D.kv([("Cầu", f"600.000 thiết bị × 100 Mbit/s = {n(demand_t, 0)} Tbit/s [S52]"),
      ("Cung tối đa", f"21,8 vệ tinh × 1 Tbit/s (V3 thiết kế) = {n(supply_t, 1)} Tbit/s [S26]"),
      ("Tỉ số", f"{n(demand_t, 0)} / {n(supply_t, 1)} = {n(demand_t / supply_t, 2)} lần: phải chia sẻ"),
      ("Mỗi thiết bị nếu cùng dùng", f"{n(supply_t, 1)} Tbit/s / 600.000 = {n(supply_t * 1e6 / 600000, 1)} Mbit/s")])
      + D.callout("warn", "Cận trên lạc quan", "Giả định mọi vệ tinh trong tầm chỉ phục vụ Việt Nam và đều là V3; V3 mới bắt đầu phóng từ cuối 9/2026 [S27].")),
  D.slide("Bốn mức tốc độ", D.tbl(["Loại số", "Giá trị (Mbit/s)", "Nguồn"], [
      ["Lý thuyết: Shannon, một kênh 240 MHz, SNR 10 dB giả định", n(sh10, 0), "tự tính [S02, tr. 11]"],
      ["Lý thuyết: tốc độ thô 16QAM một kênh", n(raw, 0), "tự tính [S02, tr. 8, 11]"],
      ["Quảng cáo ở Việt Nam", "từ 400", "[S52]; Viettel [S49]"],
      ["SpaceX công bố, Mỹ, 7/2025", "gần 200", "[S25]"],
      ["Đo độc lập: Bỉ; London", "178; 123,2", "[S10, tr. 5]; [S11, tr. 5]"]], "mid")
      + '<p style="font-size:21px">Lý thuyết là cận trên một kênh, chưa trừ mã sửa lỗi, tiêu đề, chia sẻ và thời tiết.</p>'),
  D.slide("Độ sẵn sàng và số chữ số 9", D.eqn(r"n_9=-\log_{10}(1-A)") + D.tbl(["Độ sẵn sàng", "Số chữ số 9", "Mất mỗi năm"], [
      ["90%", "1", f"{n(P.downtime_min_year(90) / 1440, 1)} ngày"], ["99%", "2", f"{n(P.downtime_min_year(99) / 1440, 2)} ngày"],
      ["99,9%", "3", f"{n(P.downtime_min_year(99.9) / 60, 2)} giờ"], ["99,99%", "4", f"{n(P.downtime_min_year(99.99), 1)} phút"]], "xl")),
  D.slide("Độ sẵn sàng do mưa (12 GHz, góc 45°)", D.tbl(["Điểm", "Mưa vượt 0,01% (mm/h)", "Dự trữ 3 dB", "6 dB", "10 dB"], [
      ["Hà Nội", "88,8", "99,72 (2,6)", "99,92 (3,1)", "99,98 (3,6)"], ["Bạch Long Vĩ", "76,9", "99,75 (2,6)", "99,93 (3,2)", "99,98 (3,7)"],
      ["Đà Nẵng", "95,6", "99,67 (2,5)", "99,91 (3,0)", "99,97 (3,5)"], ["TP.HCM", "89,5", "99,64 (2,5)", "99,89 (3,0)", "99,97 (3,5)"]], "mid")
      + '<p style="font-size:21px">Phần trăm thời gian còn liên lạc, trong ngoặc là số chữ số 9. Tự tính theo ITU-R P.618, P.837, P.839 [S73, tr. 7; S74, tr. 3; S75, tr. 3]. Starlink không công bố dự trữ M.</p>'),
  D.slide("Độ sẵn sàng do che khuất", D.tbl(["Bầu trời dùng được", "Còn liên lạc", "Mất mỗi ngày"], [
      ["Thoáng, từ 35°", "100% (ít nhất 3,8 chữ số 9)", "0 lần"], ["Nửa bắc bị che đến 70°", "100%", "0 lần"],
      ["Chỉ từ 55°", "99,70 đến 99,86%", "6 đến 11 lần, ≤ 60 giây"], ["Chỉ từ 65°", "90,31 đến 92,80%", "242 đến 294 lần, ≤ 180 giây"]], "mid")
      + '<p style="font-size:21px">Mô phỏng 24 giờ, vệ tinh từ TLE, bốn điểm như bảng mưa [S21]. Đo thật ở nơi khác: thiết bị bị cây che 96,37%, trên xe chạy 97,28% [S09, tr. 18].</p>'),
  D.slide("Ngân sách đường truyền băng Ku", D.tbl(["Đại lượng", "Cách tính", "Kết quả"], [
      ["Cự ly xiên, 485 km, góc 40°", "√((R+h)² − R²cos²e) − R sin e", f"{n(d485, 1)} km"],
      ["Suy hao không gian tự do, 12 GHz", "20 lg d + 20 lg f + 32,448 (slide D2 làm tròn 32,44)", f"{n(P.fspl_exact_db(12, d485), 1)} dB; ở 550 km {n(P.fspl_exact_db(12, d550), 1)} dB"],
      ["Shannon, một kênh 240 MHz", "SNR 10 dB giả định; 18,7 dB chưa xác minh gốc", f"{n(sh10, 0)}; {n(sh187, 1)} Mbit/s"],
      ["Tốc độ thô 16QAM, một kênh", "1020 sóng mang × 4 bit × 298 ký hiệu × 750 khung/s", f"{n(raw, 0)} Mbit/s"]], "mid")
      + D.callout("warn", "Chưa có nguồn", "EIRP, G/T của vệ tinh và thiết bị Starlink: các nguồn đã đọc chưa có số, nên SNR chỉ là giả định.")),
  D.endcard("Tự kiểm tra", D.ul(["Ô Ookla trống có phải nơi không có mạng?", "99,9% là mấy chữ số 9, mất bao lâu mỗi năm?", "Vì sao dự trữ 6 dB cho khoảng 3 chữ số 9 ở cả bốn điểm?", "Vì sao tốc độ lý thuyết lớn hơn số quảng cáo và số đo?"])),
 ],
 examples=[
  S.example(1, "Đổi số đo mất kết nối sang số chữ số 9", "S09 đo một thiết bị đứng yên bị cây che nặng: mất kết nối 654,25 s trong 5 giờ (18.000 s) [S09, tr. 18]. Độ sẵn sàng bao nhiêu, mấy chữ số 9, tương đương mất bao lâu mỗi năm?", [
      ("Độ sẵn sàng.", f"1 − 654,25 / 18.000 = {n(a_tree, 2)}%"),
      ("Số chữ số 9.", f"−lg(1 − {n(a_tree / 100, 4)}) = {n(P.nines(a_tree), 2)}"),
      ("Mất mỗi năm nếu giữ tỉ lệ đó.", f"{n((1 - a_tree / 100), 4)} × 365 = {n(P.downtime_min_year(a_tree) / 1440, 1)} ngày"),
      ("Cùng bài, thiết bị trên xe chạy: 490,099 s.", f"{n(a_car, 2)}% → {n(P.nines(a_car), 2)} chữ số 9")],
      f"cây che: <b>{n(a_tree, 2)}%</b>, khoảng <b>{n(P.nines(a_tree), 2)}</b> chữ số 9; xe chạy <b>{n(a_car, 2)}%</b>.", "Đây là trường hợp xấu, 5 giờ đo ở nơi khác, bản tiền in; không phải số đo ở Việt Nam. Nhân ra một năm chỉ để cảm nhận độ lớn."),
  S.example(2, "Ngân sách đường truyền một kênh Ku", "Vệ tinh ở 485 km, thiết bị nhìn ở góc ngẩng 40°, tần số 12 GHz, kênh 240 MHz [S02, tr. 11], SNR giả định 10 dB. Tính cự ly xiên, suy hao không gian tự do và giới hạn Shannon.", [
      ("Cự ly xiên.", f"d = √(6.863,137² − (6.378,137·cos40°)²) − 6.378,137·sin40° = {n(d485, 1)} km"),
      ("Suy hao, hằng số chính xác 32,448.", f"20 lg {n(d485, 1)} + 20 lg 12.000 + 32,448 = {n(P.fspl_exact_db(12, d485), 2)} dB"),
      ("Theo P.525 dạng (6), hằng số 32,4.", f"{n(P.fspl_db(12, d485), 2)} dB, lệch {n(P.fspl_exact_db(12, d485) - P.fspl_db(12, d485), 2)} dB"),
      ("Shannon.", f"240 × log₂(1 + 10) = {n(sh10, 1)} Mbit/s")],
      f"d ≈ <b>{n(d485, 1)} km</b>, suy hao ≈ <b>{n(P.fspl_exact_db(12, d485), 1)} dB</b>, Shannon ≈ <b>{n(sh10, 0)} Mbit/s</b> một kênh.", "Slide D2 của nhóm dùng hằng số 32,44 nên cũng ra 171,2 dB; P.525 làm tròn còn 32,4 [S36, tr. 5]. SNR 10 dB là giả định vì chưa có EIRP và G/T."),
  S.example(3, "Cầu so với cung dung lượng", "Thí điểm cho tối đa 600.000 thiết bị [S52]. Nếu tất cả cùng dùng 100 Mbit/s, so với cung tối đa của 21,8 vệ tinh V3 trong tầm, mỗi chiếc 1 Tbit/s [S26].", [
      ("Cầu.", f"600.000 × 100 Mbit/s = {n(demand_t, 0)} Tbit/s"),
      ("Cung.", f"21,8 × 1 Tbit/s = {n(supply_t, 1)} Tbit/s"),
      ("Tỉ số và phần chia đều.", f"{n(demand_t / supply_t, 2)} lần; {n(supply_t, 1)} Tbit/s / 600.000 = {n(supply_t * 1e6 / 600000, 1)} Mbit/s mỗi thiết bị")],
      f"cầu gấp <b>{n(demand_t / supply_t, 2)}</b> lần cung; chia đều mỗi thiết bị khoảng <b>{n(supply_t * 1e6 / 600000, 1)} Mbit/s</b>.", "Thực tế không phải mọi thiết bị cùng dùng một lúc, nên tỉ lệ này cho thấy vì sao phải chia sẻ chứ không cho biết tốc độ thật. Cung tối đa giả định mọi vệ tinh trong tầm chỉ phục vụ Việt Nam."),
 ],
 widget="budget", study=["19-san-sang-ngan-sach.md"], figs=[("chart-mua.png", "Suy hao riêng do mưa theo tần số (ITU-R P.838-3): tần số càng cao càng suy hao mạnh")], notebook=None,
 quiz=[
  Q("Khái niệm", "84,97% đất liền không có ô Ookla nào. Điều đó có nghĩa là gì?", "Chưa ai chạy Speedtest ở đó; không phải nơi không có mạng", ["Là nơi chắc chắn không có sóng", "Là nơi Starlink bị cấm", "Là nơi mưa quá nhiều"], "Ô chỉ cho biết có phép đo; chỉ 6 trong 453 điểm lưới cách ô đo gần nhất hơn 15 km [S62]."),
  Q("Tính", "Độ sẵn sàng 99,9% là mấy chữ số 9 và mất khoảng bao lâu mỗi năm?", f"3 chữ số 9; khoảng {n(P.downtime_min_year(99.9) / 60, 2)} giờ", [f"9 chữ số 9; khoảng {n(P.downtime_min_year(99.9), 0)} giây", f"3 chữ số 9; khoảng {n(P.downtime_min_year(99.9) / 1440 * 10, 1)} ngày", f"2 chữ số 9; khoảng {n(P.downtime_min_year(99) / 1440, 2)} ngày"], f"−lg(0,001) = 3; 0,001 × 365 × 24 = {n(P.downtime_min_year(99.9) / 60, 2)} giờ."),
  Q("Tính", "Mất 654,25 s trong 18.000 s đo. Độ sẵn sàng khoảng?", f"{n(a_tree, 2)}%", [f"{n(654.25 / 18000 * 100, 2)}%", f"{n(a_car, 2)}%", "99,64%"], f"1 − 654,25/18.000 = {n(a_tree, 2)}%, khoảng {n(P.nines(a_tree), 2)} chữ số 9 [S09, tr. 18]."),
  Q("Khái niệm", "Vì sao tăng dự trữ đường truyền từ 3 dB lên 10 dB làm độ sẵn sàng do mưa tăng?", "Chỉ mưa làm suy hao vượt dự trữ mới gây đứt, mà mưa to càng hiếm", ["Vì dự trữ lớn làm vệ tinh bay thấp hơn, gần thiết bị hơn", "Vì dự trữ lớn làm giảm độ lệch Doppler của tín hiệu", "Vì dự trữ lớn làm giảm cường độ mưa trên đường đi"], "Hà Nội: 99,72% ở 3 dB lên 99,98% ở 10 dB (tự tính theo ITU-R P.618 [S73, tr. 7])."),
  Q("Đọc nguồn", "Trong mô phỏng che khuất 24 giờ, khi nào thiết bị mất liên lạc hàng trăm lần mỗi ngày?", "Khi chỉ còn thấy trời từ góc 65° trở lên", ["Khi trời thoáng từ 35°", "Khi nửa trời phía bắc bị che đến 70°", "Khi trời mưa 90 mm/h"], "Từ 65°: 242 đến 294 lần mỗi ngày, còn 90,31 đến 92,80% (tự tính từ TLE [S21])."),
  Q("Tính", "Cầu 60 Tbit/s, cung tối đa 21,8 Tbit/s. Cầu gấp bao nhiêu lần cung?", f"{n(demand_t / supply_t, 2)} lần", [f"{n(supply_t / demand_t, 2)} lần", f"{n(demand_t - supply_t, 1)} lần", "21,8 lần"], f"60 / 21,8 = {n(demand_t / supply_t, 2)}; vì vậy phải chia sẻ băng thông [S52; S26]."),
  Q("Tính", "Một kênh 240 MHz, SNR 10 dB. Giới hạn Shannon khoảng?", f"{n(sh10, 0)} Mbit/s", [f"{n(240 * 10, 0)} Mbit/s", f"{n(raw, 0)} Mbit/s", f"{n(240 * math.log2(10), 0)} Mbit/s"], f"240 × log₂(1 + 10) = {n(sh10, 1)} Mbit/s; SNR 10 dB nghĩa là tỉ số 10, phải cộng 1 trước khi lấy log."),
  Q("Phân loại", "Vì sao giới hạn Shannon 830 Mbit/s lớn hơn số đo 178 Mbit/s ở Bỉ?", "Shannon là cận trên ở SNR giả định, chưa trừ mã, chia sẻ, thời tiết", ["Vì thiết bị đo ở Bỉ hỏng nên cho số quá thấp", "Vì nhóm đo ở Bỉ dùng băng L thay cho băng Ku", "Vì Shannon tính cho cả chòm sao chứ không một kênh"], "Cận trên lý thuyết và số đo khác loại; không so như hai phép đo [S10, tr. 5]."),
 ], terms=["do-san-sang", "chu-so-9", "du-tru", "shannon", "phan-cuc", "fspl", "mua"]))
