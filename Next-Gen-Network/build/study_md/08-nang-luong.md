# 8. Năng lượng: điện từ đâu, tiêu vào đâu, ban đêm thì sao

::: cau
**Trên đó không có ổ cắm. Một vệ tinh cần điện để làm những việc gì?**

**Nghĩ từ gốc.** Liệt kê theo chức năng: (a) **liên lạc**: phát, thu và xử lý tín hiệu ở ăng-ten vô tuyến và laser; (b) **tính toán** và điều khiển; (c) **giữ tư thế** để ăng-ten và pin chỉ đúng hướng; (d) **đẩy** để nâng, giữ, né và hạ quỹ đạo; (e) giữ nhiệt độ trong ngưỡng làm việc.

**Starlink.** Trên vệ tinh có ăng-ten mảng pha, laser, bốn bánh đà phản lực để chỉnh tư thế, cảm biến sao và động cơ ion dùng argon [S16, truy cập 26/11/2026]. <!--F: E5-001 -->

**Chưa biết.** Nhóm **chưa thấy SpaceX công bố** mỗi phần dùng bao nhiêu watt.
:::

::: cau
**Nguồn điện duy nhất đủ dùng lâu dài là gì? Và phải kèm theo cái gì?**

**Nghĩ từ gốc.** Mặt Trời. Nhưng pin mặt trời chỉ phát khi được chiếu sáng, còn vệ tinh quỹ đạo thấp đi vào bóng Trái Đất rất thường. Vậy phải có **ắc quy** tích điện lúc sáng để dùng lúc tối.

**Starlink.** SpaceX nêu vệ tinh có hai tấm pin mặt trời và ắc quy dung lượng cao để cấp điện cho tải hữu ích [S39, tr. 34]. Hai tấm được thiết kế **trung hòa khí động** để giảm lực cản mà vẫn giữ khả năng phát điện [S39, tr. 55]. Phần sống sót khi vệ tinh cháy trong khí quyển chủ yếu là silicon từ tế bào pin [S24, tr. 3]. <!--F: E7-004, E7-005, E5-086 -->
:::

::: cau
**Một tấm pin rộng bấy nhiêu thì phát được bao nhiêu điện?**

**Nghĩ từ gốc.** Công suất = diện tích × bức xạ Mặt Trời trên mỗi mét vuông × hiệu suất tế bào × phần diện tích thật sự có tế bào. Cần đủ bốn con số.

**Từng con số lấy từ đâu.**

| Con số | Giá trị | Ai nói |
|:------|:-------|:------|
| Kích thước tấm pin V2 Mini | hai tấm, mỗi tấm 4,1 × 12,8 m, cộng lại 104,96 m² (tự nhân) | Nhóm quan sát độ sáng [S30, tr. 3] |
| Diện tích dùng để ước tính | khoảng 105 m²; SpaceX không công bố thông số chính xác | Nhóm Google [S29, tr. 12] |
| Giả định | bức xạ 1,361 kW/m², hiệu suất 22%, hệ số lấp 90% | Nhóm Google [S29, tr. 12] |
| Kết quả | khoảng 28 kW, đánh dấu là **ước tính** | [S29, tr. 11] | <!--F: E7-008, E7-010, E7-011, E7-012, E7-064 -->

**Kiểm lại phép nhân.** 104,96 × 1,361 × 0,22 × 0,9 ≈ 28,28 kW. <!--F: E7-012, E7-013, E7-011 -->

**Một chi tiết để thấy mình đọc kỹ.** Bài giảng của NASA dùng bức xạ khoảng 1.371 W/m² ở khoảng cách Trái Đất [S33, tr. 71], hơi khác con số 1,361 kW/m² của nhóm Google. Chênh chưa tới 1%, không đổi bản chất ước tính. <!--F: E7-011, E8-028 -->

**Bẫy.** 28 kW **không phải** số SpaceX, không phải công suất tiêu thụ, không phải công suất phát sóng. Nó cũng không áp cho V3. <!--F: E7-011 -->
:::

::: cau
**Mỗi vòng bay, vệ tinh ở trong bóng tối bao lâu? Hãy tự suy ra.**

