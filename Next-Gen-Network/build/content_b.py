# -*- coding: utf-8 -*-
"""Module 05-08."""
import math
import phys as P
import deck_lib as D
import site_lib as S
n = S.fm
def Q(kind, q, ok, wrongs, ex): return (kind, q, ok, wrongs, ex)
deg = lambda r: r * 180 / math.pi
MODS = []

# ===================================================== M05
st60 = P.steer_deg(60, 0.5); bw0 = deg(0.886 / (16 * 0.5)); bw60 = deg(0.886 / (16 * 0.5 * math.cos(math.radians(st60))))
g_main = P.steer_deg(60, 1.0); g_lobe = math.degrees(math.asin((60 - 360) / 360))
MODS.append(dict(
 id="05", slug="05-mang-pha-da-truy-nhap", title="Ăng-ten mảng pha và chia sẻ đường truyền", short="Mảng pha",
 blurb="Vì sao cần búp sóng hẹp, đổi hướng búp bằng độ lệch pha, nhiều nhà chia chung một vệ tinh thế nào và vệ tinh nào được chọn.",
 items="Ý 3: vệ tinh với mặt đất; ý 4: thiết bị mặt đất", minutes=50, prereq=["02", "04"],
 objectives=["Giải thích vì sao ăng-ten phát đều mọi hướng không đủ bù suy hao, và vì sao búp hẹp phải ngắm đúng.",
             "Suy ra hướng búp của dàn tuyến tính đều từ độ lệch pha giữa các phần tử và tính được ví dụ số.",
             "Kể các chiều để nhiều người dùng chung một đường truyền (thời gian, tần số, không gian, phân cực).",
             "Mô tả hai tầng lập lịch mà bài đo S31 suy ra và nói rõ đây là suy luận từ phép đo, không phải SpaceX công bố."],
 plain="Phát đều mọi hướng thì phần lớn năng lượng bay vào nơi không có ai, trong khi sóng tới vệ tinh đã yếu đi hàng trăm dB (module 04). Vì vậy ăng-ten dồn năng lượng vào một búp hẹp hướng về vệ tinh. Búp hẹp thì phải ngắm đúng, mà vệ tinh thì đang bay và vài phút lại phải đổi sang vệ tinh khác. Quay đĩa bằng motor quá chậm, nên người ta ghép rất nhiều phần tử nhỏ và làm lệch pha tín hiệu giữa chúng: sóng cộng cùng pha ở một hướng và triệt nhau ở hướng khác. Đổi độ lệch pha bằng điện là đổi hướng búp, không bộ phận nào phải quay. Đó là ăng-ten mảng pha điện tử.",
 formulas=[S.formula("Hướng búp chính của dàn tuyến tính đều (kiến thức nền)", r"\sin\theta=\frac{\Delta\varphi}{2\pi\,d/\lambda}", [("Δφ", "độ lệch pha giữa hai phần tử liền kề"), ("d/λ", "khoảng cách phần tử chia cho bước sóng"), ("θ", "góc của búp chính so với pháp tuyến mặt dàn")]),
           S.formula("Độ rộng búp chính, gần đúng cho dàn đều", r"\mathrm{BW}\approx\frac{0{,}886\,\lambda}{N\,d\cos\theta}\ \ (\mathrm{rad})", [("N", "số phần tử"), ("cos θ", "búp nghiêng càng nhiều thì càng rộng ra")])],
 slides=[
  D.cover("Ăng-ten mảng pha và chia sẻ đường truyền", "Búp hẹp, đổi hướng bằng độ lệch pha, nhiều nhà chung một vệ tinh.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 05"),
  D.slide("Vì sao cần búp sóng hẹp", D.ul(["Phát đều mọi hướng: phần lớn năng lượng lãng phí.", "Búp hẹp dồn năng lượng về vệ tinh, bù phần suy hao lớn ở module 04.", "Đổi lại phải <b>ngắm đúng</b>, mà vệ tinh đang bay và vài phút lại phải đổi."], xl=True) + D.callout("info", "Kiến thức nền", "Nguyên lý ăng-ten chưa có nguồn riêng trong bộ tài liệu; hãy đối chiếu giáo trình ăng-ten.")),
  D.slide("Mảng pha: đổi hướng bằng độ lệch pha", D.eqn(r"\sin\theta=\dfrac{\Delta\varphi}{2\pi\,d/\lambda}") + D.ul(["Các phần tử phát cùng tín hiệu, lệch pha đều Δφ.", "Sóng cộng cùng pha theo một hướng, triệt nhau ở hướng khác.", "Đổi Δφ bằng điện là đổi hướng búp, không có bộ phận quay."])),
  D.slide("Một dàn 16 phần tử", D.fig("chart-array.png", 1100, cap=f"Δφ = 60°, d = 0,5λ: búp chính ở {n(st60, 2)}°, rộng cỡ {n(bw60, 1)}° (gần đúng)")),
  D.slide("Mảng pha trong hệ Starlink", D.tbl(["Nơi đặt", "Điều SpaceX công bố"], [["Thiết bị người dùng", "ăng-ten mảng pha điện tử; trường nhìn 110° hoặc 140° tùy phiên bản [S16, phiếu Standard, tr. 3; phiếu Performance, tr. 4]"], ["Vệ tinh", "5 ăng-ten mảng pha băng Ku và 3 ăng-ten hai băng Ka, E [S16, truy cập 26/11/2026]"]], "xl") + D.callout("warn", "Chưa thấy", "Phiếu thiết bị không nêu độ lợi ăng-ten và công suất phát [S16, phiếu Standard, tr. 3].")),
  D.slide("Một vệ tinh, nhiều nhà: chia theo chiều nào", D.tbl(["Chiều tách", "Ý tưởng"], [["Thời gian", "mỗi người một khe"], ["Tần số", "mỗi người một dải"], ["Không gian", "mỗi vùng một chùm tia, vùng xa dùng lại tần số"], ["Phân cực", "hai phân cực độc lập"]], "xl") + f'<p style="font-size:24px">V2: 192 chùm xuống, 144 chùm lên; V3 (thiết kế): 2.048 chùm [S26, truy cập 26/11/2026].</p>'),
  D.slide("Hai tầng lập lịch", D.fig("d02-lap-lich.png", 1060)),
  D.slide("Chọn vệ tinh nào: số đo của S31", D.kv([("35 đến 44", "vệ tinh trong tầm nhìn mỗi khe 15 giây [S31, tr. 4]"), ("22,9°", "vệ tinh được chọn cao hơn vệ tinh không được chọn (trung vị) [S31, tr. 4]"), ("30% → 80%", "chỉ 30% vệ tinh có góc 45° đến 90°, nhưng bộ lập lịch chọn 80% từ khoảng đó [S31, tr. 4]"), ("72,3%", "chọn vệ tinh đang được chiếu sáng khi có cả hai loại [S31, tr. 5]")]) + D.callout("warn", "Giới hạn", "Mẫu đo là bốn thiết bị ở Mỹ và châu Âu, bản arXiv chưa bình duyệt; không suy rộng.")),
  D.endcard("Tự kiểm tra", D.ul(["Vì sao mảng pha không cần quay cơ khí?", "Δφ = 90°, d = 0,5λ thì búp ở hướng nào?", "Hai tầng lập lịch là do ai công bố?"])),
 ],
 examples=[
  S.example(1, "Hướng búp và độ rộng búp", "Dàn 16 phần tử, d = 0,5λ, lệch pha liền kề Δφ = 60°. Búp chính ở hướng nào, rộng cỡ bao nhiêu?", [
      ("Đổi Δφ sang radian và tính sin θ.", f"sin θ = Δφ / (2π·d/λ) = 1,0472 / 3,1416 = {n(math.sin(math.radians(st60)), 4)}"),
      ("Lấy arcsin.", f"θ = {n(st60, 2)}°"),
      ("Độ rộng búp khi chưa nghiêng (θ = 0).", f"BW ≈ 0,886 / (N·d/λ) = 0,886 / 8 = {n(0.886 / 8, 4)} rad = {n(bw0, 2)}°"),
      ("Khi búp nghiêng, chia thêm cho cos θ.", f"BW ≈ {n(bw0, 2)}° / cos({n(st60, 2)}°) = {n(bw60, 2)}°")],
      f"búp chính ở <b>{n(st60, 2)}°</b>, rộng cỡ <b>{n(bw60, 1)}°</b>.", "Nghiêng càng nhiều, búp càng rộng ra; ở góc rất nghiêng độ lợi giảm và búp phụ dễ xuất hiện. Đó là một lý do thiết bị đặt góc ngẩng tối thiểu."),
  S.example(2, "Búp phụ khi phần tử đặt quá xa", "Giữ Δφ = 60° nhưng d = 1,0λ. Có búp phụ không?", [
      ("Búp chính.", f"sin θ = 60° / 360° = {n(60 / 360, 4)} → θ = {n(g_main, 2)}°"),
      ("Pha lặp lại sau mỗi 360°, nên còn nghiệm sin θ = (Δφ − 360°) / 360°.", f"sin θ = (60 − 360) / 360 = {n(-300 / 360, 4)} → θ = {n(g_lobe, 2)}°"),
      ("Nghiệm này có |sin θ| ≤ 1 nên tồn tại thật.", "→ có búp phụ cùng cường độ")],
      f"có búp phụ ở <b>{n(g_lobe, 1)}°</b>, nên d lớn hơn 0,5λ thì dễ có búp phụ.", "Mở công cụ ở mục “Thử tay” và kéo d/λ qua 0,5 để thấy búp phụ xuất hiện."),
  S.example(3, "Đọc số đo chọn vệ tinh của S31", "Bài đo S31 viết chỉ 30% vệ tinh khả dụng có góc ngẩng 45° đến 90°, nhưng bộ lập lịch chọn 80% từ khoảng đó. Điều này nói gì?", [
      ("Nếu chọn ngẫu nhiên, tỉ lệ được chọn từ khoảng ấy sẽ gần bằng tỉ lệ khả dụng.", "kỳ vọng ≈ 30%"),
      ("So với thực tế đo được.", f"80% ÷ 30% = {n(80 / 30, 2)} lần"),
      ("Tác giả giải thích: vệ tinh cao thì gần hơn và tiết kiệm công suất hơn, đồng thời quy định bảo vệ vệ tinh địa tĩnh buộc thiết bị ở vĩ độ cao nhìn lên cao [S31, tr. 4].", "→ lập luận của tác giả, SpaceX không xác nhận")],
      f"bộ lập lịch <b>ưu tiên</b> vệ tinh ở góc cao, mạnh khoảng {n(80 / 30, 1)} lần so với ngẫu nhiên (theo bốn thiết bị đo).", "Đây là suy ra từ phép đo bốn thiết bị ở Mỹ và châu Âu, bản arXiv chưa bình duyệt; không suy rộng thành quy tắc của Starlink."),
 ],
 widget="array", study=["05-ang-ten-va-chia-se.md"], figs=[("h09-mang-pha.svg", "Sơ đồ nguyên lý: trễ pha tăng dần giữa các phần tử làm mặt sóng nghiêng về một hướng"), ("d02-lap-lich.png", "Hai tầng lập lịch theo bài đo S31")], notebook=None,
 quiz=[
  Q("Tính", "Dàn có d = 0,5λ, lệch pha liền kề Δφ = 90°. Búp chính ở hướng nào?", f"{n(P.steer_deg(90, 0.5), 1)}°", [f"{n(P.steer_deg(60, 0.5), 1)}°", f"{n(P.steer_deg(45, 0.5), 1)}°", "90°"], f"sin θ = 90°/(360° × 0,5) = 0,5 → θ = {n(P.steer_deg(90, 0.5), 1)}°. Công thức sin θ = Δφ/(2π·d/λ)."),
  Q("Khái niệm", "Vì sao mảng pha không cần bộ phận quay cơ khí để đổi hướng búp?", "Đổi độ lệch pha giữa các phần tử bằng điện làm đổi hướng nơi sóng cộng cùng pha", ["Vì nó phát đều mọi hướng", "Vì nó dùng laser thay sóng vô tuyến", "Vì vệ tinh tự quay theo thiết bị"], "Sóng cộng cùng pha ở hướng mới sau khi đổi pha; không có phần cơ khí nào chuyển động."),
  Q("Khái niệm", "Búp càng hẹp thì điều nào đúng?", "Độ lợi cao hơn nhưng phải ngắm đúng hướng hơn", ["Độ lợi thấp hơn và dễ ngắm hơn", "Không đổi độ lợi", "Phủ nhiều vệ tinh cùng lúc"], "Dồn năng lượng vào vùng nhỏ thì mạnh hơn nhưng lệch hướng là mất tín hiệu, nên vệ tinh bay nhanh đòi đổi búp liên tục."),
  Q("Tính", "Dàn 16 phần tử, d = 0,5λ, búp thẳng (θ = 0). Độ rộng búp gần đúng là bao nhiêu?", f"khoảng {n(bw0, 1)}°", [f"khoảng {n(bw0 * 2, 1)}°", f"khoảng {n(bw0 / 2, 1)}°", "khoảng 30°"], f"BW ≈ 0,886/(N·d/λ) = 0,886/8 = {n(0.886 / 8, 4)} rad = {n(bw0, 2)}°. Nhiều phần tử hơn thì búp hẹp hơn."),
  Q("Hệ thống", "Cách nào KHÔNG phải một chiều để nhiều người dùng chung một đường truyền?", "Chia theo màu sắc của vỏ thiết bị", ["Chia theo thời gian", "Chia theo tần số", "Chia theo không gian bằng nhiều chùm tia"], "Bốn chiều thường dùng: thời gian, tần số, không gian, phân cực."),
  Q("Đọc nguồn", "SpaceX công bố V2 có 192 chùm xuống và 144 chùm lên, V3 có 2.048 chùm. V3 là gì?", "Thiết kế đã công bố; V3 mới triển khai rất ít, chưa phải thông số của vệ tinh đang phục vụ", ["Số đã đo trên thực tế", "Số do FCC cấp phép", "Số do nhóm tự tính"], "Trang V3 của SpaceX mô tả thiết kế [S26, truy cập 26/11/2026]; ngày 26/11/2026 McDowell ghi V3 chưa chiếc nào ở quỹ đạo vận hành [S15]."),
  Q("Đọc nguồn", "“Bộ điều khiển toàn cầu gán vệ tinh mỗi 15 giây” là loại phát biểu nào?", "Suy ra từ phép đo bốn thiết bị của một nhóm nghiên cứu (bản arXiv), SpaceX không công bố thuật toán", ["Quy định trong giấy phép FCC", "Thông số chính thức của SpaceX", "Số tự tính từ công thức"], "S31 suy ra hai tầng lập lịch từ phép đo và đối chiếu với hồ sơ FCC của SpaceX về bộ lập lịch MAC [S31, tr. 1, 2]."),
  Q("Đọc bảng", "Nếu 30% vệ tinh khả dụng ở góc 45° đến 90° mà 80% lựa chọn rơi vào đó, kết luận hợp lý nhất?", f"Bộ lập lịch ưu tiên vệ tinh ở góc cao, mạnh khoảng {n(80 / 30, 1)} lần so với ngẫu nhiên (theo bốn thiết bị đo)", ["Bộ lập lịch chọn hoàn toàn ngẫu nhiên", "Mọi thiết bị Starlink đều chọn đúng 80% như vậy", "Vệ tinh ở góc thấp không bao giờ được chọn"], "Chỉ nói được về mẫu đo; không suy rộng thành quy tắc cho cả hệ [S31, tr. 4]."),
 ], terms=["mang-pha", "bup-song", "da-truy-nhap", "lap-lich"]))

