# -*- coding: utf-8 -*-
"""Câu hỏi đào sâu: nối kiến thức trong slide của cô Linh với từng bộ phận của hệ thống Starlink
(vệ tinh, trạm cổng, thiết bị người dùng, mạng mặt đất và PoP, điều khiển toàn hệ thống).

Mỗi câu D(...) gồm: bộ phận, câu hỏi, đáp án (có trích dẫn [Sxx, tr. n]), các mã dòng sổ cái chứng cứ (fid),
các slide của cô liên quan, và chk (biểu thức sympy) nếu đáp án có số tự tính.
lecture_pages.py kiểm: mọi fid có trong sổ cái; mọi mã nguồn [Sxx] trong đáp án đều thuộc các fid đã khai;
chk đúng. Câu nào là suy luận của nhóm thì đáp án ghi rõ "suy luận của nhóm".

QX: câu trắc nghiệm liên hệ đề tài, nối thêm vào bộ ôn tập của từng bài (cùng khuôn (loại, câu, đúng, [3 sai], giải thích))."""

PARTS = {
    "ve-tinh": "Vệ tinh và liên kết giữa vệ tinh",
    "tram-cong": "Trạm cổng (gateway)",
    "dau-cuoi": "Thiết bị người dùng (dish, router)",
    "mat-dat": "Mạng mặt đất, PoP và Internet",
    "he-thong": "Điều khiển và vận hành toàn hệ thống",
}

def D(part, q, a, src=(), slides=(), chk=None):
    assert part in PARTS, part
    return dict(part=part, q=q.strip(), a=a.strip(), src=tuple(src), slides=tuple(slides), chk=chk)

DEEP = {}
QX = {}

# ------------------------------------------------------------------ L01 · Cơ bản về mạng
DEEP["L01"] = [
D("he-thong", r"""Kể tên các chặng một gói tin đi từ máy tính trong nhà người dùng Starlink tới một máy chủ trên Internet, và đặt mỗi chặng vào một tầng của mô hình TCP/IP (slide 8–11).""",
  r"""Theo S05, đường truy nhập gồm: thiết bị người dùng, router Wi-Fi, dish người dùng, một hoặc nhiều vệ tinh, dish trạm cổng, rồi PoP [S05, tr. 2]; từ PoP, gói đi tiếp qua Internet mặt đất tới máy chủ đích [S04, tr. 2].

Xếp theo tầng (suy luận của nhóm từ vai trò từng thiết bị):
- tầng ứng dụng và giao vận chỉ chạy ở hai đầu: máy người dùng và máy chủ;
- tầng mạng (IP): router nhà, nút CGNAT ở đầu ra liên kết vệ tinh, các router của PoP và Internet [S10, tr. 6];
- tầng liên kết và vật lý: Wi-Fi trong nhà, liên kết vô tuyến dish–vệ tinh–trạm cổng, cáp quang trạm cổng–PoP.

Vệ tinh không hiện ra ở tầng IP [S05, tr. 2]: với IP, cả đoạn dish–vệ tinh–trạm cổng chỉ là **một chặng**.""",
  src=("E3-036", "E3-015", "E3-071", "E3-038"), slides=(8, 9, 10, 11)),
D("ve-tinh", r"""Vệ tinh Starlink làm việc ở tầng nào? Vì sao traceroute từ nhà người dùng không thấy địa chỉ IP nào của vệ tinh?""",
  r"""Traceroute chỉ thấy các nút giảm TTL ở tầng IP. S05 khẳng định vệ tinh Starlink không hiện ra ở tầng IP [S05, tr. 2]; traceroute của S10 thấy router nhà (192.168.1.1) rồi ngay đến nút CGNAT 100.64.0.1 ở đầu ra liên kết vệ tinh [S10, tr. 6].

Vậy với tầng mạng, vệ tinh là phần của **liên kết** (tầng 1–2), không phải một router IP. Khi chỉ có bent-pipe, vệ tinh đóng vai trò bộ lặp chuyển tiếp tín hiệu xuống trạm mặt đất [S06, tr. 3]. Khi có laser giữa vệ tinh, vệ tinh phải chuyển gói sang vệ tinh khác; 3GPP gọi tải trọng làm được việc giải điều chế, giải mã, chuyển mạch hoặc định tuyến là tải trọng tái sinh [S34, tr. 16]. Ngay cả lúc đó, việc chuyển gói giữa vệ tinh vẫn không lộ ra ở tầng IP của người dùng.""",
  src=("E3-038", "E3-071", "E4-023", "E7-038"), slides=(8, 9, 12)),
D("ve-tinh", r"""Starlink nêu trễ truyền sóng mỗi chặng người dùng–vệ tinh hoặc vệ tinh–mặt đất là 1,8 đến 3,6 ms. Đổi hai con số đó ra quãng đường, và giải thích vì sao chặng ngắn nhất xấp xỉ độ cao quỹ đạo.""",
  r"""Starlink nêu 1,8–3,6 ms mỗi chặng [S22, tr. 2]. Quãng đường $d = c\,t$:
- $299\,792{,}458 \text{ km/s} \times 1{,}8 \text{ ms} \approx 540$ km;
- $\times 3{,}6 \text{ ms} \approx 1\,079$ km.

540 km cỡ độ cao các lớp vỏ băng rộng 450–490 km [S20], tức vệ tinh gần đỉnh đầu. 1 079 km ứng với vệ tinh ở góc ngẩng thấp, đường xiên dài gấp đôi. Đây là **trễ lan truyền** (một trong bốn thành phần trễ: xử lý, hàng đợi, truyền, lan truyền). Đo thực tế, RTT truy nhập cực tiểu cỡ 20 ms [S05, tr. 3], lớn hơn nhiều tổng lan truyền: phần còn lại là trễ MAC do vệ tinh hỏi vòng và hàng đợi.""",
  src=("E5-068", "E1-028", "E3-041"), slides=(4, 5),
  chk=["rel(Rational(18, 10000) * Rational(299792458, 1000), 540, 2e-3)", "rel(Rational(36, 10000) * Rational(299792458, 1000), 1079, 1e-3)"]),
D("dau-cuoi", r"""Router của bộ Starlink tự cấp địa chỉ 192.168.1.x cho máy trong nhà, rồi nút CGNAT ở trạm cổng lại đổi địa chỉ một lần nữa. Hai lần đổi địa chỉ này nằm ở tầng nào, và nó có làm vỡ nguyên lý "mỗi tầng chỉ nói chuyện với tầng ngang hàng" không?""",
  r"""S10 thấy hai tầng NAT: router Starlink (192.168.1.1) và nút CGNAT 100.64.0.1 [S10, tr. 6]; S05 xác nhận CGNAT đổi dải 100.64/10 sang IPv4 công cộng [S05, tr. 3].

NAT là thiết bị tầng mạng nhưng sửa cả **số hiệu cổng** của tầng giao vận trong tiêu đề TCP/UDP. Đây đúng là chỗ phân tầng bị "rò": thiết bị giữa đường đọc và sửa thông tin của tầng trên. Hệ quả thực tế (suy luận của nhóm): máy trong nhà không nhận được kết nối mở từ ngoài vào, nên các ứng dụng ngang hàng phải dùng máy chủ trung gian.""",
  src=("E3-071", "E3-037"), slides=(6, 7, 9, 12)),
D("mat-dat", r"""Vì sao nhờ phân tầng mà Starlink có thể thay toàn bộ đường truy nhập (cáp đồng, cáp quang) bằng vệ tinh mà trình duyệt, Zoom, TCP trên máy người dùng không phải sửa gì?""",
  r"""Phân tầng (slide 12) che giấu chi tiết tầng dưới: ứng dụng chỉ thấy dịch vụ giao vận, TCP chỉ thấy dịch vụ IP. Starlink chỉ thay tầng liên kết và vật lý của chặng truy nhập, phần IP vẫn là IPv4 thường qua CGNAT [S05, tr. 3]. S10 không phát hiện PEP (thiết bị chen vào sửa TCP) trên đường Starlink [S10, tr. 6], tức TCP đầu cuối chạy nguyên bản.

Cái giá: tầng trên vẫn "cảm" được tính chất tầng dưới qua trễ và mất gói. Ví dụ trong cuộc gọi Zoom, trễ một chiều đường lên qua Starlink trung bình 52 ms so với 27 ms qua mạng mặt đất [S04, tr. 5].""",
  src=("E3-037", "E3-071", "E3-014"), slides=(12,)),
D("tram-cong", r"""Topo của đoạn truy nhập Starlink là hình sao hay hình lưới? Trả lời riêng cho trường hợp bent-pipe và trường hợp có laser giữa vệ tinh.""",
  r"""Bent-pipe: nhiều dish cùng nối qua một vệ tinh xuống một trạm cổng, nên mỗi vệ tinh và trạm cổng của nó tạo thành **hình sao** quanh trạm cổng. Điều kiện là dish và trạm cổng cùng nằm trong vùng phủ một vệ tinh [S04, tr. 2]; theo S06, hai bên không nên cách nhau quá khoảng 1 000 km [S06, tr. 3].

Khi không có trạm cổng trong vùng phủ, các vệ tinh chuyển tiếp qua laser ("extended bent-pipe") [S04, tr. 2]; Starlink mô tả các laser trên toàn chòm sao hợp thành một **lưới** (mesh) toàn cầu [S16, tr. 2]. Vậy hệ thống là sao ở biên và lưới ở lõi trên quỹ đạo.""",
  src=("E3-016", "E4-027", "E5-003"), slides=(4, 5)),
D("he-thong", r"""Giao thức gồm cú pháp, ngữ nghĩa và định thời (slide 6–7). Trong dữ liệu đo Starlink, chỉ ra một ví dụ về "định thời" mà mọi thiết bị trong hệ thống phải tuân theo.""",
  r"""S04 thấy trễ một chiều đổi mức theo các mốc cách nhau 15 s và cho là "khoảng cấu hình lại" khi đường vệ tinh được cấp lại cho người dùng [S04, tr. 5]. Đo đồng thời ở Edinburgh và Munich cho thấy các mốc này trùng nhau, nên S04 kết luận lịch được điều phối toàn cầu [S04, tr. 7]. S09 dẫn lại các nghiên cứu cho rằng các mốc rơi vào giây 12, 27, 42, 57 mỗi phút [S09, tr. 2].

Ở mức khung vô tuyến, đường xuống có chu kỳ khung 1/750 s [S02, tr. 12]. Vậy dish, vệ tinh và trạm cổng đều phải đồng bộ thời gian chặt: đó là phần "định thời" của giao thức.""",
  src=("E3-023", "E3-024", "E2-051", "E2-014"), slides=(6, 7)),
]
QX["L01"] = [
 ("Liên hệ đề tài", "Traceroute từ nhà người dùng Starlink thấy router nhà rồi tới ngay nút nào? [S10, tr. 6]", "Nút CGNAT 100.64.0.1 ở đầu ra liên kết vệ tinh", ["Địa chỉ IP của vệ tinh đang phục vụ người dùng", "Địa chỉ IP của dish người dùng trên mái nhà", "Router biên của nhà mạng Viettel ở Hà Nội"], "S10 thấy hai tầng NAT: 192.168.1.1 rồi 100.64.0.1; vệ tinh không hiện ra ở tầng IP [S05, tr. 2]."),
 ("Liên hệ đề tài", "Với tầng IP, đoạn dish – vệ tinh – trạm cổng được tính là bao nhiêu chặng?", "Một chặng, vì vệ tinh không hiện ở tầng IP", ["Ba chặng, mỗi thiết bị một chặng", "Hai chặng, lên và xuống", "Không chặng nào, vì là sóng vô tuyến"], "Vệ tinh không hiện ra ở tầng IP [S05, tr. 2]."),
 ("Liên hệ đề tài", "Trễ lan truyền 1,8 ms ứng với quãng đường khoảng bao nhiêu? [S22, tr. 2]", "Khoảng 540 km", ["Khoảng 54 km", "Khoảng 5 400 km", "Khoảng 1 800 km"], "d = c·t = 299 792 km/s × 0,0018 s ≈ 540 km."),
]

