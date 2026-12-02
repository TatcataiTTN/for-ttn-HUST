# 10. Thiết bị thu phát dưới mặt đất

::: cau
**Để nói chuyện với một vệ tinh đang bay, hộp đặt ở nhà phải làm được những gì?**

**Nghĩ từ gốc.** Tìm vệ tinh, hướng búp sóng và bám theo, bù lệch tần, đổi vệ tinh khi được lệnh, giữ đồng bộ thời gian, và chịu nắng mưa. Mỗi việc đều tốn điện.

**Starlink: phiếu thông số (truy cập 26/11/2026).**

| Phiên bản | Trường nhìn | Điện tiêu thụ trung bình | Khối lượng | Nguồn |
|:--------|:--|:----|:---|:----|
| Standard 4 X (trang web gọi V4) | 110° | 75 đến 100 W | 2,9 kg, không chân đỡ | [S16, phiếu Standard, tr. 3] |
| V5 | 110° | 35 đến 50 W | 1,1 kg | [S16, phiếu V5, tr. 3] |
| Mini | 110° | 25 đến 40 W | 1,10 kg, không chân đỡ | [S16, phiếu Mini, tr. 3] |
| Performance Gen 3 | 140° | 75 đến 100 W | 5,2 kg | [S16, phiếu Performance, tr. 4] | <!--F: E5-011, E5-033, E5-016, E5-028, E5-022, E5-117 -->

Phiếu Standard còn ghi chỉnh hướng thủ công có phần mềm hỗ trợ, chuẩn bảo vệ IP67 Type 4, nhiệt độ làm việc từ -30 đến 50 °C [S16, phiếu Standard, tr. 3]. <!--F: E5-020, E5-019 -->

**Bẫy.** Đây là điện tiêu thụ của **thiết bị mặt đất**, không phải công suất phát sóng, càng không phải của vệ tinh.
:::

::: cau
**Số trên phiếu có khớp với thực tế không?**

**Nghĩ từ gốc.** Phiếu ghi trong điều kiện của nhà sản xuất. Thực tế còn phụ thuộc thời tiết, chế độ làm tan tuyết, tải dữ liệu.

**Số đo.** Nhóm ĐH Simon Fraser (Canada, bản tiền in, 2022) đo bằng ổ cắm thông minh: trung bình khoảng 56,3 W, cao nhất 144,5 W; một đêm bão tuyết, chế độ làm tan tuyết chạy 10 giờ với trung bình 146,3 W [S06, tr. 7]. Bài không nói phiên bản nào nên không so trực tiếp với bảng trên. <!--F: E4-029, E4-031 -->
:::

::: cau
**Thiết bị phải "nhìn" thấy trời bao nhiêu? Vì sao cây to là kẻ thù?**

**Nghĩ từ gốc.** Sóng tần số này không đi xuyên vật cản đáng kể. Vệ tinh đi khắp bầu trời trong tầm, nên vật cản ở bất kỳ phần nào của vùng trời đó cũng sẽ có lúc chắn đúng đường.

**Số đo.** Ở một thung lũng ngoài vùng phục vụ chính thức, thiết bị mất kết nối mỗi 1 đến 3 phút dù ứng dụng chỉ báo bị che 2% [S06, tr. 9]. SpaceX nêu trong hồ sơ, dẫn đơn năm 2020, góc ngẩng tối thiểu của thiết bị người dùng có thể thấp tới 25° với đại đa số vệ tinh [S17, phụ lục kỹ thuật AMD, tr. 7]; đây chưa phải thông số hiện hành được xác nhận. <!--F: E4-050, E1-130 -->
:::

::: cau
**Phía bên kia, trạm cổng làm gì và khác thiết bị ở nhà thế nào?**

**Nghĩ từ gốc.** Trạm cổng gom lưu lượng của rất nhiều người, nên cần đường vô tuyến dung lượng lớn hơn (băng rộng hơn, ăng-ten lợi hơn) và nối cáp quang vào mạng mặt đất. Số trạm và vị trí quyết định đường đi mặt đất dài hay ngắn.

**Starlink.** Trạm cổng chuyển lưu lượng từ vệ tinh qua mạng mặt đất tới PoP [S04, tr. 2]. S05 (bản tiền in, từ traceroute và thông tin cộng đồng) nhận định trạm cổng thường ở nông thôn, trên đồi hoặc nóc nhà, mỗi trạm thường có chín ăng-ten parabol [S05, tr. 4]. Công ty con của SpaceX cho biết đang dùng bảy trạm cổng ở quần đảo Anh (3/2025) [S14, tr. 2]. Tại Mỹ, SpaceX nêu hơn 100 địa điểm với hơn 1.500 ăng-ten (7/2025) [S25, truy cập 26/11/2026]. <!--F: E3-001, E3-039, E5-045, E5-087, E3-018 -->

**Chưa biết.** Chưa có tổng số trạm cổng hay PoP toàn cầu trong bộ nguồn.
:::

::: cau
**Chọn PoP gần hay xa thì khác gì?**

**Nghĩ từ gốc.** Gói tin đi vòng qua PoP xa thì tốn thêm quãng đường mặt đất, dù đoạn vệ tinh ngắn.

**Số đo.** S06 (2022) suy ra ở thí nghiệm vùng Vancouver, lưu lượng tới Sydney được chuyển qua một máy chủ đám mây ở Seattle [S06, tr. 4, 6]. Ở Philippines, sau khi có PoP trong nước (5/2023), độ trễ tới máy chủ trong nước giảm 90% [S04, tr. 4]. <!--F: E4-026, E4-025, E3-008 -->
:::