# ===================================================== M06
d25, d0, d30 = P.doppler_hz(12e9, 550, 25) / 1e3, P.doppler_hz(12e9, 550, 0) / 1e3, P.doppler_hz(12e9, 550, 30) / 1e3
d600 = P.doppler_hz(20e9, 600, 0) / 1e3
vlos = P.v_circ(550) * P.R / (P.R + 550) * math.cos(math.radians(25))
MODS.append(dict(
 id="06", slug="06-doppler-chuyen-giao", title="Doppler và chuyển vệ tinh phục vụ", short="Doppler",
 blurb="Vì sao vệ tinh bay làm lệch tần số, vài trăm kHz có lớn không, và câu bẫy: có đúng là cứ 15 giây thiết bị lại đổi vệ tinh không?",
 items="Ý 3: vấn đề khi vệ tinh chuyển động", minutes=60, prereq=["02", "05"],
 objectives=["Giải thích Doppler bằng thành phần vận tốc dọc đường nối và tính độ lệch tần ở một góc ngẩng cho trước.",
             "So độ lệch với khoảng cách giữa các sóng mang con để thấy vì sao nó là chuyện lớn.",
             "Đối chiếu công thức của nhóm với bảng của 3GPP và nói được mức chênh.",
             "Trả lời câu bẫy về nhịp 15 giây bằng bốn nguồn, không nói quá."],
 plain=f"Còi xe cứu thương nghe cao hơn khi lại gần và thấp hơn khi đi xa. Vệ tinh cũng vậy với sóng vô tuyến: lại gần thì tần số thu được cao hơn, đi xa thì thấp hơn. Chỉ phần vận tốc <b>dọc theo đường nối</b> mới tính, nên khi vệ tinh ngay trên đầu, độ lệch gần bằng không và đổi dấu. Ở 12 GHz và 550 km, độ lệch lớn nhất cỡ {n(d25, 0)} kHz. Nghe nhỏ so với 12 GHz (khoảng {n(d25 * 1e3 / 12e9 * 1e6, 0)} phần triệu), nhưng đường truyền chia thành nhiều sóng mang con sát nhau, nên điều quan trọng là so với khoảng cách giữa chúng. Vệ tinh lặn sau vài phút nên còn phải chuyển sang vệ tinh khác; phép đo thấy nhịp 15 giây, nhưng chưa thể nói lần nào cũng đổi vệ tinh.",
 formulas=[S.formula("Dịch tần do vệ tinh không địa tĩnh, dạng đóng của 3GPP [S35, tr. 41, 42]", r"f_d=\frac{f_0}{c}\,\omega\,R\cos e=\frac{f_0}{c}\,v\,\frac{R}{R+h}\cos e", [("f₀", "tần số mang"), ("ω", "vận tốc góc của vệ tinh; v = ω(R+h)"), ("e", "góc ngẩng"), ("dấu", "dương khi vệ tinh lại gần, âm khi ra xa")]),
           S.formula("Tỉ lệ với khoảng cách sóng mang con", r"\text{tỉ lệ}=\frac{f_d}{\Delta f_{\text{con}}},\qquad \Delta f_{\text{con}}=234{,}375\ \text{kHz}\ \ [S02,\ tr.\ 11]", [("Δf_con", "khoảng cách giữa các sóng mang con ở đường xuống Ku do nhóm UT Austin suy ra, chỉ so được ở 12 GHz")])],
 slides=[
  D.cover("Doppler và chuyển vệ tinh phục vụ", "Dịch tần khi vệ tinh bay, và câu bẫy nhịp 15 giây.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 06"),
  D.slide("Doppler: vì sao lệch tần", D.bigq("Lại gần thì tần số thu cao hơn, đi xa thì thấp hơn.") + D.ul(["Chỉ thành phần vận tốc <b>dọc đường nối</b> mới tính.", "Ngay trên đầu: độ lệch gần bằng không và đổi dấu.", "Gần chân trời: độ lệch lớn nhất."])),
  D.slide("Công thức và số cho Starlink", D.eqn(r"f_d=\dfrac{f_0}{c}\,v\,\dfrac{R}{R+h}\cos e") + D.kv([("12 GHz, 550 km, e = 25°", f"{n(d25, 1)} kHz"), ("cận trên hình học, e = 0°", f"{n(d0, 1)} kHz"), ("e = 30°", f"{n(d30, 1)} kHz")]) + '<p style="font-size:22px">Nhóm tự tính; bỏ qua Trái Đất tự quay [S35, tr. 41, 42].</p>'),
  D.slide("Doppler theo thời gian", D.fig("chart-doppler.png", 1080)),
  D.slide("Vài trăm kHz vẫn là chuyện lớn", D.cards([("Nhỏ so với tần số mang", f"{n(d25 * 1e3 / 12e9 * 1e6, 0)} phần triệu của 12 GHz."), ("Lớn so với sóng mang con", f"{n(d25 / 234.375, 2)} lần khoảng cách 234,375 kHz giữa các sóng mang con [S02, tr. 11]."), ("Còn co giãn thời gian", "Với kênh rộng, S02 nói phải mô hình cả co giãn thời gian của tín hiệu [S02, tr. 3].")], 3)),
  D.slide("Đối chiếu với bảng của 3GPP", D.tbl(["", "3GPP, vệ tinh 600 km", "Nhóm tự tính, 600 km"], [["20 GHz, tại chân trời", "±480 kHz (0,0024% tần số mang) [S35, tr. 42]", f"{n(d600, 1)} kHz"], ["Chênh", "", f"{n((480 - d600) / 480 * 100, 1)}% thấp hơn"]], "xl") + D.callout("warn", "Cùng cỡ, chưa khớp hẳn", "Nhóm chưa xác định nguyên nhân chênh; chưa dùng số này để khẳng định điều gì khác.")),
  D.slide("Nhịp 15 giây: bốn góc nhìn", D.tbl(["Nguồn", "Điều thấy"], [["S09 (dẫn bài trước)", "chuyển đều ở giây 12, 27, 42, 57; nhưng không phải lần nào cũng đổi vệ tinh"], ["S08 (đo một nơi)", "hai vùng trễ tăng vọt khoảng 140 ms và 75 ms mỗi chu kỳ"], ["S04 (che để chỉ còn một vệ tinh)", "RTT vẫn đổi giữa các chu kỳ"], ["S31 (nhận ra vệ tinh phục vụ)", "bộ điều khiển toàn cầu gán vệ tinh mỗi 15 giây"]])),
  D.slide("Câu bẫy: cứ 15 giây đổi vệ tinh?", D.bigq("Cứ 15 giây thiết bị lại đổi sang vệ tinh khác, đúng không?") + D.callout("good", "Trả lời an toàn", "Có nhịp 15 giây rõ ràng trong phép đo. Có bài suy ra mạng <b>gán</b> vệ tinh theo nhịp đó. Chưa thể nói lần nào cũng đổi vệ tinh.") + D.ul(["Bốn nguồn, bốn góc nhìn: S09, S08, S04, S31.", "Gán lại theo nhịp chưa có nghĩa lần nào cũng ra vệ tinh khác."])),
  D.slide("Khi bị che", D.kv([("Cầu", "làm mất kết nối khoảng 1 giây và đổi chùm [S09, tr. 6, 12]"), ("Biển báo lớn", "tải xuống giảm mạnh khoảng 3 giây nhưng thiết bị giữ chùm [S09, tr. 12]"), ("Liên kết suy giảm", "thiết bị có thể nhiều lần thử chuyển chùm sang vệ tinh khác [S09, tr. 1]"), ("SKY_SEARCH", "chiếm 45,175% thời gian mất kết nối của thiết bị di động, 22,655% ở thiết bị đứng yên bị cây che [S09, tr. 6, 11, 18]")]) + D.callout("warn", "Giới hạn", "S09 là bản tiền in, ca minh họa và thử nghiệm nhỏ; không kết luận di chuyển tốt hay xấu hơn.")),
  D.endcard("Tự kiểm tra", D.ul(["Doppler lớn nhất ở góc ngẩng nào?", "253 kHz so với khoảng cách sóng mang con là bao nhiêu lần?", "Nói thế nào về nhịp 15 giây mà không nói quá?"])),
 ],
 examples=[
  S.example(1, "Doppler ở góc ngẩng 25°", "Vệ tinh ở 550 km, sóng mang 12 GHz, thiết bị nhìn vệ tinh ở góc ngẩng 25°. Dịch tần lớn nhất?", [
      ("Tốc độ quỹ đạo từ module 02.", f"v = {n(P.v_circ(550), 3)} km/s"),
      ("Vận tốc dọc đường nối: chiếu theo hình học, v·R/(R+h)·cos e.", f"v_dọc = {n(P.v_circ(550), 3)} × {n(P.R / (P.R + 550), 4)} × {n(math.cos(math.radians(25)), 4)} = {n(vlos, 3)} km/s"),
      ("Dịch tần f_d = f₀·v_dọc / c.", f"f_d = 12×10⁹ × {n(vlos, 3)} / 299.792,458 = {n(d25 * 1e3, 0)} Hz"),
      ("Đổi đơn vị.", f"{n(d25, 1)} kHz")],
      f"khoảng <b>{n(d25, 1)} kHz</b> (cộng khi lại gần, trừ khi ra xa).", "Giả định: quỹ đạo tròn, thiết bị đứng yên, bỏ qua Trái Đất tự quay và sai lệch đồng hồ. Số này nhóm tự tính; S02, S08, S09 không nêu Doppler của Starlink bằng Hz."),
  S.example(2, "So với khoảng cách sóng mang con", "Đường xuống Ku chia sóng mang con cách nhau 234,375 kHz. Độ lệch ở ví dụ 1 bằng bao nhiêu lần khoảng đó?", [
      ("Chia.", f"{n(d25, 1)} ÷ 234,375 = {n(d25 / 234.375, 3)}"),
      ("Tỉ lệ với tần số mang.", f"{n(d25 * 1e3, 0)} ÷ 12×10⁹ = {n(d25 * 1e3 / 12e9 * 1e6, 1)} phần triệu")],
      f"độ lệch bằng khoảng <b>{n(d25 / 234.375, 2)}</b> lần khoảng cách sóng mang con, dù chỉ cỡ {n(d25 * 1e3 / 12e9 * 1e6, 0)} phần triệu của tần số mang.", "Điều quan trọng với OFDM là so với khoảng cách sóng mang con, không phải so với tần số mang. Khoảng 234,375 kHz do nhóm UT Austin suy ra từ tín hiệu thu, không phải SpaceX công bố [S02, tr. 11]."),
  S.example(3, "Đối chiếu độc lập với 3GPP", "3GPP nêu Doppler tối đa cho vệ tinh 600 km ở 20 GHz là ±480 kHz. Công thức của nhóm cho bao nhiêu?", [
      ("Tốc độ và hệ số hình học ở 600 km.", f"v = {n(P.v_circ(600), 3)} km/s; R/(R+h) = {n(P.R / (P.R + 600), 4)}"),
      ("Tại chân trời (e = 0°) độ lệch lớn nhất.", f"f_d = 20×10⁹ × {n(P.v_circ(600) * P.R / (P.R + 600), 3)} / 299.792,458 = {n(d600, 1)} kHz"),
      ("So với số của 3GPP.", f"(480 − {n(d600, 1)}) ÷ 480 = {n((480 - d600) / 480 * 100, 1)}%")],
      f"nhóm tính được <b>{n(d600, 1)} kHz</b>, thấp hơn khoảng {n((480 - d600) / 480 * 100, 0)}% so với ±480 kHz của 3GPP.", "Cùng cỡ nhưng chưa khớp tuyệt đối. Nhóm chưa xác định nguyên nhân (3GPP có thể dùng hình học và làm tròn tốc độ khác); nên coi hai số là đối chiếu về cỡ độ lớn [S35, tr. 42]."),
 ],
 widget="doppler", study=["06-chuyen-dong.md"], figs=[("h12-15-giay.svg", "Trục 15 giây và bốn góc nhìn của các bài đo"), ("h11-doppler.svg", "Doppler trong một lượt vệ tinh bay qua đỉnh đầu (12 GHz, 550 km)")], notebook="06_doppler.ipynb",
 quiz=[
  Q("Tính", "Doppler lớn nhất ở 12 GHz, 550 km, góc ngẩng 25° cỡ bao nhiêu?", f"khoảng {n(d25, 0)} kHz", [f"khoảng {n(d25 / 10, 0)} kHz", f"khoảng {n(d25 * 10, 0)} kHz", f"khoảng {n(d25 * 1e3 / 1e6, 0)} MHz"], f"f_d = f₀·v·R/(R+h)·cos e / c = {n(d25, 1)} kHz."),
  Q("Khái niệm", "Vì sao Doppler gần bằng không khi vệ tinh ở ngay trên đầu?", "Lúc đó vận tốc vuông góc với đường nối, thành phần dọc đường nối bằng không và đổi dấu", ["Vì vệ tinh dừng lại", "Vì sóng không đi thẳng đứng được", "Vì Trái Đất che mất tín hiệu"], "Chỉ thành phần vận tốc dọc đường nối gây dịch tần; cực đại ở chân trời."),
  Q("Tính", f"Độ lệch {n(d25, 1)} kHz bằng khoảng bao nhiêu lần khoảng cách sóng mang con 234,375 kHz?", f"khoảng {n(d25 / 234.375, 2)} lần", [f"khoảng {n(d25 / 234.375 / 10, 2)} lần", f"khoảng {n(d25 / 234.375 * 5, 1)} lần", "khoảng 0,001 lần"], "Tỉ lệ f_d/Δf_con quyết định độ khó với OFDM, không phải tỉ lệ với 12 GHz."),
  Q("Đọc nguồn", "Khoảng cách sóng mang con 234,375 kHz là gì?", "Do nhóm UT Austin suy ra từ tín hiệu thu đường xuống Ku, không phải SpaceX công bố", ["Số SpaceX công bố trong hồ sơ FCC", "Số do 3GPP quy định cho mọi vệ tinh", "Số nhóm tự tính từ công thức quỹ đạo"], "S02 nhận dạng mù tín hiệu bằng ăng-ten parabol 90 cm, kiểm trên vệ tinh bản 0.9, 1.0, 1.5 [S02, tr. 1, 11]."),
  Q("Đọc nguồn", "Số Doppler bằng Hz trong module này là loại số nào?", "Số tự tính từ công thức, S02, S08, S09 không nêu số Doppler của Starlink", ["Số đo của SpaceX", "Số công bố của FCC", "Số do S08 đo"], "Công thức dạng đóng của 3GPP cho dịch tần theo góc ngẩng [S35, tr. 41, 42]; ba bài đo không có Doppler bằng Hz."),
  Q("Bẫy", "Câu nào về nhịp 15 giây là AN TOÀN để nói với cô?", "Có nhịp 15 giây trong phép đo và có bài suy ra mạng gán vệ tinh theo nhịp đó; chưa thể nói lần nào cũng đổi vệ tinh", ["Cứ 15 giây thiết bị đổi sang vệ tinh khác", "Nhịp 15 giây chỉ là lỗi đo", "SpaceX đã công bố chính xác lịch đổi vệ tinh"], "S09 dẫn bài trước nhưng cũng dẫn Liu: không phải lần nào cũng đổi [S09, tr. 2, 16]; S04 bác “RTT đổi do chuyển vệ tinh” nhưng gợi ý gán vệ tinh hoặc tần số mới mỗi 15 giây [S04, tr. 7]."),
  Q("Đọc nguồn", "Hai vùng trễ khoảng 140 ms và 75 ms mỗi chu kỳ 15 giây mà S08 nêu là gì?", "Độ dài của hai vùng biên có trễ tăng vọt, không phải độ lớn phần trễ tăng; đo ở một địa điểm", ["Độ lớn phần trễ tăng thêm", "Số liệu trung bình toàn cầu", "Thời gian một lần đổi vệ tinh"], "Đỉnh trễ đường lên trung bình khoảng 74 ms trên mức trung bình; S08 chưa bình duyệt, đo tại ĐH Aalborg [S08, tr. 1, 8]."),
  Q("Tính", "So công thức nhóm ở 600 km, 20 GHz, tại chân trời với ±480 kHz của 3GPP thì kết quả là?", f"{n(d600, 0)} kHz, thấp hơn khoảng {n((480 - d600) / 480 * 100, 0)}%", ["480 kHz, trùng khớp tuyệt đối", f"{n(d600 * 2, 0)} kHz, cao hơn gấp đôi", "0 kHz vì ở chân trời"], "Cùng cỡ độ lớn nhưng không khớp tuyệt đối; nhóm chưa xác định nguyên nhân [S35, tr. 42]."),
 ], terms=["doppler", "ofdm", "chuyen-giao", "15-giay"]))

