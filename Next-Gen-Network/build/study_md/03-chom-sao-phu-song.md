# 3. Cần bao nhiêu vệ tinh, và xếp chúng thế nào

::: cau
**Tối thiểu cần bao nhiêu vệ tinh để ở đâu, lúc nào cũng có một cái trên đầu?**

**Nghĩ từ gốc.** Mỗi vệ tinh phủ một "chỏm cầu" trên mặt đất, gồm những người thấy nó cao hơn góc ngẩng tối thiểu e. Diện tích chỏm là 2πR²(1 − cos λ), còn cả Trái Đất là 4πR². Chia hai số, được cận dưới **N ≥ 2/(1 − cos λ)**. Cận này giả sử các chỏm ghép khít không chồng nhau, điều không làm được trên mặt cầu, nên số thật phải lớn hơn.

**Số tự tính** với góc ngẩng 25°: ở 340 km cần ít nhất khoảng 414 vệ tinh; ở 485 km khoảng 226; ở 550 km khoảng 184. <!--F: E8-016, E8-018, E8-020 -->

![Mỗi vệ tinh chỉ phủ một chỏm cầu; góc ở tâm lambda quyết định chỏm rộng bao nhiêu](../hinh/h06-vung-phu.svg)

**Kiểm chéo với nguồn.** Công thức hình học cho bán kính vùng phủ khoảng 848,3 km ở 485 km, góc 25°, trùng với bảng trong hồ sơ SpaceX xin sửa đổi [S17, phụ lục kỹ thuật MOD, tr. 4]. <!--F: E1-085, E1-122 -->
:::

::: cau
**Phủ kín chỉ cần vài trăm, sao Starlink cần hàng nghìn, rồi xin hàng chục nghìn?**

**Nghĩ từ gốc.** "Nhìn thấy" khác "đủ dùng". Mỗi vệ tinh có băng thông hữu hạn, chia cho mọi người trong chỏm của nó. Vùng đông người cần nhiều vệ tinh và nhiều chùm tia chồng lên nhau. Ngoài ra còn cần dự phòng khi hỏng, và các vệ tinh phân bố không đều theo vĩ độ. Vậy **dung lượng**, chứ không chỉ vùng phủ, đẩy số lượng lên.

**Dấu hiệu trong nguồn.** Khi xin dùng băng E tại Anh (3/2025), Starlink nêu khu vực London đã hết chỗ bán, không nhận đơn mới từ 11/2024 [S14, tr. 4]. Giấy phép Gen2, kèm miễn trừ giới hạn mật độ thông lượng công suất tại Mỹ, cho tối đa 8 chùm Ku cùng tần số vào một vùng hay các vùng chồng lấn cùng lúc [S12, tr. 8]. <!--F: E1-103, E5-051 -->

**Chưa biết.** Không nguồn nào trong bộ cho công thức dung lượng để suy ra chính xác cần bao nhiêu vệ tinh.
:::

::: cau
**Vì sao phải chia thành nhiều "lớp quỹ đạo" với độ nghiêng khác nhau?**

**Nghĩ từ gốc.** Độ nghiêng là góc giữa mặt phẳng quỹ đạo và xích đạo. Điểm ngay dưới vệ tinh chỉ đi tới vĩ độ bằng độ nghiêng đó (với quỹ đạo nghiêng không quá góc vuông). Lớp nghiêng 53° dành phần lớn thời gian cho vùng đông dân ở vĩ độ trung bình; vùng gần cực phải nhờ lớp nghiêng gần cực, ví dụ lớp 97,3° trong mục tiêu của SpaceX. Đây là hình học, không phải lời giải thích do SpaceX công bố. <!--F: E1-015, E1-024 -->

**Starlink làm gì.** Giấy phép Gen2 ngày 9/1/2026 gồm các lớp 340 đến 365 km và 475, 480, 485 km với nhiều độ nghiêng khác nhau [S12, tr. 2]. Mỗi lớp 340 đến 355 km và 365 km được tối đa 72 mặt phẳng, mỗi mặt phẳng 144 vệ tinh; lớp 480 và 485 km là 56 mặt phẳng, mỗi mặt 120 vệ tinh. Đây là mức trần, không phải số đang bay [S12, tr. 16]. <!--F: E1-015, E1-018 -->

**Chưa biết.** Nhóm chưa tìm thấy chỗ SpaceX giải thích vì sao chọn đúng các độ nghiêng đó.
:::

::: cau
**"Được cấp phép", "mục tiêu" và "đang bay" khác nhau chỗ nào? Vì sao cô có thể bắt bẻ ở đây?**

**Nghĩ từ gốc.** Giấy phép là quyền được làm, mục tiêu là điều muốn làm, đếm trên trời là điều đã làm tới một ngày. Ba số trả lời ba câu hỏi khác nhau, trộn vào là sai.

**Starlink.** Được cấp phép: 15.000 vệ tinh Gen2; riêng ngày 9/1/2026 thêm 7.500 [S12, tr. 15]. Mốc triển khai: một nửa số tối đa trước 1/12/2028, phần còn lại trước 1/12/2031 [S12, tr. 12]. <!--F: E1-011, E1-019 -->

**Đang bay.** Ngày 26/11/2026, McDowell đếm 13.122 vệ tinh đã phóng, 11.195 còn trên quỹ đạo, 11.181 đang hoạt động (gồm cả Gen1), 9.643 ở quỹ đạo vận hành [S15, truy cập 26/11/2026]. "Đang hoạt động" chưa chắc đang phục vụ khách. <!--F: E1-056, E1-058 -->

**Mục tiêu.** Đến cuối 2026, vệ tinh băng rộng V1, V2 ở 450 đến 490 km; vệ tinh nối thẳng điện thoại và V3 ở 330 đến 370 km; vệ tinh trên 500 km đang được hạ [S20, truy cập 26/11/2026]. <!--F: E1-028, E1-027 -->
:::
