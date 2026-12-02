# -*- coding: utf-8 -*-
"""Module 09-13."""
import math, statistics
import phys as P
import deck_lib as D
import site_lib as S
n = S.fm
def Q(kind, q, ok, wrongs, ex): return (kind, q, ok, wrongs, ex)
MODS = []

# ===================================================== M09
rep5, rep3 = 9643 / 5, 9643 / 3
yrs = (2038 + 41 / 365 - (2026 + 9 / 365))
MODS.append(dict(
 id="09", slug="09-van-hanh-tuoi-tho", title="Vận hành, tuổi thọ và môi trường", short="Vận hành, tuổi thọ",
 blurb="Vệ tinh đi qua những chặng nào, vì sao phải đốt động cơ để giữ chỗ, ba phát biểu về tuổi thọ, độ tin cậy 99% nghĩa là gì, rác và thiên văn.",
 items="Ý 1: khả năng vận hành, thời gian duy trì", minutes=45, prereq=["02", "08"],
 objectives=["Mô tả vòng đời một vệ tinh: chèn thấp, kiểm tra, nâng quỹ đạo, vận hành, hạ.",
             "Giải thích vì sao ở quỹ đạo thấp phải đốt động cơ giữ chỗ, và vì sao hạ chủ động.",
             "Đọc ba phát biểu về tuổi thọ mà không gộp, và tính nhịp thay vệ tinh trong mô hình dạy học.",
             "Đọc con số độ tin cậy 99% đúng mức: nguồn không định nghĩa cách tính."],
 plain="Vệ tinh vừa rời tên lửa ở độ cao thấp, dưới 400 km. Nếu không qua kiểm tra ban đầu, nó được hạ ngay; nếu đạt, vài ngày sau nó bắt đầu nâng lên độ cao làm việc rồi ở đó. Ngay ở vài trăm km vẫn còn chút khí quyển rất loãng, nên vệ tinh bị cản nhẹ và phải đốt động cơ đều đặn để không tụt xuống. Khi đến cuối đời, tốt nhất là chủ động hạ để nó rơi vào khí quyển và cháy, chứ không để thành rác. “Sống bao lâu” có ít nhất ba nghĩa, và SpaceX nêu ba phát biểu khác mốc tính, nên đừng gộp thành một số.",
 formulas=[S.formula("Nhịp thay vệ tinh trong mô hình dạy học (trạng thái dừng)", r"\text{số vệ tinh thay mỗi năm}\approx\frac{N}{L}", [("N", "số vệ tinh cần duy trì"), ("L", "tuổi thọ tính bằng năm; giả định mọi vệ tinh sống đúng L năm"), ("lưu ý", "chỉ là ước lượng bậc độ lớn, không phải kế hoạch của SpaceX")])],
 slides=[
  D.cover("Vận hành, tuổi thọ và môi trường", "Từ lúc rời tên lửa tới lúc hạ quỹ đạo.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 09"),
  D.slide("Vòng đời một vệ tinh", D.fig("d03-vong-doi.png", 1060)),
  D.slide("Giữ chỗ ở quỹ đạo thấp", D.cards([("Lực cản", "Ở vài trăm km vẫn còn khí quyển loãng, vệ tinh bị cản nhẹ."), ("Động cơ Hall argon", "Lực đẩy 170 mN, gấp 2,4 lần và xung riêng gấp 1,5 lần thế hệ đầu [S39, tr. 27]."), ("Việc phải làm", "Nâng, giữ chỗ bằng đốt hằng ngày, né, rồi hạ quỹ đạo [S20, truy cập 26/11/2026; S16].")], 3)),
  D.slide("Ba phát biểu về tuổi thọ", D.tbl(["Nguồn", "Phát biểu", "Mốc tính"], [["Trang độ cao [S20]", "thiết kế phục vụ từ 5 năm trở lên", "từ khi tới độ cao vận hành"], ["Hồ sơ xin sửa đổi [S17, Schedule S MOD, tr. 2]", "ước tính 5 năm", "từ ngày phóng"], ["Hồ sơ SEC [S28]", "3 đến 5 năm; kế toán: băng rộng 5 năm, di động thế hệ đầu 3 năm", "tuổi thọ hữu ích"]]) + D.callout("warn", "Không gộp", "Ba phát biểu khác mốc tính và khác mục đích; thời hạn giấy phép đến 10/2/2038 không phải tuổi thọ vệ tinh [S12, tr. 13].")),
  D.slide("Độ tin cậy 99% nghĩa là gì", D.bigq("SpaceX nêu độ tin cậy khoảng 99% sau khi triển khai gần 4.000 vệ tinh.") + D.callout("warn", "Không định nghĩa", "Nguồn không nói đếm cái gì, trên mẫu nào, trong bao lâu [S01, tr. 2]. Không biến thành số vệ tinh hỏng cụ thể.") + D.ul(["Năm 2023 SpaceX báo loại 20 vệ tinh Gen2 khỏi triển khai tiếp; 2 vệ tinh hạ quỹ đạo thất bại [S12, tr. 29]."])),
  D.slide("Hạ chủ động và mảnh vụn", D.cards([("Cam kết", "Không để mảnh vụn tồn tại quá 5 năm nếu vệ tinh mất khả năng cơ động [S01, tr. 2]."), ("Sống sót khi tái nhập", "SpaceX dự đoán khoảng 5% khối lượng V2 Mini, chủ yếu mảnh silicon rất nhỏ [S24, tr. 3]."), ("Số đếm độc lập", "26/11/2026, McDowell: 1.572 đã hạ cho tái nhập sau khi tới quỹ đạo vận hành; 154 rơi không điều khiển [S15, truy cập 26/11/2026].")], 3)),
  D.slide("Va chạm, thiên văn, khí quyển", D.kv([("Tránh va chạm", "SpaceX báo cơ động khi rủi ro từ một phần một triệu [S12, tr. 29]"), ("Thiên văn", "NASA, NSF và nhiều nhà thiên văn từng lo ngại [S12, tr. 30]; SpaceX dùng màng gương, sơn đen, xoay pin [S01, tr. 3]"), ("Khí quyển", "FCC chưa yêu cầu đánh giá thêm vì hồ sơ chưa chứng minh tác động [S12, tr. 33]")]) + D.callout("warn", "Đánh giá pháp lý, không phải phép đo", "FCC cho rằng các cam kết vẫn đủ giải quyết mối lo đã nêu [S12, tr. 31]; chưa có số đo độ sáng trong bộ nguồn.")),
  D.endcard("Tự kiểm tra", D.ul(["Vì sao phải đốt động cơ để “đứng yên” ở 550 km?", "Ba phát biểu tuổi thọ khác nhau ở mốc nào?", "99% độ tin cậy dùng được thế nào?"])),
 ],
 examples=[
  S.example(1, "Nhịp thay vệ tinh", "Để duy trì 9.643 vệ tinh ở quỹ đạo vận hành (số của McDowell, 26/11/2026), nếu tuổi thọ là 5 năm hoặc 3 năm thì mỗi năm phải thay khoảng bao nhiêu?", [
      ("Số vệ tinh ở quỹ đạo vận hành [S15, truy cập 26/11/2026].", "N = 9.643"),
      ("Giả định dạy học: trạng thái dừng, mọi vệ tinh sống đúng L năm, nên mỗi năm thay N/L.", "số thay mỗi năm ≈ N / L"),
      ("L = 5 năm.", f"9.643 / 5 = {n(rep5, 0)} vệ tinh mỗi năm"),
      ("L = 3 năm.", f"9.643 / 3 = {n(rep3, 0)} vệ tinh mỗi năm")],
      f"khoảng <b>{n(rep5, 0)}</b> (L = 5) hoặc <b>{n(rep3, 0)}</b> (L = 3) vệ tinh mỗi năm.", "Ước lượng bậc độ lớn để thấy vì sao tuổi thọ quyết định nhịp phóng. Không phải kế hoạch của SpaceX; số vệ tinh cũng thay đổi theo thời gian."),
  S.example(2, "Đọc con số 99%", "SpaceX nêu độ tin cậy khoảng 99% sau gần 4.000 vệ tinh [S01, tr. 2]. Có kết luận được “khoảng 40 vệ tinh hỏng” không?", [
      ("Nếu hiểu “1% không đạt” trên 4.000 vệ tinh.", f"4.000 × 0,01 = {n(40, 0)}"),
      ("Nhưng nguồn nói “độ tin cậy” đếm cái gì? Hỏng khi phóng, hỏng trong vận hành, hay bị hạ?", "nguồn không định nghĩa"),
      ("So với số đếm độc lập của McDowell ngày 26/11/2026: 154 rơi không điều khiển sau hỏng, 181 hỏng trước quỹ đạo vận hành [S15, truy cập 26/11/2026]; hai bộ số khác phạm vi và thời điểm.", "không so trực tiếp")],
      "không kết luận được; “99%” chỉ dùng như lời hãng nói, không thành số vệ tinh hỏng.", "Một phần trăm không kèm định nghĩa, mẫu và thời gian thì không dùng được cho tính toán."),
  S.example(3, "Giấy phép dài hơn tuổi thọ", "Giấy phép Gen2 có thời hạn đến 10/2/2038 [S12, tr. 13]. So với tuổi thọ 5 năm thì sao?", [
      ("Từ ngày cấp 9/1/2026 tới hết hạn.", f"≈ {n(yrs, 1)} năm"),
      ("Chia cho tuổi thọ 5 năm.", f"{n(yrs, 1)} ÷ 5 = {n(yrs / 5, 1)}"),
      ("Điều cần phân biệt.", "thời hạn giấy phép không phải tuổi thọ vệ tinh")],
      f"giấy phép dài khoảng <b>{n(yrs, 1)} năm</b>, gấp khoảng {n(yrs / 5, 1)} lần một đời vệ tinh 5 năm: suy ra chòm sao phải được thay nhiều lần trong thời hạn giấy phép (suy luận, không phải kế hoạch công bố).", "Hai con số trả lời hai câu hỏi khác nhau: một là quyền hoạt động, một là độ bền phần cứng."),
 ],
 widget=None, study=["09-van-hanh-tuoi-tho.md"], figs=[("d03-vong-doi.png", "Vòng đời vệ tinh và ba phát biểu tuổi thọ"), ("h18-vong-doi.svg", "Các chặng của vòng đời vệ tinh")], notebook=None,
 quiz=[
  Q("Khái niệm", "Vì sao vệ tinh ở vài trăm km vẫn phải đốt động cơ để giữ độ cao?", "Còn khí quyển rất loãng cản nhẹ vệ tinh làm quỹ đạo thấp dần", ["Vì Mặt Trăng kéo vệ tinh lên", "Vì pin mặt trời kéo vệ tinh xuống", "Vì không có hấp dẫn ở độ cao đó"], "SpaceX nói vệ tinh giữ vị trí trong shell bằng các lần đốt hằng ngày [S20, truy cập 26/11/2026]; phần vật lý lực cản là kiến thức nền."),
  Q("Đọc nguồn", "Vệ tinh không qua kiểm tra ban đầu ở quỹ đạo chèn thấp (dưới 400 km) thì?", "Được hạ nhanh, chủ động hoặc nhờ lực cản khí quyển", ["Được nâng lên shell và bỏ qua lỗi", "Được giữ lại làm dự phòng", "Được chuyển sang quỹ đạo địa tĩnh"], "Theo mô tả của SpaceX [S01, tr. 2]."),
  Q("Đọc nguồn", "Phát biểu tuổi thọ nào tính “từ ngày phóng”?", "Hồ sơ xin sửa đổi của SpaceX: ước tính 5 năm", ["Trang độ cao: 5 năm trở lên", "Hồ sơ SEC: 3 đến 5 năm hữu ích", "Giấy phép FCC: đến 10/2/2038"], "Trang độ cao tính từ khi tới độ cao vận hành [S20]; hồ sơ xin tính từ ngày phóng [S17, Schedule S MOD, tr. 2]; thời hạn giấy phép không phải tuổi thọ [S12, tr. 13]."),
  Q("Tính", "Để duy trì 9.643 vệ tinh với tuổi thọ 5 năm (mô hình dạy học), mỗi năm thay khoảng bao nhiêu?", f"khoảng {n(rep5, 0)}", [f"khoảng {n(rep5 / 5, 0)}", f"khoảng {n(rep5 * 5, 0)}", "khoảng 9.643"], f"N/L = 9.643/5 = {n(rep5, 0)}. Đây là ước lượng bậc độ lớn, không phải kế hoạch của SpaceX."),
  Q("Đọc nguồn", "“Độ tin cậy khoảng 99%” của SpaceX dùng được thế nào?", "Chỉ như lời hãng nói; nguồn không định nghĩa cách tính nên không đổi ra số vệ tinh hỏng", ["Suy ra đúng 40 vệ tinh hỏng", "Là số đo độc lập", "Bằng tỉ lệ vệ tinh còn hoạt động hôm nay"], "Nguồn không nêu đếm cái gì, trên mẫu nào, trong bao lâu [S01, tr. 2]."),
  Q("Đọc nguồn", "Thời hạn giấy phép Gen2 đến 10/2/2038 nghĩa là gì?", "Quyền hoạt động theo giấy phép, không phải tuổi thọ vệ tinh", ["Mọi vệ tinh sống đến 2038", "Vệ tinh phải hạ trước 2038", "Tuổi thọ thiết kế của V3"], "Hai con số trả lời hai câu hỏi khác nhau [S12, tr. 13]."),
  Q("Đọc nguồn", "SpaceX dự đoán phần nào của V2 Mini có thể sống sót qua tái nhập?", "Khoảng 5% khối lượng, chủ yếu mảnh silicon rất nhỏ từ tế bào pin", ["Toàn bộ vệ tinh", "Chỉ động cơ", "Không có gì, đã chứng minh cháy hết"], "Năm 2025 SpaceX nêu như vậy [S24, tr. 3], dù trước đó nêu thiết kế cháy hết [S23, tr. 1]."),
  Q("Đọc nguồn", "FCC ghi gì về mối lo thiên văn của Gen2?", "NASA, NSF và nhiều nhà thiên văn từng lo; FCC cho rằng cam kết đủ giải quyết, đó là đánh giá pháp lý, không phải phép đo", ["FCC đo độ sáng vệ tinh và kết luận không ảnh hưởng", "Không ai lo ngại", "FCC cấm Gen2 vì thiên văn"], "[S12, tr. 30, 31]; SpaceX nêu màng gương, sơn đen, xoay pin nhưng viết chưa biết đầy đủ hiệu quả trước khi có quan sát trên quỹ đạo [S01, tr. 3]."),
 ], terms=["tuoi-tho", "ha-quy-dao", "tai-nhap", "hall"]))