# ------------------------------------------------------------------ L02 · IP và chọn đường
DEEP["L02"] = [
D("tram-cong", r"""Nút CGNAT ở trạm cổng dùng dải 100.64.0.0/10. Dải này có bao nhiêu địa chỉ, từ đâu đến đâu, và địa chỉ 100.100.5.7 có nằm trong đó không? (slide 9–13)""",
  r"""S05 xác định CGNAT đổi dải 100.64/10 sang IPv4 công cộng [S05, tr. 3].
- Số địa chỉ: $2^{32-10} = 2^{22} = 4\,194\,304$.
- Mặt nạ /10 là 255.192.0.0: 8 bit của octet đầu và 2 bit đầu của octet thứ hai. Octet hai của 100.64 là 64 = 01000000, nên dải đi từ 100.64.0.0 tới 100.127.255.255.
- 100.100.5.7: $100 \wedge 192 = 64$ (AND bit với 11000000), nên địa chỉ mạng là 100.64.0.0: **có** nằm trong dải.

Lưu ý dải này không có trong danh sách địa chỉ riêng RFC 1918 ở slide 18 của cô.""",
  src=("E3-037",), slides=(9, 10, 12, 13, 18),
  chk=["same(2**(32 - 10), 4194304)", "same(100 & 192, 64)", "same(64 + 2**6 - 1, 127)"]),
D("dau-cuoi", r"""Router 3 của bộ Starlink nối tối đa 235 thiết bị và có địa chỉ 192.168.1.1. Mạng trong nhà cần mặt nạ dài nhất là bao nhiêu để đủ địa chỉ?""",
  r"""Router 3 nối tối đa 235 thiết bị [S16, tr. 5]; S10 thấy router ở 192.168.1.1 [S10, tr. 6]. Cần $235 + 1$ (router) = 236 địa chỉ máy, cộng địa chỉ mạng và địa chỉ quảng bá (slide 16).
- /25: $2^7 - 2 = 126$ địa chỉ máy, không đủ.
- /24: $2^8 - 2 = 254 \ge 236$, đủ.

Vậy mặt nạ dài nhất là **/24** (255.255.255.0), đúng dải 192.168.1.0/24 thuộc 192.168.0.0/16 riêng trong slide 18.""",
  src=("E5-024", "E3-071"), slides=(13, 16, 18), chk=["same(2**7 - 2, 126)", "same(2**8 - 2, 254)", "254 >= 236 and 126 < 236"]),
D("he-thong", r"""Trong tiêu đề IP có trường TTL, giảm 1 sau mỗi router (slide 4). Traceroute dựa vào TTL. Từ đó giải thích vì sao đo bằng traceroute không cho biết lưu lượng có đi qua laser giữa vệ tinh hay không, và các nhóm đo phải dùng cách nào thay thế.""",
  r"""Vệ tinh không hiện ra ở tầng IP [S05, tr. 2], tức không giảm TTL, nên traceroute không thấy số vệ tinh đã đi qua. S05 nói có thể nhận ra ISL qua **độ trễ** giữa hai dish [S05, tr. 2]. S10 dùng vị trí **điểm ra** của gói: tới San Francisco và Singapore gói vẫn ra khỏi mạng Starlink ở Hà Lan hoặc Đức, nên suy ra ISL lúc đó chưa bật [S10, tr. 3].""",
  src=("E3-038", "E3-072"), slides=(4,)),
D("ve-tinh", r"""Giả sử muốn chạy OSPF trên mạng laser giữa các vệ tinh. Thuật toán trạng thái liên kết cần mỗi router biết toàn bộ topo và phát LSA mỗi khi liên kết đổi (slide 39–42). Vì sao điều đó khó với mạng vệ tinh, và thông tin nào làm cho cách tính tập trung khả thi hơn?""",
  r"""Trong mô hình của Handley, liên kết laser nối hai lưới đông bắc và đông nam phải bám vệ tinh cắt ngang rất nhanh và thường xuyên ngắt khi đổi sang vệ tinh khác [S03, tr. 3]. Mỗi lần ngắt là một sự kiện OSPF phải phát LSA đi khắp vùng và mọi nút chạy lại Dijkstra.

Ngược lại, chuyển động của vệ tinh **biết trước**: lịch tinh của vệ tinh Starlink được cập nhật hằng giờ suốt đời vệ tinh [S27, tr. 2]. Suy luận của nhóm: có thể tính trước topo theo thời gian ở mặt đất rồi nạp bảng chuyển tiếp xuống vệ tinh, giống ý tưởng điều khiển tập trung của SDN (bài 5), thay vì để từng vệ tinh tự phát hiện thay đổi như OSPF.""",
  src=("E4-009", "E5-110"), slides=(39, 40, 41, 42)),
D("ve-tinh", r"""RIP dùng số chặng làm metric, tối đa 15 (slide 87). Nếu định tuyến trên lưới laser, vì sao số chặng là metric kém, và metric nào hợp lý hơn?""",
  r"""Các chặng laser dài ngắn rất khác nhau: hai láng giềng cùng mặt phẳng giữ vị trí tương đối cố định, còn liên kết chéo phải bám vệ tinh cắt ngang nhanh [S03, tr. 3]. Một đường ít chặng nhưng đi zíc zắc vẫn có thể chậm: đường London–Johannesburg ở pha 1 còn xa tối ưu vì phải đi zíc zắc, và thêm vệ tinh pha 2 cải thiện trễ khoảng 20% nhờ đường thẳng hơn [S03, tr. 4, 5].

Metric hợp lý là **độ trễ** (tỉ lệ với độ dài chặng): Handley so mọi đường theo RTT [S03, tr. 4]. Đây là ví dụ cho slide 41 của cô: chi phí liên kết do quản trị đặt, có thể là khoảng cách.""",
  src=("E4-007", "E4-009", "E4-015", "E4-016", "E4-014"), slides=(41, 67, 87)),
D("mat-dat", r"""Mô tả bảng chọn đường trên máy tính trong nhà và trên router Starlink. Đường mặc định (slide 26) trỏ đi đâu ở mỗi nơi?""",
  r"""Theo traceroute của S10: router nhà 192.168.1.1, rồi CGNAT 100.64.0.1 [S10, tr. 6]; S05 thêm rằng từ phía người dùng, trạm cổng luôn ở địa chỉ 100.64.0.1 [S05, tr. 3].
- Máy tính: 192.168.1.0/24 nối trực tiếp; 0.0.0.0/0 → 192.168.1.1.
- Router nhà: mạng trong nhà nối trực tiếp; 0.0.0.0/0 → 100.64.0.1 qua dish.

Cả hai chỉ có đúng một lối ra, đúng tình huống slide 26: "đây là đường đi duy nhất". Việc chọn đường thật sự (qua vệ tinh nào, trạm cổng nào) nằm dưới tầng IP, do Starlink lập lịch.""",
  src=("E3-071", "E3-037"), slides=(23, 24, 25, 26)),
D("tram-cong", r"""Định tuyến giữa các vùng OSPF chỉ gửi thông tin tóm tắt qua router biên vùng (slide 31, 36). Trong Starlink, bộ phận nào giữ vai trò "biên" giữa đoạn vệ tinh và mạng IP mặt đất, và vì sao S04 đo được trễ trạm cổng–PoP gần như như nhau khắp thế giới?""",
  r"""Trạm cổng chuyển lưu lượng từ vệ tinh qua mạng mặt đất tới PoP, PoP định tuyến tiếp ra Internet [S04, tr. 2]; trạm cổng nối về PoP bằng cáp quang thuê [S05, tr. 4]. Biên giữa "miền vệ tinh" và mạng IP là cặp trạm cổng – PoP.

S04 đo trễ trạm cổng đến PoP khoảng 5 ms gần như khắp nơi (Mỹ, Canada 7–8 ms) và suy ra Starlink đưa thuê bao tới trạm cổng gần PoP [S04, tr. 6]. Starlink cũng nói tối ưu vị trí trạm cổng để lưu lượng xuống mặt đất gần đích nhất [S22, tr. 2]. 5 ms trên cáp quang ứng với vài trăm km (với tốc độ ánh sáng trong sợi cỡ 200 000 km/s, minh họa): trạm cổng thường không xa PoP.""",
  src=("E3-015", "E3-039", "E3-017", "E5-066"), slides=(31, 35, 36, 38), chk=["same(200000 * Rational(5, 1000), 1000)"]),
D("mat-dat", r"""Kết hợp đường đi (slide 27) giảm số mục trong bảng định tuyến. Mọi thuê bao Starlink ở một vùng đều nằm sau CGNAT. Điều đó giúp gì cho bảng định tuyến Internet?""",
  r"""Từ phía người dùng, ai cũng thấy trạm cổng ở 100.64.0.1 và CGNAT đổi 100.64/10 sang IPv4 công cộng [S05, tr. 3]. Phía Internet chỉ cần biết các khối địa chỉ **công cộng** của bể NAT, không cần biết từng thuê bao; Starlink tự vận hành mạng xương sống (AS14593) và nối với ISP, CDN tại điểm trao đổi Internet [S05, tr. 4]. Suy luận của nhóm: vài khối công cộng gộp được quảng bá bằng BGP (bài 2b) thay cho hàng trăm nghìn thuê bao.""",
  src=("E3-037", "E3-040"), slides=(27,)),
]
QX["L02"] = [
 ("Liên hệ đề tài", "Dải 100.64.0.0/10 mà CGNAT của Starlink dùng có bao nhiêu địa chỉ? [S05, tr. 3]", "2^22 = 4 194 304 địa chỉ", ["2^10 = 1 024 địa chỉ", "2^24 = 16 777 216 địa chỉ", "2^16 = 65 536 địa chỉ"], "32 − 10 = 22 bit phần máy."),
 ("Liên hệ đề tài", "Vì sao số chặng (metric của RIP) là metric kém cho định tuyến trên lưới laser giữa vệ tinh?", "Chặng laser dài ngắn khác nhau: ít chặng chưa chắc trễ thấp", ["Vệ tinh không có địa chỉ IP nên không đếm được số chặng", "RIP chỉ chạy được trên mạng cáp đồng, không chạy trên laser", "Liên kết laser không truyền được bản tin UDP của RIP"], "Liên kết chéo bám vệ tinh cắt ngang, đường zíc zắc chậm [S03, tr. 3, 4]."),
 ("Liên hệ đề tài", "Mạng trong nhà với Router 3 (tối đa 235 thiết bị) cần mặt nạ dài nhất là bao nhiêu? [S16, tr. 5]", "/24", ["/25", "/26", "/16"], "/25 chỉ có 126 địa chỉ máy; /24 có 254."),
 ("Liên hệ đề tài", "Đo trễ trạm cổng – PoP của Starlink ở hầu hết các nước là khoảng bao nhiêu? [S04, tr. 6]", "Khoảng 5 ms", ["Khoảng 50 ms", "Khoảng 0,5 ms", "Khoảng 25 ms"], "S04 đo khoảng 5 ms (Mỹ, Canada 7–8 ms)."),
]

