# 15. Giao thức trên đường vệ tinh

::: cau
**Giao thức Internet được thiết kế cho cáp. Đường vệ tinh khác cáp ở những điểm nào?**

**Nghĩ từ gốc.** Liệt kê điều gì làm đường vệ tinh “khó”, rồi hỏi mỗi điều đòi giao thức làm gì:

| Đặc điểm | Giao thức phải |
|:--|:--|
| Trễ dài hoặc thay đổi: GEO ≈ 544,751 ms [S35, tr. 28]; Starlink 40 đến 50 ms, tăng 2 đến 4 lần khi đang tải [S04, tr. 3, 4] | chịu trễ, quản hàng đợi |
| Doppler lớn (module 06) | bù trước tần số và định thời [S34, tr. 67] |
| Đổi vệ tinh dày (module 06) | chuyển giao nhanh [S34, tr. 137] |
| Mất gói không do nghẽn: tới 50% ở vài lần đo [S11, tr. 5] | không coi mọi mất gói là nghẽn |
| Mưa, che khuất [S07, tr. 8] | điều chế và mã hóa thích nghi [S70, tr. 7] |
| Đứt quãng: thung lũng mất kết nối mỗi 1 đến 3 phút [S06, tr. 9] | lưu rồi chuyển tiếp [S65, mục 1] | <!--F: E8-002, E3-010, E3-051, E16-017, E16-018, E16-020, E16-006 -->

**Bẫy.** S34 là chuẩn 5G qua vệ tinh của 3GPP; Starlink dùng giao diện vô tuyến riêng. Chuẩn cho biết bài toán chung, không mô tả Starlink.
:::

::: cau
**Vì sao trễ dài làm TCP chậm, dù đường truyền rất rộng?**

**Nghĩ từ gốc.** TCP chỉ được gửi một lượng dữ liệu W (cửa sổ) rồi phải chờ xác nhận. Mỗi RTT gửi được tối đa W, nên thông lượng ≤ W/RTT. RFC 2488 lấy cửa sổ chuẩn tối đa 65.535 byte và RTT 560 ms qua địa tĩnh: thông lượng chỉ 117.027 byte/s [S63, tr. 12], tức chưa tới 1 Mbit/s, dù kênh rộng hơn nhiều.

**Chuẩn.** Muốn lấp đầy đường truyền thì phải có lượng dữ liệu “đang bay” bằng tích trễ × băng thông [S63, tr. 4]; RFC 2488 khuyến nghị dùng tùy chọn mở rộng cửa sổ [S63, tr. 12].

**Số.** Với Starlink, RTT khoảng 50 ms: cửa sổ chuẩn vẫn chặn ở khoảng 10,5 Mbit/s (tự tính, ví dụ 1). Trễ ngắn giúp, nhưng không thay được việc mở rộng cửa sổ.
:::

::: cau
**Khởi động chậm là gì, và vì sao nó “đau” với GEO hơn với Starlink?**

**Nghĩ từ gốc.** TCP không biết đường rộng bao nhiêu nên thử dần: bắt đầu với cửa sổ 1 đoạn, mỗi xác nhận tăng 1 đoạn [S63, tr. 9], tức gấp đôi mỗi RTT. Số vòng cần để đạt cửa sổ đủ lớn chỉ tăng theo log, nhưng **mỗi vòng dài một RTT**. Qua địa tĩnh, sau gói đầu bên gửi còn phải chờ rỗi khoảng 500 ms [S63, tr. 9]. <!--F: E16-003 -->

**Mô hình.** Với đường 178 Mbit/s, đoạn 1.460 byte: Starlink cần khoảng 10 vòng × 50 ms = 0,5 s; GEO cần khoảng 14 vòng × 560 ms = 7,84 s (tự tính, ví dụ 3, mô hình đơn giản).

**Bẫy.** Đây là suy luận của nhóm từ RFC 2488 để giải thích vì sao GEO hay dùng PEP; không nguồn nào nói thẳng “Starlink không cần PEP vì trễ ngắn”.
:::

::: cau
**PEP là gì? Starlink có dùng không?**

**Nguồn.** PEP được dùng để cải thiện TCP bị suy giảm do đường vệ tinh, WAN không dây, LAN không dây [S64]. Kiểu chia kết nối kết thúc TCP từ một đầu rồi lập TCP khác tới đầu kia [S64, mục 2.4]: đoạn có trễ dài được xử lý riêng. <!--F: E16-004, E16-005 -->

**Starlink.** UCLouvain dùng traceroute thấy hai tầng NAT nhưng không phát hiện PEP [S10, tr. 6]. <!--F: E3-071 -->

**Số đo.** Trên Starlink, thuật toán BBR đạt thông lượng cao hơn hẳn các thuật toán khác [S11, tr. 6], nhưng kể cả BBR cũng chỉ đạt khoảng một nửa mức tối đa của đường truyền, trong khi qua Wi-Fi hơn 90% [S11, tr. 6]. Lý do quen thuộc: TCP coi mọi gói mất là nghẽn [S63, tr. 4]. <!--F: E16-021, E16-022, E16-002 -->
:::

::: cau
**Khi nào cần DTN (lưu rồi chuyển tiếp)?**

**Nghĩ từ gốc.** TCP và IP giả định có một đường đầu cuối tồn tại cùng lúc. Nếu đường chỉ có theo từng đợt (vệ tinh qua rồi đi), gói phải được **giữ lại ở nút** chờ đường sau. DTN làm đúng điều đó: dùng bộ nhớ trong mạng để lưu rồi chuyển tiếp [S65, mục 2], áp dụng cả cho mạng vệ tinh có kết nối theo chu kỳ [S65, mục 1]; giao thức hiện nay là Bundle Protocol phiên bản 7 [S66]. <!--F: E16-006, E16-007, E16-008 -->

**Chưa biết.** Nhóm chưa thấy nguồn nào nói Starlink dùng DTN. Với Starlink, đường thường liên tục (module 17), nên TCP đầu cuối vẫn chạy.
:::

::: cau
**Ở tầng ứng dụng, giao thức nào hợp đường vệ tinh?**

**Nguồn.** QUIC chạy trên UDP, ghép nhiều luồng và bảo mật [S67]; kết nối không gắn chặt với một đường mạng nên chuyển được sang đường mới [S67, mục 1]. CoAP dành cho nút và mạng hạn chế, hay mất gói [S68]; chạy trên UDP, tiêu đề cố định 4 byte [S68, mục 3]; chỉ tin cậy khi đánh dấu bản tin Confirmable [S68, mục 4]. MQTT là giao thức xuất bản và đăng ký, chạy trên TCP/IP [S69], máy khách đặt khoảng giữ sống [S69]. <!--F: E16-009, E16-010, E16-011, E16-012, E16-036, E16-013, E16-035, E16-014 -->

**Số đo.** HTTP/3 (QUIC) qua Starlink chiều xuống mất 1,56% gói [S10, tr. 4]. Gọi Zoom: trễ một chiều đường lên qua Starlink khoảng 52 ms, qua mạng mặt đất 27 ms [S04, tr. 5]. <!--F: E3-065, E16-046 -->

**Bẫy.** Starlink không “dùng” MQTT hay CoAP: đó là giao thức của thiết bị IoT chạy trên đường truyền Starlink.
:::
