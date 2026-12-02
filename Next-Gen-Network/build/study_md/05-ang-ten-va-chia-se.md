# 5. Ăng-ten bám vệ tinh và chia đường truyền cho nhiều người

::: cau
**Sao không dùng ăng-ten phát đều mọi hướng cho đỡ phải ngắm?**

**Nghĩ từ gốc.** Phát đều mọi hướng thì phần lớn năng lượng bay đi nơi không có ai. Dồn năng lượng vào một búp hẹp về phía vệ tinh thì phía nhận mạnh hơn nhiều, bù được suy hao lớn ở mục 4. Đổi lại: búp càng hẹp càng phải ngắm đúng, mà vệ tinh thì đang bay. (**Kiến thức nền, chưa có nguồn.**)
:::

::: cau
**Vệ tinh lướt qua trong vài phút, lại phải nhảy sang vệ tinh khác. Quay đĩa bằng motor có kịp không?**

**Nghĩ từ gốc.** Cơ khí có quán tính, nhảy từ vệ tinh này sang vệ tinh kia mất thời gian. Cách khác: ghép rất nhiều phần tử ăng-ten nhỏ, rồi **làm lệch pha** tín hiệu ở từng phần tử. Sóng từ các phần tử cộng cùng pha theo một hướng và triệt nhau ở hướng khác. Đổi độ lệch pha là đổi hướng búp, không cần bộ phận nào chuyển động. Đó là **mảng pha**. (**Kiến thức nền, chưa có nguồn:** phần nguyên lý này cần đối chiếu một giáo trình ăng-ten trước khi trích với cô.)

![Sơ đồ nguyên lý: lệch pha đều giữa các phần tử làm mặt sóng nghiêng về một hướng](../hinh/h09-mang-pha.svg)

**Starlink.** Phiếu thông số cho biết thiết bị người dùng dùng ăng-ten mảng pha điện tử, trường nhìn 110° hoặc 140° tùy phiên bản [S16, phiếu Standard, tr. 3] [S16, phiếu Performance, tr. 4]. Trên vệ tinh có 5 ăng-ten mảng pha băng Ku và 3 ăng-ten hai băng Ka, E [S16, truy cập 26/11/2026]. <!--F: E5-014, E5-033 -->
:::

::: cau
**Một vệ tinh phục vụ rất nhiều nhà cùng lúc. Làm sao họ không đè lên nhau?**

**Nghĩ từ gốc.** Muốn dùng chung mà không đụng nhau thì phải tách theo ít nhất một chiều: **thời gian** (mỗi người một khe), **tần số** (mỗi người một dải), **không gian** (mỗi vùng một chùm tia, vùng xa nhau dùng lại cùng tần số), hoặc phân cực. Phải có ai đó chia lịch.

**Starlink: chùm tia.** SpaceX công bố vệ tinh V2 có 192 chùm xuống và 144 chùm lên; thiết kế V3 có 2.048 chùm cho đường xuống và lên [S26, truy cập 26/11/2026]. <!--F: E5-106, E5-107 -->

**Starlink: hai tầng lập lịch.** Theo một bài đo bằng bốn thiết bị (bản arXiv), một **bộ điều khiển toàn cầu** gán vệ tinh cho từng thiết bị, việc gán diễn ra mỗi 15 giây trên toàn cầu [S31, tr. 1]; sau đó **bộ lập lịch trên vệ tinh** cấp khung vô tuyến cho các thiết bị đã gán [S31, tr. 2]. <!--F: E7-049, E7-050, E7-051 -->

![Hai tầng lập lịch theo bài đo S31: gán vệ tinh ở tầng toàn cầu, cấp khung ở tầng vệ tinh](../hinh/h10-lap-lich.svg)

**Chưa biết.** Chưa có nguồn nói rõ cách đa truy nhập đường lên (chia theo thời gian, tần số ra sao). Bài S31 suy từ phép đo, không phải SpaceX công bố thuật toán.
:::

::: cau
**Nếu được chọn giữa nhiều vệ tinh đang thấy, nên chọn cái nào?**

**Nghĩ từ gốc.** Vệ tinh càng cao trên bầu trời thì càng gần, sóng ít yếu hơn, ít bị nhà cây che. Nhưng còn phải tính tải của vệ tinh đó, pin của nó, và quy định tránh can nhiễu vệ tinh địa tĩnh.

**Số đo.** Bài S31 thấy vệ tinh **được chọn** có góc ngẩng trung vị cao hơn 22,9° so với vệ tinh nhìn thấy được mà không được chọn [S31, tr. 4]. <!--F: E7-052 -->
:::