# ------------------------------------------------------------------ L02b · BGP
DEEP["L02b"] = [
D("mat-dat", r"""Starlink có số AS riêng là 14593. Số này dài 16 bit hay phải 32 bit, và có thuộc dải dành riêng không (slide 7)? Starlink dùng nó để làm gì?""",
  r"""S05: Starlink tự vận hành cả mạng truy nhập lẫn mạng xương sống toàn cầu (AS14593), nối với ISP và CDN khác tại điểm trao đổi Internet [S05, tr. 4].

$14\,593 < 2^{16} = 65\,536$ nên vừa 16 bit; và $14\,593 < 64\,512$ nên không thuộc dải riêng 64512–65535 của slide 7: đây là AS công cộng. AS này dùng eBGP với các mạng khác tại điểm trao đổi để quảng bá các khối địa chỉ công cộng của Starlink và nhận đường tới phần còn lại của Internet.""",
  src=("E3-040",), slides=(7, 42), chk=["14593 < 2**16", "14593 < 64512"]),
D("mat-dat", r"""Ở Philippines, sau khi Starlink mở PoP trong nước (5/2023), trễ tới máy chủ M-Lab trong nước giảm 90%. Giải thích bằng khái niệm điểm ra khỏi AS và quy trình chọn đường của BGP.""",
  r"""Trước đó lưu lượng đi vòng qua PoP Nhật [S04, tr. 4]: gói từ Manila tới máy chủ ở Manila phải xuống mặt đất ở Nhật, ra Internet tại PoP Nhật, rồi theo BGP quay lại Philippines. PoP là nơi mạng của Starlink (AS14593) gặp Internet [S05, tr. 4], tức **điểm ra**; đường đi sau điểm ra do BGP của các AS khác quyết định.

Khi có PoP trong nước, gói ra Internet ngay tại Philippines và tới máy chủ trong nước qua vài chặng ngắn, nên trễ giảm 90% [S04, tr. 4]. Bài học cho Việt Nam: vị trí PoP phục vụ thuê bao Việt Nam quyết định trễ tới các dịch vụ trong nước nhiều hơn chính vệ tinh.""",
  src=("E3-008", "E3-040"), slides=(4, 44, 48)),
D("mat-dat", r"""S10 đo ở Bỉ thấy gói tới San Francisco và Singapore vẫn rời mạng Starlink ở Hà Lan hoặc Đức. Gắn kết quả này với bước "chi phí IGP thấp nhất tới lối ra" trong quy trình chọn đường (slide 48).""",
  r"""Gói tới đích nào cũng ra ở cùng PoP châu Âu [S10, tr. 3]: người dùng được gán vào một PoP và mọi lưu lượng rời mạng Starlink ở đó; Starlink nói sẽ tiếp tục gán người dùng vào điểm nối Internet tối ưu [S22, tr. 2]. Sau khi ra, mạng đầu tiên nhận gói chọn đường bằng BGP như mọi lưu lượng khác.

Cách "đẩy gói ra khỏi mạng mình càng sớm càng tốt" tương ứng bước chi phí IGP thấp nhất tới lối ra của slide 48 (thường gọi hot-potato). S10 dùng chính dấu hiệu này để suy ra ISL lúc đó chưa bật [S10, tr. 3]: nếu có ISL, Starlink có thể mang gói qua quỹ đạo tới PoP gần đích hơn.""",
  src=("E3-072", "E5-067"), slides=(44, 47, 48)),
D("dau-cuoi", r"""Một doanh nghiệp ở Việt Nam dùng cáp quang làm đường chính và Starlink làm dự phòng (Viettel nói doanh nghiệp có thể dùng Starlink làm đường chính hoặc dự phòng). Nếu doanh nghiệp tự chạy BGP với hai nhà cung cấp, đặt thuộc tính nào để lưu lượng đi ra luôn qua cáp quang khi cáp còn sống?""",
  r"""Viettel nói doanh nghiệp dùng Starlink làm đường chính hoặc dự phòng [S50]; FPT nói giải pháp kết hợp với thiết bị định tuyến, chuyển mạch, SD-WAN [S46].

Theo slide 36–38: đặt **LOCAL_PREF** cao hơn (ví dụ 200) cho các tuyến học từ nhà cung cấp cáp quang, giữ 100 cho tuyến qua Starlink. LOCAL_PREF đứng đầu quy trình chọn đường (slide 48) và lan trong cả AS của doanh nghiệp. Khi phiên BGP với nhà cáp quang sập, các tuyến đó bị rút (bản tin UPDATE, mục withdrawn routes, slide 14) và tuyến qua Starlink tự động thành tốt nhất.

Lưu ý thực tế (suy luận của nhóm): thuê bao Starlink thường ở sau CGNAT [S05, tr. 3], nên doanh nghiệp khó chạy BGP trực tiếp với Starlink; dự phòng thường làm bằng SD-WAN hoặc đường mặc định có ưu tiên.""",
  src=("E12-019", "E12-025", "E3-037"), slides=(14, 36, 38, 48)),
D("mat-dat", r"""Đảo Reunion nối Internet qua PoP Frankfurt cách khoảng 9 000 km mà vẫn nhanh hơn cáp quang khoảng 60 ms. Ước lượng trễ lan truyền một chiều của 9 000 km trong sợi quang, và rút ra điều gì về đường cáp quang cũ tới đảo.""",
  r"""S04: đầu đo ở Reunion nối Internet qua PoP Frankfurt cách khoảng 9 000 km, và Starlink ở đó nhanh hơn cáp quang khoảng 60 ms [S04, tr. 7].

Với tốc độ ánh sáng trong sợi cỡ 200 000 km/s (minh họa), 9 000 km tốn $9000/200000 = 45$ ms một chiều, 90 ms khứ hồi. Starlink vẫn nhanh hơn 60 ms, tức đường Internet cũ tới đảo phải vòng rất xa hoặc qua nhiều AS, không đi theo đường thẳng. Đây là chỗ BGP chọn đường theo chính sách và AS_PATH, không theo khoảng cách địa lý.""",
  src=("E3-021",), slides=(3, 4, 31), chk=["same(Rational(9000, 200000) * 1000, 45)"]),
D("tram-cong", r"""Trong Starlink, các trạm cổng (bốn trạm ở Việt Nam) có phải là router BGP không? Phân biệt vai trò trạm cổng và PoP.""",
  r"""Việt Nam có bốn trạm cổng được cấp phép: Tăng Nhơn Phú, Tân Thuận (TP.HCM), Bình Nguyên (Phú Thọ), Liên Chiểu (Đà Nẵng) [S53]; trạm đầu tiên đặt ở trung tâm dữ liệu FPT Fornix HCM02 [S49].

Trạm cổng là phần vô tuyến mặt đất: ăng-ten nhận lưu lượng từ vệ tinh rồi chuyển qua mạng mặt đất tới PoP [S04, tr. 2]; nó nối về PoP bằng cáp quang thuê [S05, tr. 4]. PoP mới là nơi mạng Starlink gặp ISP, CDN [S05, tr. 4], tức nơi chạy eBGP. Trạm cổng nằm trong AS của Starlink và (suy luận của nhóm) chỉ cần định tuyến nội bộ tới PoP.""",
  src=("E12-008", "E12-009", "E12-033", "E3-015", "E3-039", "E3-040"), slides=(42, 43)),
D("he-thong", r"""Thuộc tính Community (slide 46) cho phép gắn một chính sách lên cả nhóm tuyến. Đề xuất một cách Starlink có thể dùng Community khi quảng bá ở nhiều PoP (câu hỏi mở, suy luận).""",
  r"""Starlink gán người dùng vào PoP tối ưu và đang bổ sung PoP (6 PoP tại Mỹ trong 2024) [S22, tr. 2]. Suy luận của nhóm: khi một khối địa chỉ bể NAT gắn với PoP nào, Starlink có thể gắn Community để đối tác ở điểm trao đổi biết khối đó nên đi vào qua PoP đó (hoặc chỉ quảng bá trong vùng). Đây là câu hỏi mở để thảo luận, không có nguồn xác nhận Starlink làm vậy.""",
  src=("E5-065", "E5-067"), slides=(46,)),
]
QX["L02b"] = [
 ("Liên hệ đề tài", "AS14593 của Starlink thuộc loại nào? [S05, tr. 4]", "AS công cộng 16 bit, không thuộc dải riêng", ["AS riêng trong dải 64512–65535", "AS 32 bit, không vừa 16 bit", "Không phải AS, chỉ là mã khách hàng"], "14593 < 64512 và < 65536."),
 ("Liên hệ đề tài", "Vì sao trễ ở Philippines giảm 90% sau khi có PoP trong nước? [S04, tr. 4]", "Lưu lượng không còn đi vòng ra Internet qua PoP Nhật", ["Vì vệ tinh phục vụ Philippines được hạ xuống quỹ đạo thấp hơn", "Vì trạm cổng ở Philippines chuyển từ băng Ka sang băng E", "Vì Starlink thay BGP bằng OSPF trên mạng xương sống"], "PoP là điểm ra khỏi mạng Starlink."),
 ("Liên hệ đề tài", "Doanh nghiệp muốn cáp quang là đường chính, Starlink dự phòng: đặt thuộc tính BGP nào cao hơn cho tuyến cáp quang?", "LOCAL_PREF", ["MED", "Weight trên router của Starlink", "ORIGIN"], "LOCAL_PREF đứng đầu quy trình chọn đường (slide 48) và lan trong cả AS."),
]

