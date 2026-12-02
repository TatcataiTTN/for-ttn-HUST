# -*- coding: utf-8 -*-
"""Module 01-04. Mọi số hiện trên trang đi qua phys.py (fm). Bảng tra giá trị: xem phys.py."""
import phys as P
import deck_lib as D
import site_lib as S
n = S.fm
def Q(kind, q, ok, wrongs, ex): return (kind, q, ok, wrongs, ex)
H = lambda m: P.horizon_km(m)
MODS = []

# ===================================================== M01
MODS.append(dict(
 id="01", slug="01-bai-toan-goc", title="Bài toán gốc và toàn cảnh Starlink", short="Bài toán gốc",
 blurb="Từ câu hỏi “làm sao đưa Internet tới nơi không có cáp?” tới năm mắt xích của hệ thống và cách đọc số trong tài liệu.",
 items="Nền cho cả năm ý của đề", minutes=40, prereq=[],
 objectives=["Giải thích bằng hình học vì sao một cột phát mặt đất không phủ được vùng rộng và vì sao phải đưa trạm lên cao.",
             "Kể đủ năm mắt xích của hệ thống (thiết bị người dùng, vệ tinh, liên kết laser, trạm cổng, PoP) và việc của từng mắt xích.",
             "Phân biệt ba loại số: <b>công bố</b>, <b>đo</b>, <b>tự tính</b>.",
             "Biết năm ý của đề của cô nằm ở module nào."],
 plain="Hãy hình dung bạn muốn gọi với sang người đứng bên kia ngọn đồi. Đứng dưới chân đồi thì đồi chắn mất, leo lên đỉnh thì thấy nhau. Trái Đất cũng là một “ngọn đồi” khổng lồ: sóng vô tuyến ở tần số cao đi gần như thẳng, còn mặt đất thì cong. Muốn một trạm phát nhìn thấy cả một vùng rộng, ta phải nâng nó thật cao, cao đến mức ra khỏi khí quyển. Đó là vệ tinh. Starlink làm việc ấy ở quy mô hàng nghìn vệ tinh, kèm thiết bị ở nhà người dùng và trạm cổng nối vào Internet mặt đất.",
 formulas=[S.formula("Đường chân trời", r"d \approx \sqrt{2Rh}\qquad\text{hoặc chính xác}\qquad d = R\arccos\frac{R}{R+h}",
                     [("d", "cự ly mặt đất xa nhất còn nhìn thẳng tới (km)"), ("R", "bán kính Trái Đất, 6.378,137 km"), ("h", "độ cao của cột hoặc vệ tinh (km)")])],
 slides=[
  D.cover("Bài toán gốc và toàn cảnh Starlink", "Từ “làm sao đưa Internet tới nơi không có cáp?” tới năm mắt xích của hệ thống.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 01"),
  D.slide("Bài toán: Internet ở nơi không có cáp", D.bigq("Làm sao đưa Internet tới một nơi không có cáp?") + D.ul([
      "Chỉ có hai cách mang tin: <b>dẫn theo dây</b> hoặc <b>truyền qua không gian</b>.",
      "Đảo, núi, biển, máy bay: kéo dây quá đắt hoặc không kéo được.",
      "Truyền qua không gian cần một trạm phát <b>nhìn thấy</b> người dùng."])),
  D.slide("Trái Đất cong che tầm nhìn của cột phát", D.eqn(r"d \approx \sqrt{2Rh}") + D.tbl(["Điểm phát", "Độ cao", "Nhìn thẳng xa tới"], [
      ["Người đứng", "1,7 m", f"{n(H(1.7), 1)} km"], ["Cột phát", "50 m", f"{n(H(50), 1)} km"], ["Cột phát cao", "300 m", f"{n(H(300), 1)} km"],
      ["Vệ tinh Starlink", "550 km", f"{n(P.max_ground_range(550), 0)} km (góc ngẩng 0°)"]]) + '<p style="font-size:22px;margin-top:6px">Nhìn xa gấp đôi thì cột phải cao gấp <b>bốn</b>: d tăng theo căn bậc hai của h.</p>'),
  D.slide("Đưa trạm lên cao: vệ tinh", D.cards([
      ("Cao hơn, thấy xa hơn", f"Vệ tinh ở 550 km thấy điểm xa nhất cách {n(P.max_ground_range(550), 0)} km, gấp khoảng {n(P.max_ground_range(550) / H(50), 0)} lần cột 50 m."),
      ("Thấy chưa là dùng được", "Nhà, cây, núi và khí quyển chắn sát chân trời, nên hệ thống đòi một <b>góc ngẩng tối thiểu</b>."),
      ("Cái giá", "Ở thấp, vệ tinh bay nhanh và chỉ qua đầu vài phút: cần nhiều vệ tinh, phải đổi vệ tinh liên tục.")], 3)),
  D.slide("Toàn cảnh một gói tin", D.fig("d01-toan-canh.png", 1060)),
  D.slide("Năm mắt xích của hệ thống", D.tbl(["Mắt xích", "Việc của nó", "Học ở"], [
      ["Thiết bị người dùng", "Ăng-ten mảng pha bám vệ tinh, nối nhà bạn với trời", "module 05, 10"], ["Vệ tinh LEO", "Chuyển tiếp tín hiệu, nằm ở độ cao thấp", "module 02, 03, 08, 09"],
      ["Liên kết laser", "Chuyển gói tin giữa các vệ tinh", "module 07"], ["Trạm cổng", "Nối vệ tinh với mạng mặt đất", "module 04, 10"], ["PoP", "Cửa ra Internet công cộng", "module 07, 10"]], "xl")),
  D.slide("Ba loại số trong tài liệu này", D.cards([
      ("Công bố", "SpaceX hoặc cơ quan quản lý nói.<br>Ví dụ: FCC cấp 15.000 vệ tinh Gen2 [S12, tr. 15]."),
      ("Đo", "Nhóm khác đo ở một nơi, một thời gian.<br>Ví dụ: hai vùng trễ khoảng 140 ms và 75 ms [S08, tr. 1, 8]."),
      ("Tự tính", f"Công thức cộng giả định.<br>Ví dụ: cận dưới RTT {n(P.rtt_lb_ms(550), 2)} ms ở 550 km (4h/c).")], 3)),
  D.slide("Bản đồ theo năm ý của đề", D.tbl(["Ý của đề", "Module"], [
      ["1. Vệ tinh, thông số triển khai, mô hình", "02, 03, 08, 09"], ["2. Giao tiếp giữa vệ tinh", "07"], ["3. Vệ tinh với mặt đất, vấn đề khi vệ tinh chuyển động", "04, 05, 06"],
      ["4. Thiết bị thu phát mặt đất", "10"], ["5. Hạn chế, vấn đề tồn tại, chất lượng", "11"]], "xl")),
  D.endcard("Tự kiểm tra", D.ul(["Chân trời từ cột cao 100 m cách bao xa?", "Kể năm mắt xích và việc của từng cái.", "Một con số là công bố, đo hay tự tính?"])),
 ],
 examples=[
  S.example(1, "Chân trời từ cột phát", "Một cột phát cao 50 m. Nhìn thẳng tới đâu trên mặt đất bằng phẳng?", [
      ("Đổi đơn vị: h = 50 m = 0,05 km.", "h = 0,05 km"),
      ("Áp dụng d ≈ √(2·R·h) với R = 6.378,137 km.", f"d = √(2 × 6.378,137 × 0,05) = √{n(2 * P.R * 0.05, 1)} = {n(H(50), 2)} km"),
      ("Kiểm bằng công thức chính xác d = R·arccos(R/(R+h)).", f"d = {n(P.R * __import__('math').acos(P.R / (P.R + 0.05)), 2)} km")],
      f"khoảng <b>{n(H(50), 1)} km</b>; người đứng (1,7 m) chỉ thấy {n(H(1.7), 1)} km.", "Hai công thức trùng nhau vì h rất nhỏ so với R. Bỏ qua khúc xạ khí quyển, thực tế nhìn xa hơn một chút."),
  S.example(2, "Vệ tinh nhìn xa gấp bao nhiêu lần cột?", "So vệ tinh cao 550 km với cột 50 m.", [
      ("Với h = 550 km, dùng công thức chính xác vì h không còn nhỏ.", f"d = 6.378,137 × arccos(6.378,137 / 6.928,137) = {n(P.max_ground_range(550), 0)} km"),
      ("Chia cho kết quả của ví dụ 1.", f"{n(P.max_ground_range(550), 0)} ÷ {n(H(50), 1)} = {n(P.max_ground_range(550) / H(50), 0)} lần")],
      f"vệ tinh thấy xa hơn khoảng <b>{n(P.max_ground_range(550) / H(50), 0)} lần</b> (ở góc ngẩng 0°).", "Đây là góc ngẩng 0°, tức vệ tinh nằm sát chân trời. Dùng được hay không còn tùy vật cản, nên hệ thống đặt góc ngẩng tối thiểu (module 02, 03)."),
  S.example(3, "Phân loại ba phát biểu", "Mỗi phát biểu dưới đây là số công bố, số đo hay số tự tính?", [
      ("“SpaceX nêu mỗi vệ tinh có 3 laser.” Ai nói? SpaceX, trên trang kỹ thuật của hãng [S16].", "→ công bố"),
      ("“Một nhóm đo thấy trễ tăng vọt ở hai đầu mỗi chu kỳ 15 giây.” Ai đo, ở đâu? ĐH Aalborg, một địa điểm [S08, tr. 1, 8].", "→ đo (một nơi, không suy rộng)"),
      (f"“Cận dưới độ trễ khứ hồi qua vệ tinh 550 km là {n(P.rtt_lb_ms(550), 2)} ms.” Có công thức và giả định (bỏ xử lý và đoạn mặt đất) không? Có: 4h/c.", "→ tự tính, không phải số đo")],
      "ba phát biểu thuộc ba loại khác nhau; khi nói với cô phải nêu rõ loại.", "Thói quen nên có: trước khi nói một con số, tự hỏi “ai nói?”, “ở đâu, khi nào?”, “có công thức không?”."),
 ],
 widget="horizon", study=["01-bai-toan-goc.md"], figs=[("d06-chuoi-suy-luan.png", "Chuỗi suy luận của cả bộ module: câu hỏi này làm nảy ra câu hỏi kế tiếp")], notebook=None,
 quiz=[
  Q("Khái niệm", "Vì sao một cột phát cao 50 m không phủ được vùng rộng hàng trăm km?", f"Sóng tần số cao đi gần như thẳng nên bị đường cong Trái Đất che; từ cột 50 m chỉ nhìn thẳng tới khoảng {n(H(50), 1)} km", ["Cột phát không phát được ở tần số GHz", "Khí quyển hấp thụ hoàn toàn sóng sau 25 km", "Quy định pháp luật cấm cột cao hơn 50 m"], "Đường nhìn thẳng bị mặt đất cong chặn. Khoảng cách nhìn được tăng theo căn bậc hai của độ cao."),
  Q("Tính", "Chân trời từ cột cao 100 m cách khoảng bao xa? (R = 6.378,137 km)", f"{n(H(100), 1)} km", [f"{n(H(10), 1)} km", f"{n(2 * H(100), 1)} km", f"{n(H(100) / 10, 2)} km"], f"d = √(2 × 6.378,137 × 0,1) = {n(H(100), 2)} km. Ba đáp án sai lần lượt ứng với cột 10 m, nhân đôi nhầm và chia 10 nhầm."),
  Q("Tính", "Muốn nhìn xa gấp đôi (cùng công thức d ≈ √(2Rh)), cột phải cao thêm bao nhiêu lần?", "4 lần", ["2 lần", "8 lần", "√2 lần"], "d tỉ lệ với √h, nên d gấp đôi thì h gấp 2² = 4 lần."),
  Q("Phân loại", "Con số nào sau đây là <b>số tự tính</b>?", f"Cận dưới RTT {n(P.rtt_lb_ms(550), 2)} ms qua vệ tinh 550 km", ["SpaceX nêu mỗi vệ tinh có 3 laser", "FCC cho phép 15.000 vệ tinh Gen2", "Một nhóm đo thấy hai vùng trễ khoảng 140 ms và 75 ms"], "4h/c là công thức cộng giả định; ba đáp án còn lại là phát biểu của SpaceX, quyết định của FCC và một phép đo [S16; S12, tr. 15; S08, tr. 1, 8]."),
  Q("Hệ thống", "Mắt xích nào nối vệ tinh vào mạng Internet mặt đất?", "Trạm cổng, rồi tới PoP", ["Thiết bị người dùng ở nhà", "Liên kết laser giữa các vệ tinh", "Router Wi-Fi trong nhà"], "Vệ tinh liên lạc xuống trạm cổng; trạm cổng nối tới PoP, cửa ra Internet công cộng [S04, tr. 2]."),
  Q("Đọc nguồn", "SpaceX nói Starlink ưu tiên cộng đồng nông thôn, hẻo lánh chưa được phục vụ tốt [S28]. Kết luận nào được bộ nguồn hỗ trợ?", "Đó là công ty tự mô tả mục tiêu; bộ nguồn chưa có phân tích chi phí độc lập so với cáp", ["Starlink luôn rẻ hơn cáp ở mọi nơi", "Starlink chỉ phục vụ đảo và biển", "Chi phí kéo cáp tới vùng thưa dân đã được kiểm chứng độc lập"], "Một phát biểu của hãng về mục tiêu không phải bằng chứng về chi phí. Nhóm chưa có số liệu độc lập về so sánh này."),
  Q("Tính", "Vệ tinh cao 550 km nhìn thấy điểm xa nhất trên mặt đất (góc ngẩng 0°) cách khoảng bao nhiêu?", f"{n(P.max_ground_range(550), 0)} km", ["550 km", f"{n(P.max_ground_range(550) / 2, 0)} km", f"{n(P.max_ground_range(550) * 2, 0)} km"], f"d = R·arccos(R/(R+h)) = {n(P.max_ground_range(550), 0)} km, xa hơn nhiều độ cao 550 km vì mặt đất cong."),
  Q("Khái niệm", "Thấy vệ tinh ở góc ngẩng 0° có nghĩa là dùng được đường truyền đó không?", "Chưa: nhà, cây, núi và khí quyển dày chắn sát chân trời nên cần góc ngẩng tối thiểu", ["Có: đường nhìn thẳng là đủ", "Có: sóng vô tuyến uốn theo mặt đất", "Chưa: vì vệ tinh đứng yên"], "Thấy trên lý thuyết hình học khác với dùng được trong thực tế; các module sau dùng góc ngẩng tối thiểu 25° làm ví dụ."),
 ], terms=["leo", "geo", "goc-ngang", "pop", "tram-cong"]))

