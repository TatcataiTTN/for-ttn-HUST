# 17. Vùng phủ, độ sẵn sàng và ngân sách đường truyền

::: cau
**Bản đồ Ookla có phải bản đồ phủ sóng không?**

**Nghĩ từ gốc.** Ô Ookla chỉ xuất hiện khi có người chạy Speedtest ở đó. Vậy ô trống có thể là nơi có mạng mà ít người đo, ví dụ rừng núi ít dân.

**Số.** Nhóm tự tính trên dữ liệu Ookla quý 3/2026 [S62]: ô cố định phủ 13,95% đất liền, ô di động 4,92%, hợp lại 15,03%; còn 84,97% không có ô nào. Nhưng chỉ 6 trong 453 điểm lưới đất liền (1,3%) cách ô đo gần nhất hơn 15 km. Trung vị tải xuống: ô cố định 247,6 Mbit/s, ô di động 149,3 Mbit/s; độ trễ trung vị 5,0 và 21,0 ms. <!--F: E15-001, E15-002, E15-003, E15-023, E15-004, E15-005 -->

**Bẫy.** Đây là số của mạng mặt đất ở Việt Nam, không phải của Starlink. Dữ liệu theo giấy phép CC BY-NC-SA 4.0.
:::

::: cau
**Từ một điểm ở Việt Nam, lúc nào cũng thấy vệ tinh Starlink chứ?**

**Nghĩ từ gốc.** Thiết bị chỉ “thấy” trong một nón quanh thiên đỉnh. Nón 110° nghĩa là góc ngẩng tối thiểu 90° − 55° = 35° [S16]. Đếm số vệ tinh trong nón ở mọi điểm, mọi lúc là biết.

**Mô hình.** Từ 10.752 vệ tinh trong TLE 17/8/2026, ở góc 35°: trung bình 21,8 vệ tinh trong tầm, ít nhất 8 ở mọi thời điểm của mẫu 4 giờ; ở góc 20° (nón 140°): trung bình 62,8, ít nhất 34 [S21]. Lúc nào cũng có ít nhất một vệ tinh vừa thấy người dùng vừa thấy một trong 4 trạm cổng (giả định góc 25°). <!--F: E15-006, E15-007, E15-008, E15-009 -->

**Bẫy.** Đây là số hình học; thiết bị thực sự dùng vệ tinh nào là do bộ lập lịch quyết định (module 05).
:::

::: cau
**Có sóng rồi, vậy mọi người cùng dùng thì đủ không?**

**Nghĩ từ gốc.** Dung lượng của các vệ tinh trên trời Việt Nam là có hạn và chia cho mọi người đang dùng.

**Số.** Nếu 600.000 thiết bị cùng dùng 100 Mbit/s thì cần 60 Tbit/s [S52]. Với trung bình 21,8 vệ tinh trong tầm và mỗi vệ tinh V3 thiết kế 1 Tbit/s đường xuống, cung tối đa là 21,8 Tbit/s [S26]: cầu gấp khoảng 2,75 lần, nên phải chia sẻ. <!--F: E15-012, E15-013, E15-014 -->

**Bẫy.** Cung tối đa là cận trên rất lạc quan: giả định mọi vệ tinh trong tầm đều là V3 và chỉ phục vụ Việt Nam.
:::

::: cau
**“Số chữ số 9” là gì? Đổi qua lại thế nào?**

**Nghĩ từ gốc.** Phần thời gian mất liên lạc là 1 − A. Mỗi chữ số 9 thêm vào làm phần mất nhỏ đi 10 lần, nên số chữ số 9 bằng −lg(1 − A).

| Độ sẵn sàng | Số chữ số 9 | Mất mỗi năm |
|:--|:--|:--|
| 90% | 1 | khoảng 36,5 ngày |
| 99% | 2 | khoảng 3,65 ngày |
| 99,9% | 3 | khoảng 8,76 giờ |
| 99,99% | 4 | khoảng 52,6 phút | <!--F: E15-015, E15-016, E15-017, E15-018 -->