# ------------------------------------------------------------------ L03 · TCP
DEEP["L03"] = [
D("he-thong", r"""Tính tích trễ × băng thông (BDP) của một kết nối Starlink 200 Mbit/s với RTT 40 ms, và trần thông lượng của TCP nếu cửa sổ nhận chỉ 65 535 byte (không có window scaling). So với 200 Mbit/s thì sao? (slide 33–37, 62)""",
  r"""Trễ bent-pipe trung vị quanh 40 ms [S04, tr. 6]; trung vị tải xuống giờ cao điểm ở Mỹ gần 200 Mbps [S25]. Tích trễ × băng thông là lượng dữ liệu cần "đang bay" để lấp đầy đường truyền.
- BDP $= 200 \cdot 10^6 \cdot 0{,}04 / 8 = 1\,000\,000$ byte $\approx 1$ MB.
- Trần TCP $= \text{Rwnd}/\text{RTT} = 65\,535 / 0{,}04 \approx 1{,}64$ MB/s $\approx 13{,}1$ Mbit/s.

Cửa sổ 64 KB chỉ dùng được khoảng 6,6% đường truyền: cần window scaling để Rwnd ít nhất 1 MB. Đây đúng là bài toán slide 62 của cô ("truyền bị giới hạn bởi cửa sổ").""",
  src=("E3-018", "E5-095"), slides=(33, 36, 62), chk=["same(200 * 10**6 * Rational(4, 100) / 8, 1000000)", "rel(65535 * 8 / Rational(4, 100) / 10**6, 13.107, 1e-3)"]),
D("ve-tinh", r"""Slow start nhân đôi cửa sổ mỗi RTT (slide 47–49). Cần bao nhiêu RTT để cwnd từ 1 MSS (1 460 byte) đạt BDP 1 MB ở câu trên? Bao nhiêu giây với RTT 40 ms (Starlink) và với RTT 600 ms (vệ tinh địa tĩnh)?""",
  r"""Cần $2^k \ge 10^6/1460 \approx 685$ đoạn, tức $k = \lceil \log_2 685 \rceil = 10$ RTT.
- Starlink, RTT 40 ms [S04, tr. 6]: $10 \times 40 = 400$ ms.
- Địa tĩnh: Starlink so độ trễ của mình (khoảng 25 ms) với hơn 600 ms của vệ tinh địa tĩnh [S16, tr. 4]; lấy 600 ms: $10 \times 600 = 6$ s. RFC 2488 cũng nói qua vệ tinh địa tĩnh slow start tốn nhiều thời gian hơn [S63, mục 4.1].

Quỹ đạo thấp rút ngắn RTT khoảng 15 lần nên giai đoạn khởi động chậm ngắn đi tương ứng: đây là lợi ích trực tiếp của độ cao vệ tinh với TCP. (Với BDP địa tĩnh thật còn lớn hơn nhiều; phép tính giữ BDP 1 MB để so sánh.)""",
  src=("E3-018", "E5-115", "E16-003"), slides=(47, 48, 49, 63), chk=["same(ceiling(log(Rational(10**6, 1460), 2)), 10)", "same(10 * 40, 400)", "same(10 * 600, 6000)"]),
D("dau-cuoi", r"""S10 đo mất gói khi truyền khối HTTP/3 qua Starlink là 1,56% (tải xuống), trong khi đối chứng không qua Starlink gần như không mất gói. TCP Reno sẽ hiểu những lần mất gói này thế nào, và vì sao đó là vấn đề? (slide 44–45, 54–59)""",
  r"""S10: mất 1,56% khi tải xuống, đối chứng từ Amsterdam gần như không mất (10 trên hơn 5,8 triệu gói), nên mất gói nằm ở phần Starlink [S10, tr. 4]. S11 cho rằng các cụm mất gói gắn với chuyển vệ tinh [S11, tr. 6].

RFC 2488: TCP coi mọi gói mất là dấu hiệu nghẽn và giảm cửa sổ [S63, mục 2]. Với Reno, ba ACK trùng thì cwnd giảm một nửa (MD), timeout thì về 1 MSS. Nhưng mất gói do chuyển vệ tinh không phải nghẽn: giảm cửa sổ chỉ làm phí đường truyền. Vì vậy S11 thấy BBR (không dựa trên mất gói) đạt thông lượng cao hơn nhiều các thuật toán khác trên Starlink, dù cũng chỉ khoảng một nửa mức tối đa [S11, tr. 6].""",
  src=("E3-065", "E3-066", "E3-052", "E16-002", "E16-021", "E16-022"), slides=(44, 45, 54, 58, 59, 61)),
D("mat-dat", r"""Khi đang tải xuống, RTT qua Starlink tăng 2 đến 4 lần, tới gần 400–500 ms. Hiện tượng này tên là gì và liên quan thế nào tới cách TCP Reno tăng cửa sổ (slide 41–46)?""",
  r"""S04 đo RTT tăng khoảng 2–4 lần khi đang tải xuống, tới gần 400–500 ms, và gọi đó là dấu hiệu bufferbloat [S04, tr. 4]. TCP dựa trên mất gói tăng cửa sổ (AI) cho tới khi có gói rơi; nếu bộ đệm ở nút nghẽn lớn, cửa sổ lấp đầy bộ đệm trước khi mất gói, nên gói phải xếp hàng lâu và RTT phình ra. Hình răng cưa của slide 46 lúc này đi kèm một hàng đợi đầy gần như thường trực. Starlink nói đã cải thiện thuật toán xếp hàng và giảm trung vị trễ giờ cao điểm ở Mỹ từ 48,5 xuống 33 ms [S22, tr. 1, 2].""",
  src=("E3-010", "E5-072", "E5-073"), slides=(41, 42, 46)),
D("tram-cong", r"""Vệ tinh phục vụ đổi theo chu kỳ 15 giây. Vì sao kết nối TCP của người dùng không bị đứt mỗi lần đổi vệ tinh? Trường hợp nào thì kết nối TCP buộc phải đứt, và QUIC xử lý khác ra sao?""",
  r"""Kết nối TCP được định danh bằng bộ bốn (IP nguồn, cổng nguồn, IP đích, cổng đích) (slide 8–9). Đổi vệ tinh xảy ra dưới tầng IP: vệ tinh không hiện ra ở tầng IP [S05, tr. 2], và từ phía người dùng trạm cổng luôn ở 100.64.0.1 [S05, tr. 3]. Địa chỉ không đổi nên kết nối giữ nguyên; người dùng chỉ thấy trễ đổi mức và thông lượng sụt ở ranh giới chu kỳ [S04, tr. 7].

Nếu địa chỉ IP công cộng của đầu người dùng đổi (ví dụ bị chuyển sang PoP khác, suy luận của nhóm), bộ bốn đổi và TCP phải lập lại kết nối. QUIC chạy trên UDP và có di chuyển kết nối sang đường mới [S67, mục 1], nên giữ được phiên.""",
  src=("E3-038", "E3-037", "E3-025", "E16-010"), slides=(8, 9, 30)),
D("tram-cong", r"""Mạng vệ tinh địa tĩnh thường đặt PEP ở trạm mặt đất. PEP làm gì với TCP, và Starlink có dùng PEP không?""",
  r"""RFC 3135: PEP được dùng để cải thiện TCP bị suy giảm trên đường vệ tinh [S64, tóm tắt]; loại chia kết nối kết thúc kết nối TCP từ một đầu rồi lập kết nối TCP khác tới đầu kia [S64, mục 2.4]. Mỗi nửa có RTT ngắn hơn nên slow start nhanh hơn. S10 không phát hiện PEP trên đường Starlink [S10, tr. 6]: với RTT cỡ 40–50 ms, TCP đầu cuối không cần chia đôi. Trade-off của PEP: nó phá ngữ nghĩa đầu cuối của bắt tay ba bước (slide 30) và không dùng được với giao thức mã hóa tiêu đề giao vận như QUIC (suy luận của nhóm).""",
  src=("E16-004", "E16-005", "E3-071"), slides=(28, 30)),
D("dau-cuoi", r"""S06 đo tới N. California: TCP đạt trung bình 107,77 Mbit/s tải xuống, UDP đạt 201,42 Mbit/s. TCP đạt bao nhiêu phần trăm của UDP, và vì sao UDP có thể "nhanh" hơn (slide 11–14)?""",
  r"""Số đo [S06, tr. 6]: $107{,}77 / 201{,}42 \approx 0{,}535$, tức TCP đạt khoảng 53,5% của UDP. UDP không có kiểm soát luồng, kiểm soát tắc nghẽn hay truyền lại (slide 12–14): bên gửi đẩy đúng tốc độ đặt sẵn, gói mất thì mất. TCP giảm cửa sổ mỗi lần thấy mất gói và phải chờ ACK. Con số UDP vì thế gần dung lượng đường truyền hơn, còn con số TCP cho thấy cái giá của cơ chế tin cậy trên một đường có mất gói. Kết quả khớp với S11: kể cả BBR cũng chỉ đạt khoảng một nửa mức tối đa [S11, tr. 6].""",
  src=("E4-039", "E16-022"), slides=(11, 12, 14), chk=["rel(Rational(10777, 100) / Rational(20142, 100), 0.535, 1e-3)"]),
D("ve-tinh", r"""Áp dụng bài dừng và chờ (slide 24): gói 1 500 byte, đường 100 Mbit/s, RTT 40 ms. Hiệu suất sử dụng đường truyền là bao nhiêu? Cần cửa sổ pipeline bao nhiêu gói để đạt gần 100%?""",
  r"""Thời gian phát $L/R = 1500 \cdot 8 / 10^8 = 0{,}12$ ms. Hiệu suất $U = \frac{L/R}{\text{RTT} + L/R} = \frac{0{,}12}{40{,}12} \approx 0{,}3\%$. Cần khoảng $(40 + 0{,}12)/0{,}12 \approx 335$ gói đang bay để lấp đường. RTT 40 ms lấy từ trễ bent-pipe đo được [S04, tr. 6]. Kết luận: trên mạng vệ tinh, dừng và chờ là không dùng được; phải pipeline với cửa sổ lớn.""",
  src=("E3-018",), slides=(23, 24), chk=["same(Rational(1500 * 8, 10**8) * 1000, Rational(12, 100))", "rel(Rational(12, 100) / (40 + Rational(12, 100)), 0.00299, 1e-2)", "same(ceiling((40 + Rational(12, 100)) / Rational(12, 100)), 335)"]),
]
QX["L03"] = [
 ("Liên hệ đề tài", "Với RTT 40 ms và Rwnd 65 535 byte, trần thông lượng TCP khoảng bao nhiêu?", "Khoảng 13 Mbit/s", ["Khoảng 200 Mbit/s", "Khoảng 1,3 Mbit/s", "Khoảng 130 Mbit/s"], "65 535 × 8 / 0,04 s ≈ 13,1 Mbit/s."),
 ("Liên hệ đề tài", "Vì sao BBR đạt thông lượng cao hơn Reno, CUBIC trên Starlink? [S11, tr. 6]", "Vì BBR không coi mỗi lần mất gói là nghẽn", ["Vì BBR chạy trên UDP thay cho TCP truyền thống", "Vì BBR tắt hẳn slow start ngay từ đầu kết nối", "Vì BBR chỉ được cài đặt trên vệ tinh Starlink"], "Mất gói trên Starlink nhiều khi do chuyển vệ tinh, không phải nghẽn."),
 ("Liên hệ đề tài", "Hiện tượng RTT tăng 2–4 lần khi đang tải xuống qua Starlink gọi là gì? [S04, tr. 4]", "Bufferbloat: hàng đợi đầy làm trễ phình ra", ["Slow start: cửa sổ nhân đôi mỗi RTT", "Fast retransmit: truyền lại sau ba ACK trùng", "Head-of-line blocking trong UDP"], "S04 gọi đó là dấu hiệu bufferbloat."),
 ("Liên hệ đề tài", "Starlink có dùng PEP chia đôi kết nối TCP như mạng địa tĩnh không? [S10, tr. 6]", "Không, S10 không phát hiện PEP", ["Có, ở mọi trạm cổng", "Có, ngay trên vệ tinh", "Chỉ với gói thuê bao doanh nghiệp"], "TCP đầu cuối chạy nguyên bản."),
]