# ===================================================== M02
v485, T485 = P.v_circ(485), P.period_min(485)
MODS.append(dict(
 id="02", slug="02-quy-dao-chuyen-dong", title="Quỹ đạo và chuyển động của vệ tinh", short="Quỹ đạo",
 blurb="Vì sao vệ tinh không rơi, bay cao thì nhanh hay chậm, thấp thì được gì và mất gì: suy ra tốc độ, chu kỳ, thời gian nhìn thấy và cận dưới độ trễ.",
 items="Ý 1: vệ tinh, độ cao, chuyển động", minutes=55, prereq=["01"],
 objectives=["Suy ra tốc độ v = √(μ/r) và chu kỳ T từ lực hấp dẫn, rồi tính cho độ cao bất kỳ.",
             "Giải thích vì sao quỹ đạo địa tĩnh ở độ cao đúng 35.786 km và vì sao Starlink không dùng nó.",
             "Tính thời gian một vệ tinh ở trên một góc ngẩng cho trước.",
             "Tính cận dưới độ trễ khứ hồi 4h/c và nói rõ nó không phải số đo."],
 plain=f"Vệ tinh không “đứng” trên trời; nó đang <b>rơi</b>, liên tục. Chỉ là nó bay ngang nhanh đến mức mặt đất cong đi đúng bằng đoạn nó rơi, nên không bao giờ chạm đất. Bay càng cao thì hấp dẫn càng yếu, cần ít tốc độ hơn, nhưng chu vi dài hơn nên một vòng lâu hơn. Ở 35.786 km, một vòng đúng bằng một ngày, vệ tinh “đứng yên” trên đầu (địa tĩnh), tiện nhưng rất xa: ánh sáng đi bốn lần quãng đó mất {n(P.rtt_lb_ms(35786), 1)} ms. Starlink chọn thấp, khoảng 550 km: chỉ {n(P.rtt_lb_ms(550), 2)} ms, đổi lại mỗi vệ tinh chỉ lướt qua đầu vài phút.",
 formulas=[S.formula("Tốc độ quỹ đạo tròn [S33, tr. 154]", r"v=\sqrt{\frac{\mu}{r}},\qquad r=R+h", [("μ", "398.600,4418 km³/s², hằng số hấp dẫn của Trái Đất"), ("r", "khoảng cách tới tâm Trái Đất (km)")]),
           S.formula("Chu kỳ, định luật Kepler thứ ba [S33, tr. 92]", r"T = 2\pi\sqrt{\frac{r^{3}}{\mu}}", [("T", "thời gian một vòng (giây)")]),
           S.formula("Thời gian nhìn thấy khi qua đỉnh đầu (nhóm lập, hình học)", r"\lambda=\arccos\frac{R\cos e}{R+h}-e,\qquad t=\frac{\lambda}{\pi}\,T", [("e", "góc ngẩng tối thiểu"), ("λ", "góc ở tâm của vùng phủ"), ("t", "thời gian trên góc e, qua đúng đỉnh đầu")]),
           S.formula("Cận dưới độ trễ khứ hồi (nhóm lập)", r"\mathrm{RTT}\ge\frac{4h}{c}", [("c", "299.792,458 km/s"), ("4h", "lên, xuống, lên, xuống; vệ tinh ngay trên đầu")])],
 slides=[
  D.cover("Quỹ đạo và chuyển động của vệ tinh", "Vì sao vệ tinh không rơi, và cái giá của việc bay thấp.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 02"),
  D.slide("Vệ tinh rơi quanh Trái Đất", D.eqn(r"v=\sqrt{\mu/r}\qquad T=2\pi\sqrt{r^{3}/\mu}") + D.ul([
      "Hấp dẫn đóng vai lực hướng tâm: μ/r² = v²/r.", "Bay cao hơn: v <b>giảm</b>, một vòng <b>dài ra</b>.", "Công thức lấy theo bài giảng cơ học quỹ đạo của NASA [S33, tr. 92, 154]."])),
  D.slide("Tốc độ và chu kỳ theo độ cao", D.fig("chart-quydao.png", 1100)),
  D.slide("Địa tĩnh so với quỹ đạo thấp", D.tbl(["", "Starlink, 550 km", "Địa tĩnh, 35.786 km"], [
      ["Tốc độ", f"{n(P.v_circ(550), 3)} km/s", f"{n(P.v_circ(35786), 3)} km/s"], ["Một vòng", f"{n(P.period_min(550), 2)} phút", f"{n(P.period_min(35786) / 60, 2)} giờ"],
      ["Cận dưới RTT 4h/c", f"{n(P.rtt_lb_ms(550), 2)} ms", f"{n(P.rtt_lb_ms(35786), 1)} ms"]]) + D.callout("warn", "Cận dưới, không phải số đo", "Chưa tính xử lý, xếp hàng và đoạn mặt đất. 3GPP tính RTT địa tĩnh kiểu chuyển tiếp là 544,751 ms [S35, tr. 28].")),
  D.slide("Thời gian nhìn thấy một vệ tinh", D.eqn(r"t=\frac{\lambda}{\pi}\,T,\quad \lambda=\arccos\frac{R\cos e}{R+h}-e") + D.tbl(["Góc ngẩng tối thiểu", "λ", "Thời gian (qua đỉnh đầu)"], [
      [f"{e}°", f"{n(P.lam(485, e) * 180 / 3.141592653589793, 2)}°", f"{n(P.visible_s(485, e), 0)} giây"] for e in (30, 25, 20)]) + '<p style="font-size:22px;margin-top:6px">Độ cao 485 km. Vệ tinh qua lệch sang bên thì ngắn hơn.</p>'),
  D.slide("Cái giá của quỹ đạo thấp", D.cards([("Cần rất nhiều vệ tinh", "Mỗi vệ tinh chỉ phủ một chỏm nhỏ (module 03)."), ("Phải đổi vệ tinh liên tục", "Vệ tinh lặn sau vài phút (module 06)."),
      ("Dịch tần Doppler lớn", "Tốc độ hơn 7 km/s (module 06)."), ("Ăng-ten phải bám", "Búp sóng đổi hướng nhanh (module 05).")], 2)),
  D.endcard("Tự kiểm tra", D.ul(["Tính tốc độ và chu kỳ ở 340 km.", "Vì sao địa tĩnh ở đúng 35.786 km?", "RTT 4h/c là số đo hay số tự tính?"])),
 ],
 examples=[
  S.example(1, "Tốc độ và chu kỳ ở 550 km", "Một vệ tinh bay tròn ở 550 km. Tính tốc độ và thời gian một vòng.", [
      ("Khoảng cách tới tâm Trái Đất.", f"r = R + h = 6.378,137 + 550 = {n(P.R + 550, 3)} km"),
      ("Tốc độ từ v = √(μ/r).", f"v = √(398.600,4418 / {n(P.R + 550, 3)}) = {n(P.v_circ(550), 3)} km/s ≈ {n(P.v_circ(550) * 3600, 0)} km/h"),
      ("Chu kỳ từ T = 2π√(r³/μ).", f"T = {n(P.period_min(550), 2)} phút = {n(P.period_min(550) * 60, 0)} giây"),
      ("Số vòng mỗi ngày.", f"1.440 ÷ {n(P.period_min(550), 2)} = {n(P.orbits_per_day(550), 2)} vòng")],
      f"v ≈ <b>{n(P.v_circ(550), 3)} km/s</b>, T ≈ <b>{n(P.period_min(550), 2)} phút</b>, khoảng {n(P.orbits_per_day(550), 1)} vòng mỗi ngày.", "Độ cao chỉ chiếm vài phần trăm bán kính Trái Đất nên tốc độ gần với tốc độ ở sát mặt đất (khoảng 7,9 km/s)."),
  S.example(2, "Thời gian nhìn thấy ở 485 km", "Thiết bị đòi góc ngẩng tối thiểu 25°. Vệ tinh ở 485 km qua đúng đỉnh đầu thì ở trên 25° bao lâu?", [
      ("Góc ở tâm của vùng phủ.", f"λ = arccos(6.378,137 × cos25° / 6.863,137) − 25° = {n(P.lam(485, 25) * 180 / 3.141592653589793, 2)}°"),
      ("Một vòng ở 485 km.", f"T = {n(P.period_min(485), 2)} phút = {n(P.period_min(485) * 60, 0)} giây"),
      ("Vệ tinh quét góc 2λ trong lúc cả vòng là 360°, nên t = (λ/π)·T.", f"t = ({n(P.lam(485, 25), 4)} ÷ π) × {n(P.period_min(485) * 60, 0)} = {n(P.visible_s(485, 25), 0)} giây"),
      ("Đổi sang phút.", f"{n(P.visible_s(485, 25) / 60, 1)} phút")],
      f"khoảng <b>{n(P.visible_s(485, 25), 0)} giây</b> (≈ {n(P.visible_s(485, 25) / 60, 1)} phút).", "Đây là lượt qua đúng đỉnh đầu, lâu nhất. Lượt lệch sang bên thì ngắn hơn. Giả định: quỹ đạo tròn, Trái Đất cầu, bỏ qua Trái Đất tự quay."),
  S.example(3, "Địa tĩnh so với quỹ đạo thấp về độ trễ", "Tính cận dưới độ trễ khứ hồi qua vệ tinh 550 km và qua vệ tinh địa tĩnh.", [
      ("Một yêu cầu rồi trả lời đi lên, xuống, lên, xuống: bốn lần độ cao.", "RTT ≥ 4h/c"),
      ("Quỹ đạo 550 km.", f"4 × 550 ÷ 299.792,458 = {n(P.rtt_lb_ms(550), 2)} ms"),
      ("Địa tĩnh 35.786 km.", f"4 × 35.786 ÷ 299.792,458 = {n(P.rtt_lb_ms(35786), 1)} ms"),
      ("Đối chiếu độc lập: 3GPP tính RTT qua vệ tinh địa tĩnh kiểu chuyển tiếp với góc ngẩng 10° (thiết bị) và 5° (trạm cổng), chưa tính xử lý [S35, tr. 28].", "544,751 ms")],
      f"cận dưới <b>{n(P.rtt_lb_ms(550), 2)} ms</b> so với <b>{n(P.rtt_lb_ms(35786), 1)} ms</b>, tức khoảng {n(P.rtt_lb_ms(35786) / P.rtt_lb_ms(550), 0)} lần.", "Số của 3GPP lớn hơn vì đường chéo (góc ngẩng 10° và 5°) dài hơn đường thẳng đứng. Cả hai đều chưa phải độ trễ đo được."),
 ],
 widget="orbit", study=["02-quy-dao.md"], figs=[("h03-roi-quanh.svg", "Bắn ngang càng nhanh, vật rơi càng xa; đủ nhanh thì không bao giờ chạm đất"), ("h05-geo-leo.svg", "Đường đi qua vệ tinh địa tĩnh dài hơn nhiều lần so với quỹ đạo thấp (không đúng tỉ lệ)")], notebook="02_quy_dao.ipynb",
 quiz=[
  Q("Tính", "Tốc độ của vệ tinh bay tròn ở 485 km là khoảng bao nhiêu?", f"{n(v485, 2)} km/s", [f"{n(v485 * 2, 2)} km/s", f"{n(v485 / 2, 2)} km/s", f"{n(P.v_circ(35786), 2)} km/s"], f"v = √(μ/r) = √(398.600,4418/6.863,137) = {n(v485, 3)} km/s. Đáp án sai ứng với nhân đôi, chia đôi và tốc độ ở độ cao địa tĩnh."),
  Q("Tính", "Một vòng ở độ cao 340 km mất khoảng bao lâu?", f"{n(P.period_min(340), 1)} phút", [f"{n(P.period_min(550), 1)} phút", f"{n(P.period_min(340) * 2, 1)} phút", f"{n(P.period_min(35786) / 60, 1)} phút"], f"T = 2π√(r³/μ) = {n(P.period_min(340), 2)} phút. Thấp hơn thì một vòng ngắn hơn (550 km cho {n(P.period_min(550), 2)} phút)."),
  Q("Khái niệm", "Vì sao vệ tinh địa tĩnh phải ở một độ cao duy nhất?", "Chỉ ở độ cao đó chu kỳ quỹ đạo bằng đúng chu kỳ tự quay của Trái Đất", ["Chỉ ở độ cao đó mới có hấp dẫn bằng không", "Chỉ ở độ cao đó mới không có khí quyển", "Do quy định quốc tế về độ cao"], f"Giải T = 2π√(r³/μ) bằng một ngày ra h ≈ 35.786 km [S33, tr. 95]; một vòng khoảng {n(P.period_min(35786) / 60, 2)} giờ theo công thức."),
  Q("Tính", "Cận dưới RTT (4h/c) qua vệ tinh ở 550 km là khoảng bao nhiêu?", f"{n(P.rtt_lb_ms(550), 2)} ms", [f"{n(P.rtt_lb_ms(550) / 2, 2)} ms", f"{n(P.rtt_lb_ms(35786), 1)} ms", f"{n(P.rtt_lb_ms(550) * 10, 1)} ms"], f"4 × 550 / 299.792,458 = {n(P.rtt_lb_ms(550), 2)} ms. Đây là cận dưới tự tính, không phải số đo."),
  Q("Phân biệt", "Số 25 ms mà SpaceX nêu cho độ trễ Starlink khác cận dưới 4h/c ở điểm nào?", "SpaceX công bố số lấy từ thiết bị khách hàng; 4h/c là cận dưới hình học tự tính bỏ mọi xử lý", ["Cả hai đều là số đo độc lập", "4h/c luôn lớn hơn số đo thật", "SpaceX tính bằng công thức 4h/c"], "Số công bố gồm xử lý, xếp hàng và mạng mặt đất, nên lớn hơn cận dưới 7,34 ms. Số của SpaceX không phải đo độc lập [S16; S25]."),
  Q("Tính", "Ở 485 km, thiết bị đòi góc ngẩng 25°. Vệ tinh qua đúng đỉnh đầu ở trên 25° khoảng bao lâu?", f"{n(P.visible_s(485, 25), 0)} giây", [f"{n(P.visible_s(485, 30), 0)} giây", f"{n(P.visible_s(485, 20), 0)} giây", f"{n(P.period_min(485) * 60, 0)} giây"], f"t = (λ/π)·T = {n(P.visible_s(485, 25), 0)} giây. 30° cho {n(P.visible_s(485, 30), 0)} giây, 20° cho {n(P.visible_s(485, 20), 0)} giây, cả vòng là {n(P.period_min(485) * 60, 0)} giây."),
  Q("Khái niệm", "Hạ góc ngẩng tối thiểu từ 25° xuống 20° thì thời gian nhìn thấy mỗi vệ tinh thay đổi thế nào?", "Dài hơn, vì chỏm phủ rộng hơn; nhưng đường truyền chéo và dài hơn, dễ bị che hơn", ["Ngắn hơn vì vệ tinh bay nhanh hơn", "Không đổi vì chỉ phụ thuộc độ cao", "Dài hơn và không có cái giá nào"], f"485 km: 25° là {n(P.visible_s(485, 25), 0)} giây, 20° là {n(P.visible_s(485, 20), 0)} giây. SpaceX xin hạ 25° xuống 20° cho vệ tinh 400 đến 500 km [S17, tường trình MOD, tr. 4]."),
  Q("Hệ quả", "Hệ quả nào KHÔNG suy ra trực tiếp từ việc chọn quỹ đạo thấp?", "Vệ tinh “đứng yên” trên một điểm của bầu trời", ["Cần rất nhiều vệ tinh", "Phải đổi vệ tinh phục vụ liên tục", "Dịch tần Doppler lớn"], "Vệ tinh thấp lướt qua đầu trong vài phút; chỉ vệ tinh địa tĩnh mới đứng yên trên bầu trời."),
 ], terms=["quy-dao-tron", "chu-ky", "goc-ngang", "rtt", "geo"]))

