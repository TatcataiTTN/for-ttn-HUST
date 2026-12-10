# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 13: ghi "output luôn âm"; đúng ra là đầu vào (tiền kích hoạt) của ReLU luôn âm nên đầu ra luôn bằng 0.
# LỖI NGUỒN: slide 35-37: ghi "γ = σ, β = μ" thì khôi phục hàm đồng nhất; chính xác là γ = sqrt(σ² + ε), β = μ.
# LỖI NGUỒN: slide 27-28: ghi "dL/dW = 0"; đúng ra là gradient xấp xỉ 0 (rất nhỏ), không bằng 0 tuyệt đối.
from lec_lib import S, Q

LECTURE = dict(
    id="L03", title="Huấn luyện mạng nơ-ron (phần 1)", en_title="Training Neural Networks (part 1)",
    note="HocSau_Chuong04_Huan_luyen_mang_no_ron.pdf",
    note_pages="Chương 4, mục 4.1 (hàm kích hoạt), 4.2 (tiền xử lý dữ liệu), 4.3 (khởi tạo trọng số), 4.4 (các kỹ thuật chuẩn hóa)",
    intro=r"""Bài gồm bốn phần: slide 3-19 so sánh các hàm kích hoạt (sigmoid, tanh, ReLU và các biến thể); slide 20-23 tiền xử lý dữ liệu; slide 24-32 khởi tạo trọng số (Xavier, He); slide 33-44 các lớp chuẩn hóa (Batch Norm, Layer Norm, Instance Norm, Group Norm).
Học xong cần giải thích được vì sao sigmoid gây gradient suy biến và vì sao đầu ra không tâm 0 làm cập nhật zig-zag, hiện tượng ReLU chết, tự suy ra phương sai khởi tạo $1/N_{in}$ và $2/N_{in}$, và viết được công thức Batch Norm khi huấn luyện lẫn khi kiểm thử.
Phần hay ra thi: đạo hàm sigmoid, công thức Xavier/He, BN lúc test dùng thống kê trượt, và so sánh BN/LN/IN/GN chuẩn hóa theo trục nào.""",
)