# ------------------------------------------------------------------ L04 · Mạng thông tin quang
DEEP["L04"] = [
D("ve-tinh", r"""Liên kết laser giữa vệ tinh là một dạng quang không gian tự do (FSO, slide 51–57). So với FSO mặt đất ở HUST (slide 54), yếu tố ảnh hưởng nào ở slide 56 biến mất trong chân không, và yếu tố nào trở nên khó hơn?""",
  r"""Starlink công bố mỗi vệ tinh có 3 laser không gian, tối đa 200 Gbps, hợp thành mạng lưới toàn cầu [S16, tr. 2]; vệ tinh V3 có sáu laser loại 400 gigabit [S26].

Trong chân không không có mưa, sương mù, hấp thụ khí quyển hay nhiễu loạn không khí: các yếu tố thời tiết của slide 56 biến mất. Cái khó hơn là **bám và ngắm**: hai đầu đều bay khoảng 7,6 km/s. Hai láng giềng cùng mặt phẳng giữ vị trí tương đối cố định nên chỉ cần tinh chỉnh; liên kết chéo phải bám vệ tinh cắt ngang rất nhanh và hay ngắt [S03, tr. 3]. Dù vậy, bài trình bày của SpaceX nêu hơn 5 000 đầu cuối quang, mỗi đầu 100 Gbps, thời gian liên kết hoạt động trên 99% [S13].""",
  src=("E5-001", "E5-002", "E5-003", "E5-101", "E4-007", "E4-009", "E5-037", "E5-038", "E5-039"), slides=(51, 52, 54, 55, 56)),
D("ve-tinh", r"""Vì sao laser trong chân không có thể cho trễ thấp hơn cáp quang trên cùng quãng đường? Dùng slide 26–28 (ánh sáng truyền trong lõi có chiết suất n) để giải thích kết luận "mạng laser vệ tinh nhanh hơn mọi cáp quang khả dĩ khi khoảng cách trên khoảng 3 000 km".""",
  r"""Trong lõi sợi, ánh sáng đi với tốc độ $c/n$. Với $n \approx 1{,}5$ (minh họa) tốc độ chỉ khoảng 200 000 km/s; trong chân không là $c \approx 300\,000$ km/s, nhanh hơn khoảng 1,5 lần. Laser vệ tinh phải đi thêm hai chặng lên xuống, nhưng khi quãng đường đủ dài thì phần lợi về tốc độ thắng phần đường thêm. Handley kết luận mạng như vậy cho trễ thấp hơn mọi mạng cáp quang mặt đất khả dĩ khi khoảng cách trên khoảng 3 000 km [S03, tr. 1]. Mốc New York–London: RTT nhỏ nhất qua cáp quang theo đường tròn lớn là 55 ms, Internet thực là 76 ms [S03, tr. 4].""",
  src=("E4-012", "E4-013"), slides=(26, 27, 28), chk=["same(Rational(3, 2) * 200000, 300000)"]),
D("tram-cong", r"""Trạm cổng nối về PoP bằng gì? Từ đó giải thích câu "Starlink là mạng vệ tinh nhưng xương sống vẫn là cáp quang".""",
  r"""Trạm cổng nối về PoP vùng hoặc quốc gia bằng cáp quang thuê; cấu trúc PoP giống ISP mặt đất [S05, tr. 4]. Starlink nói làm việc với bên cho thuê địa điểm và nhà cung cấp cáp quang [S14, tr. 5]. Starlink cũng vận hành mạng xương sống toàn cầu riêng (AS14593) [S05, tr. 4]. Vậy vệ tinh thay đoạn **truy nhập** (vị trí mạng truy nhập ở slide 152–153 của cô), còn từ trạm cổng trở đi là mạng quang thế hệ 1–2 quen thuộc: SONET/SDH, WDM, OXC (slide 64–101).""",
  src=("E3-039", "E5-060", "E3-040"), slides=(24, 64, 78, 152, 153)),
D("tram-cong", r"""Trạm cổng Starlink dùng băng Ka và băng E. Dùng các số suy hao mưa riêng ở 50 mm/h (12, 20, 30, 80 GHz) để giải thích vì sao trạm cổng băng E cần nhiều trạm, nhiều ăng-ten dự phòng, và vì sao điều này giống bài toán dự phòng ở slide 129–146.""",
  r"""Bốn trạm cổng Việt Nam được cấp phép băng E và Ka [S53]; băng E của trạm cổng là 71–76 GHz xuống và 81–86 GHz lên [S14, tr. 1]. Suy hao riêng do mưa 50 mm/h (phân cực ngang): 2,44 dB/km ở 12 GHz; 5,72 ở 20 GHz; 9,82 ở 30 GHz; 18,93 ở 80 GHz [S37]. Ở 80 GHz suy hao gấp khoảng 7,8 lần ở 12 GHz.

Một trận mưa lớn có thể cắt liên kết của một trạm, nên cần **đa dạng vị trí**: nhiều trạm cách nhau, chuyển lưu lượng sang trạm không mưa. Đây là bài toán dự phòng của cô: sự cố (slide 129–132), tính sẵn sàng (slide 131), dự phòng dành riêng hoặc chia sẻ (slide 139). Starlink nói khách hàng luôn thấy nhiều vệ tinh, đồng thời có nhiều trạm cổng và nhiều PoP để dự phòng [S25].""",
  src=("E12-010", "E5-043", "E16-031", "E16-032", "E16-033", "E16-034", "E5-090"), slides=(56, 129, 131, 139), chk=["rel(Rational(1893, 100) / Rational(244, 100), 7.76, 2e-3)"]),
D("he-thong", r"""Đường xuống băng Ku của Starlink chia thành 8 kênh, mỗi kênh 240 MHz, khoảng cách tâm 250 MHz. Đây là kiểu dồn kênh nào trong slide 44–47? Kiểm tra 8 kênh có vừa băng 10,7–12,7 GHz không, và so sánh với WDM (slide 78).""",
  r"""S02: 8 kênh, mỗi kênh 240 MHz, dải bảo vệ 10 MHz, khoảng cách tâm 250 MHz [S02, tr. 11]; đường xuống Ku là 10,7–12,7 GHz [S12, tr. 4].
- $8 \times 250 = 2000$ MHz $= 12{,}7 - 10{,}7$ GHz: vừa khít.

Đây là **dồn kênh theo tần số** (FDM): mỗi kênh một dải tần, có dải bảo vệ để không chồng lấn. WDM của slide 78 là cùng ý tưởng ở miền quang: mỗi bước sóng một kênh trên cùng sợi. Trong mỗi kênh Starlink lại chia nhỏ hơn bằng OFDM, 1 024 sóng mang con [S02, tr. 14].""",
  src=("E2-006", "E2-009", "E1-090", "E2-010"), slides=(44, 45, 78), chk=["same(8 * 250, 2000)", "same((Rational(127, 10) - Rational(107, 10)) * 1000, 2000)"]),
D("ve-tinh", r"""Mạng laser giữa vệ tinh có thể "định tuyến vòng qua sự cố mặt đất". So sánh với cơ chế dự phòng vòng SONET (UPSR, BLSR, slide 73–74, 145) và p-cycle (slide 146): giống và khác ở đâu?""",
  r"""SpaceX nói mạng laser cho phép chuyển dữ liệu vòng qua các sự cố mặt đất làm gián đoạn dịch vụ [S25], và mô tả mạng laser cỡ petabit có các đường dự phòng [S26].

Giống: đều có đường thay thế được dựng sẵn trong topo (vòng của SONET; lưới laser). Khác: vòng SONET cố định, chuyển mạch bảo vệ trong vài chục ms theo kịch bản biết trước; lưới laser thì **topo tự đổi** theo chuyển động vệ tinh (liên kết chéo hay ngắt [S03, tr. 3]), nên đường dự phòng phải tính lại liên tục. Lưới cũng có nhiều đường song song hơn vòng: trong mô phỏng pha 2 của Handley, giữa New York và London có 20 đường không dùng chung liên kết [S03, tr. 5].""",
  src=("E5-092", "E5-102", "E4-009", "E4-017"), slides=(73, 74, 145, 146)),
D("he-thong", r"""Các đầu cuối quang của Starlink có thời gian liên kết hoạt động trên 99%. Mỗi năm một liên kết 99% mất bao nhiêu giờ? Nếu hai đường độc lập cùng 99% chạy song song như dự phòng 1+1 (slide 142), độ sẵn sàng là bao nhiêu?""",
  r"""Uptime trên 99% [S13]. Một năm 365 ngày: $(1 - 0{,}99) \times 365 \times 24 = 87{,}6$ giờ không hoạt động.

Dự phòng 1+1 (slide 142): mất kết nối chỉ khi **cả hai** cùng hỏng. Với giả định hai đường hỏng độc lập (giả định của bài tập): $A = 1 - 0{,}01^2 = 0{,}9999$, tức 99,99%, còn khoảng 0,88 giờ mỗi năm. Thêm một đường tăng thêm hai chữ số 9: đó là lý do của slide 131–133. Giả định độc lập thường lạc quan, vì hai đường có thể hỏng chung một nguyên nhân (ví dụ cùng một trận mưa với trạm cổng).""",
  src=("E5-039",), slides=(131, 133, 142), chk=["rel((1 - Rational(99, 100)) * 365 * 24, 87.6, 1e-6)", "same(1 - Rational(1, 100)**2, Rational(9999, 10000))", "rel(Rational(1, 10000) * 365 * 24, 0.876, 1e-6)"]),
D("dau-cuoi", r"""So sánh Starlink và FTTx/GPON (slide 155–164) như hai mạng truy nhập cho Việt Nam: chỗ nào FTTx chưa tới, và Starlink bù được gì?""",
  r"""Trong ranh giới Việt Nam, các ô Ookla mạng cố định quý 3/2026 chỉ phủ 13,95% diện tích đất [S62]. Phần còn lại (đồi núi, đảo, tàu biển) là nơi kéo cáp quang tới từng nhà tốn kém. Ví dụ: Hải Phòng lắp Starlink ở Cát Hải và Bạch Long Vĩ [S47]; chương trình xóa lõm sóng dự kiến lắp 254 bộ [S51].

Về dung lượng, FTTx thắng: sợi quang chia sẻ cho ít nhà, còn chùm tia vệ tinh chia cho mọi người trong vùng. Gói hộ gia đình Starlink tối đa 100 Mbit/s khoảng 1,1 triệu đồng mỗi tháng [S52]. Starlink hợp làm mạng truy nhập nơi PON chưa tới hoặc làm đường dự phòng.""",
  src=("E15-001", "E12-043", "E12-044", "E12-037", "E12-004"), slides=(152, 155, 157, 163)),
D("ve-tinh", r"""Vệ tinh V3 có backhaul vô tuyến 1,2 Tbps, hơn 8 lần V2, nhờ ăng-ten bốn băng Ka, E, V, W. Đây là cách tăng dung lượng nào trong các cách của mạng quang thế hệ 2 (thêm bước sóng, tăng tốc độ mỗi kênh, thêm sợi)?""",
  r"""Trang V3: bốn ăng-ten backhaul bốn băng Ka, E, V, W [S26]; dung lượng backhaul 1,2 Tbps, hơn 8 lần V2 [S26]; ăng-ten hỗ trợ 60 GHz phổ cho đường lên backhaul, gấp 4,3 lần V2 [S26].

Thêm băng tần mới là cách tương tự **thêm bước sóng** trong WDM (slide 78–80): mở rộng tổng phổ dùng được. Phổ tăng 4,3 lần mà dung lượng tăng hơn 8 lần, phần còn lại phải đến từ hiệu suất phổ hoặc tái sử dụng phổ cao hơn (suy luận của nhóm), giống việc tăng tốc độ trên mỗi bước sóng.""",
  src=("E5-103", "E5-104", "E5-105"), slides=(78, 79, 80), chk=["8 > Rational(43, 10)"]),
]
QX["L04"] = [
 ("Liên hệ đề tài", "Trạm cổng Starlink nối về PoP bằng gì? [S05, tr. 4]", "Cáp quang thuê", ["Liên kết laser giữa vệ tinh", "Viba mặt đất băng Ku", "Cáp đồng trục"], "Cấu trúc PoP giống ISP mặt đất."),
 ("Liên hệ đề tài", "8 kênh × khoảng cách tâm 250 MHz của đường xuống Ku chiếm bao nhiêu? [S02, tr. 11]", "2 000 MHz, vừa khít 10,7–12,7 GHz", ["240 MHz, một kênh", "1 024 MHz, bằng số sóng mang con", "250 MHz, một kênh cộng dải bảo vệ"], "Đây là dồn kênh theo tần số, cùng ý tưởng với WDM."),
 ("Liên hệ đề tài", "Yếu tố nào của FSO mặt đất (slide 56) biến mất với laser giữa vệ tinh?", "Mưa, sương mù và nhiễu loạn khí quyển", ["Yêu cầu bám và ngắm chùm tia giữa hai đầu", "Suy hao do khoảng cách giữa hai đầu cuối", "Giới hạn tốc độ của bộ thu quang ở đầu nhận"], "Trong chân không không có khí quyển; bám và ngắm thì khó hơn."),
 ("Liên hệ đề tài", "Hai đường độc lập, mỗi đường sẵn sàng 99%, chạy dự phòng 1+1 thì độ sẵn sàng là bao nhiêu?", "99,99%", ["99,5%", "99,9%", "98,01%"], "1 − 0,01² = 0,9999."),
]