# ===================================================== M03
MODS.append(dict(
 id="03", slug="03-chom-sao-vung-phu", title="Chòm sao và vùng phủ", short="Chòm sao",
 blurb="Cần tối thiểu bao nhiêu vệ tinh để phủ kín, vì sao thực tế cần hàng nghìn, và đọc ba loại số: được cấp phép, mục tiêu, đang bay.",
 items="Ý 1: mô hình triển khai, độ cao, số vệ tinh", minutes=50, prereq=["01", "02"],
 objectives=["Suy ra cận dưới số vệ tinh N ≥ 2/(1 − cos λ) từ diện tích chỏm cầu.",
             "Giải thích vì sao số thật lớn hơn cận dưới nhiều lần (dung lượng, dự phòng, phân bố).",
             "Phân biệt số được cấp phép, số mục tiêu của SpaceX và số đang bay, mỗi số trả lời một câu hỏi khác nhau.",
             "Đọc bảng các lớp quỹ đạo (shell) theo độ nghiêng và độ cao."],
 plain=f"Mỗi vệ tinh chỉ “nhìn” được một chỏm tròn trên mặt đất. Muốn phủ kín cả Trái Đất, ta lát các chỏm ấy lên mặt cầu. Chỏm càng nhỏ thì càng cần nhiều vệ tinh: ở 550 km và góc ngẩng 25°, cần ít nhất khoảng {n(P.n_min(550, 25), 0)} vệ tinh, và đó mới là cận dưới, vì các hình tròn không ghép khít được trên mặt cầu. Thực tế Starlink có hàng nghìn vì mỗi vệ tinh còn phải chia băng thông cho mọi người trong chỏm của nó. Ba con số hay bị lẫn: được cấp phép (quyền được làm), mục tiêu (điều muốn làm) và đang bay (điều đã làm tới một ngày).",
 formulas=[S.formula("Diện tích chỏm cầu và cận dưới số vệ tinh", r"A_{\text{chỏm}}=2\pi R^{2}(1-\cos\lambda),\qquad N\ge\frac{4\pi R^{2}}{A_{\text{chỏm}}}=\frac{2}{1-\cos\lambda}",
                     [("λ", "góc ở tâm của vùng phủ, từ module 02"), ("N", "cận dưới; thực tế lớn hơn vì các chỏm tròn không ghép khít trên mặt cầu")]),
           S.formula("Bán kính vùng phủ", r"r_{\text{phủ}}=R\,\lambda\quad(\lambda\ \text{tính bằng rad})", [("r", "bán kính trên mặt đất; ở 485 km, góc 25° là 848,3 km, trùng bảng của SpaceX [S17, phụ lục kỹ thuật MOD, tr. 4]")])],
 slides=[
  D.cover("Chòm sao và vùng phủ", "Cần bao nhiêu vệ tinh, và ba loại số hay bị lẫn.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 03"),
  D.slide("Phủ kín cần tối thiểu bao nhiêu vệ tinh", D.fig("chart-nmin.png", 1100, cap="N ≥ 2 / (1 − cos λ): chỏm phủ ghép khít mặt cầu; λ tính từ độ cao và góc ngẩng (module 02)")),
  D.slide("Cận dưới ở góc ngẩng 25°", D.tbl(["Độ cao", "λ", "Bán kính vùng phủ", "Số vệ tinh tối thiểu"], [
      [f"{h} km", f"{n(P.lam(h, 25) * 180 / 3.141592653589793, 2)}°", f"{n(P.cap_radius(h, 25), 0)} km", f"{n(P.n_min(h, 25), 0)}"] for h in (340, 485, 550)]) + D.callout("warn", "Cận dưới, không phải số thật", "Các chỏm tròn không ghép khít trên mặt cầu, nên số thật lớn hơn nhiều.")),
  D.slide("Vì sao cần hàng nghìn", D.cards([("Dung lượng", "Mỗi vệ tinh chia băng thông cho cả chỏm. London hết chỗ bán từ 11/2024 [S14, tr. 4]."), ("Dự phòng", "Có vệ tinh hỏng, hạ quỹ đạo hoặc đang được nâng lên."), ("Phân bố không đều", "Cần nhiều lớp quỹ đạo với độ nghiêng khác nhau.")], 3)),
  D.slide("Các lớp quỹ đạo (shell): ba cột số", D.tbl(["Độ nghiêng", "Cấp phép Gen2 (km)", "Mục tiêu SpaceX (km)", "Tự tính từ TLE (km)"], [
      ["43°", "355; 485", "485; DTC 358,5", "483,1; DTC 356,4"], ["53°", "340; 480", "463; DTC 360", "462,7; DTC 359,7"], ["70°", "không có", "472,5", "572,0"], ["96,9° đến 98°", "360 (96,9°)", "462,5 (97,3°)", "465,6"]], "compact") +
      '<p style="font-size:21px">[S12, tr. 2] · [S20, truy cập 26/11/2026] · [S21, tải 17/8/2026]. Nhóm 70°: 702 trong 710 vệ tinh còn trên 500 km, chưa hạ về mục tiêu.</p>'),
  D.slide("Được cấp phép, mục tiêu, đang bay", D.cards([("Được cấp phép", "15.000 vệ tinh Gen2 [S12, tr. 15]. Quyền được làm, không phải số đã bay."), ("Mục tiêu", "Đến cuối 2026: V1, V2 ở 450 đến 490 km; V3 ở 330 đến 370 km [S20, truy cập 26/11/2026]."),
      ("Đang bay (26/11/2026)", "11.181 đang hoạt động, 9.643 ở quỹ đạo vận hành [S15, truy cập 26/11/2026].")], 3)),
  D.slide("Giấy phép nói gì về quy mô", D.kv([("Tổng Gen2", "15.000 vệ tinh; ngày 9/1/2026 thêm 7.500 [S12, tr. 15]"), ("Mốc triển khai", "50% trước 1/12/2028, phần còn lại trước 1/12/2031 [S12, tr. 12]"),
      ("Mặt phẳng", "mỗi lớp 340–355 và 365 km: tối đa 72 mặt phẳng × 144 vệ tinh [S12, tr. 16]"), ("Lớp 480 và 485 km", "tối đa 56 mặt phẳng × 120 vệ tinh [S12, tr. 16]")]) + D.callout("warn", "Đây là trần", "Giấy phép nêu mức tối đa, không phải số đang bay.")),
  D.endcard("Tự kiểm tra", D.ul(["Cận dưới số vệ tinh ở 340 km, góc 25°?", "Vì sao 15.000 khác 11.181?", "“Đang hoạt động” có nghĩa là đang phục vụ khách?"])),
 ],
 examples=[
  S.example(1, "Cận dưới số vệ tinh", "Vệ tinh ở 550 km, góc ngẩng tối thiểu 25°. Cần ít nhất bao nhiêu vệ tinh để phủ kín Trái Đất?", [
      ("Góc ở tâm của vùng phủ từ module 02.", f"λ = arccos(6.378,137 × cos25° / 6.928,137) − 25° = {n(P.lam(550, 25), 4)} rad = {n(P.lam(550, 25) * 180 / 3.141592653589793, 2)}°"),
      ("Diện tích chỏm bằng 2πR²(1 − cos λ); cả mặt cầu là 4πR². Chia hai số.", f"N ≥ 2 / (1 − cos λ) = 2 / {n(1 - __import__('math').cos(P.lam(550, 25)), 5)} = {n(P.n_min(550, 25), 1)}"),
      ("Làm tròn lên.", f"N ≥ {n(__import__('math').ceil(P.n_min(550, 25)), 0)}")],
      f"ít nhất khoảng <b>{n(__import__('math').ceil(P.n_min(550, 25)), 0)}</b> vệ tinh.", "Cận dưới giả sử các chỏm ghép khít nhau mà không chồng. Trên mặt cầu điều đó không làm được, nên số thật lớn hơn."),
  S.example(2, "Kiểm bán kính vùng phủ với hồ sơ SpaceX", "Tính bán kính vùng phủ ở 485 km, góc 25°, rồi so với hồ sơ SpaceX xin sửa đổi.", [
      ("Bán kính trên mặt đất = R·λ.", f"r = 6.378,137 × {n(P.lam(485, 25), 5)} = {n(P.cap_radius(485, 25), 1)} km"),
      ("Đối chiếu: bảng trong phụ lục kỹ thuật của hồ sơ [S17, phụ lục kỹ thuật MOD, tr. 4].", "848,3 km")],
      f"công thức hình học cho <b>{n(P.cap_radius(485, 25), 1)} km</b>, <b>trùng</b> số trong hồ sơ.", "Đây là phép kiểm độc lập: công thức do nhóm lập, số do SpaceX nêu, hai bên khớp tới hàng thập phân."),
  S.example(3, "Đọc ba con số về số lượng", "Một bài viết nói “Starlink có 15.000 vệ tinh”. Số nào đúng, và ở nghĩa nào?", [
      ("15.000: ai nói? FCC, ngày 9/1/2026, là mức tối đa được cấp cho riêng Gen2 [S12, tr. 15].", "→ được cấp phép (quyền được làm)"),
      ("11.181: ai nói? McDowell đếm ngày 26/11/2026, còn trên quỹ đạo và không bị coi là hỏng, gồm cả Gen1 [S15, truy cập 26/11/2026].", "→ đang hoạt động (không có nghĩa đang phục vụ)"),
      ("9.643: cũng của McDowell, số ở quỹ đạo vận hành [S15, truy cập 26/11/2026].", "→ đang bay ở quỹ đạo vận hành")],
      "chỉ đúng nếu nói rõ: 15.000 là mức được cấp, còn đang bay khoảng 11.181 (hoạt động) hoặc 9.643 (quỹ đạo vận hành) ngày 26/11/2026.", "Hỏi “số này trả lời câu hỏi nào?” trước khi dùng: quyền được làm, kế hoạch hay thực tế."),
 ],
 widget="orbit", study=["03-chom-sao-phu-song.md"], figs=[("h06-vung-phu.svg", "Mỗi vệ tinh chỉ phủ một chỏm cầu; góc ở tâm λ quyết định chỏm rộng bao nhiêu")], notebook="03_chom_sao.ipynb",
 quiz=[
  Q("Tính", "Cận dưới số vệ tinh ở 340 km, góc ngẩng 25°?", f"khoảng {n(P.n_min(340, 25), 0)}", [f"khoảng {n(P.n_min(550, 25), 0)}", f"khoảng {n(P.n_min(485, 25), 0)}", f"khoảng {n(P.n_min(340, 25) / 2, 0)}"], f"N ≥ 2/(1 − cos λ) = {n(P.n_min(340, 25), 1)}. Thấp hơn thì chỏm nhỏ hơn nên cần nhiều vệ tinh hơn (550 km cho {n(P.n_min(550, 25), 0)})."),
  Q("Khái niệm", "Vì sao số vệ tinh thật lớn hơn nhiều so với cận dưới N ≥ 2/(1 − cos λ)?", "Chỏm tròn không ghép khít trên mặt cầu, và còn phải chia dung lượng, dự phòng và phủ đều theo vĩ độ", ["Cận dưới tính sai", "Mỗi vệ tinh chỉ phục vụ một người", "Quy định buộc phóng gấp đôi"], "Cận dưới giả sử ghép khít không chồng. Dung lượng, dự phòng và phân bố là các lý do bổ sung; bộ nguồn không có công thức dung lượng chính xác."),
  Q("Tính", "Bán kính vùng phủ ở 485 km, góc ngẩng 25° là bao nhiêu?", f"{n(P.cap_radius(485, 25), 1)} km", [f"{n(P.cap_radius(485, 25) / 2, 1)} km", f"{n(P.cap_radius(550, 25), 1)} km", "485 km"], f"r = R·λ = {n(P.cap_radius(485, 25), 1)} km, trùng 848,3 km trong hồ sơ SpaceX [S17, phụ lục kỹ thuật MOD, tr. 4]."),
  Q("Đọc nguồn", "“15.000” của FCC cho Gen2 nghĩa là gì?", "Mức tối đa được cấp phép cho riêng Gen2, không phải số đã bay", ["Số vệ tinh Starlink đang hoạt động", "Số vệ tinh SpaceX đã phóng", "Số vệ tinh đang phục vụ khách"], "FCC cấp mức tối đa [S12, tr. 15]; số đang hoạt động ngày 26/11/2026 là 11.181 theo McDowell, gồm cả Gen1 [S15]."),
  Q("Đọc nguồn", "“Đang hoạt động” trong số đếm của McDowell có nghĩa là gì?", "Còn trên quỹ đạo và không bị coi là hỏng, chưa chắc đang phục vụ khách", ["Đang phục vụ khách hàng", "Đã ở đúng độ cao mục tiêu", "Đã qua kiểm tra của FCC"], "Định nghĩa của bảng đếm; nhóm đọc là “không xác nhận đang phục vụ” [S15, truy cập 26/11/2026]."),
  Q("Đọc bảng", "Nhóm nghiêng 70°: độ cao trung vị tự tính từ TLE là 572,0 km, mục tiêu 472,5 km. Điều nào đúng?", "Phần lớn vệ tinh nhóm này (702 trong 710) còn trên 500 km, chưa hạ về mục tiêu", ["Các vệ tinh đã đạt mục tiêu 472,5 km", "Số liệu TLE sai nên bỏ qua", "Nhóm này không tồn tại vì giấy phép không có 70°"], "Cột TLE chỉ đúng cho ngày dữ liệu; nhóm đang hạ về mục tiêu. Giấy phép Gen2 không liệt kê 70° [S12, tr. 2; S20; S21]."),
  Q("Đọc nguồn", "Giấy phép Gen2 cho tối đa 72 mặt phẳng × 144 vệ tinh ở lớp 340 đến 355 km. Đó là gì?", "Mức trần, không phải số đang bay", ["Số vệ tinh đang bay ở lớp đó", "Số vệ tinh đã phóng", "Số vệ tinh phải phóng trong năm nay"], "Giấy phép ghi trần; số thực phải đếm tại một ngày [S12, tr. 16]."),
  Q("Phân biệt", "Số nào là số <b>mục tiêu</b> của SpaceX?", "V3 ở 330 đến 370 km vào cuối 2026", ["15.000 vệ tinh Gen2", "11.181 vệ tinh đang hoạt động", "483,1 km trung vị ở nhóm 43°"], "Mục tiêu là kế hoạch SpaceX ghi trên trang độ cao [S20, truy cập 26/11/2026]; 15.000 là cấp phép, 11.181 đang bay, 483,1 là tự tính từ TLE."),
 ], terms=["shell", "do-nghieng", "gen2", "mat-phang"]))