**Nghĩ từ gốc.** Coi bóng Trái Đất là một hình trụ bán kính R kéo dài về phía ngược Mặt Trời. Góc β là góc giữa mặt phẳng quỹ đạo và hướng tới Mặt Trời. Khi β = 0, quỹ đạo đi xuyên đúng giữa bóng, đoạn tối dài nhất, và phần tối của vòng bằng arcsin(R/(R+h))/π. β càng lớn, vệ tinh càng né mép bóng; đủ lớn thì cả vòng đều sáng. <!--F: E7-017 -->

![Quỹ đạo, bóng Trái Đất và đoạn tối trên một vòng](../hinh/h15-bong-toi.svg)

**Nguồn công thức.** NASA cho góc bắt đầu vào bóng và tổng góc bị che [S33, tr. 137, 138]; đồ thị NASA cho thấy phần tối giảm rồi về không khi β lớn [S33, tr. 139]. <!--F: E7-014, E7-015, E7-016 -->

**Số tự tính ở 485 km, β = 0:** khoảng 35,8 phút tối, 58,5 phút sáng mỗi vòng; phần tối khoảng 37,96%. Ở 408 km công thức cho 0,389, khớp đồ thị NASA. <!--F: E7-017, E7-018, E7-019, E7-025 -->

![Phần thời gian trong bóng tối theo góc beta ở 485 km, tính theo công thức NASA](../hinh/h16-beta.svg)
:::

::: cau
**Vậy ắc quy phải làm việc nặng cỡ nào?**

**Nghĩ từ gốc.** Mỗi lần qua bóng là một lần xả, ra nắng lại sạc. Quỹ đạo thấp có chu kỳ ngắn nên số lần sạc xả rất nhiều. Trong bóng tối, ắc quy phải cấp toàn bộ điện cho tải.

**Số tự tính.** Ở 485 km, một ngày có khoảng 15,27 vòng; nếu vòng nào cũng qua bóng thì trong 5 năm có **tối đa khoảng 27.886** lần xả rồi sạc. Mỗi 1 kW tải chạy suốt đoạn tối 35,8 phút cần khoảng 0,597 kWh từ ắc quy, chưa kể tổn hao. <!--F: E7-018, E7-020, E7-021, E7-023 -->

**Thử một giả sử để thấy sự đánh đổi.** Nếu chỉ cho ắc quy xả 20% dung lượng mỗi vòng để pin bền hơn, thì mỗi 1 kW tải cần dung lượng khoảng 2,99 kWh. Con số 20% là **giả định dạy học**, không phải thông số Starlink. Xả nông thì pin to, nặng, tốn tiền phóng. <!--F: E8-022 -->

![Sơ đồ nguyên lý: mức điện trong ắc quy tụt khi vào bóng tối và hồi lại khi ra nắng](../hinh/h17-ac-quy.svg)
:::

::: cau
**Sạc xả hàng chục nghìn lần thì pin có "già" đi không?**

**Nghĩ từ gốc.** Phản ứng hóa học trong pin không đảo ngược hoàn hảo. Mỗi chu kỳ mất một ít khả năng tích điện. Pin mặt trời ngoài không gian cũng bị bức xạ làm yếu dần. Vậy điện dư lúc mới phóng phải đủ để cuối đời vẫn dùng được.

**Nguồn chung, không nói riêng Starlink.** NASA: sạc xả lặp lại làm pin lithium-ion lão hóa; mức lão hóa phụ thuộc nhiệt độ, tốc độ sạc xả, độ xả sâu, điều kiện bảo quản [S32, tr. 15]. Pin mặt trời không phát trong bóng tối và suy giảm theo thời gian do lão hóa và bức xạ [S32, tr. 6]. <!--F: E7-026, E7-027 -->

**Chưa biết.** Nguồn không cho biết ắc quy Starlink thuộc loại hóa học nào, dung lượng bao nhiêu, xả sâu tới đâu. Cũng **không nguồn nào nói pin quyết định tuổi thọ** Starlink.
:::

::: cau
**Điện có ảnh hưởng tới việc bạn được nối với vệ tinh nào không?**

