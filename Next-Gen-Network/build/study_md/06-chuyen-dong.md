# 6. Vấn đề khi vệ tinh chuyển động: Doppler và chuyển vệ tinh

::: cau
**Còi xe cứu thương nghe đổi giọng khi chạy qua. Chuyện đó liên quan gì tới Starlink?**

**Nghĩ từ gốc.** Nguồn phát lại gần thì các đỉnh sóng đến dồn dập hơn, tần số thu được cao hơn; đi xa thì ngược lại. Độ lệch tỉ lệ với **thành phần vận tốc dọc đường nối** hai bên, không phải toàn bộ vận tốc. Vì vậy khi vệ tinh ở ngay trên đầu, độ lệch gần bằng không và đang đổi dấu.

**Công thức.** Với vệ tinh không địa tĩnh, nghiên cứu của 3GPP cho dạng đóng **f_d = (f0/c)·ω·R·cos e**, trong đó ω là vận tốc góc của vệ tinh, e là góc ngẩng [S35, tr. 41, 42]. Vì v = ω·(R+h) nên viết cách khác là f_d = (f0/c)·v·R/(R+h)·cos e. <!--F: E7-033, E8-032 -->

![Doppler trong một lượt vệ tinh bay qua đỉnh đầu, nhóm tính ở 12 GHz và 550 km](../hinh/h11-doppler.svg)

**Số tự tính** (12 GHz, quỹ đạo tròn 550 km, góc ngẩng 25°, bỏ qua Trái Đất tự quay): độ lệch lớn nhất khoảng 253 kHz; cận trên hình học ở 0° khoảng 280 kHz. <!--F: E2-029, E2-030 -->

**Đối chiếu độc lập.** Bảng của 3GPP cho vệ tinh 600 km nêu Doppler tối đa 0,0024% tần số mang [S35, tr. 42]; số 280 kHz của nhóm bằng khoảng 0,0023% của 12 GHz (tự tính). Hai độ cao khác nhau chút ít nên khớp tới mức này là hợp lý. <!--F: E8-033, E8-034, E2-029, E2-030, E2-029, E2-030 -->
:::

::: cau
**Lệch vài trăm kHz so với 12 GHz thì nhỏ xíu. Sao vẫn là vấn đề?** <!--F: E2-029 -->

**Nghĩ từ gốc.** Tính theo tỉ lệ thì nhỏ, khoảng 21 phần triệu (tự tính). Nhưng bên trong, đường truyền chia thành nhiều **sóng mang con** rất sát nhau. Điều quan trọng là độ lệch so với **khoảng cách giữa các sóng mang con**, không phải so với tần số mang. <!--F: E8-027, E2-029 -->

**Starlink.** Theo S02, đường xuống Ku dùng OFDM: mỗi kênh có 1.024 sóng mang con cách nhau 234,375 kHz [S02, tr. 11]. Độ lệch 253 kHz bằng khoảng 1,08 lần khoảng cách này (tự tính). <!--F: E2-011, E2-023, E2-029, E2-030 -->

**Hơn nữa.** S02 cho rằng ở băng Ku, Doppler từ quỹ đạo thấp lớn đến mức với kênh rộng phải tính cả **co giãn thời gian** của tín hiệu, không chỉ dịch tần [S02, tr. 3]. <!--F: E2-022 -->

**Chưa biết.** Bài S02 không mô tả hay đo cách thiết bị Starlink bù Doppler [S02, tr. 13]. <!--F: E2-013 -->
:::

::: cau
**OFDM là gì, nghĩ theo cách đơn giản nhất?**

**Nghĩ từ gốc.** Thay vì một "ống" thật to, dùng hàng nghìn "ống" nhỏ song song, mỗi ống gửi chậm. Gửi chậm thì tín hiệu dội về trễ ít gây lẫn giữa hai ký hiệu. Giữa các ký hiệu chèn thêm một đoạn lặp gọi là **tiền tố vòng** để hứng phần dội. (**Kiến thức nền, chưa có nguồn riêng.**)