SLIDES = [
    S(1, "Bìa: Huấn luyện mạng nơ-ron (phần 1)",
      r"""Bài 3 mở đầu loạt bài về các kỹ thuật làm cho mạng sâu huấn luyện được: chọn hàm kích hoạt, chuẩn bị dữ liệu, khởi tạo trọng số và chuẩn hóa. Phần 2 (bài 4) sẽ nói về tốc độ học, thuật toán tối ưu và chống overfitting.""", v=1),
    S(2, "Mục lục",
      r"""Bốn mục theo đúng thứ tự một lần dựng mạng: chọn hàm kích hoạt (activation function), tiền xử lý dữ liệu (data preprocessing), khởi tạo trọng số (weight initialization), rồi chèn các lớp chuẩn hóa (normalization). Cả bốn cùng nhắm một mục tiêu: giữ cho tín hiệu và gradient không tắt dần hay bùng nổ khi đi qua nhiều lớp.""", v=1),
    S(3, "Phần 1: Hàm kích hoạt",
      r"""Slide chia phần. Hàm kích hoạt là thứ tạo ra tính phi tuyến; không có nó, chồng bao nhiêu lớp tuyến tính cũng chỉ ra một phép biến đổi tuyến tính.""", v=1),
    S(4, "Tổng quan các hàm kích hoạt",
      r"""Slide này gom đồ thị sáu hàm sẽ học: ba hàm cổ điển bên trái (sigmoid, tanh, ReLU) và ba biến thể bên phải (Leaky ReLU, Maxout, ELU). Để ý hình dạng: sigmoid và tanh phẳng ở hai đầu (sẽ gây bão hòa), còn ReLU và các biến thể tuyến tính ở phía dương.

Leaky ReLU ở đây viết $\max(0.1x, x)$, còn slide 14 viết $\max(0.01x, x)$. Hai cách đều đúng: độ dốc phía âm là một siêu tham số, $0{,}01$ là giá trị hay gặp nhất.""", v=2),
    S(5, "Hàm sigmoid và nhược điểm thứ nhất: bão hòa",
      r"""Hàm sigmoid $\sigma(x) = 1/(1+e^{-x})$ nén mọi số thực về khoảng $(0,1)$, nên từng được dùng rộng rãi: nó giống tỉ lệ bắn xung (firing rate) của nơ-ron sinh học, từ "im lặng" (gần 0) đến "bắn hết cỡ" (gần 1).

Nhìn đồ thị: khi $|x|$ lớn (khoảng ngoài $[-5, 5]$), đường cong gần như nằm ngang. Đó là vùng **bão hòa (saturation)**: đạo hàm gần 0, nên gradient truyền ngược qua nơ-ron này gần như bị triệt tiêu. Đây là nhược điểm thứ nhất, **gradient suy biến (vanishing gradient)**; slide sau phân tích bằng số.""",
      v=3, why="Ba nhược điểm của sigmoid là câu hỏi lý thuyết kinh điển, và giải thích vì sao mạng hiện đại chuyển sang ReLU."),
    S(6, "Sigmoid: gradient tại x = -10, 0, 10",
      r"""Nhìn cổng sigmoid trong đồ thị tính toán bên trái: gradient đi ngược ra là $\frac{\partial L}{\partial x} = \frac{\partial \sigma}{\partial x}\cdot\frac{\partial L}{\partial \sigma}$, tức gradient từ trên đổ về bị nhân với đạo hàm cục bộ $\sigma'(x) = \sigma(x)(1-\sigma(x))$ (đường đỏ đứt nét trong hình dưới).

Thay số cho ba câu hỏi trên slide:
- $x = -10$: $\sigma \approx 0{,}0000454$, $\sigma' \approx 0{,}0000454$; gradient gần như bị chặn hết.
- $x = 0$: $\sigma = 0{,}5$, $\sigma' = 0{,}25$; đây là giá trị đạo hàm **lớn nhất** có thể.
- $x = 10$: $\sigma \approx 0{,}99995$, $\sigma' \approx 0{,}0000454$; lại bị chặn.

Ngay cả trường hợp tốt nhất, mỗi lớp sigmoid cũng nhân gradient với tối đa $0{,}25$; qua 5 lớp còn $0{,}25^5 \approx 0{,}001$. Đó là lý do mạng sâu dùng sigmoid học rất chậm ở các lớp đầu.""",
      v=3, why="Giá trị cực đại 0,25 của đạo hàm sigmoid và phép nhân dồn qua nhiều lớp là lời giải thích định lượng của gradient suy biến, rất hay ra trắc nghiệm."),
    S(7, "Sigmoid: nhược điểm thứ hai",
      r"""Slide lặp lại slide 5, thêm dòng 2: đầu ra của sigmoid luôn dương nên trung bình khác 0 (không tâm 0, not zero-centered). Slide sau giải thích vì sao điều này hại cho việc cập nhật trọng số.""", v=1),
    S(8, "Đầu vào toàn dương và đường cập nhật zig-zag",
      r"""Xét nơ-ron $f(\sum_i w_i x_i + b)$ mà mọi đầu vào $x_i > 0$, chẳng hạn vì lớp trước dùng sigmoid. Gradient theo từng trọng số là $\frac{\partial L}{\partial w_i} = \sigma'(\cdot)\, x_i \times \text{upstream}$ (công thức dưới đáy slide, ô đỏ khoanh $x$). Thừa số $\sigma'(\cdot)$ và upstream gradient là chung cho mọi $i$, còn $x_i$ luôn dương, nên **mọi thành phần của gradient theo $w$ cùng dấu**: hoặc tất cả dương, hoặc tất cả âm.

Hình bên phải với $w$ hai chiều: hướng cập nhật chỉ được nằm trong hai góc phần tư màu xanh (cùng tăng hoặc cùng giảm). Nếu $w$ tối ưu nằm ở hướng "một thành phần tăng, một thành phần giảm" (mũi tên xanh dương), thuật toán buộc phải đi đường zig-zag màu đỏ, tốn nhiều bước hơn hẳn.

Vì vậy ta muốn dữ liệu và đầu ra các lớp có trung bình 0; đây cũng là lý do của bước trừ trung bình ở phần tiền xử lý.""",
      v=3, why="Giải thích vì sao cần đầu ra tâm 0: là lập luận gốc cho tanh, cho bước trừ trung bình dữ liệu và cho Batch Norm."),
    S(9, "Sigmoid: nhược điểm thứ ba",
      r"""Slide lặp, thêm dòng 3: tính $\exp()$ tốn kém hơn nhiều so với một phép so sánh với 0 như ReLU. Đây là nhược điểm nhỏ nhất trong ba cái; trên GPU, chi phí chính thường nằm ở phép nhân ma trận và tích chập.""", v=1),
    S(10, "Hàm tanh",
      r"""Hàm $\tanh(x) = \frac{e^x - e^{-x}}{e^x + e^{-x}}$ có hình chữ S giống sigmoid nhưng nhận giá trị trong $(-1, 1)$, nên đầu ra có trung bình 0: khắc phục được nhược điểm thứ hai. Thực ra $\tanh(x) = 2\sigma(2x) - 1$, chỉ là sigmoid được kéo giãn và dời xuống.

Đồ thị dưới cho thấy đạo hàm (đường tím) đạt cực đại 1 tại $x = 0$, lớn hơn mức $0{,}25$ của sigmoid, nhưng vẫn về gần 0 khi $|x| > 3$. Tanh vẫn bị bão hòa và gradient suy biến.""", v=2),
    S(11, "Hàm ReLU",
      r"""ReLU (Rectified Linear Unit) $f(x) = \max(0, x)$: giữ nguyên phần dương, cắt phần âm về 0.

Ưu điểm: ở vùng dương đạo hàm luôn bằng 1, không bão hòa nên gradient đi qua nguyên vẹn; tính toán chỉ là một phép so sánh. Con số "nhanh hơn khoảng 6 lần" lấy từ bài báo AlexNet (Krizhevsky và cộng sự, 2012): mạng CNN 4 lớp dùng ReLU đạt sai số huấn luyện 25% trên CIFAR-10 nhanh gấp 6 lần mạng dùng tanh.

Nhược điểm: đầu ra không âm nên trung bình khác 0 (giống sigmoid), và "một vấn đề nữa" là nơ-ron có thể chết, sẽ thấy ở hai slide sau.""",
      v=3, why="ReLU là hàm kích hoạt mặc định của CNN; ưu nhược điểm của nó là nền để hiểu mọi biến thể phía sau."),
    S(12, "ReLU: gradient tại x = -10, 0, 10",
      r"""Lặp lại câu hỏi như với sigmoid, giờ cho cổng ReLU:
- $x = -10$: đầu ra 0, đạo hàm 0, gradient bị chặn hoàn toàn.
- $x = 0$: đạo hàm không xác định; các thư viện quy ước lấy 0.
- $x = 10$: đầu ra 10, đạo hàm 1, gradient đi qua nguyên vẹn.

Khác sigmoid ở chỗ phía dương không bao giờ bão hòa; nhưng phía âm thì chặn hẳn, không chỉ "nhỏ".""", v=2),
    S(13, "ReLU chết (Dying ReLU)",
      r"""Hình "đám mây dữ liệu": mỗi nơ-ron ReLU ứng với một siêu phẳng $w^T x + b = 0$; phía mũi tên chỉ là phía nơ-ron hoạt động. Đường xanh lá cắt qua đám mây nên có dữ liệu làm nó hoạt động và nó vẫn nhận gradient (**active ReLU**). Đường đỏ nằm hẳn ngoài đám mây: với **mọi** mẫu, $w^T x + b < 0$, đầu ra luôn 0, gradient luôn 0, trọng số không bao giờ được cập nhật lại. Đó là **ReLU chết (Dying ReLU)**.

Trên slide ghi "output luôn âm", đúng ra là đầu vào của ReLU (tổng $w^T x + b$) luôn âm, còn đầu ra thì luôn bằng 0.

Nguyên nhân thường gặp: khởi tạo xấu, hoặc tốc độ học quá lớn khiến một bước cập nhật đẩy siêu phẳng văng ra ngoài dữ liệu. Cách phòng: khởi tạo bias dương nhỏ (ví dụ 0,01) và cẩn thận với tốc độ học; hoặc dùng các biến thể ở slide sau.""",
      v=3, why="Dying ReLU là câu hỏi lý thuyết rất hay gặp, và là động cơ ra đời của Leaky ReLU, PReLU, ELU."),
    S(14, "Leaky ReLU",
      r"""Leaky ReLU $f(x) = \max(0.01x, x)$: phía âm không cắt về 0 mà giữ một độ dốc nhỏ $0{,}01$ (đồ thị: tại $x = -10$, $f = -0{,}1$). Đạo hàm phía âm là $0{,}01$ chứ không phải 0, nên gradient không bao giờ tắt hẳn và nơ-ron **không chết**.

Các ưu điểm khác giữ nguyên như ReLU: không bão hòa, tính nhanh, hội tụ nhanh hơn sigmoid/tanh.""", v=2),
    S(15, "Parametric ReLU (PReLU)",
      r"""PReLU $f(x) = \max(\alpha x, x)$ tổng quát hóa Leaky ReLU: thay vì cố định $0{,}01$, hệ số $\alpha$ trở thành **tham số học được**, cập nhật bằng lan truyền ngược như trọng số ("backprop into alpha"). Trong bài báo gốc (He và cộng sự, 2015), $\alpha$ thường được học riêng cho từng kênh, nên chi phí tham số thêm vào rất nhỏ.""", v=2),
    S(16, "Exponential Linear Unit (ELU)",
      r"""ELU: $f(x) = x$ khi $x > 0$, và $f(x) = \alpha(e^x - 1)$ khi $x \le 0$. Phía âm là một đường cong mượt tiến dần về $-\alpha$ (đồ thị với $\alpha$ mặc định bằng 1 tiệm cận $-1$).

Lợi ích: giữ ưu điểm của ReLU; đầu ra có giá trị âm nên trung bình gần 0 hơn; phía âm bão hòa (khác Leaky ReLU cứ giảm tuyến tính mãi) nên đầu vào âm lớn do nhiễu không đẩy đầu ra đi quá xa, tức bền với nhiễu hơn. Đổi lại phải tính $\exp()$. Ví dụ với $\alpha = 1$: $f(-1) = e^{-1} - 1 \approx -0{,}632$.""", v=2),
    S(17, "Hàm Maxout",
      r"""Maxout lấy giá trị lớn nhất của vài hàm tuyến tính: với $n = 2$ là $\max(w_1^T x + b_1, w_2^T x + b_2)$ (Goodfellow và cộng sự, 2013). Nó không có dạng "tích vô hướng rồi qua một hàm phi tuyến" như các hàm trước; tính phi tuyến đến từ chính phép max.

Hình dưới: chọn $w_1 = 0, b_1 = 0$ thì được ReLU; chọn đường thứ nhất có độ dốc nhỏ thì được Leaky ReLU/PReLU; trường hợp tổng quát là hai đường bất kỳ. Vì luôn là tuyến tính từng khúc nên Maxout không bão hòa, không chết. Giá phải trả: số tham số mỗi nơ-ron tăng gấp đôi (gấp $n$ lần nếu lấy max của $n$ hàm).""", v=2),
    S(18, "Tóm tắt: chọn hàm kích hoạt trong thực tế",
      r"""Lời khuyên thực hành:
- Mặc định dùng ReLU, nhưng chọn tốc độ học cẩn thận (học quá mạnh dễ làm ReLU chết).
- Muốn vắt thêm chút độ chính xác thì thử Leaky ReLU, Maxout, ELU, SELU.
- Không dùng sigmoid hay tanh cho lớp ẩn của mạng sâu (sigmoid vẫn dùng ở lớp ra cho phân loại nhị phân, tanh/sigmoid vẫn có trong cổng của LSTM).

Các hàm mới: ReLU6 $= \min(6, \max(0, x))$ chặn trên ở 6, dùng trong MobileNet để hợp với tính toán số nguyên độ chính xác thấp; Swish $x\cdot\sigma(\beta x)$; Mish $x \cdot \tanh(\text{softplus}(x))$. Swish và Mish mượt, hơi âm ở phía trái, giống ReLU ở phía phải.""",
      v=3, why="Câu hỏi \"nên chọn hàm kích hoạt nào cho lớp ẩn\" rất hay ra; cần nhớ ReLU mặc định, tránh sigmoid/tanh ở lớp ẩn mạng sâu."),
    S(19, "Tóm tắt: đồ thị các hàm kích hoạt",
      r"""Đồ thị đặt chung các hàm trên khoảng $[-3, 3]$: sigmoid và tanh bị chặn, Swish và Mish nhúng nhẹ xuống dưới 0 rồi đi lên gần như ReLU, SoftPlus là phiên bản mượt của ReLU, Bent Identity không bị chặn ở cả hai phía. Slide chỉ để nhìn so sánh, không cần nhớ chi tiết.""", v=1),
    S(20, "Phần 2: Tiền xử lý dữ liệu",
      r"""Slide chia phần. Trước khi bàn đến mạng, ta chuẩn hóa chính dữ liệu đầu vào cho dễ học.""", v=1),
    S(21, "Đưa dữ liệu về trung bình 0, độ lệch chuẩn 1",
      r"""Với ma trận dữ liệu $X$ kích thước $N \times D$ (mỗi hàng một mẫu), hai bước cơ bản:
- Trừ trung bình theo từng đặc trưng: `X -= np.mean(X, axis=0)`. Hình giữa: đám mây đỏ lệch khỏi gốc được kéo về tâm (0, 0). Lợi ích trực tiếp là tránh hiện tượng gradient cùng dấu và zig-zag ở slide 8.
- Chia cho độ lệch chuẩn theo từng đặc trưng: `X /= np.std(X, axis=0)`. Hình phải: mọi trục có cùng thang đo, đặc trưng có đơn vị lớn (lương) không lấn át đặc trưng đơn vị nhỏ (tuổi).

Để ý hình phải: đám mây vẫn nghiêng, vì phép chia theo từng trục không khử được tương quan giữa các đặc trưng.

Lỗi hay gặp: trung bình và độ lệch chuẩn phải tính **trên tập huấn luyện** rồi áp nguyên cho tập validation và test, không tính lại trên tập test.""",
      v=3, why="Chuẩn hóa z-score là bước gần như bắt buộc trong mọi pipeline; câu hỏi tính trung bình trên tập nào là bẫy thường gặp."),
    S(22, "PCA và làm trắng dữ liệu (whitening)",
      r"""Đi xa hơn một bước: PCA xoay hệ trục theo các vector riêng của ma trận hiệp phương sai, sau xoay các đặc trưng không còn tương quan (hình giữa, ma trận hiệp phương sai thành ma trận chéo). Làm trắng (whitening) chia thêm mỗi trục cho căn bậc hai trị riêng tương ứng, đám mây thành hình tròn (hình phải), ma trận hiệp phương sai thành ma trận đơn vị.""", v=2),
    S(23, "Tiền xử lý ảnh trong thực tế",
      r"""Với ảnh, thường **chỉ trừ trung bình**, ví dụ CIFAR-10 ảnh $32 \times 32 \times 3$:
- Trừ ảnh trung bình (AlexNet): trung bình là một mảng $32 \times 32 \times 3$, tức 3072 số.
- Trừ trung bình theo kênh (VGGNet): chỉ 3 số, một cho mỗi kênh R, G, B.
- Trừ trung bình rồi chia độ lệch chuẩn theo kênh (ResNet): 3 trung bình và 3 độ lệch chuẩn.

PCA và whitening hầu như không dùng cho ảnh: ma trận hiệp phương sai $3072 \times 3072$ rất tốn, và mạng tích chập tự khai thác cấu trúc không gian của điểm ảnh.""", v=2),
    S(24, "Phần 3: Khởi tạo trọng số",
      r"""Slide chia phần. Câu hỏi: trước bước huấn luyện đầu tiên, nên đặt trọng số bằng bao nhiêu? (Số trang in trên slide từ đây lệch một đơn vị so với số thứ tự slide; site dùng số thứ tự.)""", v=1),
    S(25, "Khởi tạo toàn bộ trọng số bằng 0",
      r"""Nếu mọi $W = 0$ (hay mọi trọng số bằng cùng một hằng số), mọi nơ-ron trong một lớp ẩn nhận cùng đầu vào và cùng trọng số nên tính ra cùng đầu ra. Khi lan truyền ngược, chúng nhận cùng gradient, được cập nhật giống hệt nhau, và sau mỗi vòng lặp vẫn giống hệt nhau. Lớp ẩn 4 nơ-ron trong hình rốt cuộc chỉ học được một đặc trưng, lặp lại 4 lần.

Hiện tượng này gọi là **đối xứng (symmetry)**, và gradient descent không tự phá được nó. Vì vậy trọng số phải khởi tạo **ngẫu nhiên**; bias thì khởi tạo bằng 0 được, vì trọng số ngẫu nhiên đã phá đối xứng.""",
      v=3, why="\"Vì sao không khởi tạo trọng số bằng 0\" là câu hỏi lý thuyết rất hay gặp; đáp án là phá đối xứng."),
    S(26, "Ý tưởng đầu tiên: số ngẫu nhiên nhỏ",
      r"""Lấy trọng số từ phân phối Gauss trung bình 0, độ lệch chuẩn $10^{-2}$: `W = 0.01 * np.random.randn(Din, Dout)`. Cách này phá được đối xứng và chạy tạm ổn với mạng nhỏ, nhưng với mạng sâu thì hỏng, như hai thí nghiệm sau cho thấy.""", v=2),
    S(27, "Thí nghiệm: trọng số quá nhỏ làm kích hoạt tắt dần",
      r"""Đoạn code dựng mạng 6 lớp, mỗi lớp 4096 nơ-ron, kích hoạt tanh, trọng số `0.01 * randn`. Các histogram cho thấy độ lệch chuẩn của kích hoạt giảm dần: $0{,}49 \to 0{,}29 \to 0{,}18 \to 0{,}11 \to 0{,}07 \to 0{,}05$, tức các kích hoạt dồn hết về 0.

Vì sao: mỗi lớp, phương sai tín hiệu nhân với $D_{in}\cdot \mathrm{var}(w) = 4096 \times 10^{-4} \approx 0{,}41$, độ lệch chuẩn nhân khoảng $0{,}64$; qua nhiều lớp tín hiệu co lại theo cấp số nhân (khớp với tỉ số giữa các cột, khoảng $0{,}6$).

Hậu quả với gradient: theo công thức dưới slide, $\frac{\partial C}{\partial w^l_{jk}} = a^{l-1}_k \delta^l_j$; kích hoạt $a^{l-1}$ gần 0 thì gradient theo trọng số cũng gần 0. Slide ghi "dL/dW = 0", chính xác là xấp xỉ 0: mạng gần như không học.""",
      v=3, why="Thí nghiệm này cho thấy bằng số vì sao cần khởi tạo theo kích thước lớp; là nền để suy ra Xavier ở slide 29."),
    S(28, "Thí nghiệm: tăng độ lệch chuẩn thì kích hoạt bão hòa",
      r"""Thử ngược lại: tăng độ lệch chuẩn khởi tạo từ $0{,}01$ lên $0{,}05$. Lúc này mỗi lớp nhân phương sai với $4096 \times 0{,}0025 \approx 10{,}2$, độ lệch chuẩn của tổng vào tanh tăng khoảng 3,2 lần, nên tanh bị đẩy vào vùng bão hòa: histogram mọi lớp dồn về hai cột $-1$ và $+1$, độ lệch chuẩn đứng ở $0{,}85$.

Lần này kích hoạt không nhỏ, nhưng $\delta^l = ((w^{l+1})^T \delta^{l+1}) \odot \sigma'(z^l)$ chứa đạo hàm tanh, mà ở vùng bão hòa $\tanh' \approx 0$. Gradient lại xấp xỉ 0.

Hai thí nghiệm kẹp hai phía: $0{,}01$ quá nhỏ, $0{,}05$ quá lớn. Cần một quy tắc chọn đúng thang đo, đó là Xavier.""",
      v=3, why="Cặp thí nghiệm quá nhỏ / quá lớn là cách giải thích chuẩn cho vấn đề khởi tạo, hay được hỏi dưới dạng \"điều gì xảy ra nếu...\"."),
    S(29, "Khởi tạo Xavier: suy ra công thức phương sai",
      r"""Ý tưởng: chọn phương sai của trọng số sao cho **phương sai đầu ra của một lớp bằng phương sai đầu vào**, để tín hiệu không co lại hay phình ra qua các lớp (Glorot và Bengio, 2010).

Giả sử các $w_i$ độc lập cùng phân phối, các $x_i$ độc lập cùng phân phối, $w$ độc lập với $x$, và cả hai có trung bình 0. Với $y = \sum_{i=1}^{N_{in}} w_i x_i + b$:
$$\mathrm{var}(w_i x_i) = E(x_i)^2\mathrm{var}(w_i) + E(w_i)^2\mathrm{var}(x_i) + \mathrm{var}(w_i)\mathrm{var}(x_i) = \mathrm{var}(w_i)\mathrm{var}(x_i)$$
vì hai số hạng đầu (tô đỏ trên slide) bằng 0. Cộng $N_{in}$ số hạng độc lập, $b$ là hằng nên không góp phương sai: $\mathrm{var}(y) = N_{in}\,\mathrm{var}(w_i)\,\mathrm{var}(x_i)$. Muốn $\mathrm{var}(y) = \mathrm{var}(x_i)$ thì $\mathrm{var}(w_i) = 1/N_{in}$.

Lập luận tương tự cho gradient chạy ngược cho $1/N_{out}$; lấy trung bình hai yêu cầu: $\mathrm{var}(w_i) = 2/(N_{in} + N_{out})$.

Áp vào thí nghiệm trước với $N_{in} = 4096$: độ lệch chuẩn $= 1/\sqrt{4096} = 1/64 \approx 0{,}0156$, nằm giữa $0{,}01$ (quá nhỏ) và $0{,}05$ (quá lớn).""",
      v=3, why="Phép suy ra Xavier và hai công thức 1/N_in, 2/(N_in+N_out) gần như chắc chắn có trong đề, cả dạng lý thuyết lẫn dạng tính số."),
    S(30, "Khởi tạo Xavier: kết quả thí nghiệm",
      r"""Thay `W = np.random.randn(Din, Dout) / np.sqrt(Din)`, tức độ lệch chuẩn $1/\sqrt{D_{in}}$. Độ lệch chuẩn kích hoạt qua 6 lớp là $0{,}63, 0{,}49, 0{,}41, 0{,}36, 0{,}32, 0{,}30$: vẫn giảm nhẹ do tanh co tín hiệu, nhưng phân phối giữ dáng đẹp, không sập về 0, không dồn về $\pm 1$. Lớp nào cũng có gradient dùng được.""", v=2),
    S(31, "Đổi tanh sang ReLU: Xavier không còn đúng",
      r"""Giữ nguyên khởi tạo Xavier nhưng đổi kích hoạt sang ReLU. Histogram lại sập dần về 0: trung bình $0{,}39 \to 0{,}07$, độ lệch chuẩn $0{,}58 \to 0{,}10$ sau 6 lớp.

Lý do: Xavier giả định hàm kích hoạt đối xứng quanh 0 (gần tuyến tính quanh gốc như tanh). ReLU cắt bỏ nửa âm, nên trung bình mỗi lớp mất khoảng một nửa "năng lượng" tín hiệu: $\mathrm{var}(y) = \frac{N_{in}}{2}\,\mathrm{var}(w_i)\,\mathrm{var}(x_i)$. Muốn giữ phương sai thì $\frac{N_{in}}{2}\mathrm{var}(w_i) = 1$, tức $\mathrm{var}(w_i) = 2/N_{in}$, gấp đôi Xavier. Hệ số 2 đó chính là bù cho nửa bị ReLU cắt.""",
      v=3, why="Hệ số 2 phân biệt He với Xavier là chi tiết hay bị hỏi: khởi tạo nào đi với hàm kích hoạt nào."),
    S(32, "Khởi tạo He / MSRA",
      r"""Khởi tạo He (Kaiming He và cộng sự, 2015, nhóm Microsoft Research Asia nên còn gọi là MSRA): `W = np.random.randn(Din, Dout) * np.sqrt(2/Din)`, độ lệch chuẩn $\sqrt{2/D_{in}}$. Với $D_{in} = 4096$: $\sqrt{2/4096} \approx 0{,}0221$.

Kết quả: qua cả 6 lớp ReLU, trung bình đứng ở $0{,}55$-$0{,}57$ và độ lệch chuẩn ở $0{,}81$-$0{,}83$, phân phối không sập cũng không phình.

Quy tắc nhớ: tanh/sigmoid dùng Xavier ($1/N_{in}$ hoặc $2/(N_{in}+N_{out})$); ReLU và biến thể dùng He ($2/N_{in}$). Trong PyTorch tương ứng `xavier_normal_` và `kaiming_normal_`.""",
      v=3, why="He là khởi tạo mặc định cho mạng ReLU hiện đại; câu tính độ lệch chuẩn sqrt(2/D_in) là dạng bài tập thường gặp."),
    S(33, "Phần 4: Các kỹ thuật chuẩn hóa",
      r"""Slide chia phần. Khởi tạo tốt chỉ đảm bảo phân phối đẹp lúc bắt đầu; khi trọng số thay đổi trong lúc huấn luyện, phân phối lại trôi. Các lớp chuẩn hóa ép phân phối về dạng chuẩn ở mọi bước.""", v=1),
    S(34, "Batch Normalization: chuẩn hóa theo mini-batch",
      r"""Ý tưởng của Batch Normalization (BN, Ioffe và Szegedy, 2015): muốn kích hoạt có trung bình 0 và độ lệch chuẩn 1 thì cứ chuẩn hóa thẳng nó, như một lớp trong mạng: $\hat{x}^{(k)} = \frac{x^{(k)} - E[x^{(k)}]}{\sqrt{\mathrm{Var}[x^{(k)}]}}$.

Với đầu vào $x$ kích thước $N \times D$ (N mẫu trong mini-batch, D đặc trưng), hình bên trái: các mũi tên đỏ chạy dọc theo trục $N$, tức với **mỗi đặc trưng (cột) $j$**, tính:
- trung bình $\mu_j = \frac{1}{N}\sum_i x_{i,j}$ và phương sai $\sigma_j^2 = \frac{1}{N}\sum_i (x_{i,j} - \mu_j)^2$, mỗi cái là vector độ dài $D$;
- $\hat{x}_{i,j} = (x_{i,j} - \mu_j)/\sqrt{\sigma_j^2 + \varepsilon}$, kích thước vẫn $N \times D$.

$\varepsilon$ là số rất nhỏ (cỡ $10^{-5}$) để tránh chia cho 0. Mọi phép ở đây khả vi nên lan truyền ngược qua BN bình thường.""",
      v=3, why="Công thức BN khi huấn luyện, và việc thống kê được tính theo trục batch, là kiến thức bắt buộc cho mọi câu hỏi về chuẩn hóa."),
    S(35, "Batch Normalization: tham số co giãn và dịch γ, β",
      r"""Ép cứng trung bình 0, độ lệch chuẩn 1 là quá chặt: có khi lớp sau cần kích hoạt lệch hẳn một phía (chẳng hạn để tanh hoạt động ở vùng phi tuyến), ràng buộc cứng có thể làm mô hình underfit. Lối thoát: thêm hai tham số **học được** $\gamma, \beta$ (mỗi cái độ dài $D$):
$$y_{i,j} = \gamma_j \hat{x}_{i,j} + \beta_j$$
$\gamma$ chỉnh độ lớn (phương sai), $\beta$ dịch trung bình.

Nếu mạng học được $\beta = \mu$ và $\gamma = \sqrt{\sigma^2 + \varepsilon}$ (slide viết gọn là $\gamma = \sigma$) thì BN trả lại đúng đầu vào: hàm đồng nhất. Nghĩa là thêm BN không làm giảm khả năng biểu diễn; mạng tự quyết định chuẩn hóa bao nhiêu. Số tham số học được của BN là $2D$.""",
      v=3, why="Vai trò của γ, β và việc BN có thể khôi phục hàm đồng nhất là câu hỏi lý thuyết hay gặp, kèm câu đếm số tham số."),
    S(36, "Batch Normalization lúc kiểm thử: vấn đề",
      r"""Khung đỏ: $\mu_j$ và $\sigma_j^2$ được tính từ mini-batch hiện tại. Lúc kiểm thử không làm thế được: có thể chỉ có một ảnh, và dự đoán cho một ảnh không được phụ thuộc vào những ảnh khác tình cờ nằm cùng batch. Cần thống kê cố định, slide sau.""", v=2),
    S(37, "Batch Normalization lúc kiểm thử: dùng trung bình trượt",
      r"""Lời giải: trong lúc huấn luyện, giữ **trung bình trượt (running average)** của các $\mu_j$ và $\sigma_j^2$ đã gặp qua các mini-batch; lúc kiểm thử dùng hai giá trị cố định này thay cho thống kê của batch. Phần còn lại của công thức giữ nguyên.

Khi đó $\mu, \sigma^2, \gamma, \beta$ đều là hằng, nên BN chỉ còn là $y = a x + c$ với $a = \gamma/\sqrt{\sigma^2+\varepsilon}$, $c = \beta - a\mu$: **một phép biến đổi tuyến tính**. Nó gộp được (fuse) vào lớp fully-connected hay tích chập ngay trước đó bằng cách nhân trọng số với $a$ và sửa bias, nên lúc suy luận BN không tốn thêm phép tính nào.

Trong PyTorch, chuyển giữa hai chế độ bằng `model.train()` và `model.eval()`; quên `model.eval()` khi đánh giá là lỗi rất phổ biến.""",
      v=3, why="BN hành xử khác nhau giữa huấn luyện và kiểm thử: câu thi hay hỏi lúc test dùng thống kê nào, và là nguồn bug thực tế số một của BN."),
    S(38, "Batch Normalization cho mạng FC và mạng tích chập",
      r"""So sánh hai trường hợp:
- Mạng fully-connected: $x$ là $N \times D$, chuẩn hóa theo trục $N$; $\mu, \sigma, \gamma, \beta$ đều $1 \times D$.
- Mạng tích chập (Spatial Batchnorm, `BatchNorm2d`): $x$ là $N \times C \times H \times W$, chuẩn hóa theo cả ba trục $N, H, W$ (ba mũi tên đỏ); $\mu, \sigma, \gamma, \beta$ đều $1 \times C \times 1 \times 1$, tức **một cặp thống kê và một cặp $\gamma, \beta$ cho mỗi kênh**.

Lý do gộp cả $H, W$: một bộ lọc tích chập dùng chung cho mọi vị trí, nên mọi vị trí trong một kênh được coi như cùng một đặc trưng. Ví dụ batch 32, bản đồ đặc trưng $56 \times 56$, 64 kênh: mỗi trung bình tính trên $32 \times 56 \times 56 = 100352$ giá trị, và lớp BN có $2 \times 64 = 128$ tham số học được.""",
      v=3, why="Hình dạng của μ, σ, γ, β trong BN cho CNN là nền để so sánh với LN, IN, GN và để đếm số tham số."),
    S(39, "Batch Normalization: vị trí đặt trong mạng",
      r"""BN thường đặt ngay sau lớp fully-connected hoặc tích chập và **trước** hàm phi tuyến: FC → BN → tanh → FC → BN → tanh. Như vậy đầu vào của tanh luôn có phân phối được kiểm soát, ít rơi vào vùng bão hòa. Mẹo thêm: lớp FC/conv đứng ngay trước BN không cần bias, vì phép trừ trung bình sẽ khử nó và $\beta$ đã đảm nhận việc dịch.""", v=2),
    S(40, "Batch Normalization: ưu và nhược điểm",
      r"""Ưu điểm (chữ xanh):
- Mạng sâu dễ huấn luyện hơn hẳn, gradient lưu thông tốt hơn.
- Cho phép tốc độ học cao hơn mà không phân kỳ, nên hội tụ nhanh hơn.
- Bớt nhạy với cách khởi tạo trọng số.
- Có tác dụng điều chuẩn (regularization) nhẹ: thống kê mỗi batch hơi khác nhau nên như thêm nhiễu vào kích hoạt.
- Lúc kiểm thử không tốn thêm chi phí vì gộp được vào lớp tích chập (slide 37).

Nhược điểm (chữ đỏ): hành xử khác nhau giữa huấn luyện và kiểm thử, nguồn bug rất phổ biến. Lecture note bổ sung: BN cần batch đủ lớn để thống kê ổn định; batch nhỏ (hay gặp ở phát hiện đối tượng, phân đoạn ảnh) làm thống kê nhiễu, batch size 1 thì không dùng được; BN cũng khó áp vào RNN. Những hạn chế này dẫn tới LN, IN, GN ở các slide sau.""",
      v=3, why="Danh sách ưu nhược điểm của BN là dạng câu hỏi chọn phát biểu đúng/sai rất phổ biến."),
    S(41, "Layer Normalization",
      r"""Chuẩn hóa tầng (Layer Normalization, LN; Ba, Kiros và Hinton, 2016) đổi trục: thay vì chuẩn hóa mỗi đặc trưng theo các mẫu trong batch, LN chuẩn hóa **mỗi mẫu theo tất cả đặc trưng của nó**.

So sánh hai khung xanh: với $x$ là $N \times D$, BN cho $\mu, \sigma$ kích thước $1 \times D$ (mũi tên dọc theo $N$), LN cho $\mu, \sigma$ kích thước $N \times 1$ (mũi tên dọc theo $D$). Tham số $\gamma, \beta$ của cả hai vẫn là $1 \times D$.

Vì thống kê chỉ dùng chính mẫu đó nên LN không phụ thuộc kích thước batch và **hành xử giống hệt khi huấn luyện và kiểm thử**, không cần trung bình trượt. LN dùng được trong mạng hồi quy (RNN), và là lớp chuẩn hóa chuẩn của Transformer.""",
      v=3, why="Phân biệt BN và LN theo trục chuẩn hóa là câu thi rất hay gặp; LN là thành phần của Transformer ở các bài sau."),
    S(42, "Instance Normalization",
      r"""Chuẩn hóa mẫu (Instance Normalization, IN) cho mạng tích chập: với $x$ là $N \times C \times H \times W$, IN chỉ chuẩn hóa theo $H, W$ (hai mũi tên đỏ), nên $\mu, \sigma$ có kích thước $N \times C \times 1 \times 1$: **mỗi mẫu, mỗi kênh** một cặp thống kê. So với BN (bên trái, $1 \times C \times 1 \times 1$), IN bỏ trục $N$ khỏi phép lấy trung bình.

Giống LN, IN không phụ thuộc batch nên hành xử như nhau khi huấn luyện và kiểm thử. IN xóa thông tin về độ tương phản, độ sáng riêng của từng ảnh, nên hay dùng trong chuyển đổi phong cách ảnh (style transfer).""", v=2),
    S(43, "So sánh các lớp chuẩn hóa",
      r"""Ba khối lập phương có trục $N$ (mẫu), $C$ (kênh), và $H, W$ gộp làm một trục. Phần tô xanh là tập giá trị được dùng chung một trung bình và một phương sai:
- **Batch Norm**: một kênh, trải trên mọi mẫu và mọi vị trí. Phụ thuộc batch.
- **Layer Norm**: một mẫu, trải trên mọi kênh và mọi vị trí.
- **Instance Norm**: một mẫu, một kênh, trải trên mọi vị trí.

Cách nhớ: cả ba đều lấy trung bình trên $H, W$; khác nhau ở chỗ có gộp thêm trục $N$ (BN), gộp thêm trục $C$ (LN), hay không gộp gì thêm (IN). Chỉ BN dùng trục batch, nên chỉ BN cần trung bình trượt khi kiểm thử.""",
      v=3, why="Hình khối lập phương này là cách hỏi chuẩn để phân biệt các lớp chuẩn hóa; nhìn hình phải gọi đúng tên."),
    S(44, "Group Normalization",
      r"""Chuẩn hóa nhóm (Group Normalization, GN; Wu và He, 2018) thêm khối thứ tư: chia $C$ kênh thành $G$ nhóm, mỗi mẫu, mỗi nhóm kênh chuẩn hóa riêng (phần tô xanh gồm vài kênh liền nhau của một mẫu). GN là trung gian giữa LN và IN: $G = 1$ thì thành LN, $G = C$ thì thành IN.

GN không phụ thuộc batch size nên ổn định cả khi batch rất nhỏ, thay BN tốt trong phát hiện đối tượng và phân đoạn ảnh, nơi ảnh lớn chỉ cho phép vài ảnh mỗi batch.""", v=2),
    S(45, "Tài liệu tham khảo",
      r"""Hai nguồn chính: bài giảng CS231n của Stanford (phần lớn hình và thí nghiệm khởi tạo lấy từ đây) và một bài viết giải thích khởi tạo Xavier. Muốn đọc kỹ hơn bằng tiếng Việt, xem Chương 4 lecture note của môn.""", v=1),
]