**Nghĩ từ gốc.** Vệ tinh đang tối chỉ còn điện trong ắc quy. Nếu mạng biết điều đó, nó có thể ưu tiên vệ tinh đang được chiếu sáng, hoặc giao cho vệ tinh tối những người dùng "dễ phục vụ" hơn, ở gần hơn.

**Số đo (bản arXiv, bốn thiết bị ở Mỹ và châu Âu).** Khi cùng một khe có cả vệ tinh sáng và tối, bộ lập lịch toàn cầu chọn vệ tinh **được chiếu sáng trong 72,3%** số lần [S31, tr. 5]. Vệ tinh tối được chọn có góc ngẩng cao hơn 25° so với vệ tinh sáng tương ứng; tác giả giải thích là để tiết kiệm điện vì pin có hạn [S31, tr. 5]. <!--F: E7-028, E7-029, E7-063 -->

**Chưa biết.** SpaceX không xác nhận. Đây là **suy luận từ quan sát**.
:::

::: cau
**Đẩy bằng điện là gì? Vì sao động cơ cũng là chuyện năng lượng?**

**Nghĩ từ gốc.** Động cơ đẩy bằng cách phóng khối lượng ra phía sau. Động cơ ion dùng **điện** để tăng tốc khí đã ion hóa tới vận tốc rất cao, nên tốn ít nhiên liệu cho cùng một lượng đổi vận tốc, đổi lại lực đẩy rất nhỏ và cần điện. Lực nhỏ nên nâng quỹ đạo phải đốt lâu. (**Kiến thức nền, chưa có nguồn riêng** cho phần nguyên lý.)

**Starlink.** Động cơ Hall dùng argon của V2 Mini cho lực đẩy 170 mN; so với động cơ trên thế hệ đầu, lực đẩy gấp 2,4 lần và xung riêng gấp 1,5 lần [S39, tr. 27]. Động cơ dùng để nâng quỹ đạo, cơ động và hạ quỹ đạo [S16, truy cập 26/11/2026]. <!--F: E7-003, E5-005, E5-006 -->

**Chưa biết.** Công suất điện của động cơ không có trong tài liệu SpaceX mà nhóm đã đọc. Trên mạng có con số, nhưng nhóm không dùng vì chưa thấy nguồn chính thức.
:::

::: cau
**Thế hệ mới giải bài toán điện thế nào? Và vệ tinh nặng bao nhiêu?**

**Starlink.** SpaceX nói tấm pin mới của V3 sẽ phát khoảng **gấp đôi** pin của V2, mỗi dàn ghép bốn đoạn dài 19 m, tối ưu để giảm lực cản ở quỹ đạo thấp [S26, truy cập 26/11/2026]. Đây là **thiết kế**. V2 Mini bản tối ưu (2024) được nâng cấp hệ nguồn [S39, tr. 26], nặng khoảng 575 kg khi phóng, nhẹ hơn gần 22% so với bản đầu [S39, tr. 27]. <!--F: E5-099, E7-002, E7-001 -->

**Bẫy.** Đừng lấy 28 kW nhân đôi rồi nói V3 phát bấy nhiêu. 28 kW là ước tính của bên khác. <!--F: E7-011 -->
:::

## Câu tổng hợp về năng lượng

::: cau
**Cô hỏi: "Năng lượng của vệ tinh Starlink thế nào?" Trả lời trong một phút.**

"Vệ tinh dùng hai tấm pin mặt trời và ắc quy, SpaceX công bố vậy nhưng chưa công bố công suất. Một nhóm của Google ước tính V2 Mini khoảng 28 kW dựa trên diện tích pin khoảng 105 m², đó là ước tính. Theo hình học, ở 485 km mỗi vòng tối nhiều nhất khoảng 35,8 phút, nên ắc quy phải sạc xả rất nhiều lần. Có một phép đo cho thấy mạng ưu tiên vệ tinh đang được chiếu sáng. Dung lượng ắc quy và điện tiêu thụ từng phần em chưa thấy số liệu." <!--F: E7-011, E7-018, E7-028, E7-010 -->
:::