# ===================================================== M07
d_vac, d_fib = P.oneway_ms(3000), P.oneway_ms(3000) * 1.47
def dstar(h, sf, ss): return 2 * h / (1.47 * sf - ss)
MODS.append(dict(
 id="07", slug="07-duong-di-laser", title="Gói tin đi đâu: chuyển tiếp, laser và trạm cổng", short="Gói tin, laser",
 blurb="Vệ tinh làm gì với tín hiệu, vì sao cần laser giữa vệ tinh, đường vòng lên trời có thể nhanh hơn cáp quang không, và vì sao traceroute không thấy vệ tinh.",
 items="Ý 2: giao tiếp giữa vệ tinh", minutes=55, prereq=["02", "04"],
 objectives=["Phân biệt tải trọng trong suốt và tái sinh, và liên hệ với kiến trúc bent-pipe và laser.",
             "Giải thích vì sao cần liên kết giữa vệ tinh khi không có trạm cổng trong tầm.",
             "Tính điểm hòa vốn giữa đường qua vệ tinh và đường cáp quang bằng mô hình đồ chơi và nói rõ giới hạn của nó.",
             "Đọc bảng số laser (công bố, tóm tắt hội nghị, giả định) mà không trộn lẫn."],
 plain=f"Vệ tinh nhận được tín hiệu của bạn thì làm được hai mức: chỉ như một tấm gương có khuếch đại (trong suốt), hoặc giải mã ra bit rồi chọn đường gửi tiếp như một bộ định tuyến trên trời (tái sinh). Nếu bạn ở giữa biển, không có trạm cổng nào trong tầm của vệ tinh, các vệ tinh phải chuyền tay nhau qua laser cho tới khi một vệ tinh thấy trạm cổng. Ánh sáng đi trong chân không nhanh hơn trong sợi quang khoảng 47%, nên đường vòng lên trời có thể thắng cáp quang khi đủ xa; nhưng mô phỏng không phải đo, và đo ở Vancouver năm 2022 thì trễ <b>cao hơn</b> cáp 10%.",
 formulas=[S.formula("Thời gian một chiều: sợi quang so với vệ tinh (mô hình đồ chơi)", r"t_{\text{quang}}=\frac{1{,}47\,s_f\,d}{c},\qquad t_{\text{vệ tinh}}=\frac{s_s\,d+2h}{c}", [("d", "quãng đường mặt đất"), ("s_f, s_s", "hệ số ngoằn ngoèo của cáp và của đường laser"), ("1,47", "ánh sáng trong chân không nhanh hơn trong thủy tinh khoảng 47% [S03, tr. 1]")]),
           S.formula("Quãng đường hòa vốn", r"d^{*}=\frac{2h}{1{,}47\,s_f-s_s}", [("điều kiện", "chỉ tồn tại khi mẫu số dương; với d > d* đường qua vệ tinh nhanh hơn trong mô hình này")])],
 slides=[
  D.cover("Gói tin đi đâu: chuyển tiếp, laser và trạm cổng", "Vệ tinh làm gì với tín hiệu, và vì sao cần laser.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 07"),
  D.slide("Trong suốt hay tái sinh", D.tbl(["Tải trọng", "Làm gì", "Hệ quả"], [["Trong suốt", "lọc, đổi tần, khuếch đại; dạng sóng không đổi", "mọi xử lý ở trạm cổng"], ["Tái sinh", "còn giải mã, chuyển mạch hoặc định tuyến", "như trạm gốc trên vệ tinh"]], "xl") + '<p style="font-size:23px">Theo 3GPP, liên kết giữa vệ tinh là tùy chọn, cần tải trọng tái sinh, có thể dùng vô tuyến hoặc quang [S34, tr. 16].</p>'),
  D.slide("Một chặng so với chuyển tiếp qua laser", D.cards([("Một chặng (bent-pipe)", "Dùng được khi thiết bị và trạm cổng cùng trong vùng phủ một vệ tinh [S04, tr. 2]. S06 cho rằng hai bên không nên cách quá khoảng 1.000 km [S06, tr. 3]."), ("Chuyển tiếp qua laser", "Nếu một vệ tinh không phủ được cả hai, các vệ tinh chuyển tiếp cho nhau qua laser, đường vẫn kết thúc ở trạm cổng [S04, tr. 2; S05, tr. 2].")], 2)),
  D.slide("Laser giữa vệ tinh: vì sao, cái khó", D.cards([("Vì sao", "Ngoài khí quyển không có mây mưa cản ánh sáng; tia hẹp dồn năng lượng."), ("Cái khó", "Hai bên đều đang bay: phải bắt, bám và chịu rung."), ("SpaceX nói", "Cải tiến giảm rung tia, tăng cự ly và bắt liên kết nhanh hơn [S39, tr. 27].")], 3) + D.callout("info", "Kiến thức nền", "So sánh bước sóng chưa có nguồn riêng trong bộ tài liệu.")),
  D.slide("Số laser: công bố và giả định", D.tbl(["", "SpaceX công bố", "Giả định, tóm tắt"], [["Laser mỗi vệ tinh", "3 [S16]", "Handley 2018: giả định 5 [S03, tr. 1]"], ["Tốc độ", "tối đa 200 Gbit/s, không ghi mỗi liên kết [S16]", "100 Gbit/s mỗi đầu cuối (tóm tắt hội nghị 2024) [S13]"], ["Quy mô", "hơn 23.000 laser đến 31/3/2026 [S28]", "hơn 5.000 đầu cuối (2024) [S13]"], ["V3 (thiết kế)", "6 laser loại 400 gigabit [S26]", ""]])),
  D.slide("Đường vòng có thể nhanh hơn cáp quang?", D.kv([("47%", "ánh sáng trong chân không nhanh hơn trong thủy tinh [S03, tr. 1]"), ("3.000 km", f"chân không {n(d_vac, 1)} ms, sợi quang {n(d_fib, 1)} ms (đường thẳng minh họa)"), ("Mô phỏng", "có thể nhanh hơn cáp khi xa trên khoảng 3.000 km [S03, tr. 1]"), ("Đo thật", "Vancouver 2022: trễ cao hơn cáp 10% [S06, tr. 6]")]) + D.callout("warn", "Mô phỏng không phải đo", "Cấu hình và số laser của Handley là giả định năm 2018.")),
  D.slide("Gói tin qua các tầng", D.fig("d04-goi-tin-tang-ip.png", 1060)),
  D.slide("Laser đã bật thật chưa", D.tbl(["Thời điểm", "Quan sát"], [["Đầu 2022, Bỉ", "bài preprint suy ra liên kết giữa vệ tinh chưa bật [S10, tr. 3]"], ["Giữa 2023", "chưa phải vệ tinh nào cũng có hoặc bật [S05, tr. 2]"], ["12/2022 đến 9/2023, Reunion", "S04 suy ra đường đi dùng liên kết này [S04, tr. 3, 7]"]], "xl")),
  D.endcard("Tự kiểm tra", D.ul(["Tải trọng trong suốt khác tái sinh thế nào?", "“200 Gbit/s mỗi laser” sai ở đâu?", "Mô phỏng 2018 và đo 2022 nói gì về cáp quang?"])),
 ],
 examples=[
  S.example(1, "Ánh sáng đi 3.000 km", "So thời gian ánh sáng đi 3.000 km đường thẳng trong chân không và trong sợi quang.", [
      ("Chân không.", f"t = 3.000 / 299.792,458 = {n(d_vac, 2)} ms"),
      ("Sợi quang chậm hơn 1,47 lần (chân không nhanh hơn 47% [S03, tr. 1]).", f"t = {n(d_vac, 2)} × 1,47 = {n(d_fib, 2)} ms"),
      ("Hiệu.", f"{n(d_fib, 1)} − {n(d_vac, 1)} = {n(d_fib - d_vac, 1)} ms")],
      f"chân không <b>{n(d_vac, 1)} ms</b>, sợi quang <b>{n(d_fib, 1)} ms</b>; chênh {n(d_fib - d_vac, 1)} ms một chiều.", "Đây là đường thẳng minh họa. Cáp thật ngoằn ngoèo hơn, nhưng đường vệ tinh cũng phải đi lên và xuống."),
  S.example(2, "Quãng đường hòa vốn", "Vệ tinh ở 550 km. Từ khoảng cách nào đường qua vệ tinh nhanh hơn cáp quang, theo mô hình đồ chơi?", [
      ("Mô hình: cáp ngoằn ngoèo s_f, laser dài thêm s_s, cộng 2h cho đường lên và xuống.", "d* = 2h / (1,47·s_f − s_s)"),
      ("Lý tưởng s_f = 1, s_s = 1.", f"d* = 1.100 / 0,47 = {n(dstar(550, 1, 1), 0)} km"),
      ("Cáp ngoằn ngoèo hơn (s_f = 1,3), laser dài thêm 10% (s_s = 1,1).", f"d* = 1.100 / (1,911 − 1,1) = {n(dstar(550, 1.3, 1.1), 0)} km"),
      ("Cáp thẳng (s_f = 1) nhưng laser dài thêm 30% (s_s = 1,3).", f"d* = 1.100 / 0,17 = {n(dstar(550, 1, 1.3), 0)} km")],
      f"d* từ khoảng <b>{n(dstar(550, 1.3, 1.1), 0)} km</b> tới <b>{n(dstar(550, 1, 1.3), 0)} km</b> tùy giả định; lý tưởng {n(dstar(550, 1, 1), 0)} km.", "Kết quả rất nhạy với hệ số ngoằn ngoèo, nên không có một con số “vệ tinh nhanh hơn từ X km”. Mô hình bỏ mọi xử lý, xếp hàng và độ nghiêng. Handley nêu khoảng 3.000 km từ mô phỏng của ông [S03, tr. 1]."),
  S.example(3, "Đọc một dòng nói về laser", "Bài báo nói “mỗi laser của Starlink chạy 200 Gbit/s”. Đúng không?", [
      ("Trang kỹ thuật của SpaceX viết gì? “3 laser mỗi vệ tinh, hoạt động tới 200 Gbit/s”, không ghi mỗi liên kết hay thế hệ [S16].", "→ 200 Gbit/s không gắn với “mỗi laser”"),
      ("Tóm tắt hội nghị 2024: 100 Gbit/s mỗi đầu cuối quang, chỉ đọc được tóm tắt [S13].", "→ một con số khác, khác nguồn và khác năm"),
      ("Handley 2018: 5 laser, giả định cho mô phỏng [S03, tr. 1].", "→ không phải số thật")],
      "câu đó nói quá: nguồn không ghi 200 Gbit/s là tốc độ mỗi laser.", "Ba con số này không so trực tiếp được vì khác thời điểm, cách gọi và loại phát biểu."),
 ],
 widget="latency", study=["07-duong-di-va-laser.md"], figs=[("d04-goi-tin-tang-ip.png", "Gói tin đi qua các tầng; vệ tinh không hiện ở tầng IP"), ("h13-bent-pipe-isl.svg", "Một chặng so với chuyển tiếp qua laser giữa các vệ tinh")], notebook="07_duong_di_laser.ipynb",
 quiz=[
  Q("Khái niệm", "Tải trọng trong suốt khác tái sinh ở điểm nào?", "Trong suốt chỉ lọc, đổi tần, khuếch đại; tái sinh còn giải mã và chuyển mạch hoặc định tuyến", ["Trong suốt dùng laser, tái sinh dùng vô tuyến", "Trong suốt luôn ở địa tĩnh, tái sinh ở quỹ đạo thấp", "Không khác nhau"], "Định nghĩa của 3GPP; liên kết giữa vệ tinh cần tải trọng tái sinh [S34, tr. 16]."),
  Q("Hệ thống", "Khi nào cần liên kết giữa vệ tinh để đưa dữ liệu ra Internet?", "Khi không có trạm cổng nào nằm trong vùng phủ của vệ tinh phục vụ", ["Mọi lúc, vì vệ tinh không nối được với trạm cổng", "Chỉ khi trời mưa", "Chỉ với vệ tinh địa tĩnh"], "Một chặng chỉ dùng được khi thiết bị và trạm cổng cùng trong vùng phủ một vệ tinh [S04, tr. 2]."),
  Q("Tính", "Ánh sáng đi 3.000 km trong sợi quang (chậm hơn chân không 1,47 lần) mất khoảng?", f"{n(d_fib, 1)} ms", [f"{n(d_vac, 1)} ms", f"{n(d_fib * 2, 1)} ms", f"{n(d_vac / 1.47, 1)} ms"], f"3.000/299.792,458 × 1,47 = {n(d_fib, 2)} ms. {n(d_vac, 1)} ms là trong chân không."),
  Q("Tính", "Mô hình đồ chơi (s_f = 1, s_s = 1, h = 550 km): quãng đường hòa vốn d* là?", f"khoảng {n(dstar(550, 1, 1), 0)} km", [f"khoảng {n(550 * 2, 0)} km", "khoảng 3.000 km", f"khoảng {n(dstar(550, 1, 1) * 2, 0)} km"], f"d* = 2h/(1,47·s_f − s_s) = 1.100/0,47 = {n(dstar(550, 1, 1), 0)} km. Kết quả đổi mạnh theo s_f và s_s."),
  Q("Đọc nguồn", "Nói “mỗi laser của Starlink chạy 200 Gbit/s” là?", "Nói quá: trang SpaceX ghi “3 laser, tối đa 200 Gbit/s”, không ghi mỗi liên kết", ["Đúng, theo trang kỹ thuật của SpaceX", "Đúng, theo FCC", "Sai vì laser chỉ chạy 100 Gbit/s"], "Trang Technology viết “each satellite contains 3 space lasers operating at up to 200 Gbps” [S16, truy cập 26/11/2026]; 100 Gbit/s là của tóm tắt hội nghị [S13]."),
  Q("Đọc nguồn", "Handley (2018) dùng 5 laser mỗi vệ tinh. Đó là?", "Giả định cho mô phỏng, suy từ phần mảnh vụn của hồ sơ, không phải số vệ tinh thật", ["Số SpaceX công bố năm 2026", "Số đo của McDowell", "Thông số trong giấy phép Gen2"], "Bài chỉ mô hình hóa độ trễ do tô pô và tốc độ ánh sáng, không mô hình dung lượng [S03, tr. 1, 2]."),
  Q("Đọc nguồn", "Đo thật ở Vancouver (2022) tới các vùng máy chủ đám mây cho thấy so với mạng cáp?", "Độ trễ trung bình cao hơn mạng cáp khoảng 10%", ["Thấp hơn mạng cáp 47%", "Bằng nhau", "Thấp hơn mạng cáp khoảng 10%"], "Bản tiền in S06; một nơi, năm 2022, trước khi nhiều laser được bật [S06, tr. 6]."),
  Q("Khái niệm", "Vì sao traceroute không thấy chặng vệ tinh?", "Vệ tinh không hiện ra ở tầng IP; traceroute chỉ thấy các nút định tuyến IP", ["Vì vệ tinh tắt khi có traceroute", "Vì traceroute bị cấm trên Starlink", "Vì vệ tinh nằm ngoài Internet"], "Theo S05, vệ tinh không hiện ra ở tầng IP [S05, tr. 2]."),
 ], terms=["bent-pipe", "isl", "trong-suot", "tai-sinh", "cgnat", "traceroute"]))