# ------------------------------------------------------------------ L05 · SDN
DEEP["L05"] = [
D("he-thong", r"""Slide 7 so tốc độ hoạt động của ba mặt phẳng: dữ liệu, điều khiển, quản lý. Gán cho mỗi mặt phẳng một nhịp thời gian quan sát được trong hệ thống Starlink.""",
  r"""- Mặt phẳng dữ liệu: chu kỳ khung đường xuống 1/750 s, tức khoảng 1,33 ms [S02, tr. 12], mỗi ký hiệu OFDM 4,4 µs [S02, tr. 13].
- Mặt phẳng điều khiển: đường vệ tinh của người dùng được cấp lại theo các mốc cách nhau 15 s [S04, tr. 5].
- Mặt phẳng quản lý: lịch tinh vệ tinh cập nhật hằng giờ [S27, tr. 2]; phần mềm vệ tinh được cập nhật liên tục, 193 bản dựng khác nhau từ đầu 2024 [S22, tr. 3].

Ba nhịp cách nhau nhiều bậc độ lớn, đúng tinh thần slide 7: dữ liệu nhanh nhất, quản lý chậm nhất.""",
  src=("E2-014", "E2-013", "E3-023", "E5-110", "E5-075"), slides=(2, 4, 5, 6, 7), chk=["rel(Rational(1, 750) * 1000, 1.333, 1e-3)"]),
D("he-thong", r"""S04 thấy các mốc 15 s trùng nhau ở Edinburgh và Munich dù hai nơi thuộc PoP khác nhau. Vì sao kết quả này gợi ý một kiểu điều khiển giống SDN (controller tập trung, slide 8–15) hơn là điều khiển phân tán (slide 10)?""",
  r"""S04: đo đồng thời ở Edinburgh và Munich (khác PoP, không thể chung vệ tinh), các mốc 15 s trùng nhau, nên lịch được điều phối toàn cầu, không theo từng dish hay vệ tinh [S04, tr. 7]. Cơ chế "bộ lập lịch toàn cầu cấp lại đường người dùng–vệ tinh–trạm cổng mỗi 15 s" là **giả thuyết** của tác giả [S04, tr. 7].

Nếu mỗi vệ tinh tự quyết như router phân tán, không có lý do gì các ranh giới trùng nhau trên toàn cầu. Một nhịp chung toàn cầu giống một controller logic tập trung tính lịch cho cả mạng rồi đẩy xuống thiết bị: đúng kiến trúc slide 13 (app, controller, thiết bị chuyển tiếp).""",
  src=("E3-024", "E3-032"), slides=(8, 10, 13, 15)),
D("ve-tinh", r"""Trong OpenFlow, gói không khớp luật nào được gửi lên controller (slide 33). Nếu controller ở mặt đất và vệ tinh bay ở 485 km, một vòng hỏi–đáp tốn ít nhất bao nhiêu ms? Từ đó, nên cài luật kiểu phản ứng hay chủ động?""",
  r"""Vệ tinh ngay trên đầu ở 485 km [S20]: một chiều tối thiểu $485/299\,792{,}458 \approx 1{,}62$ ms, khứ hồi $\approx 3{,}24$ ms, chưa kể xử lý, hàng đợi và trường hợp vệ tinh xa trạm cổng phải qua laser. Trong 3,24 ms, một kênh 240 MHz [S02, tr. 11] đã phát khoảng 2,4 khung 1/750 s [S02, tr. 12].

Kiểu phản ứng (mỗi luồng mới hỏi controller) sẽ làm trễ mọi luồng đầu tiên. Vì chuyển động vệ tinh biết trước (lịch tinh cập nhật hằng giờ [S27, tr. 2]), cách hợp lý là **chủ động**: tính trước và cài luật theo từng khe thời gian (suy luận của nhóm, khớp giả thuyết lịch 15 s của S04 [S04, tr. 7]).""",
  src=("E1-024", "E2-006", "E2-014", "E5-110", "E3-032"), slides=(33, 35, 40), chk=["rel(Rational(485, 1) / Rational(299792458, 1000) * 1000 * 2, 3.236, 1e-3)", "rel(Rational(3236, 1000) / (Rational(1, 750) * 1000), 2.43, 2e-3)"]),
D("dau-cuoi", r"""Một chùm tia vệ tinh phục vụ nhiều dish cùng lúc. Nếu coi "cấp cho dish X kênh Y của chùm Z trong 15 s" là một flow entry, thì trường match, action, counter và timeout tương ứng với gì (slide 21–22, 29–30)?""",
  r"""Một vệ tinh nối nhiều thiết bị cùng lúc và cấp khung vô tuyến cho các thiết bị được gán [S31, tr. 2]; mảng pha V2 hỗ trợ 192 chùm đường xuống và 144 chùm đường lên [S26]. S04 gợi ý Starlink gán vệ tinh (hoặc tần số) mới cho terminal mỗi 15 s [S04, tr. 7].

Ánh xạ (suy luận của nhóm, để hiểu khái niệm):
- match: định danh dish (như địa chỉ nguồn);
- action: chùm, kênh tần số và khe thời gian được cấp (như "chuyển tới cổng");
- counter: số byte, số khung đã phục vụ, dùng tính cước theo dữ liệu cho doanh nghiệp [S52];
- hard timeout: 15 s, hết khe thì luật hết hiệu lực và lịch mới thay thế.""",
  src=("E7-051", "E5-107", "E3-031", "E12-006"), slides=(21, 22, 29, 30)),
D("he-thong", r"""Controller SDN thường có module ứng dụng chính sách (slide 14–17). Giấy phép FCC ràng buộc ở băng Ku không được dùng quá 8 chùm tia cùng tần số từ vệ tinh Gen2 vào cùng một vùng. Ràng buộc này nên nằm ở đâu trong kiến trúc SDN?""",
  r"""Điều kiện giấy phép: ở băng Ku SpaceX không được dùng quá 8 chùm tia Gen2 cùng tần số vào cùng vùng hoặc vùng chồng lấn [S12, tr. 8].

Trong kiến trúc slide 13–17, đây là **ràng buộc chính sách** mà ứng dụng lập lịch (lớp app) phải tôn trọng khi tính lịch cấp chùm. Controller nhận lịch, kiểm tra nhất quán rồi đẩy xuống thiết bị qua giao diện southbound (slide 18–19). Nếu ràng buộc chỉ cài trong từng vệ tinh, hai vệ tinh khác nhau có thể cùng chiếu một tần số vào một vùng mà không biết nhau: lý do nên đặt ở lớp tập trung (suy luận của nhóm).""",
  src=("E1-103",), slides=(13, 14, 17, 18)),
D("mat-dat", r"""Slide 46–47 ghép miền SDN với mạng IP qua BGP. Ở Starlink, đâu là "biên" giữa phần điều khiển kiểu tập trung và Internet IP, và Starlink quảng bá ra ngoài bằng gì?""",
  r"""PoP là nơi mạng Starlink gặp Internet; Starlink vận hành mạng xương sống AS14593 và nối với ISP, CDN tại điểm trao đổi Internet [S05, tr. 4]. Phía trong là đoạn vệ tinh có lịch điều phối toàn cầu [S04, tr. 7]; phía ngoài là Internet chạy BGP. Đúng mô hình slide 46: miền SDN bên trong, BGP ở biên để trao đổi đường đi với mạng IP.""",
  src=("E3-040", "E3-024"), slides=(46, 47)),
D("dau-cuoi", r"""FPT giới thiệu giải pháp Starlink cho doanh nghiệp kết hợp với SD-WAN và quản trị băng thông tập trung nhiều địa điểm. SD-WAN dùng ý tưởng nào của SDN?""",
  r"""Giải pháp kết hợp với thiết bị định tuyến, chuyển mạch, SD-WAN, điện toán đám mây [S46]; có công cụ Skygate Dashboard quản trị băng thông tập trung nhiều địa điểm [S45].

SD-WAN tách quyết định "gửi luồng nào qua đường nào" (cáp quang, 4G, Starlink) ra một bộ điều khiển trung tâm, còn thiết bị ở các chi nhánh chỉ thực thi: đúng ý tách mặt phẳng điều khiển khỏi mặt phẳng dữ liệu (slide 8, 13). Ví dụ: đặt luật "video họp đi qua cáp quang; khi cáp đứt, chuyển sang Starlink" ở bộ điều khiển rồi đẩy xuống mọi chi nhánh.""",
  src=("E12-025", "E12-024"), slides=(8, 13, 48)),
D("ve-tinh", r"""Vì sao có thể nói vệ tinh Starlink là "thiết bị chuyển tiếp được lập trình bằng phần mềm"? Dẫn hai bằng chứng về việc phần mềm vệ tinh và thiết bị được cập nhật từ mặt đất.""",
  r"""- Từ đầu năm 2024 Starlink đã triển khai và thử 193 bản dựng phần mềm vệ tinh khác nhau [S22, tr. 3].
- Thiết bị đo của WetLinks chạy phần sụn mới nhất do Starlink đẩy xuống [S07, tr. 3].
- Mức tiêu thụ điện của chảo giảm từ trung bình 105 W (đo 2021) xuống khoảng 56,3 W, S06 cho là nhờ tối ưu phần sụn [S06, tr. 7].

Đúng tinh thần slide 11: nút đơn giản, hành vi do phần mềm điều khiển quyết định và thay đổi được mà không đổi phần cứng.""",
  src=("E5-075", "E4-055", "E4-029", "E4-030"), slides=(9, 11, 20)),
]
QX["L05"] = [
 ("Liên hệ đề tài", "Nhịp 15 s trùng nhau ở Edinburgh và Munich gợi ý điều gì? [S04, tr. 7]", "Lịch được điều phối toàn cầu, giống controller tập trung", ["Mỗi vệ tinh tự chọn lịch riêng theo vị trí của nó", "Hai nơi đo dùng chung một vệ tinh phục vụ duy nhất", "Mỗi dish tự đồng bộ bằng GPS rồi tự quyết lịch đổi"], "S04: khác PoP, không thể chung vệ tinh; đây là giả thuyết của tác giả."),
 ("Liên hệ đề tài", "Controller ở mặt đất, vệ tinh ở 485 km: khứ hồi lan truyền tối thiểu khoảng bao nhiêu?", "Khoảng 3,2 ms", ["Khoảng 0,3 ms", "Khoảng 32 ms", "Khoảng 15 s"], "2 × 485 km / c ≈ 3,24 ms."),
 ("Liên hệ đề tài", "Ràng buộc FCC \"không quá 8 chùm Ku cùng tần số vào một vùng\" nên đặt ở đâu trong kiến trúc SDN? [S12, tr. 8]", "Ứng dụng lập lịch ở lớp trên controller", ["Trong phần mềm của từng vệ tinh riêng lẻ", "Trong dish của từng người dùng ở mặt đất", "Trong bảng flow của router Wi-Fi trong nhà"], "Chỉ lớp tập trung thấy được mọi vệ tinh cùng lúc."),
]

