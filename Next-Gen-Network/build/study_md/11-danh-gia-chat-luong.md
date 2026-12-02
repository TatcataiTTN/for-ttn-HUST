# 11. Đánh giá chất lượng, hạn chế và vấn đề tồn tại

::: cau
**"Mạng tốt" nghĩa là gì? Có một con số nào nói hết được không?**

**Nghĩ từ gốc.** Người dùng cảm nhận nhiều thứ khác nhau: **độ trễ** (gọi video, chơi game), **thông lượng** (tải phim), **độ dao động** của trễ, **mất gói**, và **độ sẵn sàng** (có bị đứt không). Một con số không thay được các thứ còn lại. Mỗi số còn phải kèm: đo ở đâu, khi nào, bằng công cụ gì, tới máy chủ nào.
:::

::: cau
**Vì sao người ta hay dùng "trung vị" và "phân vị 99" thay vì trung bình?** <!--F: E2-041 -->

**Nghĩ từ gốc.** Trung bình bị kéo lệch bởi vài giá trị rất lớn. Trung vị cho biết trải nghiệm điển hình. Phân vị 99 cho biết những lúc tệ nhất mà người dùng thỉnh thoảng gặp, ví dụ lúc gọi video bị giật. RTT cực tiểu (minRTT) thì gần với phần trễ không thể tránh của đường đi. <!--F: E2-041 -->
:::

::: cau
**Các nhóm đo được gì? (đọc theo từng điều kiện)**

| Ai đo | Ở đâu, khi nào | Độ trễ | Thông lượng, Mbit/s (xuống; lên) |
|:----|:------|:------|:-------|
| ĐH Kỹ thuật Munich, Edinburgh [S04, tr. 3] | M-Lab, 34 nước, từ 6/2021 | trung vị minRTT khoảng 40 đến 50 ms | phân vị 75: khoảng 50 đến 100; 4 đến 12 |
| UCLouvain, bản preprint [S10, tr. 2, 5] | một điểm ở Bỉ, từ 12/2021 | trung vị RTT không tải 46 đến 52 ms | trung vị Ookla 178; 17 |
| Kassem và cộng sự [S11, tr. 5] | London, Seattle, 6 tháng từ 12/2021 | không đo RTT trong phép này | London 123,2; 11,3. Seattle 90,3; 6,6 |
| Osnabrück, Twente, bản tiền in [S07, tr. 5, 6] | Đức, Hà Lan, 2023 đến đầu 2024 | RTT trung bình 61,52 và 63,53 ms | UDP, trung vị theo giờ, gộp hai nơi: xuống khoảng 180 đến 250 | <!--F: E3-005, E3-058, E3-069, E3-047, E4-067, E4-072, E3-059, E4-071, E3-007 -->

**Nghĩ từ gốc.** Đừng cộng hay xếp hạng các dòng này: khác năm, khác nơi, khác công cụ.

**Số SpaceX tự công bố** (lấy từ router khách hàng, không phải đo độc lập): tại Mỹ, trung vị trễ giờ cao điểm giảm từ 48,5 ms xuống 33 ms (tài liệu 3/2024) [S22, tr. 1], là 25,7 ms vào 6/2025 [S25, truy cập 26/11/2026]. <!--F: E5-073, E5-094 -->
:::

::: cau
**Vì sao đang tải file nặng thì gọi video lại giật, dù tốc độ cao?**

**Nghĩ từ gốc.** Khi gửi nhanh hơn đường truyền chịu được, gói tin xếp hàng trong bộ đệm. Hàng càng dài, gói đến sau chờ càng lâu. Bộ đệm quá to thì không mất gói nhưng trễ phình lên: gọi là **bufferbloat**.

**Số đo.** S04 thấy khi tải xuống, RTT tăng khoảng 2 đến 4 lần, tới gần 400 đến 500 ms [S04, tr. 4]; bài xem đó là dấu hiệu bufferbloat, nguyên nhân cụ thể chỉ nêu như khả năng. S10 thấy trung vị RTT 95 ms khi tải xuống, 104 ms khi tải lên [S10, tr. 3]. <!--F: E3-010, E3-063 -->