# ===================================================== M10
MODS.append(dict(
 id="10", slug="10-thiet-bi-mat-dat", title="Thiết bị thu phát mặt đất: terminal, trạm cổng, PoP", short="Thiết bị mặt đất",
 blurb="Hộp ở nhà phải làm gì, đọc phiếu thông số, điện thực tế, trạm cổng và PoP, vị trí PoP ảnh hưởng đường đi ra sao.",
 items="Ý 4: thiết bị thu phát mặt đất", minutes=45, prereq=["04", "05"],
 objectives=["Kể những việc hộp ở nhà phải làm để nói chuyện với một vệ tinh đang bay.",
             "Đọc bảng thông số bốn phiên bản thiết bị người dùng và tính điện tiêu thụ theo ngày, theo tháng.",
             "Phân biệt số phiếu thông số (nhà sản xuất) với số đo thực tế (nhóm khác).",
             "Mô tả trạm cổng và PoP, và nói rõ bộ nguồn chưa có tổng số toàn cầu."],
 plain="Để nói chuyện với một vệ tinh đang bay, hộp ở nhà phải tìm vệ tinh, hướng búp sóng và bám theo, bù lệch tần, đổi vệ tinh khi được lệnh, giữ đồng bộ thời gian, và chịu nắng mưa. Mỗi việc đều tốn điện, nên phiếu thông số ghi điện tiêu thụ trung bình từ 25 W cho bản nhỏ nhất tới 100 W cho bản lớn. Phía bên kia, trạm cổng gom lưu lượng của rất nhiều người, nối cáp quang vào mạng mặt đất, rồi tới điểm hiện diện (PoP) để ra Internet. Vị trí của PoP quyết định gói tin phải đi thêm bao xa dưới mặt đất.",
 formulas=[S.formula("Điện tiêu thụ theo thời gian", r"E=P\cdot t", [("P", "công suất trung bình (W)"), ("t", "thời gian (giờ)"), ("E", "điện (Wh); chia 1.000 ra kWh")])],
 slides=[
  D.cover("Thiết bị thu phát mặt đất", "Terminal, trạm cổng và điểm hiện diện (PoP).", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 10"),
  D.slide("Việc hộp ở nhà phải làm", D.cards([("Tìm và bám", "Tìm vệ tinh, hướng búp sóng và bám theo."), ("Đổi vệ tinh", "Chuyển khi vệ tinh lặn hoặc bị che."), ("Bù lệch tần", "Doppler cỡ vài trăm kHz (module 06)."), ("Chịu thời tiết", "IP67, làm việc từ −30 đến 50 °C [S16, phiếu Standard, tr. 3].")], 2)),
  D.slide("Bốn phiên bản thiết bị", D.tbl(["Phiên bản", "Trường nhìn", "Điện trung bình", "Khối lượng"], [["Standard 4 X", "110°", "75 đến 100 W", "2,9 kg"], ["V5", "110°", "35 đến 50 W", "1,1 kg"], ["Mini", "110°", "25 đến 40 W", "1,10 kg"], ["Performance Gen 3", "140°", "75 đến 100 W", "5,2 kg"]], "xl") + '<p style="font-size:21px">[S16, phiếu Standard, tr. 3; phiếu V5, tr. 3; phiếu Mini, tr. 3; phiếu Performance, tr. 4]</p>'),
  D.slide("Điện thực tế so với phiếu", D.kv([("56,3 W", "trung bình bộ thiết bị, đo bằng ổ cắm thông minh [S06, tr. 7]"), ("144,5 W", "cao nhất trong phép đo [S06, tr. 7]"), ("146,3 W", "trung bình khi làm tan tuyết 10 giờ, đêm bão tuyết 19 sang 20/12/2022 [S06, tr. 7]"), ("75 đến 100 W", "điện trung bình trên phiếu Standard, để so mốc [S16, phiếu Standard, tr. 3]")]) + D.callout("warn", "Không so trực tiếp", "S06 không nói đời thiết bị nào, đo bao lâu; phiếu Standard không nêu điều kiện đo công suất.")),
  D.slide("Trạm cổng", D.kv([("Chín ăng-ten", "mỗi trạm thường có chín ăng-ten parabol trong vòm bảo vệ (suy từ traceroute và thông tin cộng đồng) [S05, tr. 4]"), ("Bảy trạm", "ở quần đảo Anh, hồ sơ nộp Ofcom 3/2025, ăng-ten băng Ka [S14, tr. 2]"), ("Hơn 100 địa điểm", "hơn 1.500 ăng-ten ở Mỹ, SpaceX nêu 7/2025 [S25, truy cập 26/11/2026]")]) + D.callout("warn", "Chưa có tổng số toàn cầu", "Bộ nguồn không có tổng số trạm cổng hay PoP trên thế giới; bảy trạm ở Anh không phải tổng số.")),
  D.slide("PoP và đường đi của gói tin", D.cards([("Vị trí PoP quan trọng", "S06 suy ra ở vùng Vancouver, lưu lượng tới Sydney được chuyển qua một máy chủ đám mây ở Seattle [S06, tr. 4, 6]."), ("Có PoP trong nước", "Philippines sau khi có PoP (5/2023): độ trễ tới máy chủ trong nước giảm 90% [S04, tr. 4]."), ("Chưa có tổng số", "Bộ nguồn không có tổng số trạm cổng hay PoP toàn cầu.")], 3)),
  D.slide("Che khuất và góc ngẩng tối thiểu", D.kv([("Thung lũng", "mất kết nối mỗi 1 đến 3 phút dù ứng dụng chỉ báo bị che 2% [S06, tr. 9]"), ("25°", "SpaceX nêu, dẫn đơn năm 2020, góc ngẩng tối thiểu của thiết bị có thể thấp tới 25° với đại đa số vệ tinh [S17, phụ lục kỹ thuật AMD, tr. 7]"), ("Phiếu thiết bị", "không nêu góc ngẩng tối thiểu [S16, truy cập 26/11/2026]")]) + D.callout("warn", "Chưa phải thông số hiện hành", "Đó là điều SpaceX nêu trong hồ sơ, chưa được xác nhận là thông số đang dùng.")),
  D.endcard("Tự kiểm tra", D.ul(["Terminal 75 W chạy cả ngày dùng bao nhiêu kWh?", "56,3 W so với phiếu thông số nói gì?", "Vì sao vị trí PoP ảnh hưởng độ trễ?"])),
 ],
 examples=[
  S.example(1, "Điện một ngày, một tháng", "Một thiết bị Standard tiêu thụ trung bình 75 đến 100 W, chạy suốt ngày. Dùng bao nhiêu kWh mỗi ngày và mỗi tháng (30 ngày)?", [
      ("Đổi W sang kWh cho 24 giờ: E = P × 24 / 1.000.", f"75 W → {n(75 * 24 / 1000, 2)} kWh; 100 W → {n(100 * 24 / 1000, 2)} kWh"),
      ("Nhân 30 ngày.", f"{n(75 * 24 / 1000 * 30, 0)} đến {n(100 * 24 / 1000 * 30, 0)} kWh"),
      ("So với bản V5, 35 đến 50 W.", f"{n(35 * 24 / 1000, 2)} đến {n(50 * 24 / 1000, 2)} kWh mỗi ngày; {n(35 * 24 / 1000 * 30, 1)} đến {n(50 * 24 / 1000 * 30, 0)} kWh mỗi tháng")],
      f"Standard: <b>{n(75 * 24 / 1000, 1)} đến {n(100 * 24 / 1000, 1)} kWh</b> mỗi ngày, <b>{n(75 * 24 / 1000 * 30, 0)} đến {n(100 * 24 / 1000 * 30, 0)} kWh</b> mỗi tháng.", "Tính theo giá trị trung bình trên phiếu, chạy liên tục; thực tế đổi theo thời tiết và chế độ làm tan tuyết."),
  S.example(2, "Chế độ làm tan tuyết", "S06 đo chế độ làm tan tuyết chạy 10 giờ ở công suất trung bình 146,3 W. Điện dùng bao nhiêu, so với bình thường 56,3 W?", [
      ("Điện chế độ làm tan tuyết.", f"146,3 W × 10 giờ = {n(146.3 * 10, 0)} Wh = {n(146.3 * 10 / 1000, 3)} kWh"),
      ("Nếu 10 giờ ở mức trung bình 56,3 W.", f"56,3 × 10 = {n(56.3 * 10, 0)} Wh"),
      ("Tỉ số.", f"{n(146.3 / 56.3, 2)} lần")],
      f"<b>{n(146.3 * 10 / 1000, 2)} kWh</b>, khoảng {n(146.3 / 56.3, 1)} lần mức trung bình.", "Hai số cùng nguồn S06 (bản tiền in, một nơi, 2022): trung bình 56,3 W và 146,3 W trong đêm bão tuyết [S06, tr. 7]."),
  S.example(3, "Đọc phiếu thông số: năm câu hỏi", "Phiếu ghi “điện trung bình 75 đến 100 W”. Cần hỏi gì trước khi dùng con số này?", [
      ("Đo trong điều kiện nào?", "phiếu Standard không nêu điều kiện đo công suất"),
      ("Đời thiết bị nào?", "mỗi phiếu một phiên bản, không so lẫn với S06 vì không rõ đời"),
      ("Đây là gì?", "điện tiêu thụ của thiết bị mặt đất, không phải công suất phát vô tuyến"),
      ("Có độ lợi ăng-ten, công suất phát không?", "phiếu Standard không nêu"),
      ("Khi chạy thực tế?", "thời tiết và chế độ làm tan tuyết làm đổi mức điện")],
      "con số trên phiếu là số nhà sản xuất công bố, dùng được làm mốc nhưng không thay số đo.", "Thói quen: phiếu thông số là “công bố”, phép đo của nhóm khác là “đo”; không trộn."),
 ],
 widget=None, study=["10-thiet-bi-mat-dat.md"], figs=[("d04-goi-tin-tang-ip.png", "Đường đi gói tin qua trạm cổng và PoP")], notebook=None,
 quiz=[
  Q("Tính", "Một thiết bị 75 W chạy suốt 24 giờ dùng bao nhiêu kWh?", f"{n(75 * 24 / 1000, 1)} kWh", [f"{n(75 / 1000, 3)} kWh", f"{n(75 * 24, 0)} kWh", f"{n(75 * 24 / 1000 * 30, 0)} kWh"], "E = P·t = 75 × 24 / 1.000 = 1,8 kWh. 54 kWh là cho 30 ngày."),
  Q("Đọc nguồn", "Phiếu thông số ghi điện trung bình 25 đến 100 W. Đó là?", "Điện tiêu thụ của thiết bị mặt đất, không phải công suất phát vô tuyến", ["Công suất phát của vệ tinh", "Công suất phát vô tuyến của thiết bị", "Điện cả trạm cổng"], "Phiếu Standard còn không nêu độ lợi và công suất phát [S16, phiếu Standard, tr. 3]."),
  Q("Đọc nguồn", "S06 đo điện bộ thiết bị trung bình 56,3 W. Có nên so trực tiếp với phiếu Standard 75 đến 100 W?", "Không: S06 không nói đời thiết bị nào, đo bao lâu", ["Có: chứng minh phiếu sai", "Có: chứng minh S06 sai", "Không cần so vì cùng một số"], "Bản tiền in, một nơi, năm 2022 [S06, tr. 7]."),
  Q("Tính", "Chế độ làm tan tuyết 146,3 W chạy 10 giờ dùng bao nhiêu kWh?", f"{n(146.3 * 10 / 1000, 2)} kWh", [f"{n(146.3 / 1000, 2)} kWh", f"{n(146.3 * 10, 0)} kWh", f"{n(56.3 * 10 / 1000, 2)} kWh"], "146,3 W × 10 giờ = 1.463 Wh = 1,463 kWh."),
  Q("Đọc nguồn", "Mỗi trạm cổng thường có bao nhiêu ăng-ten theo S05 và đó là loại phát biểu nào?", "Chín ăng-ten parabol, nhận định suy từ traceroute và thông tin cộng đồng", ["Hai ăng-ten, SpaceX công bố", "Chín ăng-ten, FCC cấp phép", "Một ăng-ten, tự tính"], "[S05, tr. 4]; S04 cho biết không có nguồn chính thức về vị trí trạm cổng và PoP [S04, tr. 2]."),
  Q("Đọc nguồn", "Số “bảy trạm cổng” của hồ sơ Ofcom là gì?", "Số trạm cổng đang dùng ở quần đảo Anh tháng 3/2025, không phải tổng toàn cầu", ["Tổng số trạm cổng toàn cầu", "Tổng số trạm dùng băng E", "Số trạm cổng ở Mỹ"], "[S14, tr. 2]; tại Mỹ SpaceX nêu hơn 100 địa điểm, hơn 1.500 ăng-ten (7/2025) [S25]."),
  Q("Đọc nguồn", "Vì sao vị trí PoP ảnh hưởng độ trễ?", "Gói tin phải đi thêm quãng đường mặt đất tới PoP, dù đoạn vệ tinh ngắn", ["Vì PoP làm vệ tinh bay chậm", "Vì PoP chỉ hoạt động ban đêm", "Vì PoP quyết định tần số"], "Ở Philippines, có PoP trong nước làm độ trễ tới máy chủ trong nước giảm 90% [S04, tr. 4]; ở Vancouver lưu lượng tới Sydney qua Seattle [S06, tr. 4, 6]."),
  Q("Đọc nguồn", "Góc ngẩng tối thiểu 25° của thiết bị là gì trong bộ nguồn?", "Điều SpaceX nêu trong hồ sơ, dẫn đơn năm 2020; chưa phải thông số hiện hành được xác nhận", ["Thông số trong phiếu thiết bị", "Quy định của FCC", "Số tự tính"], "[S17, phụ lục kỹ thuật AMD, tr. 7]; phiếu thiết bị không nêu góc ngẩng tối thiểu."),
 ], terms=["terminal", "tram-cong", "pop"]))

# ===================================================== M11
ds = [20, 22, 24, 25, 26, 30, 400]; mean, med = statistics.mean(ds), statistics.median(ds)
drop = (218.12 - 181.52) / 218.12 * 100; spx = (48.5 - 33) / 48.5 * 100
MODS.append(dict(
 id="11", slug="11-chat-luong-han-che", title="Đánh giá chất lượng, hạn chế và vấn đề tồn tại", short="Chất lượng, hạn chế",
 blurb="Chất lượng gồm những đại lượng nào, trung vị và phân vị, các nhóm đã đo được gì, bufferbloat, so với địa tĩnh, mưa và che khuất, giới hạn của cả giải pháp.",
 items="Ý 5: hạn chế, vấn đề tồn tại, chất lượng", minutes=60, prereq=["04", "06", "10"],
 objectives=["Nêu các chiều của “chất lượng mạng” và vì sao không số nào thay được số khác.",
             "Phân biệt trung bình, trung vị và phân vị, và dùng đúng khi đọc bảng đo.",
             "Đọc bảng đo của nhiều nhóm mà không cộng hay xếp hạng các dòng khác điều kiện.",
             "Nêu giới hạn của cả giải pháp và nói rõ chỗ bộ nguồn chưa có số liệu."],
 plain="“Mạng tốt” có nhiều nghĩa: độ trễ (gọi video, chơi game), thông lượng (tải phim), độ dao động của trễ, mất gói, và có bị đứt không. Một con số không thay được các số còn lại. Mỗi số lại chỉ đúng cho nơi, thời gian và cách đo của nó: nhóm đo ở Bỉ năm 2022 không nói thay cho nhóm đo ở Đức năm 2024. Khi gửi nhanh hơn đường truyền chịu được, gói tin xếp hàng, trễ phình lên dù không mất gói (bufferbloat). Mưa, che khuất và di chuyển đều làm kém đi, nhưng bằng chứng hiện có chủ yếu là quan sát nhỏ ở vùng ôn đới.",
 formulas=[S.formula("Trung vị và phân vị", r"\text{trung vị}=\text{giá trị ở giữa},\qquad p_{99}=\text{giá trị mà 99\% số đo nằm dưới}", [("trung vị", "ít bị vài giá trị rất lớn kéo lệch, phản ánh trải nghiệm điển hình"), ("phân vị 99", "cho biết những lúc tệ nhất thỉnh thoảng gặp, ví dụ lúc gọi video giật")])],
 slides=[
  D.cover("Đánh giá chất lượng, hạn chế và vấn đề tồn tại", "Đo được gì, đọc thế nào, và giới hạn ở đâu.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 11"),
  D.slide("Chất lượng gồm những gì", D.tbl(["Đại lượng", "Người dùng cảm thấy"], [["Độ trễ", "gọi video, chơi game"], ["Thông lượng", "tải phim, tải tệp"], ["Dao động của trễ", "tiếng giật, hình khựng"], ["Mất gói", "phải gửi lại"], ["Độ sẵn sàng", "có bị đứt không"]], "xl")),
  D.slide("Trung vị hay trung bình", D.tbl(["Bảy phép đo độ trễ (ms)", "Trung bình", "Trung vị"], [["20, 22, 24, 25, 26, 30, 400", f"{n(mean, 1)}", f"{n(med, 0)}"]], "xl") + D.callout("info", "Ý nghĩa", "Một giá trị 400 ms kéo trung bình lên gấp ba, nhưng trung vị vẫn 25 ms. Phân vị 99 mới cho thấy những lúc tệ nhất.")),
  D.slide("Các nhóm đã đo được gì", D.tbl(["Ai đo", "Ở đâu, khi nào", "Độ trễ", "Tải xuống; lên (Mbit/s)"], [["Munich, Edinburgh [S04, tr. 3]", "M-Lab, 34 nước, từ 6/2021", "minRTT trung vị 40 đến 50 ms", "phân vị 75: 50 đến 100; 4 đến 12"], ["UCLouvain [S10, tr. 2, 5]", "một điểm ở Bỉ, từ 12/2021", "RTT không tải 46 đến 52 ms", "trung vị 178; 17"], ["Osnabrück, Twente [S07, tr. 5, 6]", "Đức, Hà Lan, 2023 đến đầu 2024", "RTT trung bình 61,52 và 63,53 ms", "UDP xuống khoảng 180 đến 250"]], "mid")),
  D.slide("Bufferbloat", D.kv([("2 đến 4 lần", "RTT tăng khi tải xuống, tới gần 400 đến 500 ms [S04, tr. 4]"), ("95 ms và 104 ms", "trung vị RTT khi tải xuống và tải lên [S10, tr. 2, 3]"), ("210 và 310 ms", "phân vị 99 tương ứng [S10, tr. 2, 3]"), ("Nguyên nhân", "S04 chỉ nêu bufferbloat như khả năng, chưa chứng minh [S04, tr. 4]")]) + D.callout("warn", "Hai bài trái nhau", "Về chiều nặng hơn và dùng công cụ khác nhau (TCP BBR so với QUIC Cubic); không ghép.")),
  D.slide("So với vệ tinh địa tĩnh (một nơi, một gói)", D.tbl(["Đại lượng", "Starlink", "Địa tĩnh"], [["Tải xuống trung vị", "178 Mbit/s", "82 Mbit/s"], ["Tải lên trung vị", "17 Mbit/s", "4,5 Mbit/s"], ["Thời gian tải trang (onLoad)", "2,12 s", "10,91 s"]], "xl") + D.callout("warn", "Giới hạn", "Chỉ một gói địa tĩnh (trần 100 xuống, 10 lên) và không đo RTT địa tĩnh [S10, tr. 2, 5, 6].")),
  D.slide("Mưa, che khuất, di chuyển", D.tbl(["Vấn đề", "Kết quả", "Mức bằng chứng"], [["Mưa [S07, tr. 8]", "xuống 181,52 Mbit/s khi mưa, 218,12 khi không", "Đức, Hà Lan; tương quan"], ["Mưa [S06, tr. 3, 7]", "giảm trung bình 27% khi có giáng thủy", "Vancouver 2022; tương quan"], ["Thung lũng [S06, tr. 9]", "mất kết nối mỗi 1 đến 3 phút", "quan sát"], ["Di chuyển [S06, tr. 3, 10]", "cách 16,5 s lại mất kết nối, kéo dài 5 s", "thử 30 phút, 2022"]], "mid")),
  D.slide("Giới hạn của cả giải pháp", D.cards([("Dung lượng", "chia sẻ trong từng vùng; London hết chỗ bán từ 11/2024 [S14, tr. 4]"), ("Đường nhìn", "che là đứt"), ("Thời tiết", "mưa ảnh hưởng mạnh hơn ở tần số cao"), ("Thay vệ tinh", "tuổi thọ vài năm, kéo theo chi phí và rác"), ("Chưa có số liệu", "an ninh, gây nhiễu, giá, mưa nhiệt đới, Việt Nam")], 3)),
  D.endcard("Tự kiểm tra", D.ul(["Vì sao dùng trung vị thay trung bình?", "Có xếp hạng được các dòng trong bảng đo không?", "Mưa làm giảm bao nhiêu phần trăm?"])),
 ],
 examples=[
  S.example(1, "Trung bình bị kéo lệch", "Bảy phép đo độ trễ (ms): 20, 22, 24, 25, 26, 30, 400. Tính trung bình và trung vị, nói con số nào mô tả trải nghiệm điển hình.", [
      ("Trung bình.", f"(20 + 22 + 24 + 25 + 26 + 30 + 400) / 7 = {n(sum(ds), 0)} / 7 = {n(mean, 1)} ms"),
      ("Trung vị: giá trị ở giữa khi sắp xếp.", f"sắp xếp rồi lấy phần tử thứ 4 = {n(med, 0)} ms"),
      ("Mức bị kéo lệch.", f"{n(mean, 1)} ÷ {n(med, 0)} = {n(mean / med, 1)} lần")],
      f"trung bình <b>{n(mean, 1)} ms</b>, trung vị <b>{n(med, 0)} ms</b>; trung vị mô tả trải nghiệm điển hình.", "Dữ liệu minh họa do nhóm đặt ra, không phải số đo Starlink. Phân vị 99 sẽ cho thấy giá trị 400 ms."),
  S.example(2, "Mưa làm giảm bao nhiêu phần trăm", "S07 thấy trung vị tải xuống 181,52 Mbit/s khi mưa và 218,12 khi không mưa. Giảm bao nhiêu phần trăm? Có đổi sang “mưa làm giảm 17% ở Starlink” được không?", [
      ("Hiệu số.", f"218,12 − 181,52 = {n(218.12 - 181.52, 2)} Mbit/s"),
      ("Chia cho mức không mưa.", f"{n(218.12 - 181.52, 2)} ÷ 218,12 = {n(drop, 1)}%"),
      ("Đối chiếu S06: giảm trung bình 27% khi có giáng thủy, ở Vancouver, nơi và cách đo khác.", "27%"),
      ("Hai số khác nhau.", "không ghép, không trung bình")],
      f"S07: giảm khoảng <b>{n(drop, 1)}%</b>; S06: <b>27%</b>; không có “một con số chung”.", "Phép tính phần trăm là của nhóm (tự tính) từ hai trung vị S07 [S07, tr. 8]. Nhóm không mưa của S07 chỉ gồm mẫu có bức xạ mặt trời trên 300 W/m², nên có thể lệch theo giờ. Cả ba phép đo mưa ở vùng ôn đới."),
  S.example(3, "Số công bố không phải số đo độc lập", "SpaceX nêu trung vị độ trễ giờ cao điểm ở Mỹ giảm từ 48,5 ms xuống 33 ms (3/2024). Giảm bao nhiêu phần trăm, và đó là loại số gì?", [
      ("Hiệu số.", f"48,5 − 33 = {n(48.5 - 33, 1)} ms"),
      ("Phần trăm.", f"{n(48.5 - 33, 1)} ÷ 48,5 = {n(spx, 1)}%"),
      ("Ai đo, đo thế nào? Lấy từ router của khách hàng, SpaceX tự công bố [S22, tr. 1].", "→ công bố, không phải đo độc lập")],
      f"giảm khoảng <b>{n(spx, 1)}%</b>; là số công bố của SpaceX.", "Đừng so thẳng với minRTT 40 đến 50 ms của S04: khác đại lượng (trung vị giờ cao điểm so với trung vị của minRTT), khác thời điểm và khác cách đo [S04, tr. 3]."),
 ],
 widget=None, study=["11-danh-gia-chat-luong.md"], figs=[("h19-hang-doi.svg", "Gửi nhanh hơn đường truyền chịu được thì gói phải xếp hàng: trễ phình lên dù không mất gói")], notebook=None,
 quiz=[
  Q("Tính", "Bảy số đo: 20, 22, 24, 25, 26, 30, 400. Trung vị là?", f"{n(med, 0)}", [f"{n(mean, 1)}", "30", "400"], f"Sắp xếp rồi lấy giá trị thứ 4 = 25. {n(mean, 1)} là trung bình, bị kéo lệch bởi 400."),
  Q("Khái niệm", "Vì sao phân vị 99 hữu ích khi đánh giá độ trễ?", "Cho biết những lúc tệ nhất thỉnh thoảng gặp, ví dụ lúc gọi video bị giật", ["Cho biết độ trễ thấp nhất", "Bằng trung bình cộng", "Chỉ dùng cho thông lượng"], "Trung vị mô tả trải nghiệm điển hình, phân vị 99 mô tả đuôi xấu; S10 báo p99 là 210 và 310 ms [S10, tr. 2, 3]."),
  Q("Đọc nguồn", "Có nên xếp hạng các dòng trong bảng đo của các nhóm (Bỉ, Đức, Vancouver…)?", "Không: khác nơi, thời gian, công cụ và đại lượng", ["Có: lấy dòng cao nhất làm chuẩn", "Có: lấy trung bình các dòng", "Không: vì các nhóm đều sai"], "Mỗi số chỉ đúng cho nơi, thời gian và cách đo của nó."),
  Q("Khái niệm", "Bufferbloat là gì?", "Trễ phình lên vì hàng đợi quá dài khi gửi nhanh hơn đường truyền chịu được, dù không mất gói", ["Mất gói tăng vì hỏng ăng-ten", "Băng thông tăng khi tải nhiều", "Vệ tinh bay chậm lại"], "S04 thấy RTT tăng khoảng 2 đến 4 lần khi tải xuống, tới gần 400 đến 500 ms, và xem đó là dấu hiệu bufferbloat, nguyên nhân cụ thể chỉ nêu như khả năng [S04, tr. 4]."),
  Q("Đọc nguồn", "S10 so Starlink (178 Mbit/s) với một gói địa tĩnh (82 Mbit/s). Điều gì phải nhớ?", "Chỉ một gói địa tĩnh có trần 100 xuống, 10 lên, speed test 2 tuần so với 4 tháng; S10 không đo RTT địa tĩnh", ["Địa tĩnh luôn chỉ đạt 82 Mbit/s", "S10 đã đo RTT địa tĩnh ra 600 ms", "Hai số đo cùng điều kiện nên so tuyệt đối"], "[S10, tr. 2, 5, 6]."),
  Q("Tính", "Trung vị tải xuống 181,52 (mưa) và 218,12 (không mưa) Mbit/s. Giảm khoảng?", f"{n(drop, 1)}%", [f"{n(218.12 - 181.52, 1)}%", "27%", f"{n(drop * 2, 1)}%"], f"(218,12 − 181,52)/218,12 = {n(drop, 1)}%. 27% là của S06, một phép đo khác."),
  Q("Đọc nguồn", "Mức giảm do mưa nên nói thế nào với cô?", "Không có một con số chung: S06 giảm trung bình 27% (Vancouver), S07 trung vị khoảng 17% (Đức, Hà Lan), cả hai ở vùng ôn đới và là tương quan", ["Mưa làm giảm đúng 27% ở mọi nơi", "Mưa không ảnh hưởng đáng kể", "Mưa làm giảm 50% ở Việt Nam"], "Bộ nguồn chưa có số đo mưa nhiệt đới; mô hình ITU cho thấy mưa to ảnh hưởng mạnh hơn nhưng đó không phải số đo Starlink [S06, tr. 7; S07, tr. 8]."),
  Q("Phân loại", "Số 33 ms (trung vị độ trễ giờ cao điểm ở Mỹ, 3/2024) là loại số nào?", "Số công bố của SpaceX lấy từ router khách hàng, không phải đo độc lập", ["Số đo độc lập của M-Lab", "Số tự tính 4h/c", "Số do FCC quy định"], "[S22, tr. 1]; không so thẳng với minRTT 40 đến 50 ms của S04."),
 ], terms=["trung-vi", "phan-vi", "bufferbloat", "thong-luong", "min-rtt"]))

# ===================================================== M12
s10, s5 = P.slant_range(600, 10), P.slant_range(600, 5)
MODS.append(dict(
 id="12", slug="12-ntn-5g-lich-su", title="NTN, 5G và lịch sử Starlink", short="NTN, 5G, lịch sử",
 blurb="Mạng phi mặt đất theo 3GPP, vì sao đưa 5G lên vệ tinh khó, nối thẳng điện thoại, dòng thời gian và những chỗ hai nguồn vênh nhau.",
 items="Nền, mở rộng (mạng thế hệ sau, bối cảnh)", minutes=45, prereq=["06", "07"],
 objectives=["Nói được NTN là gì theo cách gọi của 3GPP và mối liên hệ với 5G mà không nói quá.",
             "Giải thích vì sao thủ tục mạng di động khó áp cho vệ tinh LEO (trễ, Doppler, vùng phủ chạy).",
             "Dựng dòng thời gian có nguồn và chỉ ra chỗ hai nguồn vênh nhau.",
             "Đối chiếu công thức cự ly xiên của nhóm với bảng của 3GPP."],
 plain="Môn học tên là “Mạng thế hệ sau”, và một ý tưởng của mạng thế hệ mới là phủ mọi nơi, kể cả nơi trạm mặt đất không tới, bằng cách coi trạm trên trời là một phần của cùng hệ thống. 3GPP, tổ chức viết chuẩn 5G, gọi đó là mạng phi mặt đất (NTN). Thủ tục của mạng di động vốn giả định trạm đứng yên, gần và trễ nhỏ; vệ tinh LEO phá cả ba: xa, bay nhanh (Doppler lớn) và vùng phủ chạy trên mặt đất nên chuyển trạm xảy ra liên tục kể cả khi người dùng đứng yên. Nhưng <b>đừng nói</b> thiết bị Starlink băng Ku là thiết bị theo chuẩn 5G NTN: nguồn của nhóm không nói vậy.",
 formulas=[S.formula("Cự ly xiên tới vệ tinh ở góc ngẩng e (hình học)", r"d_{\text{xiên}}=\sqrt{(R+h)^{2}-R^{2}\cos^{2}e}-R\sin e", [("e", "góc ngẩng"), ("d", "khoảng cách thiết bị tới vệ tinh; thời gian một chiều là d/c")])],
 slides=[
  D.cover("NTN, 5G và lịch sử Starlink", "Bối cảnh mạng thế hệ sau và dòng thời gian.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 12"),
  D.slide("Mạng phi mặt đất theo 3GPP", D.bigq("NTN: mạng hoặc đoạn mạng dùng phương tiện trên không hoặc vũ trụ mang thiết bị chuyển tiếp hay trạm gốc [S35, tr. 10].") + D.ul(["Kỳ vọng thúc đẩy 5G ở vùng mạng mặt đất chưa hoặc ít phủ [S35, tr. 13].", "3GPP mô tả vệ tinh LEO thường cao 500 đến 2.000 km [S35, tr. 11].", "Phương tiện không gian gồm vệ tinh LEO, MEO, GEO và quỹ đạo elip cao [S35, tr. 11]."])),
  D.slide("Vì sao 5G trên vệ tinh LEO khó", D.cards([("Trễ lớn", "xa hơn nhiều so với trạm mặt đất"), ("Doppler lớn", "tốc độ hơn 7 km/s (module 06)"), ("Vùng phủ chạy", "chuyển trạm liên tục kể cả khi đứng yên; cập nhật vị trí thường xuyên khi vệ tinh LEO bay qua là gánh nặng [S34, tr. 94]")], 3) + '<p style="font-size:22px">Nhiều lớp Starlink Gen2 được cấp phép thấp hơn khoảng 500 đến 2.000 km [S12, tr. 2].</p>'),
  D.slide("Nối thẳng điện thoại", D.kv([("1/2024", "SpaceX bắt đầu triển khai chòm sao riêng nối thẳng điện thoại [S28]"), ("Thách thức", "tốc độ vệ tinh, ăng-ten điện thoại độ lợi thấp, công suất phát nhỏ [S39, tr. 41]"), ("Giấy phép", "gồm các dải di động cho việc này [S12, tr. 5, 6]"), ("Quy mô", "khoảng 650 vệ tinh V1 Mobile đến 31/3/2026 [S28]")]) + D.callout("warn", "Đừng nói quá", "Nguồn không nói thiết bị Starlink băng Ku là thiết bị 5G NTN của 3GPP.")),
  D.slide("Dòng thời gian", D.tbl(["Thời điểm", "Mốc", "Nguồn"], [["2002", "SpaceX thành lập", "[S28]"], ["2/2018", "cặp vệ tinh thử; McDowell gọi là Tintin", "[S03, tr. 1]; [S15, tr. 4]"], ["2019", "đợt V0.9, 60 vệ tinh", "[S15, tr. 4]"], ["2020", "bắt đầu cung cấp dịch vụ", "[S28]"], ["2022", "FCC cấp đợt đầu Gen2, tối đa 7.500", "[S12, tr. 3]"], ["1/2024", "chòm sao nối điện thoại", "[S28]"], ["9/1/2026", "FCC: tổng 15.000 Gen2", "[S12, tr. 15]"], ["cuối 9/2026", "26 vệ tinh V3 đầu tiên", "[S27]"]], "compact")),
  D.slide("Hai nguồn vênh nhau", D.bigq("Hồ sơ SEC viết lần phóng vệ tinh đầu tiên là 2019, còn vệ tinh thử đã bay năm 2018.") + D.callout("warn", "Không tự giải thích", "Đoạn nhóm đã đọc không giải thích chỗ lệch [S28; S15, tr. 4; S03, tr. 1]. Có thể hồ sơ chỉ tính vệ tinh vận hành, nhưng đó là phỏng đoán.") + D.ul(["Khi hai nguồn vênh nhau: nêu cả hai, không chọn thay họ."])),
  D.slide("Phát triển nhanh: thuê bao", D.tbl(["Mốc", "Thuê bao (triệu)", "Tăng so với mốc trước"], [["Cuối 2023", "2,3", ""], ["Cuối 2024", "4,4", f"+{n((4.4 / 2.3 - 1) * 100, 0)}%"], ["Cuối 2025", "8,9", f"+{n((8.9 / 4.4 - 1) * 100, 0)}%"], ["31/3/2026", "10,3", f"gấp {n(10.3 / 2.3, 2)} lần so với cuối 2023"]], "xl") + '<p style="font-size:21px">Số công ty tự báo [S28].</p>'),
  D.endcard("Tự kiểm tra", D.ul(["NTN là gì theo 3GPP?", "Vì sao 5G trên LEO khó?", "Hai nguồn nào vênh nhau về lần phóng đầu tiên?"])),
 ],
 examples=[
  S.example(1, "Đối chiếu cự ly xiên với bảng của 3GPP", "Vệ tinh LEO 600 km. 3GPP nêu cự ly thiết bị tới vệ tinh ở góc ngẩng 10° là 1.932,24 km và trạm cổng ở 5° là 2.329,01 km. Công thức hình học của nhóm cho bao nhiêu?", [
      ("Thiết bị, e = 10°.", f"d = √(6.978,137² − (6.378,137·cos10°)²) − 6.378,137·sin10° = {n(s10, 2)} km"),
      ("Trạm cổng, e = 5°.", f"d = {n(s5, 2)} km"),
      ("Thời gian một chiều qua đường chuyển tiếp một chặng, với c = 300.000 km/s như 3GPP.", f"(1.932,24 + 2.329,01) / 300.000 = {n((1932.24 + 2329.01) / 300000 * 1000, 3)} ms (bảng: 14,204 ms)"),
      ("Cùng phép tính với c chính xác.", f"({n(s10, 2)} + {n(s5, 2)}) / 299.792,458 = {n((s10 + s5) / P.C * 1000, 3)} ms")],
      f"nhóm: <b>{n(s10, 2)} km</b> và <b>{n(s5, 2)} km</b>, lệch dưới 0,03 km so với <b>1.932,24 km</b> và <b>2.329,01 km</b> của 3GPP [S35, tr. 34].", "Chênh nhỏ do 3GPP làm tròn bán kính Trái Đất; hai cách tính độc lập cho cùng kết quả. Một chiều bent-pipe 14,2 ms là cận dưới truyền sóng, chưa tính xử lý."),
  S.example(2, "Thuê bao tăng nhanh cỡ nào", "Thuê bao Starlink theo bảng của công ty: 2,3 triệu (cuối 2023), 4,4 (cuối 2024), 8,9 (cuối 2025), 10,3 (31/3/2026). Tăng bao nhiêu mỗi năm và tổng cộng?", [
      ("2023 → 2024.", f"4,4 / 2,3 = {n(4.4 / 2.3, 3)} → +{n((4.4 / 2.3 - 1) * 100, 1)}%"),
      ("2024 → 2025.", f"8,9 / 4,4 = {n(8.9 / 4.4, 3)} → +{n((8.9 / 4.4 - 1) * 100, 1)}%"),
      ("Cuối 2023 → 31/3/2026.", f"10,3 / 2,3 = {n(10.3 / 2.3, 2)} lần")],
      f"khoảng <b>+{n((4.4 / 2.3 - 1) * 100, 0)}%</b> rồi <b>+{n((8.9 / 4.4 - 1) * 100, 0)}%</b> mỗi năm; gấp <b>{n(10.3 / 2.3, 2)}</b> lần sau khoảng hai năm ba tháng.", "Số do công ty tự báo trong hồ sơ SEC [S28]; phép chia là của nhóm. Chưa có kiểm chứng độc lập về số thuê bao."),
  S.example(3, "Starlink có phải NTN của 3GPP?", "Một bài viết nói “Starlink là mạng NTN 5G chuẩn 3GPP”. Có thể nói vậy không?", [
      ("3GPP định nghĩa NTN là gì?", "mạng hoặc đoạn mạng dùng phương tiện trên không hoặc vũ trụ [S35, tr. 10]"),
      ("Starlink có thể được xem là một ví dụ của mạng vệ tinh?", "có, về mặt khái niệm"),
      ("Nguồn của nhóm có nói thiết bị Starlink băng Ku tuân theo chuẩn 5G NTN không?", "không")],
      "chỉ nói được “Starlink là một ví dụ mạng vệ tinh, còn NTN là hướng chuẩn hóa của 3GPP”; không khẳng định tuân theo chuẩn.", "Ranh giới giữa “cùng loại bài toán” và “cùng chuẩn kỹ thuật” là chỗ cô dễ hỏi vặn."),
 ],
 widget=None, study=["12-ntn-5g.md", "13-lich-su.md"], figs=[("h20-lich-su.svg", "Các mốc chính của Starlink (khoảng cách không theo tỉ lệ thời gian)")], notebook=None,
 quiz=[
  Q("Khái niệm", "NTN theo cách gọi của 3GPP là gì?", "Mạng hoặc đoạn mạng dùng phương tiện trên không hoặc vũ trụ mang thiết bị chuyển tiếp hay trạm gốc", ["Mạng chỉ gồm vệ tinh địa tĩnh", "Mạng 6G dùng laser", "Mạng cáp quang xuyên đại dương"], "Định nghĩa trong báo cáo TR 38.811 [S35, tr. 10]."),
  Q("Khái niệm", "Vì sao thủ tục mạng di động khó áp cho vệ tinh LEO?", "Vì trạm “chạy”: trễ lớn, Doppler lớn, vùng phủ di chuyển nên chuyển trạm liên tục kể cả khi người dùng đứng yên", ["Vì vệ tinh LEO không phát được sóng", "Vì mạng di động không dùng sóng vô tuyến", "Vì vệ tinh LEO đứng yên"], "Doppler cỡ ±480 kHz ở 20 GHz cho vệ tinh 600 km [S35, tr. 42]; cập nhật vị trí thường xuyên là gánh nặng khi vệ tinh LEO bay qua [S34, tr. 94]."),
  Q("Đọc nguồn", "Nói “Starlink là mạng 5G NTN theo chuẩn 3GPP” là?", "Nói quá: nguồn nhóm đọc không nói thiết bị Starlink băng Ku tuân theo chuẩn 5G NTN", ["Đúng, theo FCC", "Đúng, theo SpaceX", "Sai vì Starlink không dùng sóng vô tuyến"], "Có thể nói Starlink là một ví dụ mạng vệ tinh; NTN là hướng chuẩn hóa của 3GPP."),
  Q("Tính", f"Công thức cự ly xiên cho thiết bị nhìn vệ tinh 600 km ở góc 10° ra khoảng?", f"{n(s10, 1)} km (3GPP: 1.932,24 km)", [f"{n(s10 / 2, 1)} km", "600 km", f"{n(s10 * 2, 1)} km"], f"d = √((R+h)² − R²cos²e) − R sin e = {n(s10, 2)} km, khớp bảng của 3GPP [S35, tr. 34]."),
  Q("Đọc nguồn", "Hồ sơ SEC ghi lần phóng vệ tinh đầu tiên năm 2019, còn McDowell và Handley cho thấy vệ tinh thử bay năm 2018. Nên làm gì?", "Nêu cả hai và nói đoạn đã đọc không giải thích chỗ vênh; không tự giải thích thay họ", ["Bỏ nguồn nào ít quen hơn", "Chọn năm 2019 vì hồ sơ chính thức hơn", "Lấy trung bình 2018,5"], "[S28; S15, tr. 4; S03, tr. 1]."),
  Q("Tính", f"Thuê bao từ 2,3 triệu (cuối 2023) lên 4,4 triệu (cuối 2024) tăng khoảng?", f"{n((4.4 / 2.3 - 1) * 100, 0)}%", [f"{n(4.4 - 2.3, 1)}%", f"{n(4.4 / 2.3, 1)}%", f"{n((8.9 / 4.4 - 1) * 100, 0)}%"], f"4,4/2,3 = {n(4.4 / 2.3, 3)} → +{n((4.4 / 2.3 - 1) * 100, 1)}%; số công ty tự báo [S28]."),
  Q("Đọc nguồn", "Chòm sao nối thẳng điện thoại của SpaceX bắt đầu triển khai khi nào?", "Tháng 1/2024, theo hồ sơ SEC", ["2018", "2022", "Cuối 9/2026"], "[S28]; thách thức nêu ở báo cáo tiến độ 2024 [S39, tr. 41]."),
  Q("Đọc nguồn", "FCC cấp đợt đầu Gen2 năm 2022 tối đa bao nhiêu vệ tinh?", "7.500 vệ tinh băng Ku và Ka ở 525, 530, 535 km", ["15.000 vệ tinh", "4.425 vệ tinh", "29.988 vệ tinh"], "[S12, tr. 3]; ngày 9/1/2026 cấp thêm, tổng 15.000 [S12, tr. 15]."),
 ], terms=["ntn", "3gpp", "d2c", "fcc"]))

# ===================================================== M13
t340, t550 = P.visible_s(340, 25), P.visible_s(550, 25)
MODS.append(dict(
 id="13", slug="13-on-tap-tu-goc", title="Ôn tập từ gốc: nếu đổi giả thiết thì sao", short="Ôn tập",
 blurb="Mười câu trả lời trong một câu, các câu hỏi “nếu đổi giả thiết”, mười bẫy hay gặp và những chỗ nhóm chưa có số liệu.",
 items="Ôn cả năm ý", minutes=50, prereq=["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"],
 objectives=["Trả lời mười câu cốt lõi trong một câu mỗi câu.",
             "Trả lời câu “nếu đổi một giả thiết thì điều gì thay đổi” bằng ba bước: đại lượng nào đổi, công thức nào nối, hệ quả là gì.",
             "Nhận ra mười bẫy hay gặp khi trả lời cô.",
             "Biết chỗ nào nên nói thẳng “trong nguồn nhóm đã đọc chưa có”."],
 plain="Cô hay kiểm tra hiểu bài bằng cách đổi một giả thiết: “nếu hạ vệ tinh xuống thấp hơn thì sao?”. Muốn trả lời được, đừng nhớ đáp án mà nhớ chuỗi suy luận: vệ tinh rơi quanh Trái Đất, bay thấp thì nhanh và chỉ nhìn được chỏm nhỏ, nên cần nhiều vệ tinh, phải đổi vệ tinh, Doppler lớn, ăng-ten phải bám nhanh, điện và ắc quy làm việc nhiều. Khi bị hỏi điều nguồn không nói, câu trả lời tốt nhất là “trong nguồn nhóm đã đọc chưa có số liệu”, không đoán.",
 formulas=[S.formula("Ba bước trả lời mọi câu “nếu đổi”", r"\text{đại lượng nào đổi}\ \to\ \text{công thức nào nối}\ \to\ \text{hệ quả cho Starlink}", [("ví dụ", "hạ độ cao h: λ giảm → N tối thiểu tăng, vệ tinh qua đầu nhanh hơn")])],
 slides=[
  D.cover("Ôn tập từ gốc", "Nếu đổi giả thiết thì sao.", "Mạng thế hệ sau · Đề tài 7: Starlink<br>Module 13"),
  D.slide("Mười câu trả lời trong một câu", D.tbl(["Câu hỏi", "Ý phải có"], [["Starlink bán gì?", "đường truy nhập Internet qua chòm vệ tinh quỹ đạo thấp"], ["Vì sao quỹ đạo thấp?", "trễ truyền sóng và suy hao nhỏ hơn địa tĩnh"], ["Vì sao nhiều vệ tinh?", "chỏm phủ nhỏ, dung lượng chia sẻ, dự phòng"], ["Vì sao phải đổi vệ tinh?", "mỗi vệ tinh chỉ trong tầm vài phút"], ["Vì sao Doppler lớn?", "tốc độ hơn 7 km/s ở tần số GHz"], ["Vì sao cần mảng pha?", "đổi hướng búp nhanh, không dựa cơ khí"], ["Vì sao cần trạm cổng?", "vệ tinh phải nối vào Internet mặt đất"], ["Vì sao cần laser?", "phục vụ nơi không có trạm cổng trong tầm"], ["Vì sao cần ắc quy?", "một phần mỗi vòng nằm trong bóng Trái Đất"], ["Yếu nhất ở đâu?", "dung lượng, che khuất, thời tiết, thiếu số đo mới"]], "compact")),
  D.slide("Nếu đổi giả thiết: quỹ đạo", D.tbl(["Nếu", "Thì"], [["Hạ từ 550 xuống 340 km", f"cận dưới số vệ tinh {n(P.n_min(550, 25), 0)} → {n(P.n_min(340, 25), 0)}; thời gian thấy {n(t550, 0)} → {n(t340, 0)} giây"], ["Hạ góc ngẩng 25° xuống 20°", f"thấy lâu hơn ({n(P.visible_s(485, 25), 0)} → {n(P.visible_s(485, 20), 0)} giây ở 485 km) nhưng dễ bị che"], ["Trái Đất nặng gấp đôi", "tốc độ quỹ đạo nhân √2, khoảng 1,414 lần"]], "xl")),
  D.slide("Nếu đổi giả thiết: đường truyền", D.tbl(["Nếu", "Thì"], [["Cự ly gấp đôi", f"suy hao tự do thêm {n(20 * math.log10(2), 2)} dB"], ["Tần số 12 → 20 GHz, mưa 50 mm/h", f"suy hao riêng {n(P.rain_db_per_km(12, 50), 2)} → {n(P.rain_db_per_km(20, 50), 2)} dB/km"], ["Tăng số phần tử mảng pha", "búp hẹp hơn, độ lợi cao hơn, phải ngắm đúng hơn"]], "xl")),
  D.slide("Nếu đổi giả thiết: năng lượng và vận hành", D.tbl(["Nếu", "Thì"], [["Quỹ đạo cao hơn (485 → 1.150 km, β = 0)", f"phần tối {n(P.dark_fraction(485) * 100, 1)}% → {n(P.dark_fraction(1150) * 100, 1)}%"], ["Tải điện gấp đôi", "ắc quy, tấm pin và tản nhiệt đều phải to ra, tăng khối lượng"], ["Tuổi thọ 5 → 3 năm", f"nhịp thay ≈ {n(9643 / 5, 0)} → {n(9643 / 3, 0)} vệ tinh mỗi năm (mô hình dạy học)"]], "xl")),
  D.slide("Mười bẫy hay gặp", D.tbl(["Bẫy", "Đúng là"], [["Trộn cấp phép, mục tiêu, đang bay", "ba số trả lời ba câu hỏi khác nhau"], ["FCC chia Ku cho người dùng, Ka cho trạm cổng", "giấy phép gộp chung một nhãn"], ["“200 Gbit/s mỗi laser”", "trang ghi “3 laser, tối đa 200 Gbit/s”"], ["Cứ 15 giây đổi vệ tinh", "có nhịp 15 giây; chưa nói lần nào cũng đổi"], ["Cận dưới độ trễ là số đo", "4h/c là tự tính"], ["Gộp ba phát biểu tuổi thọ", "ba mốc tính khác nhau"], ["28 kW là số SpaceX", "ước tính của nhóm Google"], ["Điện thiết bị mặt đất là điện vệ tinh", "hai thứ khác nhau"], ["Một phần trăm chung cho mưa", "mỗi phép đo một nơi"], ["Starlink theo chuẩn 5G NTN", "nguồn không nói vậy"]], "compact")),
  D.slide("Chỗ nhóm chưa có số liệu hoặc nguồn", D.ul(["Công suất tiêu thụ và dung lượng ắc quy của vệ tinh; độ xả sâu.", "Đa truy nhập đường lên; độ lợi, công suất phát của thiết bị người dùng.", "Tổng số trạm cổng và PoP toàn cầu; đo mưa nhiệt đới; an ninh, gây nhiễu, giá cước, tình hình tại Việt Nam.", "Văn bản FCC ngày 1/10/2026 mà cổng ICFS ghi “Dismissed in Part”.", "Nguyên lý mảng pha, OFDM, TCP và lực cản khí quyển từ giáo trình (hiện ghi “kiến thức nền”)."], xl=True)),
  D.endcard("Tự kiểm tra", D.ul(["Trả lời mười câu trong một câu mỗi câu.", "Chọn một “nếu đổi” và đi đủ ba bước.", "Nhận ra bẫy trong câu hỏi của bạn mình."])),
 ],
 examples=[
  S.example(1, "Nếu hạ vệ tinh từ 550 xuống 340 km", "Điều gì thay đổi, theo ba bước?", [
      ("Đại lượng nào đổi? Độ cao h giảm từ 550 xuống 340 km (góc ngẩng tối thiểu giữ 25°).", "h: 550 → 340 km"),
      ("Công thức nào nối? λ = arccos(R·cos e/(R+h)) − e; N ≥ 2/(1 − cos λ); t = (λ/π)·T.", f"λ: {n(deg_ := math.degrees(P.lam(550, 25)), 2)}° → {n(math.degrees(P.lam(340, 25)), 2)}°"),
      ("Cận dưới số vệ tinh.", f"{n(P.n_min(550, 25), 0)} → {n(P.n_min(340, 25), 0)}"),
      ("Thời gian nhìn thấy (qua đỉnh đầu, 25°).", f"{n(t550, 0)} → {n(t340, 0)} giây"),
      ("Đường truyền ngắn hơn: suy hao tự do ở 12 GHz.", f"{n(P.fspl_db(12, 550), 1)} → {n(P.fspl_db(12, 340), 1)} dB")],
      f"được: trễ và suy hao nhỏ hơn; mất: cần nhiều vệ tinh hơn ({n(P.n_min(340, 25) / P.n_min(550, 25), 1)} lần theo cận dưới), vệ tinh qua đầu nhanh hơn, lực cản mạnh hơn.", "Ba bước “đại lượng, công thức, hệ quả” dùng được cho mọi câu “nếu đổi”."),
  S.example(2, "Nếu quỹ đạo cao hơn thì bóng tối thay đổi thế nào", "So phần vòng trong bóng tối ở 340, 485 và 1.150 km (β = 0).", [
      ("Công thức.", "f = arcsin(R/(R+h)) / π"),
      ("340 km.", f"{n(P.dark_fraction(340) * 100, 2)}%"),
      ("485 km.", f"{n(P.dark_fraction(485) * 100, 2)}%"),
      ("1.150 km.", f"{n(P.dark_fraction(1150) * 100, 2)}%")],
      "cao hơn thì phần tối giảm một chút (Trái Đất che một góc nhỏ hơn), nhưng một vòng dài hơn nên số phút tối ít đổi.", f"Số phút tối: 340 km {n(P.dark_minutes(340), 1)}; 485 km {n(P.dark_minutes(485), 1)}; 1.150 km {n(P.dark_minutes(1150), 1)}. Quỹ đạo cao hơn thì ít vòng mỗi ngày, nên ít chu kỳ sạc xả hơn."),
  S.example(3, "Nếu Trái Đất nặng gấp đôi", "Bán kính không đổi. Vệ tinh cùng độ cao phải bay nhanh hơn bao nhiêu?", [
      ("Đại lượng nào đổi? μ = G·M tăng gấp đôi.", "μ → 2μ"),
      ("Công thức nào nối?", "v = √(μ/r)"),
      ("Hệ số.", f"√2 = {n(math.sqrt(2), 3)}")],
      f"tốc độ nhân <b>{n(math.sqrt(2), 3)}</b>; chu kỳ chia cho cùng hệ số.", "Câu hỏi giả định chỉ để luyện suy luận từ công thức, không liên quan thực tế."),
 ],
 widget="orbit", study=["14-on-tap-tu-goc.md", "15-phu-luc.md"], figs=[("d06-chuoi-suy-luan.png", "Chuỗi suy luận của cả bộ module")], notebook=None,
 quiz=[
  Q("Nếu đổi", "Hạ vệ tinh từ 550 xuống 340 km (góc ngẩng 25°). Cận dưới số vệ tinh thay đổi thế nào?", f"Tăng từ khoảng {n(P.n_min(550, 25), 0)} lên khoảng {n(P.n_min(340, 25), 0)}", [f"Giảm từ {n(P.n_min(340, 25), 0)} xuống {n(P.n_min(550, 25), 0)}", "Không đổi", f"Tăng lên khoảng {n(P.n_min(340, 25) * 10, 0)}"], "Chỏm phủ nhỏ hơn nên cần nhiều vệ tinh hơn."),
  Q("Nếu đổi", "Cự ly tới vệ tinh tăng gấp đôi thì suy hao tự do tăng thêm?", f"{n(20 * math.log10(2), 2)} dB", ["3,01 dB", "12,04 dB", "Không đổi"], "ΔL = 20·log10(2) = 6,02 dB ở mọi tần số."),
  Q("Nếu đổi", "Trái Đất nặng gấp đôi, cùng độ cao: tốc độ quỹ đạo?", f"Nhân {n(math.sqrt(2), 3)}", ["Nhân 2", "Giảm một nửa", "Không đổi"], "v = √(μ/r), μ gấp đôi → v nhân √2."),
  Q("Bẫy", "Câu nào sau đây là bẫy phải tránh?", "“Cứ 15 giây thiết bị lại đổi sang vệ tinh khác”", ["“Có nhịp 15 giây trong phép đo”", "“Cận dưới RTT là số tự tính”", "“28 kW là ước tính của nhóm Google”"], "Ba câu còn lại đã được rào đúng mức nguồn nói."),
  Q("Bẫy", "Câu nào đúng về số vệ tinh?", "15.000 là mức cấp phép; số đang bay phải nêu ngày và định nghĩa", ["15.000 là số đang bay", "11.181 là số đang phục vụ khách", "9.643 là số được cấp phép"], "[S12, tr. 15; S15, truy cập 26/11/2026]."),
  Q("Bẫy", "Nên làm gì khi cô hỏi điều trong nguồn nhóm không có?", "Nói thẳng “trong nguồn nhóm đã đọc chưa có số liệu” và không đoán", ["Đoán số hợp lý nhất", "Lấy số của nguồn khác dù khác điều kiện", "Nói đó là kiến thức chung nên không cần nguồn"], "Cô yêu cầu mọi nội dung có nguồn và phải mở được nguồn khi được hỏi."),
  Q("Nếu đổi", "Tuổi thọ giảm từ 5 xuống 3 năm thì (mô hình dạy học, N = 9.643) số vệ tinh thay mỗi năm?", f"Tăng từ khoảng {n(9643 / 5, 0)} lên khoảng {n(9643 / 3, 0)}", [f"Giảm từ {n(9643 / 3, 0)} xuống {n(9643 / 5, 0)}", "Không đổi", "Tăng gấp đôi chính xác"], "N/L; ước lượng bậc độ lớn, không phải kế hoạch của SpaceX."),
  Q("Nếu đổi", "Quỹ đạo cao hơn (485 → 1.150 km, β = 0) thì phần vòng trong bóng tối?", f"Giảm một chút, từ {n(P.dark_fraction(485) * 100, 1)}% xuống {n(P.dark_fraction(1150) * 100, 1)}%", ["Tăng mạnh", "Không đổi", "Về 0"], "f = arcsin(R/(R+h))/π giảm khi h tăng."),
 ], terms=["trung-vi"]))