**Số đo.** S09 đo một thiết bị bị cây che nặng mất 654,25 s trong 5 giờ: khoảng 96,37%, tức 1,44 chữ số 9; trên xe chạy mất 490,099 s: 97,28%, 1,56 chữ số 9 [S09, tr. 18]. Đó là trường hợp xấu, ở nơi khác, không phải Việt Nam. <!--F: E15-019, E15-020 -->
:::

::: cau
**Vì sao dự trữ đường truyền quyết định độ sẵn sàng do mưa?**

**Nghĩ từ gốc.** Thiết kế dư ra M dB so với mức tối thiểu. Mưa làm suy hao; chỉ khi suy hao vượt M thì mới mất liên lạc. Mưa càng to càng hiếm, nên M càng lớn thì phần thời gian mất càng nhỏ.

**Mô hình.** Nhóm dùng ITU-R P.618 (suy hao mưa trên đường xiên) [S73, tr. 7], P.837 (cường độ mưa) [S74, tr. 3], P.839 (độ cao mưa) [S75, tr. 3], ở 12 GHz, góc 45°. Hà Nội: mưa bị vượt 0,01% thời gian là 88,8 mm/h, suy hao vượt 0,01% là 13,64 dB. Với M = 3 dB còn 99,72% (2,6 chữ số 9); 6 dB còn 99,92% (3,1); 10 dB còn 99,98% (3,6). Đà Nẵng mưa to nhất trong bốn điểm (95,6 mm/h) nên ở 3 dB chỉ còn 99,67%. <!--F: E17-004, E17-005, E17-006, E17-007, E17-012, E17-013 -->

**Chưa biết.** Starlink không công bố dự trữ M, EIRP hay G/T; ba mức M là giả định thử.
:::

::: cau
**Che khuất khác mưa ở chỗ nào?**

**Nghĩ từ gốc.** Mưa làm yếu tín hiệu của mọi vệ tinh cùng lúc. Che khuất thì chặn một phần bầu trời: nếu phần còn lại đủ rộng thì luôn có vệ tinh khác thế chỗ; nếu chỉ còn một mẩu trời thì có lúc không vệ tinh nào nằm trong đó.

**Mô hình.** 24 giờ, vệ tinh từ TLE, bốn điểm [S21]: trời thoáng từ 35°, hay nửa trời phía bắc bị che đến 70°, đều không lúc nào mất vệ tinh. Chỉ thấy từ 55°: Hà Nội 99,84%, 8 lần mất mỗi ngày, dài nhất 30 giây. Chỉ thấy từ 65°: Hà Nội 92,52%, 251 lần mỗi ngày; Đà Nẵng 90,31%, 294 lần, dài nhất 180 giây. <!--F: E17-020, E17-021, E17-022, E17-026, E17-028 -->

**Kết luận của mô hình.** Trời thoáng thì mưa quyết định: dư 6 dB được khoảng 3 chữ số 9; bị che chỉ còn từ 65° thì còn khoảng 1 chữ số 9.
:::

::: cau
**Vì sao tốc độ lý thuyết của một kênh (830 đến 912 Mbit/s) lớn hơn nhiều so với số quảng cáo và số đo?**

**Nghĩ từ gốc.** Giới hạn Shannon C = B·log₂(1 + SNR) là cận trên cho một kênh ở một SNR. Một kênh Ku rộng 240 MHz [S02, tr. 11]; với SNR giả định 10 dB, C ≈ 830 Mbit/s. Tốc độ thô 16QAM của một kênh (1020 sóng mang, 4 bit, 298 ký hiệu mỗi khung, 750 khung mỗi giây) khoảng 912 Mbit/s [S02, tr. 8, 11]. <!--F: E15-010, E15-011 -->

**Số.** Quảng cáo ở Việt Nam từ 400 Mbit/s [S52]; SpaceX nêu ở Mỹ gần 200 [S25]; đo độc lập ở Bỉ 178 [S10, tr. 5], London 123,2 [S11, tr. 5].

**Nghĩ từ gốc.** Từ cận trên tới thực tế còn trừ mã sửa lỗi, tiêu đề, chia kênh cho nhiều người, thời tiết và hàng đợi. Bốn loại số này khác loại, không xếp hạng như các phép đo cùng điều kiện.
:::