![Sơ đồ nguyên lý: hàng đợi dài làm gói tin mới phải chờ lâu](../hinh/h19-hang-doi.svg)
:::

::: cau
**So với vệ tinh địa tĩnh, đo thật thì hơn bao nhiêu?**

**Nghĩ từ gốc.** Muốn so công bằng phải cùng nơi, cùng thời gian, gói tương đương.

**Số đo.** S10 đo cùng khuôn viên ở Bỉ: trung vị tải xuống 178 so với 82 Mbit/s, tải lên 17 so với 4,5; thời gian tải trang 2,12 s so với 10,91 s [S10, tr. 5, 6]. Nhưng chỉ là **một gói địa tĩnh** (trần 100 xuống, 10 lên), speed test 2 tuần so với 4 tháng [S10, tr. 2]. Bài **không đo RTT** đường địa tĩnh. <!--F: E3-069, E3-070, E3-058 -->
:::

::: cau
**Mưa làm giảm bao nhiêu phần trăm?**

**Nghĩ từ gốc.** Mức giảm phụ thuộc cường độ mưa, tần số, góc đường truyền và cách đo. Không thể có một phần trăm chung. Tương quan cũng chưa phải nhân quả: lúc mưa còn có mây dày và người ở nhà dùng mạng khác đi.

**Số đo.** Vancouver 2022: thông lượng giảm trung bình 27% khi có mưa, tuyết; tương quan lớn nhất chỉ 0,34 về trị số [S06, tr. 7]. Đức, Hà Lan: trung vị tải xuống 181,52 Mbit/s khi mưa, 218,12 khi không mưa [S07, tr. 8], hệ số tương quan khoảng -0,165 và -0,192 [S07, tr. 6]. London: thời gian tải trang (không phải RTT) 931,5 ms khi mưa vừa, 470,5 ms khi quang [S11, tr. 4]. <!--F: E4-042, E4-077, E4-073, E3-053, E4-045 -->

**Chưa biết.** Cả ba phép đo ở vùng ôn đới. Chưa có số đo mưa nhiệt đới như ở Việt Nam. Mô hình ITU ở mục 4 cho thấy mưa to ảnh hưởng mạnh hơn nhiều, nhưng đó chưa phải số đo trên Starlink.
:::

::: cau
**Đang chạy xe thì sao? "Mất kết nối" do đâu?**

**Nghĩ từ gốc.** Chạy xe thêm vật cản đổi liên tục. Ăng-ten còn phải bù chuyển động của xe, tuy nhỏ so với tốc độ vệ tinh.

**Số đo.** Thử 30 phút ở 40 đến 70 km/h (2022, khi chưa hỗ trợ chính thức): trung vị cách 16,5 giây lại mất kết nối, kéo dài 5 giây [S06, tr. 3, 10]. Ở S09, "tìm vệ tinh" chiếm 45,175% tổng thời gian mất kết nối của thiết bị di động và 22,655% của thiết bị đứng yên bị cây che [S09, tr. 6, 11, 18]; hai thiết bị khác mẫu, khác môi trường nên **không kết luận** được di chuyển tốt hay xấu hơn. <!--F: E4-020, E4-052, E2-052, E2-069, E2-064 -->
:::

::: cau
**Giới hạn lớn nhất của cả giải pháp là gì? Hãy tự suy ra.**

**Nghĩ từ gốc.** (a) **Dung lượng** chia sẻ trong mỗi vùng, đông người thì phần mỗi người ít đi. (b) **Đường nhìn thẳng**: che là đứt. (c) **Thời tiết** ở tần số cao. (d) **Phải thay vệ tinh liên tục** vì tuổi thọ vài năm, kéo theo chi phí và rác. (e) **Phụ thuộc trạm cổng, PoP và pháp lý** từng nước.

**Chưa biết.** Bộ nguồn chưa có phần an ninh mạng, gây nhiễu, giá cước, và tình hình tại Việt Nam. Nếu cô hỏi, nói thẳng là nhóm chưa tìm hiểu phần đó.
:::