# ===================================================== M08
A = 2 * 4.1 * 12.8; PW = P.solar_kw(A, 0.22, 0.9); T485 = P.period_min(485)
MODS.append(dict(
 id="08", slug="08-nang-luong", title="Năng lượng: pin mặt trời, bóng tối, ắc quy", short="Năng lượng",
 blurb="Điện để làm gì, ước tính công suất pin từ bốn con số, bóng tối mỗi vòng dài bao lâu, ắc quy làm việc nặng cỡ nào, và SpaceX công bố gì, chưa công bố gì.",
 items="Ý 1: năng lượng", minutes=65, prereq=["02"],
 objectives=["Kể được các việc tiêu điện trên vệ tinh và nguồn cấp: pin mặt trời, ắc quy.",
             f"Ước tính công suất pin từ diện tích, bức xạ, hiệu suất, hệ số lấp, và nói đúng đây là ước tính của bên ngoài (khoảng {n(PW, 0)} kW cho V2 Mini).",
             "Tính phần vòng trong bóng tối từ độ cao và góc β, số chu kỳ sạc xả và điện ắc quy phải cấp.",
             "Phân biệt bốn loại điều có trong bài: SpaceX công bố, bên khác ước tính, nhóm tự tính, và điều chưa thấy số."],
 plain=f"Trên trời không có ổ cắm, nên điện duy nhất đủ dùng lâu dài là Mặt Trời, kèm ắc quy để dùng lúc vệ tinh chui vào bóng Trái Đất. Quỹ đạo thấp có chu kỳ ngắn, nên cứ khoảng {n(T485, 0)} phút lại có một lần sáng rồi tối: ở 485 km, lúc tối nhất mỗi vòng có khoảng {n(P.dark_minutes(485), 1)} phút trong bóng. Vì thế ắc quy bị sạc xả rất nhiều lần, tối đa khoảng {n(P.orbits_per_day(485) * 365.25 * 5, 0)} lần trong 5 năm. SpaceX công bố vệ tinh có hai tấm pin và ắc quy, nhưng <b>chưa</b> công bố công suất. Một nhóm của Google ước tính V2 Mini khoảng {n(PW, 0)} kW từ diện tích pin; đó là ước tính, không phải số của SpaceX.",
 formulas=[S.formula("Công suất pin khi được chiếu sáng", r"P_{\text{pin}}=A\cdot G\cdot\eta\cdot\kappa", [("A", "diện tích pin (m²)"), ("G", "bức xạ Mặt Trời, 1,361 kW/m² [S29, tr. 12]"), ("η", "hiệu suất tế bào, giả định 22% [S29, tr. 12]"), ("κ", "hệ số lấp tế bào, giả định 90% [S29, tr. 12]")]),
           S.formula("Phần vòng trong bóng tối, bóng trụ [S33, tr. 137 đến 139]", r"f_{\text{tối}}=\frac{1}{\pi}\arcsin\sqrt{\frac{(R/(R+h))^{2}-\sin^{2}\beta}{\cos^{2}\beta}}", [("β", "góc giữa mặt phẳng quỹ đạo và hướng Mặt Trời"), ("β ≥ β*", "với β* = arcsin(R/(R+h)) không còn bóng tối"), ("β = 0", "f = arcsin(R/(R+h))/π, đoạn tối dài nhất")]),
           S.formula("Điện ắc quy phải cấp", r"E_{\text{ắc quy}}=P_{\text{tải}}\cdot t_{\text{tối}},\qquad C=\frac{E_{\text{ắc quy}}}{\mathrm{DoD}}", [("t_tối", "thời gian trong bóng tối mỗi vòng"), ("DoD", "độ xả sâu cho phép; xả nông thì pin bền hơn nhưng to hơn (giả định dạy học)")])],
 slides=[
  D.cover("Năng lượng: pin mặt trời, bóng tối, ắc quy", "Điện từ đâu, tiêu vào đâu, ban đêm thì sao.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 08"),
  D.slide("Điện để làm gì", D.cards([("Liên lạc", "ăng-ten vô tuyến, laser, xử lý tín hiệu"), ("Giữ tư thế", "bánh đà phản lực, cảm biến sao [S16]"), ("Đẩy", "động cơ Hall argon: nâng, giữ, né, hạ quỹ đạo"), ("Giữ nhiệt", "giữ thiết bị trong ngưỡng làm việc")], 2) + '<p style="font-size:22px">SpaceX chưa công bố mỗi phần dùng bao nhiêu watt.</p>'),
  D.slide("Pin mặt trời và ắc quy", D.fig("d07-chu-ky-nang-luong.png", 1060)),
  D.slide("Ước tính công suất pin: bốn con số", D.tbl(["Con số", "Giá trị", "Ai nói"], [["Diện tích hai tấm (V2 Mini)", f"{n(A, 2)} m²", "tự nhân từ 4,1 × 12,8 m mỗi tấm [S30, tr. 3]"], ["Bức xạ Mặt Trời", "1,361 kW/m²", "giả định của nhóm Google [S29, tr. 12]"], ["Hiệu suất tế bào", "22%", "giả định [S29, tr. 12]"], ["Hệ số lấp", "90%", "giả định [S29, tr. 12]"], ["Công suất", f"{n(PW, 2)} kW", "ước tính, không phải số SpaceX"]])),
  D.slide("Bóng tối mỗi vòng", D.eqn(r"f_{\text{tối}}(\beta=0)=\dfrac{1}{\pi}\arcsin\dfrac{R}{R+h}") + D.tbl(["Góc β", "Phần tối", "Tối mỗi vòng"], [[f"{b}°", f"{n(P.dark_fraction(485, b) * 100, 1)}%", f"{n(P.dark_minutes(485, b), 1)} phút"] for b in (0, 30, 60)] + [[f"≥ {n(P.beta_crit_deg(485), 1)}°", "0%", "không có bóng tối"]]) + '<p style="font-size:22px">485 km, bóng trụ; một vòng ' + n(T485, 2) + ' phút.</p>'),
  D.slide("Phần tối theo góc β", D.fig("chart-beta.png", 1100)),
  D.slide("Ắc quy làm việc nặng cỡ nào", D.cards([("Số vòng", f"{n(P.orbits_per_day(485), 2)} vòng mỗi ngày ở 485 km"), ("Số chu kỳ", f"tối đa {n(P.orbits_per_day(485) * 365.25 * 5, 0)} lần sạc xả trong 5 năm"), ("Điện cấp lúc tối", f"{n(P.battery_kwh_per_kw(485), 3)} kWh cho mỗi 1 kW tải"), ("Nếu xả chỉ 20%", f"cần {n(P.battery_kwh_per_kw(485) / 0.2, 2)} kWh cho mỗi 1 kW tải (giả định dạy học)")], 2)),
  D.slide("Điện ảnh hưởng việc phục vụ", D.kv([("72,3%", "khi có cả vệ tinh sáng và tối, bộ lập lịch chọn vệ tinh sáng [S31, tr. 5]"), ("25°", "vệ tinh tối được chọn có góc ngẩng cao hơn vệ tinh sáng tương ứng [S31, tr. 5]"), ("Giải thích", "của tác giả: pin vệ tinh tối có hạn, góc cao đỡ tốn công suất phát"), ("Mẫu đo", "bốn thiết bị ở Mỹ và châu Âu, bản arXiv [S31, tr. 1, 5]")]) + D.callout("warn", "Suy luận từ quan sát", "SpaceX không xác nhận.")),
  D.slide("SpaceX công bố gì, chưa công bố gì", D.tbl(["Loại", "Nội dung"], [["SpaceX công bố", "hai tấm pin và ắc quy [S39, tr. 34]; động cơ 170 mN [S39, tr. 27]; pin V3 gấp đôi V2 [S26]"], ["Bên khác ước tính", f"khoảng {n(PW, 0)} kW cho V2 Mini [S29, tr. 12]"], ["Nhóm tự tính", f"bóng tối {n(P.dark_minutes(485), 1)} phút mỗi vòng ở 485 km"], ["Chưa thấy", "công suất, dung lượng ắc quy, độ xả sâu"]])),
  D.endcard("Tự kiểm tra", D.ul(["28 kW tính từ những con số nào, ai nói?", "Phần tối ở 485 km, β = 60° là bao nhiêu?", "Điện ắc quy cấp cho 1 kW tải lúc tối?"])),
 ],
 examples=[
  S.example(1, "Công suất pin V2 Mini", "Hai tấm pin mỗi tấm 4,1 × 12,8 m. Giả định bức xạ 1,361 kW/m², hiệu suất 22%, hệ số lấp 90%. Công suất khi được chiếu sáng?", [
      ("Diện tích hai tấm.", f"A = 2 × 4,1 × 12,8 = {n(A, 2)} m²"),
      ("Nhân bức xạ.", f"{n(A, 2)} × 1,361 = {n(A * 1.361, 1)} kW chiếu tới"),
      ("Nhân hiệu suất và hệ số lấp.", f"{n(A * 1.361, 1)} × 0,22 × 0,9 = {n(PW, 2)} kW"),
      ("Đối chiếu với nguồn: nhóm Google nêu khoảng 28 kW cho V2 Mini (bảng 1, đánh dấu ước tính) [S29, tr. 11, 12].", "≈ 28 kW")],
      f"khoảng <b>{n(PW, 1)} kW</b> khi được chiếu sáng, ước tính của bên ngoài.", "Đây là công suất phát khi tấm pin được chiếu sáng theo giả định, không phải điện tiêu thụ, công suất phát vô tuyến hay thông số của V3. SpaceX không công bố số này; V3 chỉ được nói là phát khoảng gấp đôi V2 [S26, truy cập 26/11/2026]."),
  S.example(2, "Bóng tối ở 485 km với hai góc β", "Tính phần vòng trong bóng tối và số phút ở β = 0° và β = 60°.", [
      ("Một vòng ở 485 km.", f"T = {n(T485, 2)} phút"),
      ("β = 0: đoạn tối dài nhất.", f"f = arcsin(6.378,137/6.863,137)/π = {n(P.dark_fraction(485) * 100, 2)}% → {n(P.dark_minutes(485), 1)} phút"),
      ("β = 60°: dùng công thức đầy đủ với sin²β = 0,75, cos²β = 0,25.", f"f = (1/π)·arcsin√(({n((P.R / (P.R + 485)) ** 2, 4)} − 0,75)/0,25) = {n(P.dark_fraction(485, 60) * 100, 2)}% → {n(P.dark_minutes(485, 60), 1)} phút"),
      ("β tới hạn, trên mức này không còn bóng tối.", f"β* = arcsin(R/(R+h)) = {n(P.beta_crit_deg(485), 1)}°")],
      f"β = 0: <b>{n(P.dark_minutes(485), 1)} phút</b> ({n(P.dark_fraction(485) * 100, 1)}%); β = 60°: <b>{n(P.dark_minutes(485, 60), 1)} phút</b> ({n(P.dark_fraction(485, 60) * 100, 1)}%); trên {n(P.beta_crit_deg(485), 1)}° không có bóng tối.", "Bóng trụ, quỹ đạo tròn, Trái Đất cầu. Kiểm chéo: ở 408 km công thức cho 0,389 mỗi vòng khi β = 0, khớp đồ thị NASA [S33, tr. 139]."),
  S.example(3, "Ắc quy phải cấp bao nhiêu điện", "Ở 485 km, β = 0. Cho mỗi 1 kW tải, ắc quy cấp bao nhiêu điện lúc tối, cần dung lượng bao nhiêu nếu chỉ cho xả 20%, và sạc xả bao nhiêu lần trong 5 năm?", [
      ("Điện cấp trong một lần tối.", f"E = 1 kW × {n(P.dark_minutes(485), 1)} phút ÷ 60 = {n(P.battery_kwh_per_kw(485), 3)} kWh"),
      ("Dung lượng với độ xả sâu 20% (giả định dạy học).", f"C = {n(P.battery_kwh_per_kw(485), 3)} ÷ 0,20 = {n(P.battery_kwh_per_kw(485) / 0.2, 2)} kWh"),
      ("Số vòng trong 5 năm.", f"{n(P.orbits_per_day(485), 2)} × 365,25 × 5 = {n(P.orbits_per_day(485) * 365.25 * 5, 0)} vòng")],
      f"<b>{n(P.battery_kwh_per_kw(485), 3)} kWh</b> mỗi 1 kW tải; cần <b>{n(P.battery_kwh_per_kw(485) / 0.2, 2)} kWh</b> nếu xả 20%; tối đa <b>{n(P.orbits_per_day(485) * 365.25 * 5, 0)}</b> chu kỳ.", "Cận trên chu kỳ giả sử vòng nào cũng có bóng tối. Pin lithium-ion lão hóa tùy nhiệt độ, tốc độ sạc xả và độ xả sâu [S32, tr. 15]. Nguồn của nhóm không cho biết loại ắc quy, dung lượng hay độ xả sâu của Starlink."),
 ],
 widget="eclipse", study=["08-nang-luong.md"], figs=[("d07-chu-ky-nang-luong.png", "Chu kỳ năng lượng: pin mặt trời cấp điện và sạc, ắc quy cấp khi tối"), ("h15-bong-toi.svg", "Quỹ đạo, bóng Trái Đất và đoạn tối trên một vòng (β = 0)")], notebook="08_nang_luong.ipynb",
 quiz=[
  Q("Tính", "Hai tấm pin mỗi tấm 4,1 × 12,8 m, bức xạ 1,361 kW/m², hiệu suất 22%, hệ số lấp 90%. Công suất khoảng?", f"{n(PW, 1)} kW", [f"{n(A * 1.361, 1)} kW", f"{n(PW / 2, 1)} kW", f"{n(PW * 2, 1)} kW"], f"{n(A, 2)} × 1,361 × 0,22 × 0,9 = {n(PW, 2)} kW. {n(A * 1.361, 1)} kW là phần chiếu tới trước khi nhân hiệu suất và hệ số lấp."),
  Q("Đọc nguồn", "Con số khoảng 28 kW cho V2 Mini là của ai?", "Ước tính của nhóm Google từ diện tích pin và các giả định, không phải số SpaceX", ["Số SpaceX công bố trong hồ sơ FCC", "Số đo của McDowell", "Thông số trong phiếu thiết bị người dùng"], "S29 viết SpaceX chưa công bố thông số chính xác; họ dùng diện tích khoảng 105 m² và giả định hiệu suất [S29, tr. 11, 12]."),
  Q("Tính", "Ở 485 km, β = 0, mỗi vòng có khoảng bao nhiêu phút trong bóng tối?", f"{n(P.dark_minutes(485), 1)} phút", [f"{n(T485, 1)} phút", f"{n(P.dark_minutes(485, 60), 1)} phút", f"{n(T485 - P.dark_minutes(485), 1)} phút"], f"f = arcsin(R/(R+h))/π = {n(P.dark_fraction(485) * 100, 2)}%, nhân {n(T485, 2)} phút. {n(T485 - P.dark_minutes(485), 1)} phút là phần sáng."),
  Q("Tính", "Cùng độ cao 485 km, β = 60° thì phần vòng trong tối là?", f"{n(P.dark_fraction(485, 60) * 100, 1)}%", [f"{n(P.dark_fraction(485) * 100, 1)}%", "0%", f"{n(P.dark_fraction(485, 60) * 200, 1)}%"], "β lớn thì vệ tinh né bớt bóng; β = 0 cho đoạn tối dài nhất."),
  Q("Khái niệm", "Vì sao quỹ đạo thấp làm ắc quy bị sạc xả rất nhiều lần?", "Chu kỳ ngắn nên cứ khoảng 95 phút lại có một lần sáng và tối", ["Vì ắc quy bị hỏng nhanh", "Vì pin mặt trời không phát điện khi sáng", "Vì vệ tinh dừng sạc ban ngày"], f"{n(P.orbits_per_day(485), 2)} vòng mỗi ngày; tối đa khoảng {n(P.orbits_per_day(485) * 365.25 * 5, 0)} chu kỳ trong 5 năm."),
  Q("Tính", "Mỗi 1 kW tải chạy suốt đoạn tối ở 485 km, β = 0, ắc quy phải cấp khoảng bao nhiêu kWh?", f"{n(P.battery_kwh_per_kw(485), 2)} kWh", [f"{n(P.battery_kwh_per_kw(485) / 0.2, 2)} kWh", f"{n(P.battery_kwh_per_kw(485) * 60, 1)} kWh", "1 kWh"], f"E = 1 kW × {n(P.dark_minutes(485), 1)} phút ÷ 60 = {n(P.battery_kwh_per_kw(485), 3)} kWh. {n(P.battery_kwh_per_kw(485) / 0.2, 2)} kWh là dung lượng nếu chỉ cho xả 20%."),
  Q("Giới hạn", "SpaceX đã công bố điều nào về năng lượng của vệ tinh?", "Có hai tấm pin mặt trời và ắc quy; pin V3 phát khoảng gấp đôi V2; chưa công bố công suất", ["Công suất 28 kW cho mọi vệ tinh", "Dung lượng ắc quy 10 kWh", "Độ xả sâu 20%"], "Ba đáp án sai là số nhóm không thấy trong nguồn của SpaceX [S39, tr. 34; S26]."),
  Q("Đọc nguồn", "S31 thấy bộ lập lịch chọn vệ tinh đang được chiếu sáng 72,3% số lần có cả hai loại. Kết luận phù hợp?", "Có xu hướng ưu tiên vệ tinh sáng; lý do pin là giải thích của tác giả, SpaceX không xác nhận", ["SpaceX xác nhận chọn vệ tinh theo pin", "Vệ tinh tối không bao giờ được chọn", "Mọi thiết bị đều thấy đúng 72,3%"], "Mẫu bốn thiết bị ở Mỹ và châu Âu, bản arXiv [S31, tr. 5]."),
 ], terms=["beta", "bong-toi", "acquy", "do-xa-sau", "pin-mt", "hall"]))