QUESTIONS = [
    Q(r"Giá trị lớn nhất của đạo hàm hàm sigmoid $\sigma'(x) = \sigma(x)(1-\sigma(x))$ là bao nhiêu và đạt tại đâu?",
      "0,25 tại x = 0", ["1 tại x = 0", "0,5 tại x = 0", "0,25 tại x = 1"],
      r"Tại $x = 0$, $\sigma = 0{,}5$ nên $\sigma' = 0{,}5 \times 0{,}5 = 0{,}25$; đây là cực đại. Giá trị 1 là đạo hàm cực đại của tanh, còn 0,5 là giá trị của chính $\sigma(0)$.",
      slide=6, chk="abs((1/(1+exp(0)))*(1-1/(1+exp(0))) - 0.25) < 1e-12"),
    Q(r"Một lớp fully-connected có $N_{in} = 256$, $N_{out} = 768$. Theo khởi tạo Xavier dạng trung bình $\mathrm{var}(w) = 2/(N_{in}+N_{out})$, phương sai trọng số là?",
      "1/512", ["1/256", "1/768", "1/1024"],
      r"$2/(256+768) = 2/1024 = 1/512$. Đáp án 1/256 chỉ dùng $N_{in}$, 1/768 chỉ dùng $N_{out}$, còn 1/1024 quên hệ số 2 ở tử.",
      slide=29, chk="2/(256+768) == 1/512"),
    Q(r"Lớp dùng ReLU có $D_{in} = 512$. Theo khởi tạo He, độ lệch chuẩn của trọng số là?",
      "0,0625", ["0,0442", "0,0039", "0,125"],
      r"He: $\mathrm{std} = \sqrt{2/D_{in}} = \sqrt{2/512} = \sqrt{1/256} = 0{,}0625$. 0,0442 là $\sqrt{1/512}$ (Xavier, thiếu hệ số 2); 0,0039 là phương sai $2/512$ chứ chưa lấy căn.",
      slide=32, chk="abs(sqrt(2/512) - 0.0625) < 1e-12"),
    Q(r"Lớp `BatchNorm2d` đặt sau một lớp tích chập cho đầu ra 64 kênh. Lớp BN này có bao nhiêu tham số **học được**?",
      "128", ["64", "256", "Phụ thuộc vào kích thước batch N"],
      r"Mỗi kênh có một $\gamma$ và một $\beta$: $2 \times 64 = 128$. Trung bình và phương sai trượt cũng được lưu nhưng không học bằng gradient, nên 256 là đếm thừa; số tham số không phụ thuộc $N$.",
      slide=38, chk="2*64 == 128"),
    Q(r"Với Leaky ReLU $f(x) = \max(0.01x, x)$, tại $x = -5$ giá trị hàm và đạo hàm lần lượt là?",
      "−0,05 và 0,01", ["0 và 0", "−5 và 1", "−0,05 và 0"],
      r"Với $x < 0$, $0{,}01x > x$ nên $f(-5) = -0{,}05$ và đạo hàm là 0,01. Đáp án '0 và 0' là của ReLU thường; chính độ dốc 0,01 khác 0 giúp nơ-ron không chết.",
      slide=14, chk="abs(max(0.01*-5, -5) + 0.05) < 1e-12"),
    Q("Nếu khởi tạo toàn bộ trọng số của mạng bằng 0, điều gì xảy ra trong lúc huấn luyện?",
      "Mọi nơ-ron trong một lớp nhận cùng gradient, cập nhật như nhau, không phá được đối xứng",
      ["Gradient bùng nổ ngay từ bước đầu vì sai số tích lũy qua nhiều lớp liên tiếp",
       "Mạng hội tụ nhanh hơn vì xuất phát đúng tại cực tiểu của hàm mất mát",
       "Chỉ lớp đầu ra bị ảnh hưởng, các lớp ẩn vẫn học được các đặc trưng khác nhau"],
      "Trọng số giống nhau thì đầu ra và gradient của các nơ-ron cùng lớp giống nhau, nên chúng mãi giống nhau (đối xứng). Khởi tạo 0 không gây bùng nổ và không phải cực tiểu.",
      slide=25),
    Q("Vì sao đầu vào toàn dương (ví dụ đầu ra của lớp sigmoid trước đó) làm việc cập nhật trọng số kém hiệu quả?",
      "Mọi thành phần gradient theo w của nơ-ron cùng dấu, nên đường cập nhật phải đi zig-zag",
      ["Gradient theo w luôn bằng 0 nên nơ-ron ngừng học hoàn toàn sau vài bước đầu",
       "Gradient theo w đổi dấu ngẫu nhiên giữa các bước nên tốc độ học bị nhân đôi",
       "Đầu ra bị chặn trong khoảng [0, 1] nên hàm mất mát trở thành hàm không lồi"],
      r"$\partial L/\partial w_i = (\text{chung}) \times x_i$ với $x_i > 0$, nên mọi thành phần cùng dấu; muốn đi theo hướng có thành phần tăng, thành phần giảm thì phải zig-zag. Gradient không bằng 0 và không đổi dấu ngẫu nhiên.",
      slide=8),
    Q("Khi kiểm thử (test time), lớp Batch Normalization dùng trung bình và phương sai nào?",
      "Trung bình trượt của μ và σ² đã tích lũy trong suốt quá trình huấn luyện",
      ["Trung bình và phương sai tính trên chính batch kiểm thử đang đưa vào mạng",
       "Không dùng gì cả, lớp BN bị bỏ hẳn vì γ và β chỉ có tác dụng khi huấn luyện",
       "Trung bình và phương sai tính lại trên toàn bộ tập kiểm thử trước khi dự đoán"],
      "Lúc test, dự đoán không được phụ thuộc các mẫu khác trong batch, nên BN dùng thống kê trượt cố định lấy từ huấn luyện; khi đó BN là một phép biến đổi tuyến tính. Tính thống kê trên tập test là rò rỉ dữ liệu và làm kết quả phụ thuộc batch.",
      slide=37),
    Q(r"Với đầu vào $x$ kích thước $N \times D$, Layer Normalization tính $\mu, \sigma$ có kích thước nào?",
      "N × 1: mỗi mẫu một cặp μ, σ tính trên D đặc trưng của nó",
      ["1 × D: mỗi đặc trưng một cặp μ, σ tính trên N mẫu của batch",
       "1 × 1: một cặp μ, σ chung cho toàn bộ các phần tử của batch",
       "N × D: mỗi phần tử một cặp μ, σ riêng không gộp theo trục nào"],
      r"LN chuẩn hóa mỗi mẫu theo các đặc trưng của nó nên thống kê là $N \times 1$; $1 \times D$ là của Batch Norm. Vì không dùng trục batch, LN hành xử như nhau khi huấn luyện và kiểm thử.",
      slide=41),
    Q("Group Normalization chia C kênh thành G nhóm. Phát biểu nào đúng?",
      "Với G = 1, GN trùng Layer Norm; với G = C, GN trùng Instance Norm",
      ["Với G = 1, GN trùng Instance Norm; với G = C, GN trùng Layer Norm",
       "Với G = 1, GN trùng Batch Norm; với G = C, GN trùng Layer Norm",
       "Với G = N, GN trùng Batch Norm; với G = C, GN trùng Instance Norm"],
      "Một nhóm chứa mọi kênh thì GN chuẩn hóa mỗi mẫu trên toàn bộ C, H, W, chính là LN; mỗi nhóm một kênh thì thành IN. GN không bao giờ gộp trục batch nên không trùng BN.",
      slide=44),
]
