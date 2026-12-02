# 2. Đặt trạm lên trời: quỹ đạo và chuyển động

::: cau
**Cái gì giữ vệ tinh không rơi, khi trên đó không có cột nào đỡ?**

**Nghĩ từ gốc.** Vệ tinh đang rơi thật, rơi liên tục. Nó bay ngang nhanh đến mức mỗi khi rơi xuống một đoạn thì mặt đất cong cũng "lùi" xuống đúng đoạn đó. Lực hấp dẫn đóng vai lực hướng tâm: μ/r² = v²/r. Suy ra **v = √(μ/r)**, với r là khoảng cách tới tâm Trái Đất, μ là hằng số hấp dẫn của Trái Đất.

![Bắn ngang càng nhanh vật rơi càng xa, đủ nhanh thì không bao giờ chạm đất](../hinh/h03-roi-quanh.svg)

**Nguồn.** Công thức vận tốc quỹ đạo tròn có trong bài giảng cơ học quỹ đạo của NASA [S33, tr. 154]. <!--F: E7-031 -->
:::

::: cau
**Bay cao hơn thì phải bay nhanh hơn hay chậm hơn? Một vòng lâu bao nhiêu?**

**Nghĩ từ gốc.** Cao hơn thì xa tâm hơn, hấp dẫn yếu hơn, nên cần ít tốc độ hơn để "rơi vòng quanh". Chu vi lại dài hơn, nên một vòng càng lâu. Gộp lại được định luật Kepler thứ ba: **T = 2π·√(r³/μ)** [S33, tr. 92]. <!--F: E7-030 -->

| Độ cao (km) | Tốc độ (km/s) | Một vòng (phút) |
|---:|---:|---:|
| 340 | 7,703 | 91,33 |
| 485 | 7,621 | 94,31 |
| 550 | 7,585 | 95,65 |
| 35.786 | 3,075 | 1.436,07 | <!--F: E8-004, E8-005, E8-006, E8-007, E8-008, E8-009, E8-010, E8-011, E7-032 -->

![Tốc độ và chu kỳ quỹ đạo tròn theo độ cao, do nhóm tính](../hinh/h04-toc-do-chu-ky.svg)
:::

::: cau
**Có độ cao nào mà vệ tinh "đứng yên" trên đầu ta không?**

**Nghĩ từ gốc.** Muốn đứng yên so với mặt đất, vệ tinh phải quay một vòng đúng bằng thời gian Trái Đất tự quay. Giải T = 2π√(r³/μ) theo r ra đúng một độ cao duy nhất, và phải bay trên mặt phẳng xích đạo. Đó là quỹ đạo **địa tĩnh (GEO)**.

**Nguồn.** NASA nêu độ cao địa tĩnh khoảng 35.786 km [S33, tr. 95]. Theo công thức trên, một vòng ở đó khoảng 23,93 giờ (tự tính). <!--F: E7-032, E8-012 -->
:::

::: cau
**Địa tĩnh tiện như vậy, ăng-ten chỉ cần chỉ một chỗ. Sao Starlink không dùng?**

**Nghĩ từ gốc.** Không có gì đi nhanh hơn ánh sáng. Một yêu cầu rồi trả lời qua vệ tinh phải đi lên, xuống, lên, xuống: bốn lần độ cao. Cận dưới của độ trễ khứ hồi (RTT) chỉ riêng truyền sóng là 4h/c. Xa còn làm sóng yếu hơn nhiều (mục 4).

**Số tự tính.** Với vệ tinh ngay trên đầu, bỏ hết xử lý và đoạn mặt đất, cận dưới RTT khoảng 477,5 ms qua địa tĩnh ở 35.786 km, so với khoảng 7,34 ms qua vệ tinh 550 km. <!--F: E1-086, E1-087, E7-032 -->

**Đối chiếu.** Tài liệu 3GPP tính RTT qua vệ tinh địa tĩnh kiểu chuyển tiếp là 544,751 ms khi góc ngẩng phía người dùng 10°, phía trạm cổng 5°, cũng chưa tính xử lý [S35, tr. 28]. Số này lớn hơn 477,5 ms vì đường đi chéo dài hơn đường thẳng đứng. <!--F: E8-002, E1-086 -->

![Đường đi qua vệ tinh địa tĩnh dài hơn nhiều lần so với quỹ đạo thấp](../hinh/h05-geo-leo.svg)

**Bẫy.** Đây là **cận dưới hình học**, không phải độ trễ đo được. Độ trễ thật còn cộng xử lý, xếp hàng và đoạn mạng mặt đất (mục 11).
:::

::: cau
**Hạ thấp được độ trễ rồi. Vậy cái giá phải trả là gì?**

**Nghĩ từ gốc.** Ở thấp, vệ tinh bay nhanh và chỉ "nhìn" được một mảng nhỏ. Với người dưới đất, nó mọc lên rồi lặn trong vài phút. Suy ra ngay bốn hệ quả: cần **rất nhiều** vệ tinh (mục 3), phải **đổi vệ tinh liên tục** (mục 6), tần số bị **lệch do chuyển động** (mục 6), và ăng-ten phải **bám theo** (mục 5). Ở thấp còn có lực cản khí quyển, phải dùng động cơ giữ quỹ đạo (mục 9).

**Số tự tính.** Ở 485 km, một vệ tinh ở trên góc ngẩng 30° tối đa khoảng 201 giây; với 25° là 240 giây, với 20° là 288 giây (lượt bay qua đúng đỉnh đầu). <!--F: E1-082, E1-083, E1-084 -->
:::

::: cau
**Nếu cô hỏi: "Em suy ra thời gian nhìn thấy vệ tinh như thế nào?"**

**Nghĩ từ gốc, từng bước.** (a) Vẽ tâm Trái Đất O, người quan sát A, vệ tinh S. (b) Góc ở tâm giữa A và S khi S ở đúng góc ngẩng e là λ = arccos(R·cos e/(R+h)) − e. (c) Vệ tinh trong tầm khi nó đi từ −λ đến +λ, tức quét 2λ. (d) Vệ tinh quay đủ 2π trong thời gian T. (e) Vậy t = (λ/π)·T.

**Giả định phải nói ra.** Quỹ đạo tròn, Trái Đất hình cầu, bỏ qua Trái Đất tự quay, và vệ tinh bay đúng qua đỉnh đầu. Lượt bay lệch sang bên thì thời gian ngắn hơn.
:::
