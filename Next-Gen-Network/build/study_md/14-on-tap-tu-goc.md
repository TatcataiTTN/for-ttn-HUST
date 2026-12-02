# 14. Luyện tư duy từ gốc: câu hỏi "nếu đổi thì sao"

Cô hay kiểm tra hiểu bài bằng cách đổi một giả thiết. Với mỗi câu dưới đây, hãy trả lời theo ba bước: **đại lượng nào đổi**, **công thức nào nối chúng**, **hệ quả cho Starlink là gì**.

## A. Quỹ đạo và vùng phủ

::: cau
**A1. Hạ vệ tinh từ 550 km xuống 340 km thì được gì, mất gì?** <!--F: E8-016, E8-020, E8-004, E8-008 -->

Được: đường truyền ngắn hơn nên trễ truyền sóng và suy hao nhỏ hơn. Mất: chỏm phủ nhỏ hơn nên cận dưới số vệ tinh tăng (từ khoảng 184 lên khoảng 414 ở góc 25°, tự tính), vệ tinh qua đầu nhanh hơn, lực cản mạnh hơn. <!--F: E8-016, E8-020 -->
:::

::: cau
**A2. Giả sử Trái Đất nặng gấp đôi mà bán kính không đổi, vệ tinh cùng độ cao phải bay nhanh hơn bao nhiêu?**

Vì v = √(μ/r) và μ tỉ lệ với khối lượng, v nhân √2, khoảng 1,414 lần. Chu kỳ thì chia cho cùng hệ số. <!--F: E8-021 -->
:::

::: cau
**A3. Hạ góc ngẩng tối thiểu từ 25° xuống 20° thì điều gì thay đổi? Có cái giá nào?** <!--F: E1-083, E1-084, E8-017 -->

Chỏm phủ rộng hơn, thời gian thấy mỗi vệ tinh dài hơn (ở 485 km từ 240 giây lên 288 giây, tự tính). Cái giá: đường truyền chéo và dài hơn, đi qua khí quyển dày hơn, dễ bị cây nhà che, và búp mảng pha phải quét lệch nhiều hơn. Đó là điều SpaceX **xin** trong hồ sơ [S17, tường trình MOD, tr. 4]. <!--F: E1-083, E1-084, E1-119 -->
:::

::: cau
**A4. Chỉ có một mặt phẳng quỹ đạo thì phủ sóng ra sao?**

Chỉ một dải hẹp thấy vệ tinh tại một thời điểm. Trái Đất quay bên dưới nên mỗi nơi chỉ được phục vụ lúc dải đó đi qua. Cần nhiều mặt phẳng rải đều quanh Trái Đất.
:::

::: cau
**A5. Quỹ đạo nghiêng 53° có phục vụ được người ở vĩ độ rất cao không?** <!--F: E1-015 -->

Điểm ngay dưới vệ tinh chỉ lên tới vĩ độ khoảng 53°. Nhờ chỏm phủ rộng thêm vài độ, người hơi xa hơn vẫn thấy, nhưng gần cực thì không. Phải có lớp gần cực. <!--F: E1-015 -->
:::

## B. Đường truyền

::: cau
**B1. Vì sao không đơn giản tăng công suất phát để bù mọi suy hao?**

Điện trên vệ tinh có hạn, nhất là lúc trong bóng tối (mục 8). Công suất lớn còn gây nhiễu cho hệ khác và vệ tinh địa tĩnh, nên bị giới hạn theo quy định. Thiết bị mặt đất cũng bị giới hạn an toàn và điện năng.
:::

::: cau
**B2. Cự ly tăng gấp đôi, tín hiệu yếu đi mấy lần?**

Cường độ trải trên diện tích tỉ lệ d², nên còn một phần tư, tức thêm khoảng 6,02 dB. <!--F: E8-023 -->
:::

::: cau
**B3. Vì sao nói tần số cao "vừa lợi vừa hại"?**

Lợi: dải trống rộng hơn, ăng-ten cùng kích thước tạo búp hẹp hơn. Hại: mưa làm yếu mạnh hơn, ví dụ ở mưa 50 mm/h mô hình ITU cho khoảng 2,44 dB/km ở 12 GHz và 5,72 dB/km ở 20 GHz. <!--F: E7-047, E7-048 -->
:::

::: cau
**B4. Vì sao đường lên chậm hơn đường xuống trong mọi bảng đo?**

Suy luận hợp lý: thiết bị người dùng phát yếu hơn vệ tinh, dải đường lên hẹp hơn, và nhiều người phải chia khe phát. Nhưng đây là suy luận. Bộ nguồn **không tách** được phần đóng góp của từng nguyên nhân.
:::

## C. Chuyển động

::: cau
**C1. Doppler lớn nhất khi nào, bằng không khi nào?**

Lớn nhất khi vệ tinh ở thấp gần chân trời, vì vận tốc hướng gần dọc đường nối. Gần bằng không khi vệ tinh ở điểm gần nhất, vận tốc vuông góc với đường nối, và đó cũng là lúc đổi dấu.
:::

