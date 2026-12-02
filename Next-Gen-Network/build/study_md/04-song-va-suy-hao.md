# 4. Truyền tin qua không gian: tần số, dải rộng và mất mát

::: cau
**Làm sao nhét được dữ liệu vào một sóng?**

**Nghĩ từ gốc.** Một sóng đều đều không mang tin gì. Muốn mang tin, ta phải **thay đổi** nó theo dữ liệu: đổi biên độ, đổi pha, hoặc cả hai. Càng nhiều trạng thái phân biệt được, mỗi lần gửi càng chở nhiều bit, nhưng các trạng thái càng sát nhau nên cần tín hiệu càng sạch. (**Kiến thức nền, chưa có nguồn** trong bộ này.)

**Starlink.** Theo phân tích tín hiệu của nhóm Đại học Texas tại Austin, đường xuống băng Ku dùng 4QAM và 16QAM; bài không khẳng định chỉ có hai kiểu này [S02, tr. 8]. QAM là điều chế đổi cả biên độ lẫn pha. <!--F: E2-020 -->
:::

::: cau
**Muốn tải nhanh hơn thì cần gì? Vì sao Starlink dùng tần số cao?**

**Nghĩ từ gốc.** Tốc độ tăng khi dải tần rộng hơn hoặc tín hiệu sạch hơn (**kiến thức nền, chưa có nguồn**). Dải tần thấp đã chật vì nhiều dịch vụ dùng; ở tần số cao còn những khoảng rộng hơn. Cái giá là sóng tần số cao bị mưa làm yếu mạnh hơn (xem câu về mưa ở cuối mục này).

**Starlink.** Giấy phép Gen2 xếp các băng Ku, Ka, V, E, W chung một nhãn "liên kết dịch vụ và trạm cổng" [S12, tr. 3, 4]. Cấp phép chưa có nghĩa đang dùng. <!--F: E1-017, E1-088 -->

| Dải (GHz) | Thường dùng cho | Nguồn |
|:---------|:------------|:------|
| Ku xuống 10,7-12,7 | Thiết bị người dùng | [S12, tr. 4] [S07, tr. 2] |
| Ku lên 14,0-14,5 | Thiết bị người dùng | [S12, tr. 5] [S07, tr. 2] |
| Ka xuống 17,8-18,6; lên 27,5-29,1 và 29,5-30 | Trạm cổng | [S12, tr. 5] [S07, tr. 2] |
| E xuống 71-76; lên 81-86 | Trạm cổng | [S12, tr. 5] [S14, tr. 1] | <!--F: E1-090, E4-062, E1-094, E5-042, E4-061, E1-091 -->

**Bẫy.** Giấy phép FCC **không** chia "Ku cho người dùng, Ka cho trạm cổng". Cách chia này lấy từ bài nghiên cứu và hồ sơ Starlink nộp tại Anh. FCC còn cho phép liên kết người dùng ở một phần băng Ka có điều kiện [S12, tr. 7]. <!--F: E1-102 -->
:::

::: cau
**Đi xa thì sóng yếu đi. Yếu đi theo quy luật nào?**

**Nghĩ từ gốc.** Năng lượng phát ra trải trên mặt cầu ngày càng lớn, diện tích mặt cầu tăng theo d². Ăng-ten thu lại có kích thước hữu dụng tỉ lệ với bình phương bước sóng. Gộp lại được công thức suy hao tự do của ITU: **Lbf = 20·log10(4πd/λ) dB** [S36, tr. 5]. Cự ly gấp đôi thì suy hao thêm khoảng 6,02 dB. <!--F: E7-040, E8-023 -->

**Số tự tính** ở 12 GHz, vệ tinh ngay trên đầu: khoảng 168,8 dB tới độ cao 550 km, và 205,1 dB tới địa tĩnh 35.786 km, chênh khoảng 36,3 dB. <!--F: E7-043, E7-044, E7-045, E7-032 -->

![Suy hao tự do ở 12 GHz theo cự ly, tính theo công thức ITU-R P.525](../hinh/h07-suy-hao.svg)
:::

::: cau
**Một "ngân sách đường truyền" nghĩa là gì?**

**Nghĩ từ gốc.** Như sổ thu chi tính bằng dB: bắt đầu từ công suất phát, cộng độ lợi ăng-ten phát, trừ suy hao tự do, trừ suy hao khí quyển và mưa, cộng độ lợi ăng-ten thu. Phần còn lại phải đủ lớn hơn nhiễu thì mới giải mã được. Mất ở một khoản thì phải bù ở khoản khác: tăng công suất, dùng ăng-ten lợi hơn, hoặc gửi chậm lại với kiểu điều chế chắc hơn. (**Kiến thức nền;** tham số ngân sách cho mạng phi mặt đất có trong báo cáo kỹ thuật S34 của 3GPP, chưa trích vào đây.)

**Chưa biết.** Phiếu thông số thiết bị người dùng không nêu độ lợi, công suất phát [S16, truy cập 26/11/2026]. Vì thế **không dựng được ngân sách đường truyền thật của Starlink** từ bộ nguồn này. <!--F: E5-001 -->
:::

::: cau
**Trời mưa thì chuyện gì xảy ra với sóng?**

**Nghĩ từ gốc.** Hạt nước hấp thụ và tán xạ sóng. Mưa càng to, nước trên đường đi càng nhiều. Bước sóng càng ngắn, tức tần số càng cao, hạt mưa càng "đáng kể" so với bước sóng.

**Mô hình của ITU.** Suy hao trên mỗi km: **γ = k·R^α** (dB/km), R là cường độ mưa tính bằng mm/h [S37, tr. 1]; k, α phụ thuộc tần số và phân cực [S37, tr. 6]. <!--F: E7-041, E7-042 -->

**Số tự tính** với phân cực ngang: ở 12 GHz, mưa 5 mm/h làm mất khoảng 0,160 dB/km, mưa 50 mm/h khoảng 2,44 dB/km; ở 20 GHz, mưa 50 mm/h khoảng 5,72 dB/km. Muốn ra tổng suy hao còn phải nhân với đoạn đường thật đi trong mưa. <!--F: E7-046, E7-047, E7-048 -->

![Suy hao riêng do mưa theo cường độ mưa ở 12 và 20 GHz, mô hình ITU-R P.838](../hinh/h08-mua.svg)

**Bẫy.** Đây là mô hình vật lý chung, **không phải số đo trên Starlink**. Số đo thật trên Starlink nằm ở mục 11, và chỉ ở vùng ôn đới.
:::
