# 15. Phụ lục: thuật ngữ, công thức, bẫy

## Thuật ngữ

| Thuật ngữ | Nghĩa ngắn |
|:--------|:------------------|
| LEO, GEO | Quỹ đạo thấp; quỹ đạo địa tĩnh |
| Lớp quỹ đạo (shell) | Nhóm vệ tinh cùng độ cao và độ nghiêng |
| Góc ngẩng | Góc từ chân trời lên tới vệ tinh |
| Góc beta | Góc giữa mặt phẳng quỹ đạo và hướng tới Mặt Trời |
| ISL | Liên kết giữa các vệ tinh |
| Trạm cổng (gateway) | Trạm mặt đất nối vệ tinh vào mạng mặt đất |
| PoP | Điểm hiện diện, cửa ra Internet |
| CGNAT | Dịch địa chỉ ở cấp nhà mạng |
| OFDM, QAM | Chia nhiều sóng mang con; điều chế biên độ và pha |
| RTT, minRTT | Độ trễ khứ hồi; giá trị nhỏ nhất đo được |
| Bufferbloat | Trễ phình lên do hàng đợi quá dài |
| NTN | Mạng phi mặt đất theo cách gọi của 3GPP |
| Tải trọng trong suốt, tái sinh | Chỉ chuyển tiếp; có giải mã và định tuyến |

## Công thức phải tự viết lại được

| Việc cần tính | Công thức | Học ở |
|:-----------|:---------------------|:--|
| Vận tốc quỹ đạo tròn | v = √(μ/r) | mục 2 |
| Chu kỳ | T = 2π·√(r³/μ) | mục 2 |
| Góc ở tâm của vùng phủ | λ = arccos(R·cos e/(R+h)) − e | mục 2 |
| Thời gian trong tầm | t = (λ/π)·T | mục 2 |
| Cận dưới số vệ tinh | N ≥ 2/(1 − cos λ) | mục 3 |
| Cận dưới độ trễ khứ hồi | 4h/c | mục 2 |
| Doppler do vệ tinh | f_d = (f0/c)·v·R/(R+h)·cos e | mục 6 |
| Phần tối khi β = 0 | arcsin(R/(R+h))/π | mục 8 | <!--F: E7-017 -->

## Mười bẫy hay gặp

1. Trộn "được cấp phép", "mục tiêu", "đang bay".
2. Nói FCC quy định Ku cho người dùng, Ka cho trạm cổng.
3. Nói "200 Gbit/s mỗi laser", hoặc coi 5 laser của Handley là số thật.
4. Khẳng định cứ 15 giây thiết bị đổi vệ tinh.
5. Coi cận dưới độ trễ tự tính là số đo.
6. Gộp ba phát biểu tuổi thọ thành một.
7. Nói 28 kW là số của SpaceX, hoặc nhân đôi cho V3.
8. Lấy công suất thiết bị mặt đất làm công suất vệ tinh.
9. Đưa một phần trăm chung cho ảnh hưởng của mưa.
10. Nói Starlink dùng chuẩn 5G NTN khi nguồn không nói vậy. <!--F: E1-067, E7-011, E5-002, E7-050 -->

## Chỗ nhóm chưa có số liệu hoặc nguồn

Công suất tiêu thụ và dung lượng ắc quy của vệ tinh; đa truy nhập đường lên; độ lợi, công suất phát của thiết bị người dùng (nên chưa dựng được ngân sách đường truyền thật); nguyên lý mảng pha và OFDM từ giáo trình; đo mưa nhiệt đới; an ninh, gây nhiễu, giá cước, tình hình tại Việt Nam; tổng số trạm cổng và PoP toàn cầu; văn bản FCC ngày 1/10/2026 mà cổng ICFS ghi "Dismissed in Part". <!--F: E1-128 -->