::: cau
**C2. Người dùng đứng yên vẫn phải chuyển vệ tinh. Điều này khác mạng di động thế nào?**

Ở mạng di động, chuyển trạm chủ yếu do người dùng di chuyển. Ở đây "trạm" di chuyển, nên chuyển đổi xảy ra liên tục kể cả khi bạn ngồi yên.
:::

::: cau
**C3. Nếu bạn thiết kế, nên chuyển vệ tinh theo lịch hay theo chất lượng tín hiệu?**

Theo lịch: đoán trước được vì quỹ đạo tính được, điều phối toàn mạng dễ. Theo tín hiệu: phản ứng kịp vật cản bất ngờ. Số đo gợi ý Starlink có nhịp 15 giây, và S09 thấy khi bị che có thể đổi cả trong khe [S09, tr. 9]. Câu trả lời tốt nêu cả hai. <!--F: E2-054 -->
:::

## D. Mạng

::: cau
**D1. Nếu mất toàn bộ liên kết laser, mạng còn dùng được ở đâu?**

Chỉ ở nơi một vệ tinh thấy được cả người dùng lẫn một trạm cổng. Giữa đại dương xa bờ thì mất dịch vụ.
:::

::: cau
**D2. Định tuyến trên mạng vệ tinh khác Internet mặt đất ở điểm gốc nào?**

Tô pô thay đổi liên tục nhưng **dự đoán được**, vì quỹ đạo tính trước được. Nên có thể tính sẵn đường theo thời gian thay vì chờ phát hiện đứt. Phần giao thức định tuyến thật của Starlink **chưa được công bố** trong bộ nguồn; Handley mô phỏng đường ngắn nhất (thuật toán Dijkstra, trọng số là độ trễ) trên mạng giả định [S03, tr. 3]. <!--F: E8-035, E4-001 -->
:::

::: cau
**D3. TCP có "hiểu lầm" gì khi dùng trên Starlink?**

TCP kiểu cũ coi mất gói là dấu hiệu nghẽn nên giảm tốc. Trên đường vô tuyến, gói có thể mất do che hay chuyển vệ tinh, không phải nghẽn. Thuật toán điều khiển nghẽn khác nhau sẽ cho kết quả khác nhau; vì thế hai bài S04 và S10 dùng công cụ khác nhau thì kết quả khác. (**Phần lý thuyết TCP là kiến thức nền, chưa có nguồn riêng.**)
:::

## E. Năng lượng và vận hành

::: cau
**E1. Quỹ đạo cao hơn thì phần thời gian tối tăng hay giảm?**

Giảm một chút: cao hơn thì Trái Đất che một góc nhỏ hơn. Với β = 0, phần tối bằng arcsin(R/(R+h))/π, tăng h thì arcsin giảm. <!--F: E7-017 -->
:::

::: cau
**E2. Nếu tải điện của vệ tinh tăng gấp đôi, những gì phải to ra theo?**

Ắc quy (đủ cho đoạn tối), tấm pin (đủ vừa chạy tải vừa sạc lại), và hệ tản nhiệt. Tất cả thêm khối lượng, kéo theo chi phí phóng và cần động cơ mạnh hơn. Đây là vòng đánh đổi gốc của thiết kế vệ tinh.
:::

::: cau
**E3. Vì sao hạ vệ tinh chủ động trước khi nó hỏng hẳn?**

Khi còn điều khiển được thì chọn được lúc và cách hạ, tránh va chạm. Hỏng hẳn rồi thì chỉ còn trông vào lực cản. SpaceX cũng viết thường hạ trước khi hết tuổi thọ, chủ yếu để giảm rủi ro hỏng hệ tránh va chạm [S28, truy cập 26/11/2026]. <!--F: E6-001 -->
:::

## F. Mười câu trả lời trong một câu

Che cột phải, tự trả lời từng dòng.

| Câu hỏi cốt lõi | Ý phải có |
|:-------------|:---------------|
| Starlink bán cái gì? | Đường truy nhập Internet qua chòm vệ tinh quỹ đạo thấp |
| Vì sao quỹ đạo thấp? | Trễ truyền sóng và suy hao nhỏ hơn địa tĩnh |
| Vì sao nhiều vệ tinh? | Chỏm phủ nhỏ, dung lượng chia sẻ, thay thế khi hỏng |
| Vì sao phải chuyển vệ tinh? | Vệ tinh chỉ trong tầm vài phút |
| Vì sao có Doppler lớn? | Vận tốc tương đối hàng km mỗi giây ở tần số cỡ GHz |
| Vì sao cần mảng pha? | Phải đổi hướng búp nhanh, không dựa vào cơ khí |
| Vì sao cần trạm cổng? | Vệ tinh phải nối vào Internet mặt đất ở đâu đó |
| Vì sao cần laser? | Phục vụ nơi không có trạm cổng trong tầm |
| Vì sao cần ắc quy? | Một phần mỗi vòng nằm trong bóng Trái Đất |
| Yếu nhất ở đâu? | Dung lượng vùng đông, che khuất, thời tiết, thiếu số liệu độc lập mới |
