# 14. Lịch sử ý tưởng và so sánh chòm sao

::: cau
**Nếu chỉ có một vệ tinh, đặt nó ở đâu để lúc nào cũng thấy?**

**Nghĩ từ gốc.** Muốn vệ tinh đứng yên trên trời thì nó phải quay một vòng đúng bằng một ngày, theo chiều Trái Đất quay. Định luật Kepler chỉ cho một độ cao như vậy: quỹ đạo địa tĩnh, khoảng 35.786 km. Clarke đề xuất ý này năm 1945 [S43]. Cái giá là khoảng cách: riêng truyền sóng đã mất cỡ nửa giây cho một vòng hỏi đáp.

**Số.** Cận dưới 4h/c ở 35.786 km khoảng 477,5 ms (module 02); 3GPP tính RTT kiểu chuyển tiếp qua vệ tinh địa tĩnh là 544,751 ms [S35, tr. 28]. <!--F: E8-002 -->
:::

::: cau
**Bay thấp cho trễ nhỏ. Vậy vấn đề là gì? (bài học Telstar)**

**Nghĩ từ gốc.** Vệ tinh thấp bay nhanh hơn Trái Đất quay nên vụt qua bầu trời. Telstar 1 (10/7/1962) là vệ tinh đầu tiên chuyển tiếp truyền hình từ châu Âu sang Bắc Mỹ, nhưng mỗi lượt chỉ phát được khoảng 18 phút [S43]. Muốn liên tục thì phải có vệ tinh khác vào thế chỗ: một **chòm sao**. <!--F: E11-002, E11-003, E11-004 -->

**Số.** Ở 485 km, từ góc ngẩng 25°, một lượt qua đỉnh đầu tối đa khoảng 240 giây (tự tính, module 02).

**Starlink.** Thiết bị mặt đất cũng đổi: ăng-ten thu Andover của Telstar cao bảy tầng, nặng 340 tấn; nay ăng-ten truyền hình vệ tinh cỡ cái ô [S43]. Starlink dùng ăng-ten mảng pha phẳng tự bám vệ tinh (module 05). <!--F: E11-005, E11-006 -->
:::

::: cau
**Iridium đã làm chòm sao quỹ đạo thấp từ thập niên 1990. Starlink khác gì?**

**Nguồn.** Vệ tinh Iridium đầu tiên lên năm 1997, mạng vận hành đầy đủ năm 1998, ở khoảng 780 km, mỗi vệ tinh nối với bốn vệ tinh khác, liên lạc người dùng ở băng L [S44]. <!--F: E11-007, E11-008, E11-009, E11-010, E16-015 -->

**Nghĩ từ gốc.** Iridium phục vụ thoại và dữ liệu băng hẹp; băng L hẹp nhưng chịu thời tiết tốt. Starlink nhắm Internet băng rộng: cần dải tần rộng hơn (Ku, Ka, E), nhiều lớp quỹ đạo và hàng nghìn vệ tinh. Hồ sơ FCC năm 2018 mà Handley dựng mô phỏng nêu 4.425 vệ tinh, 1.600 chiếc đầu ở 1.150 km, dùng ăng-ten mảng pha và laser giữa vệ tinh [S03, tr. 1, 2]. <!--F: E4-001, E4-002, E13-001 -->

**Bẫy.** Mạch “Clarke → Telstar → Iridium → Starlink” là do nhóm sắp xếp để dễ hiểu; không nguồn nào nói SpaceX kế thừa các hệ đó.
:::

::: cau
**Hai công thức nào đủ để so Starlink với OneWeb, Amazon Leo, Iridium?**

**Nghĩ từ gốc.** Trễ tối thiểu tỉ lệ với độ cao: 4h/c. Vùng phủ của một vệ tinh lớn dần theo độ cao: bán kính R·λ với λ = arccos(R cos e/(R+h)) − e. Hai công thức kéo ngược nhau: bay thấp thì trễ nhỏ nhưng vùng phủ hẹp, nên cần nhiều vệ tinh.

| Chòm sao | Độ cao (km) | 4h/c (ms) | Bán kính phủ ở 25° (km) |
|:--|--:|--:|--:|
| Starlink, mục tiêu [S20] | 485 | 6,47 | 848 |
| Amazon Leo [S72, tr. 2] | 630 | 8,41 | 1.050 |
| Iridium [S44] | 780 | 10,41 | 1.240 |
| OneWeb [S71, tr. 2] | 1.200 | 16,01 | 1.702 | <!--F: E16-037, E16-038, E16-039, E16-040, E16-041, E16-042, E16-043, E16-044 -->

**Bẫy.** Số vệ tinh của OneWeb (720) và Amazon Leo (3.236) là số trong quyết định FCC năm 2017 và 2020 [S71, tr. 1; S72, tr. 2]; hồ sơ có thể đã sửa sau đó, và đó không phải số đang bay.
:::

::: cau
**FCC đã “cho phép một triệu vệ tinh trung tâm dữ liệu” chưa?**

**Nguồn.** SpaceX nộp hồ sơ ngày 30/1/2026, FCC nhận ngày 4/2/2026: tối đa một triệu vệ tinh, 500 đến 2.000 km, liên kết quang với Starlink [S60, tr. 1]. Lệnh DA 26-1273 ngày 25/11/2026 ghi “cấp một phần, hoãn một phần”, kèm điều kiện [S61, tr. 2]. Phần được cấp là liên lạc vô tuyến dự phòng và khẩn cấp (TT&C), các lớp dày 50 km từ 500 đến 1.002 km [S61, tr. 2]; liên lạc chính là liên kết quang với chòm Starlink [S61, tr. 8]. Vệ tinh đầu chậm nhất 25/11/2033, hoàn tất chậm nhất 25/11/2040, giấy phép 15 năm [S61, tr. 5]. <!--F: E14-001, E14-002, E14-003, E14-005, E14-006, E14-007, E14-008, E14-009, E14-010, E14-011 -->

**Bẫy.** Nói “FCC cho phóng một triệu vệ tinh” là nói quá. Hồ sơ SEC nói SpaceX dự kiến bắt đầu triển khai vệ tinh tính toán sớm nhất từ 2028 [S28]. <!--F: E14-013 -->
:::

::: cau
**“Starlink có bao nhiêu vệ tinh?” Vì sao có nhiều đáp án đúng?**

**Nghĩ từ gốc.** Câu hỏi chưa đủ nghĩa: được cấp bao nhiêu, định đạt bao nhiêu, hay đang bay bao nhiêu? Ba câu hỏi, ba số.

**Số.** Được cấp: trần Gen2 15.000 từ 9/1/2026 [S12, tr. 15]. Đang hoạt động theo McDowell: 11.181 ngày 26/11/2026, gồm cả Gen1 [S15, tr. 4]; 11.156 ngày 8/12/2026 [S59]. Từ TLE 17/8/2026, nhóm đếm 3.623 vệ tinh nhóm 43°, 5.049 nhóm 53°, 710 nhóm 70°, 1.370 nhóm 97 đến 98° [S21]; 9,3% dưới 450 km, 57,4% dưới 480 km, 88,3% dưới 500 km. <!--F: E1-011, E1-057, E12-054, E15-024 -->

**Bẫy.** Đừng chia 11.181 cho 15.000 để ra “tỉ lệ đã triển khai”: một số gồm cả Gen1, số kia là trần riêng của Gen2.
:::
