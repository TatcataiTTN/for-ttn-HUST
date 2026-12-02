# 7. Gói tin đi đâu: chuyển tiếp, laser giữa vệ tinh, trạm cổng

::: cau
**Vệ tinh nhận được tín hiệu của bạn. Nó có thể làm gì tiếp?**

**Nghĩ từ gốc.** Hai mức. (a) Chỉ như tấm gương có khuếch đại: đổi tần số rồi phát xuống ngay. (b) Giải mã ra bit, đọc, rồi **chọn đường** gửi tiếp, giống một bộ định tuyến trên trời. Mức (b) phức tạp và tốn điện hơn nhưng linh hoạt hơn.

**Chuẩn gọi tên.** 3GPP gọi (a) là tải trọng **trong suốt**: chỉ lọc, đổi tần, khuếch đại nên dạng sóng không đổi; (b) là tải trọng **tái sinh**: có thêm giải điều chế, giải mã, chuyển mạch hoặc định tuyến [S34, tr. 16]. Cũng theo đó, liên kết giữa vệ tinh là tùy chọn, cần tải trọng tái sinh, và có thể dùng vô tuyến hoặc quang [S34, tr. 16]. <!--F: E7-037, E7-038, E7-039 -->

**Suy luận, nói rõ là suy luận.** Starlink có liên kết laser, nên theo cách phân loại của 3GPP, các vệ tinh đó cần xử lý trên vệ tinh. 3GPP mô tả kiến trúc chung, không mô tả riêng Starlink.
:::

::: cau
**Bạn ở giữa biển, quanh đó không có trạm cổng nào. Làm sao ra Internet?**

**Nghĩ từ gốc.** Nếu một vệ tinh phải thấy **cả bạn lẫn trạm cổng**, thì hai bên không được cách nhau quá bề rộng vùng phủ. Muốn đi xa hơn, các vệ tinh phải **chuyền tay** cho nhau cho tới khi một cái thấy được trạm cổng.

**Starlink.** Kiểu một chặng (bent-pipe) dùng được khi thiết bị và trạm cổng cùng nằm trong vùng phủ một vệ tinh; nếu không, vệ tinh chuyển tiếp cho nhau qua laser [S04, tr. 2]. S06 (bản tiền in) cho rằng với kiểu một chặng, hai bên không nên cách quá khoảng 1.000 km [S06, tr. 3]. <!--F: E3-001, E4-020 -->

![Một chặng so với chuyển tiếp qua laser giữa các vệ tinh](../hinh/h13-bent-pipe-isl.svg)
:::

::: cau
**Giữa các vệ tinh, vì sao dùng laser mà không dùng sóng vô tuyến? Cái khó là gì?**

**Nghĩ từ gốc.** Ngoài khí quyển không có mây mưa cản ánh sáng. Bước sóng ánh sáng rất ngắn nên tia rất hẹp: năng lượng tập trung, ít gây nhiễu, chở được nhiều dữ liệu. Cái khó chính là **ngắm**: hai bên đều đang bay, phải tìm thấy nhau (bắt), giữ tia đúng hướng (bám), và chịu được rung. (Phần so sánh bước sóng là **kiến thức nền, chưa có nguồn riêng**.)

**Starlink.** Báo cáo tiến độ 2024 của SpaceX nói cải tiến công nghệ laser giảm rung tia, tăng cự ly liên kết và bắt liên kết nhanh hơn [S39, tr. 27]. <!--F: E8-003, E7-002 -->

| Thông số | SpaceX công bố | Nguồn khác |
|:------|:------------|:---------|
| Số laser mỗi vệ tinh | 3, không ghi thế hệ [S16, truy cập 26/11/2026] | Handley 2018 **giả định** 5 [S03, tr. 1] |
| Tốc độ | tối đa 200 Gbit/s, không ghi mỗi liên kết [S16, truy cập 26/11/2026] | Tóm tắt hội nghị 2024: 100 Gbit/s mỗi đầu cuối quang [S13, truy cập 26/11/2026] |
| Quy mô | hơn 23.000 laser đến 31/3/2026 [S28, truy cập 26/11/2026] | hơn 5.000 đầu cuối quang (2024) [S13, truy cập 26/11/2026] |
| V3 (thiết kế) | 6 laser loại 400 gigabit [S26, truy cập 26/11/2026] | | <!--F: E5-002, E4-001, E5-037, E6-003, E5-101 -->

