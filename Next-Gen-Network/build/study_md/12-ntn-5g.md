# 12. Starlink trong "mạng thế hệ sau": liên hệ 5G và mạng phi mặt đất

::: cau
**Môn này tên là "Mạng thế hệ sau". Vệ tinh thì liên quan gì?**

**Nghĩ từ gốc.** Mạng thế hệ mới muốn phủ **mọi nơi**, kể cả nơi trạm mặt đất không tới. Muốn vậy, phải coi trạm trên trời là một phần của cùng hệ thống.

**Chuẩn.** 3GPP, tổ chức viết chuẩn 5G, gọi **mạng phi mặt đất (NTN)** là mạng hoặc đoạn mạng dùng phương tiện trên không hoặc vũ trụ để mang thiết bị chuyển tiếp hoặc trạm gốc [S35, tr. 10]. NTN được kỳ vọng thúc đẩy triển khai 5G ở vùng mạng mặt đất chưa hoặc ít phủ [S35, tr. 13]. <!--F: E7-034, E7-035 -->

**Bẫy rất quan trọng.** Nguồn của nhóm **không nói** thiết bị Starlink băng Ku là thiết bị theo chuẩn 5G NTN của 3GPP. Hãy nói "Starlink là một ví dụ mạng vệ tinh, còn NTN là hướng chuẩn hóa của 3GPP".
:::

::: cau
**3GPP gặp những khó khăn nào khi đưa 5G lên vệ tinh? Chúng có giống Starlink không?**

**Nghĩ từ gốc.** Thủ tục của mạng di động giả định trạm đứng yên, gần, trễ nhỏ. Vệ tinh phá cả ba: xa nên trễ lớn, bay nên **Doppler** lớn và vùng phủ chạy trên mặt đất, nên chuyển trạm xảy ra thường xuyên kể cả khi người dùng đứng yên. Đó chính là các vấn đề ở mục 6.

**Nguồn.** 3GPP có nghiên cứu Doppler cho NTN [S35, tr. 41, 42] và gọi vệ tinh quỹ đạo thấp thường ở độ cao 500 đến 2.000 km [S35, tr. 11]. Nhiều lớp Starlink Gen2 được cấp phép nằm **thấp hơn** khoảng này [S12, tr. 2]. <!--F: E8-032, E7-033, E7-036, E1-011, E1-015 -->
:::

::: cau
**Điện thoại thường nối thẳng vệ tinh (direct-to-cell) khác thiết bị đĩa ở chỗ nào? Hãy suy ra từ gốc.**

**Nghĩ từ gốc.** Điện thoại có ăng-ten nhỏ, gần như phát mọi hướng, công suất bé. Ngân sách đường truyền thiếu nghiêm trọng, nên phía vệ tinh phải bù: ăng-ten rất lớn, bay thấp hơn, và chấp nhận tốc độ thấp hơn.

**Starlink.** Từ 1/2024, SpaceX triển khai chòm sao Starlink Mobile bằng vệ tinh riêng nối với điện thoại [S28, truy cập 26/11/2026]. Báo cáo tiến độ nói thách thức là tốc độ vệ tinh, khoảng cách tới khách hàng, ăng-ten điện thoại lợi thấp và công suất phát nhỏ [S39, tr. 41]. Giấy phép Gen2 gồm các dải di động cho việc này [S12, tr. 5, 6]. <!--F: E7-056, E8-030, E1-091, E1-100 -->
:::