# ===================================================== M04
MODS.append(dict(
 id="04", slug="04-song-tan-so-suy-hao", title="Sóng, tần số và suy hao", short="Sóng và suy hao",
 blurb="Mang tin bằng sóng thế nào, dải tần được cấp, sóng yếu đi theo quy luật nào khi đi xa và khi gặp mưa, và “sổ thu chi” đường truyền.",
 items="Ý 1 (tần số) và ý 3 (vệ tinh với mặt đất)", minutes=55, prereq=["02"],
 objectives=["Nói được ý tưởng mang tin bằng cách biến đổi sóng (biên độ, pha) và vì sao cần dải tần rộng.",
             "Đọc bảng dải tần được cấp phép mà không nói quá điều giấy phép không nói.",
             "Tính suy hao không gian tự do (ITU-R P.525) và suy hao riêng do mưa (ITU-R P.838-3).",
             "Dựng “sổ thu chi” đường truyền và nêu chỗ bộ nguồn chưa đủ số để dựng cho Starlink."],
 plain="Một sóng đều đều không mang tin gì. Muốn mang tin, ta phải <b>thay đổi</b> sóng theo dữ liệu: đổi biên độ, đổi pha, hoặc cả hai. Có nhiều trạng thái phân biệt được thì mỗi lần gửi chở được nhiều bit, nhưng các trạng thái càng sát nhau thì càng cần tín hiệu sạch. Sóng đi xa thì yếu vì năng lượng trải ra mặt cầu lớn dần, và trời mưa thì giọt nước lại lấy đi một phần nữa, tần số càng cao càng mất nhiều. Mọi thứ cộng trừ như một sổ thu chi tính bằng dB: phần còn lại phải đủ lớn hơn nhiễu thì mới giải mã được.",
 formulas=[S.formula("Suy hao không gian tự do, ITU-R P.525 dạng (6) [S36, tr. 5]", r"L_{bf}=32{,}4+20\log_{10}f+20\log_{10}d\ \ (\mathrm{dB})", [("f", "tần số, MHz"), ("d", "cự ly, km"), ("32,4", "hằng số làm tròn của ITU (chính xác hơn là 32,448)")]),
           S.formula("Suy hao riêng do mưa, ITU-R P.838-3 [S37, tr. 1, 6]", r"\gamma_R = k\,R^{\alpha}\ \ (\mathrm{dB/km})", [("R", "cường độ mưa, mm/h"), ("k, α", "hệ số phụ thuộc tần số và phân cực, tính từ Bảng 1 đến 4 của khuyến nghị"), ("tổng suy hao", "γ nhân đoạn đường đi trong mưa")])],
 slides=[
  D.cover("Sóng, tần số và suy hao", "Mang tin bằng sóng, dải tần được cấp, suy hao khi đi xa và khi gặp mưa.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 04"),
  D.slide("Mang tin bằng cách biến đổi sóng", D.ul(["Sóng đều đều không mang tin; ta đổi <b>biên độ</b>, <b>pha</b> hoặc cả hai theo dữ liệu.", "Nhiều trạng thái phân biệt được: mỗi lần gửi chở nhiều bit, nhưng cần tín hiệu sạch hơn.",
      "Đường xuống băng Ku của Starlink dùng 4QAM và 16QAM theo nhóm UT Austin; bài không khẳng định chỉ có hai kiểu [S02, tr. 8]."]) + D.callout("info", "Kiến thức nền", "Phần nguyên lý điều chế chưa có nguồn riêng trong bộ tài liệu.")),
  D.slide("Dải tần được cấp phép cho Gen2", D.tbl(["Dải (GHz)", "Thường dùng cho", "Nguồn"], [
      ["Ku xuống 10,7 đến 12,7", "Thiết bị người dùng", "[S12, tr. 4]"], ["Ku lên 14,0 đến 14,5", "Thiết bị người dùng", "[S12, tr. 5]"], ["Ka xuống 17,8 đến 18,6", "Trạm cổng", "[S12, tr. 5]"], ["E xuống 71 đến 76; lên 81 đến 86", "Trạm cổng", "[S12, tr. 5]; [S14, tr. 1]"]]) +
      D.callout("warn", "Bẫy", "FCC <b>không</b> chia “Ku cho người dùng, Ka cho trạm cổng”. Cách chia lấy từ bài nghiên cứu và hồ sơ Starlink tại Anh. Cấp phép chưa có nghĩa đang dùng.")),
  D.slide("Suy hao không gian tự do", D.fig("chart-fspl.png", 1100, cap="L = 32,4 + 20·log f + 20·log d (dB), f tính MHz, d tính km [S36, tr. 5]")),
  D.slide("Sổ thu chi đường truyền", D.fig("d05-so-thu-chi.png", 1060)),
  D.slide("Mưa làm yếu sóng", D.fig("chart-mua.png", 1060, cap=f"Mưa 50 mm/h: {n(P.rain_db_per_km(12, 50), 2)} dB/km ở 12 GHz, {n(P.rain_db_per_km(20, 50), 2)} dB/km ở 20 GHz (mô hình, chưa nhân đoạn đường trong mưa)")),
  D.slide("Ba bẫy khi đọc về tần số", D.cards([("Cấp phép khác đang dùng", "Giấy phép nêu băng được phép, không nói băng nào đang chạy."), ("Mô hình khác số đo", "Suy hao ITU là mô hình chung, không phải đo trên Starlink."), ("Thiếu số thật", "Phiếu thiết bị không nêu độ lợi và công suất phát nên chưa dựng được sổ thu chi thật.")], 3)),
  D.endcard("Tự kiểm tra", D.ul(["Cự ly gấp đôi thì suy hao tự do tăng bao nhiêu dB?", "Vì sao mưa ảnh hưởng 20 GHz nhiều hơn 12 GHz?", "FCC có chia Ku cho người dùng không?"])),
 ],
 examples=[
  S.example(1, "Suy hao tự do ở 12 GHz", "Tính suy hao không gian tự do ở 12 GHz tới vệ tinh ngay trên đầu ở 550 km và ở địa tĩnh 35.786 km.", [
      ("Đổi tần số sang MHz: f = 12.000 MHz.", "20 log10(12.000) = 81,58 dB"),
      ("Cự ly 550 km.", f"L = 32,4 + 81,58 + 20·log10(550) = {n(P.fspl_db(12, 550), 1)} dB"),
      ("Cự ly 35.786 km.", f"L = 32,4 + 81,58 + 20·log10(35.786) = {n(P.fspl_db(12, 35786), 1)} dB"),
      ("Chênh nhau.", f"{n(P.fspl_db(12, 35786), 1)} − {n(P.fspl_db(12, 550), 1)} = {n(P.fspl_db(12, 35786) - P.fspl_db(12, 550), 1)} dB")],
      f"<b>{n(P.fspl_db(12, 550), 1)} dB</b> so với <b>{n(P.fspl_db(12, 35786), 1)} dB</b>; địa tĩnh mất thêm {n(P.fspl_db(12, 35786) - P.fspl_db(12, 550), 1)} dB.", f"Chênh {n(P.fspl_db(12, 35786) - P.fspl_db(12, 550), 1)} dB tức công suất thu yếu hơn khoảng {n(10 ** ((P.fspl_db(12, 35786) - P.fspl_db(12, 550)) / 10), 0)} lần. Dạng chính xác (5) cho kết quả lệch {n(P.fspl_exact_db(12, 550) - P.fspl_db(12, 550), 3)} dB do hằng số 32,4 làm tròn."),
  S.example(2, "Cự ly gấp đôi", "Cự ly tới vệ tinh tăng gấp đôi thì suy hao tự do tăng bao nhiêu dB? Có phụ thuộc tần số không?", [
      ("Hiệu hai suy hao cùng tần số.", "ΔL = 20·log10(d₂) − 20·log10(d₁) = 20·log10(d₂/d₁)"),
      ("Với d₂/d₁ = 2.", f"ΔL = 20·log10(2) = {n(20 * __import__('math').log10(2), 2)} dB")],
      f"tăng <b>{n(20 * __import__('math').log10(2), 2)} dB</b>, không phụ thuộc tần số.", "Hằng số và số hạng tần số bị triệt tiêu khi lấy hiệu, nên “cự ly gấp đôi, thêm 6 dB” đúng ở mọi tần số."),
  S.example(3, "Mưa to ở 12 GHz và 20 GHz", "Mưa 50 mm/h, phân cực ngang, đường đi trong mưa 3 km. Tổng suy hao do mưa ở 12 và 20 GHz?", [
      ("Hệ số ở 12 GHz, phân cực ngang (Bảng 5 của khuyến nghị).", f"k = {n(P.rain_kalpha(12, 'H')[0], 5)}; α = {n(P.rain_kalpha(12, 'H')[1], 4)}"),
      ("γ = k·R^α với R = 50.", f"γ(12 GHz) = {n(P.rain_kalpha(12, 'H')[0], 5)} × 50^{n(P.rain_kalpha(12, 'H')[1], 4)} = {n(P.rain_db_per_km(12, 50), 2)} dB/km"),
      ("Cùng cách ở 20 GHz.", f"γ(20 GHz) = {n(P.rain_kalpha(20, 'H')[0], 5)} × 50^{n(P.rain_kalpha(20, 'H')[1], 4)} = {n(P.rain_db_per_km(20, 50), 2)} dB/km"),
      ("Nhân đoạn đường 3 km.", f"12 GHz: {n(P.rain_db_per_km(12, 50) * 3, 1)} dB; 20 GHz: {n(P.rain_db_per_km(20, 50) * 3, 1)} dB")],
      f"<b>{n(P.rain_db_per_km(12, 50) * 3, 1)} dB</b> ở 12 GHz và <b>{n(P.rain_db_per_km(20, 50) * 3, 1)} dB</b> ở 20 GHz.", "Hệ số k, α do công thức của khuyến nghị tính ra, đã đối chiếu với Bảng 5 tại 12 và 20 GHz (trùng đến chữ số công bố). Đoạn 3 km do ví dụ giả định. Đây không phải số đo trên Starlink."),
 ],
 widget="link", study=["04-song-va-suy-hao.md"], figs=[("d05-so-thu-chi.png", "Sổ thu chi đường truyền: cộng (xanh), trừ (đỏ), phần còn lại phải lớn hơn nhiễu"), ("h08-mua.svg", "Suy hao riêng do mưa theo cường độ mưa ở 12 và 20 GHz (ITU-R P.838-3)")], notebook="04_song_suy_hao.ipynb",
 quiz=[
  Q("Tính", "Cự ly tới vệ tinh tăng gấp đôi thì suy hao không gian tự do tăng thêm bao nhiêu dB?", f"{n(20 * __import__('math').log10(2), 2)} dB", ["3,01 dB", "12,04 dB", "2 dB"], "ΔL = 20·log10(2) = 6,02 dB. 3,01 dB là của 10·log10(2), tức công suất chứ không phải bình phương cự ly."),
  Q("Tính", "Suy hao tự do ở 12 GHz tới vệ tinh ngay trên đầu ở 550 km là khoảng bao nhiêu?", f"{n(P.fspl_db(12, 550), 1)} dB", [f"{n(P.fspl_db(12, 35786), 1)} dB", f"{n(P.fspl_db(12, 550) - 20, 1)} dB", f"{n(P.fspl_db(2, 550), 1)} dB"], f"L = 32,4 + 20·log10(12.000) + 20·log10(550) = {n(P.fspl_db(12, 550), 1)} dB. 205,1 dB là của địa tĩnh, 153,2 dB là ở 2 GHz."),
  Q("Khái niệm", "Vì sao mưa ảnh hưởng 20 GHz nhiều hơn 12 GHz?", f"Hệ số k tăng theo tần số: ở 50 mm/h mô hình cho {n(P.rain_db_per_km(12, 50), 2)} dB/km ở 12 GHz và {n(P.rain_db_per_km(20, 50), 2)} dB/km ở 20 GHz", ["Vì 20 GHz đi xa hơn", "Vì hạt mưa chỉ cản sóng thấp tần", "Vì vệ tinh phát mạnh hơn ở 12 GHz"], "Bước sóng càng ngắn thì giọt mưa càng đáng kể so với bước sóng; k tăng theo tần số [S37, tr. 6]."),
  Q("Đọc nguồn", "Nói “FCC quy định Ku cho người dùng, Ka cho trạm cổng” là đúng hay sai?", "Sai: giấy phép gộp các băng chung một nhãn; cách chia lấy từ bài nghiên cứu và hồ sơ Starlink tại Anh", ["Đúng: FCC ghi rõ từng băng", "Đúng: nhưng chỉ cho Gen1", "Sai: Ku dành cho trạm cổng"], "Giấy phép xếp Ku, Ka, V, E, W chung nhãn “liên kết dịch vụ và trạm cổng” [S12, tr. 3, 4]; còn cho dùng liên kết người dùng ở một phần Ka có điều kiện [S12, tr. 7]."),
  Q("Khái niệm", "“Sổ thu chi” đường truyền cộng và trừ những khoản nào?", "Cộng công suất phát và độ lợi hai ăng-ten; trừ suy hao tự do và suy hao khí quyển, mưa", ["Chỉ cộng công suất phát và trừ cự ly", "Cộng suy hao tự do và trừ độ lợi ăng-ten", "Chỉ tính suy hao do mưa"], "Phần còn lại phải lớn hơn nhiễu mới giải mã được; tăng công suất, dùng ăng-ten lợi hơn hoặc gửi chậm hơn đều là cách bù."),
  Q("Giới hạn", "Vì sao nhóm chưa dựng được sổ thu chi thật của Starlink?", "Phiếu thông số thiết bị không nêu độ lợi ăng-ten và công suất phát", ["Vì sóng vô tuyến không tính được", "Vì Starlink không dùng sóng vô tuyến", "Vì FCC cấm công bố"], "Bộ nguồn không có các số này [S16, truy cập 26/11/2026]; không đoán thay."),
  Q("Phân biệt", f"Con số {n(P.rain_db_per_km(12, 50), 2)} dB/km (mưa 50 mm/h, 12 GHz) là loại số nào?", "Số tự tính từ mô hình ITU, không phải số đo trên Starlink", ["Số đo của SpaceX", "Số đo độc lập ở Vancouver", "Số công bố của FCC"], "Số do công thức của ITU-R P.838-3 tính ra [S37, tr. 1, 6]; số đo thật trên Starlink ở module 11."),
  Q("Tính", "Nếu mưa 50 mm/h, đoạn đường trong mưa 3 km, suy hao do mưa ở 12 GHz (phân cực ngang) là khoảng?", f"{n(P.rain_db_per_km(12, 50) * 3, 1)} dB", [f"{n(P.rain_db_per_km(12, 50), 2)} dB", f"{n(P.rain_db_per_km(20, 50) * 3, 1)} dB", f"{n(P.rain_db_per_km(12, 5) * 3, 2)} dB"], f"γ × L = {n(P.rain_db_per_km(12, 50), 2)} × 3 = {n(P.rain_db_per_km(12, 50) * 3, 1)} dB. 20 GHz cho {n(P.rain_db_per_km(20, 50) * 3, 1)} dB."),
 ], terms=["fspl", "mua", "db", "ku", "ka", "qam"]))