**Bẫy.** Đừng nói "200 Gbit/s mỗi laser": trang SpaceX không ghi như vậy. <!--F: E5-002 -->
:::

::: cau
**Đi đường vòng lên trời mà lại có thể nhanh hơn cáp quang dưới đất?**

**Nghĩ từ gốc.** Độ trễ = quãng đường chia cho tốc độ. Ánh sáng trong sợi thủy tinh chậm hơn trong chân không. Đường cáp lại ngoằn ngoèo theo địa hình và theo chỗ chôn cáp. Khi đủ xa, phần lợi về tốc độ có thể thắng phần đi lên đi xuống.

**Nguồn và số tự tính.** Handley nêu tốc độ ánh sáng trong chân không cao hơn trong thủy tinh khoảng 47% [S03, tr. 1]. Cùng 3.000 km đường thẳng minh họa: chân không mất khoảng 10,0 ms, sợi quang khoảng 14,7 ms (tự tính). Mô phỏng của ông cho thấy mạng kiểu này **có thể** trễ thấp hơn mọi mạng cáp quang mặt đất khả dĩ khi xa trên khoảng 3.000 km [S03, tr. 1]. <!--F: E8-001, E8-025, E8-026 -->

**Bẫy.** Đó là **mô phỏng của Handley** với cấu hình và số laser giả định. Đo thật ở Vancouver năm 2022 tới nhiều vùng máy chủ đám mây: độ trễ trung bình **cao hơn** mạng cáp 10% [S06, tr. 6]. SpaceX cũng viết đi qua laser có thể **làm tăng** độ trễ trong một số trường hợp [S22, tr. 2]. <!--F: E4-025, E5-064 -->
:::

::: cau
**Đã có laser thật trên trời từ bao giờ?**

**Nghĩ từ gốc.** "Thiết kế có" không bằng "đang bật". Phải tìm dấu hiệu từ phép đo.

**Các mốc quan sát.** Đầu 2022 tại Bỉ, một bài suy ra liên kết giữa vệ tinh chưa bật [S10, tr. 3]. Giữa 2023, chưa phải vệ tinh nào cũng có hoặc bật [S05, tr. 2]. Với đầu đo ở đảo Reunion (12/2022 đến 9/2023), S04 suy ra đường đi dùng liên kết này [S04, tr. 3, 7]. <!--F: E3-072, E3-035, E3-002, E3-021 -->
:::

::: cau
**Từ vệ tinh, gói tin còn đi qua những đâu nữa? Vì sao traceroute không thấy vệ tinh?**

**Nghĩ từ gốc.** Vệ tinh nối với mặt đất qua **trạm cổng**. Từ đó cần một cửa ra Internet công cộng, có địa chỉ IP: **điểm hiện diện (PoP)**. Công cụ traceroute chỉ thấy các **nút định tuyến ở tầng IP**; thiết bị chuyển tiếp ở tầng dưới thì vô hình.

**Starlink (S05 là bản tiền in).** Tuyến: máy bạn, router Wi-Fi, thiết bị người dùng, một hoặc nhiều vệ tinh, trạm cổng, PoP [S05, tr. 2]. Vệ tinh không hiện ra ở tầng IP [S05, tr. 2]. Nhìn từ người dùng, nút 100.64.0.1 là điểm NAT cấp nhà mạng (CGNAT), đổi sang địa chỉ IPv4 công cộng gắn với PoP [S05, tr. 3]. Starlink tự vận hành mạng xương sống, hệ tự trị AS14593 [S05, tr. 4]. <!--F: E3-036, E3-037, E3-040 -->

![Một gói tin đi qua các tầng; vệ tinh không phải một chặng IP](../diagrams/d04-goi-tin-tang-ip.png)
:::
