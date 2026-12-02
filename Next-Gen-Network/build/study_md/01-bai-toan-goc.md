# 1. Bài toán gốc: đưa Internet đến nơi không có cáp

::: cau
**Internet đến nhà bạn bằng cái gì? Bỏ hết tên công nghệ, còn lại gì?**

**Nghĩ từ gốc.** Thông tin phải đi qua một môi trường vật lý. Chỉ có hai kiểu: dẫn theo dây (cáp đồng, cáp quang) hoặc truyền qua không gian (sóng vô tuyến, ánh sáng). Nơi nào kéo dây quá đắt hoặc không kéo được (đảo, núi, biển, máy bay), chỉ còn cách truyền qua không gian.
:::

::: cau
**Vậy cứ dựng một cột phát sóng thật cao là xong chứ?**

**Nghĩ từ gốc.** Sóng ở tần số cao đi gần như theo đường thẳng, còn Trái Đất thì cong. Từ cột cao h, đường nhìn thẳng chỉ chạm mặt đất ở khoảng cách d ≈ √(2·R·h), với R là bán kính Trái Đất. Cột cao hơn thì nhìn xa hơn, nhưng chỉ tăng theo căn bậc hai: muốn xa gấp đôi phải cao gấp bốn.

**Số tự tính.** Cột cao 50 m có đường chân trời cách khoảng 25,3 km (R = 6.378,137 km). <!--F: E8-013, E7-032 -->

![Cột trên mặt đất bị Trái Đất cong che, vệ tinh ở cao nhìn được xa hơn nhiều](../hinh/h02-chan-troi.svg)
:::

::: cau
**Muốn một trạm phát "nhìn" được cả một vùng rộng thì đặt nó ở đâu?**

**Nghĩ từ gốc.** Đưa trạm càng cao thì càng ít bị đường cong Trái Đất che. Đẩy ý này đến cùng, ta đặt trạm ra ngoài khí quyển: đó là vệ tinh. Với một vệ tinh cao 550 km, người ở cách điểm ngay dưới nó tới khoảng 2.559 km theo mặt đất vẫn còn thấy nó ở sát chân trời (tự tính). <!--F: E8-014 -->

**Chỗ phải cẩn thận.** Thấy ở sát chân trời chưa phải là dùng được: nhà cửa, cây, núi và khí quyển dày chắn mất. Vì vậy người ta đòi vệ tinh phải cao hơn chân trời một góc gọi là **góc ngẩng tối thiểu**. Mục 3 dùng góc này để tính vùng phủ.
:::

::: cau
**Starlink giải bài toán cho ai? Vì sao không thay luôn mạng cáp?**

**Nghĩ từ gốc.** Mạng mặt đất rẻ trên mỗi người dùng khi người ở đông. Ở nơi thưa dân, chi phí kéo cáp chia cho quá ít người. Một vệ tinh bay qua nhiều vùng, nên nơi thưa và xa là chỗ nó có lợi thế.

**Starlink làm gì.** Trong hồ sơ nộp Ủy ban Chứng khoán Mỹ, SpaceX viết hãng cung cấp dịch vụ cho khách từ 2020 và ưu tiên cộng đồng nông thôn, hẻo lánh chưa được phục vụ tốt [S28, truy cập 26/11/2026]. <!--F: E7-055 -->

**Chưa biết.** Đây là công ty tự mô tả. Bộ nguồn của nhóm chưa có phân tích chi phí độc lập so với cáp.
:::

## Tự kiểm tra mục 1

::: cau
**Vì sao nói "giải pháp Starlink" là một hệ thống chứ không chỉ là vệ tinh?**

Vệ tinh chỉ là trạm trung gian. Muốn ra Internet còn cần thiết bị ở nhà người dùng, trạm cổng nối vào mạng mặt đất, điểm hiện diện (PoP) nối ra Internet, và có thể thêm liên kết giữa các vệ tinh. Thiếu một mắt xích thì gói tin không tới đích.
:::