# ------------------------------------------------------------------ L04 (tiếp) · Mô hình trạm phát, trạm thu
DEEP["L04"] += [
D("tram-cong", r"""Vẽ chuỗi "phát – kênh – thu" của slide 24 cho một gói đi từ Internet xuống máy người dùng Starlink, và chiều ngược lại. Mỗi chặng dùng băng tần nào? Vì sao đường trạm cổng và đường người dùng dùng băng khác nhau?""",
  r"""Băng tần theo S07 [S07, tr. 2]:
- Xuống: trạm cổng phát lên vệ tinh băng Ka 27,5–29,1 và 29,5–30 GHz; vệ tinh phát xuống dish băng Ku 10,7–12,7 GHz.
- Lên: dish phát lên vệ tinh băng Ku 14,0–14,5 GHz; vệ tinh phát xuống trạm cổng băng Ka 17,8–18,6 GHz.

Mỗi vệ tinh có 5 ăng-ten mảng pha băng Ku cho người dùng và 3 ăng-ten hai băng (Ka và E) [S16, tr. 2]. Tách băng (suy luận của nhóm): vệ tinh vừa thu vừa phát cùng lúc, tách tần số giúp máy phát không gây nhiễu chính máy thu của nó, và mỗi loại liên kết dùng ăng-ten tối ưu riêng: chùm rộng, nhiều chùm cho người dùng; chùm hẹp, độ lợi cao cho trạm cổng. Đây là cùng ý với slide 44–45: mỗi kênh một dải tần riêng.""",
  src=("E4-059", "E4-060", "E4-061", "E4-062", "E5-004"), slides=(24, 44, 45)),
D("ve-tinh", r"""Slide 48 phân biệt bộ khuếch đại và bộ tái sinh. Một vệ tinh bent-pipe "chỉ chuyển tiếp" giống loại nào? Vệ tinh có laser giữa vệ tinh thì sao? Từ đó giải thích nhiễu tích lũy thế nào trên đường lên + xuống.""",
  r"""S06 mô tả vệ tinh đang nối với chảo đóng vai trò **bộ lặp**, chuyển tiếp tín hiệu xuống trạm mặt đất [S06, tr. 3]: giống bộ khuếch đại (như EDFA, slide 49), khuếch đại cả tín hiệu lẫn nhiễu thu được ở đường lên. Nhiễu đường lên và đường xuống cộng dồn tại máy thu cuối.

Bộ tái sinh giải điều chế, quyết định bit rồi phát lại tín hiệu sạch: nhiễu đường lên bị "cắt" tại vệ tinh, hai đường có quỹ đường truyền riêng. 3GPP gọi đó là tải trọng tái sinh (giải điều chế, giải mã, chuyển mạch hoặc định tuyến) và nêu liên kết giữa vệ tinh cần tải trọng tái sinh [S34, tr. 16]. Vậy vệ tinh Starlink có laser phải tái sinh ít nhất với lưu lượng đi qua laser; bài S06 cũng nói vệ tinh xử lý số ở băng Ku và Ka [S06, tr. 2].""",
  src=("E4-023", "E7-038", "E7-039", "E4-022"), slides=(48, 49)),
D("dau-cuoi", r"""Vì sao trạm cổng dùng ăng-ten parabol còn thiết bị người dùng dùng mảng pha điện tử? So sánh với lựa chọn nguồn phát LED và laser ở slide 32–35 (chùm rộng hay hẹp, đắt hay rẻ).""",
  r"""SpaceX gọi trạm theo loại ăng-ten: mảng pha cho băng Ku và Ka; parabol cho băng Ka, V và W [S17, tr. 14]. Bảy trạm cổng ở Anh dùng parabol băng Ka [S14, tr. 2]; trạm cổng E-band dùng chùm hẹp, độ lợi cao, góc ngẩng tối thiểu cao, búp phụ thấp [S14, tr. 2]. Thiết bị Standard dùng mảng pha điện tử, trường nhìn 110° [S16, tr. 3].

Suy luận của nhóm:
- Trạm cổng cố định, mang lưu lượng của hàng nghìn người: cần độ lợi tối đa cho mỗi vệ tinh, nên mỗi ăng-ten parabol bám một vệ tinh (Mỹ có hơn 100 địa điểm với hơn 1 500 ăng-ten [S25, tr. 3]).
- Thiết bị người dùng phải rẻ, không có động cơ, đổi vệ tinh mỗi 15 s: lái chùm bằng điện tử là hợp lý.

Giống slide 32–35: laser cho chùm hẹp, mạnh nhưng đắt; LED rẻ, chùm rộng. Lựa chọn phụ thuộc vai trò của trạm.""",
  src=("E1-126", "E5-046", "E5-047", "E5-013", "E5-014", "E5-087", "E5-088"), slides=(32, 34, 35)),
D("ve-tinh", r"""Cáp quang ở slide 41 mã hóa bằng OOK: 1 bit mỗi ký hiệu. Starlink dùng 4QAM và 16QAM trên OFDM. Tính cận trên tốc độ thô của một kênh 240 MHz khi mọi ký hiệu dữ liệu đều dùng 16QAM.""",
  r"""Số liệu S02: kênh có 1 024 sóng mang con [S02, tr. 14], 4 sóng mang giữa để trống [S02, tr. 11]; khung có 302 ký hiệu, trong đó 4 ký hiệu đồng bộ, 298 còn lại [S02, tr. 10]; chu kỳ khung 1/750 s [S02, tr. 12]; điều chế thấy được là 4QAM và 16QAM [S02, tr. 8].

Cận trên thô = sóng mang × bit/ký hiệu × ký hiệu/khung × khung/giây:
$$1020 \times 4 \times 298 \times 750 = 911{,}88 \text{ Mbit/s}.$$
Với 4QAM là một nửa, khoảng 456 Mbit/s. Tốc độ thực thấp hơn vì còn mã sửa lỗi, ký hiệu tiêu đề và pilot. Mỗi ký hiệu QAM mang nhiều bit hơn OOK nhưng cần tỉ số tín hiệu trên nhiễu cao hơn: vì vậy hệ thống đổi điều chế theo chất lượng kênh.""",
  src=("E2-010", "E2-012", "E2-015", "E2-014", "E2-020"), slides=(38, 39, 40, 41), chk=["same(1020 * 4 * 298 * 750, 911880000)", "same(1020 * 2 * 298 * 750, 455940000)"]),
D("dau-cuoi", r"""Ở máy thu của dish, Doppler lớn nhất ở 12 GHz cỡ bao nhiêu, và so với khoảng cách giữa hai sóng mang con OFDM thì thế nào? Máy thu dựa vào đâu để bù? (Bộ thu quang ở slide 36 không gặp vấn đề này.)""",
  r"""Nhóm tự tính: Doppler lớn nhất gần đúng ở 12 GHz cho quỹ đạo 550 km, góc ngẩng 25° khoảng 253 kHz [tự tính, sổ cái E2-029]. Khoảng cách sóng mang con $= 240 \text{ MHz} / 1024 = 234{,}375$ kHz, khớp với $1/T$ khi $T = 64/15$ µs [S02, tr. 13]. Doppler **lớn hơn** một khoảng sóng mang con: không bù thì máy thu đọc nhầm sóng mang này sang sóng mang bên cạnh.

S02 diễn giải việc kẹp mỗi khung bằng các chuỗi đồng bộ ở đầu và cuối giúp thiết bị người dùng ước lượng Doppler rất chính xác [S02, tr. 13]; chuỗi PSS giống nhau trên mọi vệ tinh [S02, tr. 9]. Sợi quang không có chuyển động tương đối giữa đầu phát và đầu thu, nên bộ thu quang không phải bù Doppler.""",
  src=("E2-029", "E2-013", "E2-025", "E2-019"), slides=(36,), chk=["same(Rational(240 * 10**6, 1024), 234375)", "same(1 / (Rational(64, 15) * Rational(1, 10**6)), 234375)", "253000 > 234375"]),
D("dau-cuoi", r"""Thiết bị Standard có trường nhìn 110°. Nếu đặt nằm ngửa nhìn thẳng lên trời, nó thấy được vệ tinh có góc ngẩng thấp nhất bao nhiêu? So với góc ngẩng tối thiểu 25° mà SpaceX nêu, và với bản Performance trường nhìn 140°.""",
  r"""Trường nhìn 110° [S16, tr. 3] nghĩa là lệch tối đa 55° khỏi trục. Nằm ngửa: góc ngẩng thấp nhất $90° - 55° = 35°$. Góc ngẩng tối thiểu thiết bị người dùng có thể dùng thấp tới 25° [S17, tr. 7], nên nằm ngửa thì bỏ phí dải 25–35°. Vì vậy thiết bị được ngắm hướng (thủ công có phần mềm hỗ trợ [S16, tr. 3]): nghiêng về phía có nhiều vệ tinh. Bản Performance trường nhìn 140° [S16, tr. 4]: $90° - 70° = 20° < 25°$, nằm ngửa vẫn phủ hết.""",
  src=("E5-014", "E1-130", "E5-015", "E5-033"), slides=(31,), chk=["same(90 - Rational(110, 2), 35)", "same(90 - Rational(140, 2), 20)"]),
D("dau-cuoi", r"""Thiết kế trạm thu cho một điểm trên đảo (như Bạch Long Vĩ) chạy bằng điện mặt trời: mỗi ngày bộ Standard và bộ Mini tốn bao nhiêu điện ở mức công suất trung bình cao nhất? Pin cần bao nhiêu để chạy 12 giờ đêm?""",
  r"""Hải Phòng lắp thiết bị Starlink ở Cát Hải và Bạch Long Vĩ [S47]. Công suất trung bình: Standard 75–100 W, Mini 25–40 W [S16, tr. 3].
- Standard 100 W: $100 \times 24 = 2{,}4$ kWh/ngày; 12 giờ đêm cần $1{,}2$ kWh.
- Mini 40 W: $0{,}96$ kWh/ngày; đêm cần $0{,}48$ kWh.

Đo thực tế bộ chảo trung bình khoảng 56,3 W, nhưng có lúc tới 144,5 W [S06, tr. 7]; chế độ tan tuyết trung bình 146,3 W [S06, tr. 7] (Việt Nam không cần). Thiết kế nên lấy mức cao để dư, cộng hao hụt của bộ đổi điện.""",
  src=("E12-043", "E12-044", "E5-016", "E5-031", "E4-029", "E4-031"), slides=(24,), chk=["same(100 * 24, 2400)", "same(100 * 12, 1200)", "same(40 * 24, 960)", "same(40 * 12, 480)"]),
D("tram-cong", r"""Với bốn trạm cổng ở Phú Thọ, Đà Nẵng và TP.HCM, liệu mọi nơi trên đất liền Việt Nam có dùng được bent-pipe (dish và trạm cổng cùng thấy một vệ tinh)? Mỗi vệ tinh phủ một vùng bán kính bao nhiêu?""",
  r"""Bốn trạm cổng: Tăng Nhơn Phú, Tân Thuận (TP.HCM), Bình Nguyên (Phú Thọ), Liên Chiểu (Đà Nẵng) [S53]. Một vệ tinh ở 485 km với góc ngẩng tối thiểu 25° phủ vùng bán kính khoảng 848 km [S20]. Mô phỏng của nhóm trên mẫu 4 giờ: 100% thời gian, mọi điểm lưới có ít nhất một vệ tinh vừa thấy người dùng vừa thấy một trong 4 trạm cổng (giả định góc ngẩng 25°) [S21].

Vậy trong mô hình, đất liền Việt Nam dùng được bent-pipe một chặng; vùng biển xa hơn (ngoài tầm cùng nhìn một vệ tinh với trạm cổng) phải nhờ laser giữa vệ tinh.""",
  src=("E12-008", "E12-009", "E16-041", "E15-007"), slides=(57,)),
D("tram-cong", r"""Giai đoạn thí điểm ở Việt Nam có tối đa 600 000 thiết bị đầu cuối trên 4 trạm cổng. Nếu chia đều, mỗi trạm cổng phục vụ bao nhiêu thiết bị? Starlink có những cách nào để tăng dung lượng một trạm cổng?""",
  r"""Giai đoạn đầu chạy trên 4 trạm cổng và tối đa 600 000 thiết bị [S52]: chia đều $600\,000 / 4 = 150\,000$ thiết bị mỗi trạm (không phải ai cũng dùng cùng lúc).

Cách tăng dung lượng theo hồ sơ của Starlink:
- thêm băng E (71–76/81–86 GHz) cho trạm cổng [S14, tr. 1]; Starlink dự kiến điều này tăng 20% dung lượng dùng được của vệ tinh v2-Mini [S14, tr. 4];
- thêm trạm và ăng-ten (Mỹ có hơn 100 địa điểm, hơn 1 500 ăng-ten [S25, tr. 3]);
- cải thiện thuật toán xếp hàng trên liên kết trạm cổng lên vệ tinh [S22, tr. 2].

Giống mạng quang: thêm bước sóng (băng mới), thêm sợi (trạm mới), dùng tốt hơn cái đang có.""",
  src=("E12-007", "E5-043", "E5-054", "E5-087", "E5-088", "E5-072"), slides=(78, 79), chk=["same(Rational(600000, 4), 150000)"]),
]
QX["L04"] += [
 ("Liên hệ đề tài", "Vì sao trạm cổng dùng ăng-ten parabol còn người dùng dùng mảng pha? [S17, tr. 14]", "Trạm cổng cần độ lợi cao, người dùng cần rẻ và lái chùm điện tử", ["Vì ăng-ten parabol chỉ thu được băng Ku, không thu được Ka", "Vì mảng pha không phát được băng Ka lên vệ tinh Starlink", "Vì người dùng không được cấp phép dùng ăng-ten parabol"], "Giống chọn laser hay LED theo vai trò của trạm (slide 32–35)."),
 ("Liên hệ đề tài", "Doppler cỡ 253 kHz so với khoảng cách sóng mang con 234,375 kHz thì sao?", "Lớn hơn một khoảng sóng mang con, nên máy thu phải bù", ["Nhỏ hơn nhiều so với khoảng sóng mang con, có thể bỏ qua", "Bằng đúng một khoảng sóng mang con nên tự triệt tiêu", "Không liên quan, vì OFDM vốn miễn nhiễm với Doppler"], "240 MHz / 1024 = 234,375 kHz; chuỗi đồng bộ đầu, cuối khung giúp ước lượng [S02, tr. 13]."),
 ("Liên hệ đề tài", "Vệ tinh bent-pipe chỉ chuyển tiếp giống thiết bị nào ở slide 48?", "Bộ khuếch đại: khuếch đại cả tín hiệu lẫn nhiễu", ["Bộ tái sinh: giải điều chế và quyết định lại từng bit", "Bộ ghép kênh WDM: gộp nhiều bước sóng vào một sợi", "Bộ chuyển đổi bước sóng: đổi kênh trước khi phát lại"], "S06: vệ tinh đóng vai trò bộ lặp [S06, tr. 3]."),
]