**Starlink (suy ra từ tín hiệu thu được, không phải SpaceX công bố).** Đường xuống chia 8 kênh rộng 240 MHz, giữa các kênh có dải bảo vệ 10 MHz [S02, tr. 11]; ký hiệu dài 4,4 µs với tiền tố vòng 32 mẫu [S02, tr. 11, 13]; chu kỳ khung 1/750 s [S02, tr. 12]. Đặc tả được kiểm trên vệ tinh bản 0.9, 1.0, 1.5; bản 2.0 trở đi chỉ là dự đoán [S02, tr. 1]. <!--F: E2-009, E2-013, E2-014, E2-001, E2-006 -->
:::

::: cau
**Vệ tinh đang phục vụ sắp lặn. Phải làm gì, và rủi ro ở đâu?**

**Nghĩ từ gốc.** Phải chuyển sang vệ tinh khác trước khi mất liên kết. Lúc chuyển, đường đi đổi dài ngắn, tần số lệch đổi dấu, và có thể phải đồng bộ lại. Rủi ro là gói tin trễ đột ngột hoặc mất. Chuyển quá sớm thì mất thời gian phục vụ, quá muộn thì đứt.

![Trục thời gian 15 giây và các góc nhìn của những bài đo](../hinh/h12-15-giay.svg)
:::

::: cau
**Có đúng là cứ 15 giây thiết bị lại đổi vệ tinh không? (câu bẫy hay nhất)** <!--F: E7-050 -->

**Nghĩ từ gốc.** "Cứ 15 giây có gì đó thay đổi" khác "cứ 15 giây đổi sang vệ tinh khác". Lập lịch lại theo chu kỳ có thể chọn **vẫn vệ tinh cũ**. Muốn khẳng định đổi vệ tinh, phải **nhận ra được vệ tinh nào** đang phục vụ ở từng chu kỳ. <!--F: E7-050 -->

**Bốn góc nhìn trong nguồn.**

1. S09 (bản tiền in) dẫn bài trước: chuyển đều mỗi 15 giây ở giây 12, 27, 42, 57 [S09, tr. 2]; nhưng chính S09 sau đó dẫn Liu: không phải lần nào cũng đổi vệ tinh [S09, tr. 16].
2. S08 (bản tiền in, một địa điểm) thấy hai vùng trễ tăng vọt dài khoảng 140 ms và 75 ms ở hai đầu mỗi chu kỳ [S08, tr. 1, 8], nhưng phương pháp không dùng định danh vệ tinh [S08, tr. 6].
3. S04 che thiết bị để chỉ còn một vệ tinh phục vụ được trong một cửa sổ; RTT vẫn đổi giữa các chu kỳ, nên bác giả thuyết RTT đổi **do** chuyển vệ tinh [S04, tr. 7]. Bài đồng thời gợi ý Starlink gán vệ tinh hoặc tần số mới mỗi 15 giây [S04, tr. 7].
4. S31 (bản arXiv) có cách nhận ra vệ tinh phục vụ, và kết luận bộ điều khiển toàn cầu **gán** vệ tinh mỗi 15 giây [S31, tr. 1]. "Gán lại" vẫn không có nghĩa lần nào cũng ra vệ tinh khác. <!--F: E2-051, E2-061, E2-035, E2-036, E2-033, E3-021, E7-049 -->

**Câu trả lời an toàn.** "Có nhịp 15 giây rõ ràng trong phép đo. Có bài suy ra mạng gán vệ tinh theo nhịp đó. Em chưa thể nói lần nào cũng đổi vệ tinh." <!--F: E7-050 -->
:::

::: cau
**Ngoài lịch định kỳ, còn khi nào phải đổi?**

**Nghĩ từ gốc.** Khi đường nhìn thẳng bị chắn (cây, cầu, biển báo) hoặc tín hiệu xấu đi, chờ tới nhịp kế tiếp có thể quá lâu.

**Số đo.** S09 cho biết khi liên kết suy giảm, thiết bị có thể nhiều lần thử chuyển chùm tia sang vệ tinh khác [S09, tr. 1]. Một cây cầu làm mất kết nối khoảng 1 giây [S09, tr. 6, 12]. Nhưng một biển báo lớn làm tải xuống giảm mạnh khoảng 3 giây mà thiết bị vẫn giữ chùm [S09, tr. 12]. <!--F: E2-050, E2-052, E2-055 -->
:::
