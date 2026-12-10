# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 14: tiêu đề ghi "Overfiting and underfiting", dòng "Hight bias"; đúng chính tả là overfitting, underfitting, high bias.
# LỖI NGUỒN: slide 15: "Artifacial neural networks"; đúng là "Artificial".
# LỖI NGUỒN: slide 33: phát biểu "any bounded continuous function"; định lý Cybenko/Hornik nói về hàm liên tục trên một miền đóng và bị chặn (tập compact) của R^n, không phải mọi hàm liên tục bị chặn trên toàn R^n.
# LỖI NGUỒN: slide 37: "action functions"; đúng là "activation functions" (hàm kích hoạt).
# LỖI NGUỒN: slide 82: mốc SGD ghi 1952; lecture note và bài báo gốc Robbins và Monro ("A Stochastic Approximation Method") là năm 1951.
from lec_lib import S, Q

LECTURE = dict(
    id="L01", title="Giới thiệu về học sâu", en_title="Introduction to Deep Learning",
    note="HocSau_Chuong01_Gioi_thieu_ve_hoc_sau.pdf",
    note_pages="Chương 1 (học sâu là gì, vì sao bùng nổ, nhắc lại học máy: học có giám sát, học quá/học chưa đủ, độ lệch/dao động, hàm mục tiêu, tụt dốc gradient)",
    intro="""Bài mở đầu gồm bốn phần: slide 1-8 giới thiệu học phần và trả lời "học sâu là gì, vì sao cần"; slide 9-14 nhắc lại học máy (học có giám sát, tập huấn luyện/kiểm tra, độ lệch và dao động, học quá và học chưa đủ); slide 15-38 xây mạng nơ-ron nhân tạo từ perceptron, hàm kích hoạt, kiến trúc mạng, định lý xấp xỉ vạn năng, hàm mất mát và tụt dốc gradient; slide 39-77 là trọng tâm: thuật toán lan truyền ngược (back-propagation) có ví dụ mạng 2-3-2-1 tính từng tín hiệu lỗi $\\delta$, rồi SGD và mini-batch. Học xong cần viết được công thức $\\delta$ cho nơ-ron đầu ra và nơ-ron ẩn, quy tắc cập nhật $\\Delta w = \\eta\\,\\delta\\,x$, và giải thích vì sao hàm kích hoạt phải phi tuyến và khả vi. Câu thi hay rơi vào: dấu hiệu overfitting/underfitting, đạo hàm sigmoid, đếm tham số mạng, một bước cập nhật gradient, so sánh GD với SGD.""",
)

SLIDES = [
    S(1, "Bìa: Học sâu ứng dụng, bài 1", "Bài đầu tiên của học phần IT4653: giới thiệu học sâu và nền móng của nó là mạng nơ-ron nhân tạo cùng thuật toán lan truyền ngược.", v=1),
    S(2, "Thông tin học phần", "Học phần 2 tín chỉ, bắt buộc, cần học trước IT3190 Nhập môn học máy và khai phá dữ liệu. Slide và thuật ngữ bằng tiếng Anh, giảng bằng tiếng Việt, nên ta sẽ luôn ghi song song hai cách gọi.", v=1),
    S(3, "Mục tiêu và chuẩn đầu ra", "Học phần đi từ mạng nhiều tầng, cách huấn luyện và tối ưu, qua CNN, RNN (LSTM, GRU), mạng sinh dữ liệu (Autoencoder, GAN), tới ứng dụng thị giác máy và xử lý ngôn ngữ tự nhiên. Ba chuẩn đầu ra CLO1 đến CLO3 thiên về khả năng thiết kế và đưa học sâu vào tổ chức.", v=1),
    S(4, "Nội dung chín chương", "Chín chương xếp theo thứ tự: nền tảng (chương 1, 2, 4), kiến trúc (CNN, RNN, mạng sinh), phần cứng và phần mềm, rồi hai chương ứng dụng thị giác máy và ngôn ngữ. Tuần 14 và 15 dành cho báo cáo bài tập lớn nhóm.", v=1),
    S(5, "Đánh giá học phần", "Điểm quá trình 50% (tham gia học, báo cáo và thuyết trình bài tập lớn nhóm), thi cuối kỳ 50% hình thức trắc nghiệm. Điểm bài tập lớn chấm riêng từng thành viên theo bảng phân công, nên nhóm phải nộp bảng này.", v=1),
    S(6, "Tài liệu học tập", "Năm nguồn chính: sách Deep Learning của Goodfellow, Bengio, Courville; sách tương tác Dive into Deep Learning (d2l.ai); ba khoá MIT 6.S191, CMU 11-785, Stanford CS224n. Công cụ thực hành là Python trên Colab hoặc Jupyter với PyTorch, TensorFlow hay Keras. Dòng chữ lớn \"hvzfzvw\" ở cuối slide nhiều khả năng là mã lớp học trực tuyến của giảng viên, slide không giải thích.", v=1),
    S(7, "Học sâu là gì",
      """Học sâu (deep learning) là một lớp thuật toán học máy dùng nhiều tầng xếp chồng để rút trích dần các đặc trưng ở mức trừu tượng ngày càng cao từ dữ liệu thô. Hình dưới vẽ ba vòng lồng nhau: trí tuệ nhân tạo (artificial intelligence) là mọi kỹ thuật giúp máy hành xử thông minh; học máy (machine learning) là phần con học từ dữ liệu thay vì lập trình tường minh, ví dụ bộ lọc thư rác; học sâu là phần con nữa, dùng mạng nơ-ron nhân tạo, ví dụ nhận dạng chữ số viết tay.

Lecture note tóm lại một câu dễ nhớ: học sâu là nhánh của học máy dùng mạng nơ-ron nhân tạo để **trích xuất đặc trưng tự động** từ dữ liệu. Chữ "sâu" chỉ số tầng của mạng, không chỉ độ khó.""",
      v=3, why="Định nghĩa và quan hệ bao hàm AI ⊃ ML ⊃ DL là câu hỏi khái niệm gần như chắc có trong đề trắc nghiệm."),
    S(8, "Vì sao cần học sâu: tự học đặc trưng",
      """Với học máy truyền thống, bước trích chọn đặc trưng (feature engineering) làm thủ công, tách riêng khỏi bước huấn luyện, và phụ thuộc kinh nghiệm của chuyên gia lĩnh vực. Học sâu gộp hai bước: đặc trưng được học ngay từ dữ liệu trong lúc huấn luyện.

Ba ô ảnh minh hoạ điều đó trên dữ liệu khuôn mặt. Tầng đầu học các nét thẳng và cạnh (lines & edges); tầng giữa ghép cạnh thành mắt, mũi, tai; tầng cao ghép bộ phận thành cấu trúc cả khuôn mặt. Không ai lập trình sẵn "mắt trông như thế nào", mạng tự tìm ra để giảm lỗi.""",
      v=3, why="Học đặc trưng phân cấp tự động là lý do cốt lõi để chọn học sâu; ý này lặp lại ở slide ưu điểm ANN (slide 79) và ở toàn bộ chương CNN."),
    S(9, "Chia phần: vài khái niệm học máy", "Phần ngắn nhắc lại học máy: học có giám sát, quy trình chia dữ liệu, độ lệch, dao động, học quá và học chưa đủ. Đây là kiến thức nền từ IT3190, cần chắc trước khi vào mạng nơ-ron.", v=1),
    S(10, "Học có giám sát (supervised learning)",
      """Học có giám sát có hai nguyên liệu, vẽ ở hàng trên: một lớp hàm $\\mathcal{F}$ gồm các ánh xạ $f:\\mathcal{X}\\to\\mathcal{Y}$, và tập huấn luyện gồm các cặp $(x_i, y_i)$ đã có nhãn. Pha học (LEARNING) tìm một hàm $\\hat f \\in \\mathcal{F}$ sao cho $y_i \\approx \\hat f(x_i)$ trên mọi mẫu huấn luyện. Pha dự đoán (PREDICTION) đưa dữ liệu mới $x$ vào và lấy $y = \\hat f(x)$.

Với học sâu, $\\mathcal{F}$ là tập mọi hàm mà một kiến trúc mạng cố định biểu diễn được khi thay đổi trọng số; "tìm $\\hat f$" chính là tìm bộ trọng số. Cái ta thực sự cần là $\\hat f$ đúng trên dữ liệu mới, không chỉ trên tập huấn luyện.""",
      v=3, why="Khung $\\mathcal{F}$, tập huấn luyện, $\\hat f$ là ngôn ngữ chung để định nghĩa hàm mất mát, overfitting và thuật toán học ở mọi bài sau."),
    S(11, "Quy trình học máy: train, validation, test",
      """Dữ liệu lịch sử được chia làm ba: tập huấn luyện (training set) để học trọng số, tập kiểm định (validation set) để chọn siêu tham số và tối ưu mô hình (nét đứt trong sơ đồ), tập kiểm tra (test set) chỉ dùng một lần ở cuối để đo chất lượng.

Lỗi hay gặp là dùng tập kiểm tra để chỉnh siêu tham số; khi đó điểm trên test không còn khách quan vì mô hình đã gián tiếp "nhìn" thấy nó.""",
      v=2),
    S(12, "Tập huấn luyện và tập kiểm tra",
      """Hình giữa là tập vũ trụ (universal set) mà ta không bao giờ quan sát hết. Bên trái, tập huấn luyện là phần quan sát được qua thu thập dữ liệu; cả đường thẳng nét đứt lẫn đường cong đều tách đúng hai lớp ở đây. Bên phải, tập kiểm tra đến từ sử dụng thực tế, chưa từng thấy, và có những điểm lẫn vào phía bên kia.

Ý của hình: mô hình khớp hoàn hảo trên dữ liệu đã thấy chưa chắc tốt trên dữ liệu mới. Lecture note gọi đó là lý do phải có tập kiểm tra $T$ không tham gia huấn luyện để đánh giá độc lập.""",
      v=2),
    S(13, "Độ lệch (bias) và dao động (variance)",
      """Hình bia bắn cung giải thích hai khái niệm. Tâm đỏ là giá trị đúng, mỗi chấm xanh là một lần dự đoán (ví dụ của mô hình huấn luyện trên các mẫu dữ liệu khác nhau).

- Độ lệch (bias): khoảng cách giữa dự đoán trung bình và giá trị đúng. Hàng dưới có độ lệch cao: cụm chấm nằm lệch hẳn khỏi tâm.
- Dao động (variance): mức phân tán của các dự đoán quanh trung bình của chúng. Cột phải có dao động cao: chấm toả rộng.

Ô trên trái (độ lệch thấp, dao động thấp) là cái ta muốn. Ô dưới phải tệ nhất: vừa lệch vừa tản. Đừng nhầm: dao động cao không có nghĩa là sai trung bình, mà là dự đoán thiếu ổn định.""",
      v=3, why="Cặp bias/variance là nền để chẩn đoán overfitting/underfitting và chọn cách chữa (thêm dữ liệu, điều chuẩn, tăng mô hình); đề hay hỏi ô nào trên hình bia ứng với trường hợp nào."),
    S(14, "Học quá (overfitting) và học chưa đủ (underfitting)",
      """Học chưa đủ (underfitting): mô hình quá đơn giản, ví dụ đường thẳng trong ô trái hình dưới không tách được hai lớp. Dấu hiệu: lỗi cao trên **cả** tập huấn luyện lẫn tập kiểm tra; độ lệch cao, dao động thấp.

Học quá (overfitting): mô hình quá phức tạp, học thuộc cả nhiễu, như đường cong uốn lượn ở ô phải. Dấu hiệu: lỗi huấn luyện thấp nhưng lỗi kiểm tra cao; độ lệch thấp, dao động cao.

Đồ thị bên phải tóm tắt: khi độ phức tạp tăng, lỗi huấn luyện (xanh) giảm mãi, còn lỗi kiểm tra (đỏ) giảm rồi tăng lại. Mô hình tốt nằm ở đáy đường đỏ (vùng tròn xanh nhạt). Trên slide có lỗi chính tả "Overfiting", "Hight bias"; đúng là overfitting, high bias.""",
      v=3, why="Câu chẩn đoán \"lỗi train thấp, lỗi test cao là gì\" xuất hiện ở hầu hết đề thi; chương 4 (huấn luyện mạng) xây các kỹ thuật chống overfitting trên nền slide này."),
    S(15, "Chia phần: mạng nơ-ron nhân tạo (ANN)", "Phần chính của bài: mạng nơ-ron nhân tạo (artificial neural network, ANN), từ một nơ-ron tới mạng nhiều tầng. Tiêu đề slide viết \"Artifacial\", đúng là \"Artificial\".", v=1),
    S(16, "Cảm hứng sinh học: nơ-ron trong não", "Não người gồm rất nhiều nơ-ron nối với nhau; mỗi nơ-ron nhận tín hiệu từ nơ-ron khác qua khớp thần kinh (synapse). Khi tổng tín hiệu nhận được trong vài mili giây đủ lớn, nơ-ron \"phát xung\" truyền tiếp. Ý \"cộng dồn rồi vượt ngưỡng thì kích hoạt\" chính là thứ perceptron mô phỏng.", v=2),
    S(17, "Cấu tạo nơ-ron sinh học", "Hình phải gọi tên các bộ phận: sợi nhánh (dendrites) nhận xung vào thân tế bào (cell body) có nhân; sợi trục (axon) dẫn xung ra và tách thành các đầu tận cùng (axon terminals) nối sang nơ-ron khác. Khi sang mô hình toán, sợi nhánh thành các đầu vào có trọng số, thân tế bào thành phép cộng, sợi trục thành đầu ra sau hàm kích hoạt.", v=2),
    S(18, "Mô hình perceptron của Rosenblatt",
      """Perceptron (Rosenblatt, 1957) là mô hình toán đầu tiên của một nơ-ron có trọng số học được. Hình vẽ: các đầu vào $x_1,\\dots,x_N$ nhân với trọng số $w_1,\\dots,w_N$, cộng lại cùng hằng số $-T$ (ngưỡng), ra tổng $z = \\sum_i w_i x_i - T$. Sau đó qua hàm bậc thang: $y = 1$ nếu $z \\ge 0$, ngược lại $y = 0$.

Nói cách khác, nơ-ron "bắn" khi tổng có trọng số đạt ngưỡng $T$. Slide ghi "Bias $x_0 = T$": ngưỡng được coi như một đầu vào phụ cố định, nhờ đó có thể học nó như một trọng số. Ví dụ: $w=(1, 1)$, $T=1{,}5$ thì chỉ khi $x_1=x_2=1$ mới có $z=0{,}5\\ge 0$, perceptron thực hiện phép AND.""",
      v=3, why="Perceptron là đơn vị cơ bản của mọi mạng phía sau; công thức tổng có trọng số trừ ngưỡng rồi qua hàm kích hoạt lặp lại trong toàn bộ thuật toán lan truyền ngược."),
    S(19, "Tổng đầu vào (net input) và vai trò của bias",
      """Tổng đầu vào thường là hàm tuyến tính: $Net = w_0 + w_1x_1 + \\dots + w_mx_m = \\sum_{i=0}^{m} w_ix_i$, với quy ước $x_0 = 1$ để gộp bias $w_0$ vào tổng.

Vì sao cần $w_0$? Hình trái: họ đường $Net = w_1x_1$ luôn đi qua gốc toạ độ, nên dù xoay thế nào cũng không tách được chấm trắng khỏi ba chấm đen. Hình phải: thêm $w_0$ cho phép tịnh tiến đường thẳng, và giờ tách được.

Hiểu đơn giản: trọng số quyết định độ dốc, bias quyết định vị trí. Thiếu bias, mặt phân cách bị buộc đi qua gốc.""",
      v=3, why="Mẹo $x_0=1$ gộp bias vào tổng được dùng khi viết công thức gọn và khi đếm tham số (mỗi nơ-ron thêm một trọng số bias)."),
    S(20, "Hàm kích hoạt (activation function)", "Hình đặt mô hình nơ-ron lên ảnh nơ-ron sinh học: các đầu vào có trọng số đi vào nút $\\Sigma$ (thân tế bào), kết quả qua hàm kích hoạt (activation function) nằm ở vị trí sợi trục, rồi tới các nhánh đầu ra. Các slide tiếp theo xem từng loại hàm kích hoạt.", v=1),
    S(21, "Hàm giới hạn cứng (hard-limiter)",
      """Hàm giới hạn cứng là hàm bậc thang: ra 1 khi đầu vào không âm, ra 0 khi âm, $\\varphi(v) = 1$ nếu $v\\ge 0$ và $0$ nếu $v<0$. Đồ thị vẽ theo $Net$ với bước nhảy tại ngưỡng $\\theta$; hai cách viết khớp nhau khi đặt $v = Net - \\theta$.

Ba gạch đầu dòng nói tính chất: có ngưỡng, gián đoạn, đạo hàm gián đoạn (bằng 0 ở mọi nơi trừ tại ngưỡng, nơi không có đạo hàm). Vì thế không dùng được với học bằng gradient: gradient bằng 0 thì trọng số không biết nên đổi theo hướng nào.""",
      v=2),
    S(22, "Hàm logic ngưỡng (threshold logic, tuyến tính bão hoà)",
      """Hàm này nối 0 và 1 bằng một đoạn thẳng thay vì nhảy bậc: $Out = \\max(0, \\min(1, \\alpha(Net+\\theta)))$ với $\\alpha>0$. Đồ thị: bằng 0 khi $Net<-\\theta$, tăng tuyến tính tới 1 tại $Net = 1/\\alpha - \\theta$, sau đó giữ 1; độ rộng đoạn dốc là $1/\\alpha$.

Hàm liên tục nhưng đạo hàm vẫn gián đoạn tại hai điểm gấp. Ví dụ $\\alpha=0{,}5$, $\\theta=1$, $Net=0$: $\\alpha(Net+\\theta)=0{,}5$, nằm trong đoạn dốc nên $Out=0{,}5$.""",
      v=2),
    S(23, "Hàm sigmoid",
      """Sigmoid là hàm kích hoạt phổ biến nhất trong mạng kinh điển: $Out = \\dfrac{1}{1+e^{-\\alpha(Net+\\theta)}}$, đầu ra nằm trong khoảng $(0,1)$, đi qua $0{,}5$ tại $Net=-\\theta$, và $\\alpha$ điều khiển độ dốc. Khác hai hàm trước, sigmoid trơn: đạo hàm liên tục ở mọi nơi.

Đạo hàm rất gọn: với dạng chuẩn ($\\alpha=1,\\theta=0$), $\\sigma'(x) = \\sigma(x)(1-\\sigma(x))$. Tính đạo hàm chỉ cần giá trị đầu ra đã có từ lượt lan truyền tiến, không phải tính lại hàm mũ. Ví dụ $\\sigma(0)=0{,}5$ nên $\\sigma'(0)=0{,}25$, cũng là giá trị lớn nhất của đạo hàm. Khi có $\\alpha$, đạo hàm nhân thêm $\\alpha$: $\\alpha\\,\\sigma(1-\\sigma)$.""",
      v=3, why="Công thức $\\sigma'=\\sigma(1-\\sigma)$ dùng trực tiếp trong mọi phép tính $\\delta$ của lan truyền ngược và hay ra thành câu tính số; giá trị cực đại 0,25 là gốc của hiện tượng gradient tiêu biến ở chương 4."),
    S(24, "Bảng các hàm kích hoạt thường gặp",
      """Bảng (của Sebastian Raschka) gom tám hàm, mỗi hàng có công thức, mô hình dùng nó và đồ thị:

- Bậc thang (unit step/Heaviside) và dấu (sign): dùng trong biến thể perceptron, ra 0/1 hoặc $-1$/1.
- Tuyến tính $\\phi(z)=z$: Adaline, hồi quy tuyến tính.
- Tuyến tính từng khúc: giống hàm logic ngưỡng ở slide 22.
- Logistic (sigmoid) $1/(1+e^{-z})$: hồi quy logistic, mạng nhiều tầng.
- Tanh $(e^z-e^{-z})/(e^z+e^{-z})$: ra $(-1,1)$, đối xứng quanh 0.
- ReLU $\\max(0,z)$ và softplus $\\ln(1+e^z)$ (phiên bản trơn của ReLU): mạng nhiều tầng hiện đại.

ReLU là lựa chọn mặc định trong mạng sâu ngày nay: tính rẻ, đạo hàm bằng 1 khi $z>0$ nên không bị bão hoà như sigmoid.""",
      v=3, why="Câu thi hay hỏi miền giá trị (sigmoid (0,1), tanh (-1,1), ReLU [0,∞)) hoặc tính nhanh giá trị một hàm tại một điểm; bảng này là nơi gom đủ."),
    S(25, "Vai trò của tính phi tuyến",
      """Hàm kích hoạt có mục đích đưa tính phi tuyến vào mạng. Nếu mọi tầng đều tuyến tính, ghép nhiều tầng vẫn ra một phép biến đổi tuyến tính: $W_2(W_1x) = (W_2W_1)x$. Vì vậy hình trái, dù mạng lớn tới đâu, chỉ vẽ được một đường thẳng và cắt ngang cả hai lớp đỏ, xanh.

Hình phải: với hàm kích hoạt phi tuyến, mạng vẽ được biên phân lớp uốn lượn bao đúng vùng xanh. Đây là lý do một mạng sâu "thật" bắt buộc phải có hàm kích hoạt phi tuyến giữa các tầng.""",
      v=3, why="\"Bỏ hàm kích hoạt thì mạng nhiều tầng tương đương mô hình nào?\" là câu khái niệm kinh điển; đáp án là một mô hình tuyến tính."),
    S(26, "Mạng nơ-ron nhân tạo và bộ não", "Mạng sinh học có kết nối phức tạp; mạng nhân tạo đơn giản hoá bằng cách xếp nơ-ron thành tầng, nhờ đó tính song song được. ANN có khả năng học, ghi nhớ và tổng quát hoá từ dữ liệu. Năng lực của một ANN phụ thuộc bốn thứ: kiến trúc (topology), đặc tính vào/ra của từng nơ-ron (hàm kích hoạt), thuật toán học, và dữ liệu học.", v=2),
    S(27, "Kiến trúc ANN (1): các thành phần",
      """Một kiến trúc ANN được xác định bởi: số tín hiệu vào và ra, số tầng, số nơ-ron mỗi tầng, số liên kết của mỗi nơ-ron, và cách nơ-ron nối với nhau. Mạng phải có tầng vào và tầng ra; tầng ẩn có thể không có, có một hay nhiều.

Ví dụ hình phải: 3 tín hiệu vào, 1 tầng ẩn 4 nơ-ron, tầng ra 2 nơ-ron, tổng cộng 6 nơ-ron (tầng vào chỉ là tín hiệu, không tính là nơ-ron). Ô vuông đen và chấm tròn đen là bias. Đếm tham số khi nối đầy đủ: tầng ẩn có $4\\times(3+1)=16$, tầng ra có $2\\times(4+1)=10$, tổng 26 trọng số.""",
      v=3, why="Đếm số nơ-ron và số tham số (nhớ cộng bias) là dạng bài tính toán quen thuộc, mở rộng ra ở chương CNN."),
    S(28, "Kiến trúc ANN (2): tầng và kết nối đầy đủ", "Tầng là một nhóm nơ-ron. Tầng ẩn nằm giữa tầng vào và tầng ra, nút của nó không giao tiếp trực tiếp với môi trường bên ngoài. Mạng gọi là kết nối đầy đủ (fully connected) khi mọi đầu ra của một tầng nối tới mọi nơ-ron của tầng kế tiếp, như hình: mỗi nút nối với cả ba nút tầng sau.", v=2),
    S(29, "Kiến trúc ANN (3): truyền thẳng và hồi quy",
      """Ba định nghĩa cần phân biệt:

- Mạng truyền thẳng (feed-forward): không có đầu ra nào của một nút quay lại làm đầu vào cho nút cùng tầng hoặc tầng trước. Tín hiệu chỉ đi một chiều từ vào tới ra.
- Mạng phản hồi (feedback): có đầu ra nối ngược về nút cùng tầng hoặc tầng trước. Nếu nối về nút cùng tầng thì gọi là phản hồi bên (lateral feedback).
- Mạng hồi quy (recurrent): mạng phản hồi có vòng kín.

Mạng truyền thẳng là đối tượng của bài này và chương CNN; mạng hồi quy là chủ đề chương 7 (RNN).""",
      v=3, why="Phân biệt feed-forward với recurrent là câu khái niệm hay gặp và là ranh giới giữa nửa đầu (MLP, CNN) và chương RNN của học phần."),
    S(30, "Mạng truyền thẳng (feed-forward)", "Hình: ba tín hiệu vào qua tầng vào, một tầng ẩn 3 nút, tầng ra 2 nút; mũi tên chỉ đi từ trái sang phải. Theo ngôn ngữ đồ thị, các liên kết không tạo chu trình có hướng, nên có thể tính đầu ra lần lượt từng tầng một.", v=2),
    S(31, "Mạng hồi quy (recurrent)", "Khác hình trước ở mũi tên đỏ phía trên: đầu ra của một nút tầng sau quay về làm đầu vào cho nút tầng trước, tạo chu trình có hướng. Nhờ vòng lặp, mạng có \"trạng thái\" lưu thông tin từ bước trước, thích hợp cho dữ liệu chuỗi; chi tiết ở chương 7.", v=2),
    S(32, "Vì sao cần mạng nhiều tầng", "Mạng đủ rộng (nhiều nơ-ron mỗi tầng) và đủ sâu (nhiều tầng) biểu diễn được mọi hàm. Nếu bớt độ sâu, nhiều trường hợp phải bù bằng độ rộng tăng theo hàm mũ: mạng một tầng ẩn có thể cần số nơ-ron lớn hơn theo cấp số mũ so với mạng nhiều tầng để biểu diễn cùng một hàm. Đó là lý do mạng sâu \"đáng giá\" hơn mạng nông.", v=2),
    S(33, "Định lý xấp xỉ vạn năng (universal approximation theorem)",
      """Định lý (Cybenko 1989, Hornik 1991): mạng chỉ với **một tầng ẩn**, đủ nhiều nơ-ron và hàm kích hoạt phi tuyến phù hợp, xấp xỉ được với sai số tuỳ ý mọi hàm liên tục trên một miền đóng và bị chặn. Slide ghi "any bounded continuous function"; phát biểu chính xác cần miền đóng và bị chặn (tập compact), không phải mọi hàm bị chặn trên toàn trục số.

Hình minh hoạ cách làm: 6 nơ-ron ReLU, mỗi cái là một "khúc gấp", cộng trừ lại thành $Z(x)$ (đường đỏ gấp khúc) bám theo đường cong xanh. Thử tại $x=0$: chỉ $n_3(0)=\\text{ReLU}(1)=1$ khác 0, nên $Z(0)=-1$, đúng điểm đỏ trên đồ thị. Tại $x=-1$ cả sáu đều bằng 0 nên $Z(-1)=0$, khớp đỉnh. Thêm nơ-ron thì thêm khúc gấp, xấp xỉ mịn hơn.

Định lý nói "tồn tại" mạng như vậy, không nói học được bằng gradient hay cần bao nhiêu nơ-ron; slide 32 cho biết số đó có thể rất lớn.""",
      v=3, why="Định lý xấp xỉ vạn năng là cơ sở lý thuyết của mạng nơ-ron, hay bị hỏi kiểu \"bao nhiêu tầng ẩn là đủ về lý thuyết\" (một)."),
    S(34, "Hai kiểu học trong mạng nơ-ron", "Học tham số (parameter learning) điều chỉnh trọng số các liên kết; học cấu trúc (structure learning) điều chỉnh chính kiến trúc, gồm số nơ-ron và kiểu kết nối, như hai hình khác nhau ở giữa slide. Hai kiểu có thể làm cùng lúc hoặc riêng. Trong học phần ta gần như chỉ xét học tham số: kiến trúc cố định, học trọng số.", v=2),
    S(35, "Nguyên lý học của mạng nơ-ron", "Ba bước: định nghĩa hàm lỗi (hàm mất mát, loss function), đặt mục tiêu tìm trọng số làm hàm lỗi nhỏ nhất, rồi dùng một phương pháp tối ưu, ở đây là tụt dốc gradient (gradient descent) kết hợp lan truyền ngược lỗi. Hình trái: đầu ra $Out$ so với giá trị mong muốn $d$ tạo tín hiệu học, nhân với tốc độ học $\\eta$ và đầu vào $x$ thành $\\Delta w$. Hình phải: bề mặt lỗi theo hai trọng số và đường đi từng bước xuống thung lũng.", v=2),
    S(36, "Ví dụ hàm mất mát: tổng bình phương lỗi",
      """Với mạng có $n$ nơ-ron đầu ra và một mẫu $(x, d)$, lỗi do trọng số hiện tại gây ra là
$$E_x(w) = \\frac{1}{2}\\sum_{i=1}^{n}(d_i - Out_i)^2.$$
Lỗi trên cả tập huấn luyện $D$ là trung bình: $E_D(w) = \\frac{1}{|D|}\\sum_{x\\in D}E_x(w)$.

Hệ số $\\tfrac12$ chỉ để khi lấy đạo hàm, số mũ 2 rơi xuống triệt tiêu, công thức gọn hơn. Ví dụ $d=(1, 0)$, $Out=(0{,}8;\\,0{,}3)$: $E = \\tfrac12(0{,}04 + 0{,}09) = 0{,}065$.""",
      v=3, why="Đây là hàm lỗi dùng xuyên suốt phần suy ra công thức lan truyền ngược; mọi $\\delta$ phía sau đều là đạo hàm của chính biểu thức này."),
    S(37, "Cực tiểu lỗi bằng gradient",
      """Gradient $\\nabla E(w) = \\left(\\frac{\\partial E}{\\partial w_1},\\dots,\\frac{\\partial E}{\\partial w_N}\\right)$ là vectơ các đạo hàm riêng theo $N$ trọng số của mạng. Nó chỉ hướng lỗi **tăng** nhanh nhất, nên muốn giảm lỗi nhanh nhất ta đi ngược hướng:
$$\\Delta w = -\\eta\\,\\nabla E(w), \\qquad \\Delta w_i = -\\eta\\frac{\\partial E}{\\partial w_i}.$$

Ví dụ: $\\eta=0{,}1$, $w=1{,}0$, $\\partial E/\\partial w = 2$ thì $\\Delta w=-0{,}2$, trọng số mới $0{,}8$. Lỗi hay gặp là quên dấu trừ, làm lỗi tăng thay vì giảm.

Điều kiện kèm theo: hàm kích hoạt phải có đạo hàm liên tục (slide ghi "action functions", ý là activation functions). Đây là lý do sigmoid thay thế hàm bậc thang.""",
      v=3, why="Quy tắc cập nhật $w \\leftarrow w - \\eta\\nabla E$ là công thức được dùng nhiều nhất trong cả học phần và gần như chắc có câu tính một bước cập nhật."),
    S(38, "Minh hoạ tụt dốc gradient", "Hình trái, không gian một chiều: tại điểm đang đứng, tiếp tuyến dốc lên về phía phải, nên đi ngược dốc là sang trái, về phía đáy của $E(w)$. Đồ thị cũng cho thấy hàm lỗi có thể có nhiều cực tiểu. Hình phải, không gian hai chiều $E(w_0,w_1)$ hình cái bát: mũi tên đi từ điểm cao xuống đáy, mỗi bước theo hướng ngược gradient.", v=2),
    S(39, "Chia phần: thuật toán lan truyền ngược", "Phần trọng tâm của bài: thuật toán lan truyền ngược (back-propagation, BP), cách tính gradient cho mọi trọng số của mạng nhiều tầng. Từ đây số trang in trên slide lệch một đến ba so với số thứ tự slide trên trang này.", v=1),
    S(40, "Mạng nhiều tầng và thuật toán BP", "Mạng nhiều tầng biểu diễn được hàm phân tách phi tuyến mạnh, và BP là thuật toán học trọng số cho nó. Hai giả thiết: cấu trúc mạng cố định (nơ-ron và liên kết không đổi), và hàm kích hoạt của mỗi nơ-ron có đạo hàm liên tục. BP áp dụng tụt dốc gradient trong quy tắc cập nhật, nhằm giảm chênh lệch giữa đầu ra thực tế và đầu ra mong muốn trên các mẫu học.", v=2),
    S(41, "Thuật toán BP (1): hai giai đoạn",
      """BP tìm vectơ trọng số làm cực tiểu lỗi tổng trên tập huấn luyện, và mỗi lần xử lý một mẫu gồm hai giai đoạn:

- Lan truyền tiến (forward): vectơ đầu vào đi từ tầng vào, qua các tầng ẩn, tới tầng ra; ta có đầu ra thực tế.
- Lan truyền ngược lỗi (backward): so đầu ra với giá trị mong muốn để tính lỗi; bắt đầu từ tầng ra, lỗi được truyền ngược từng tầng về phía tầng vào.

Lan truyền ngược thực chất là tính **đệ quy** gradient cục bộ (tín hiệu lỗi $\\delta$) của từng nơ-ron: $\\delta$ tầng sau dùng để tính $\\delta$ tầng trước. Nhờ đệ quy này, chi phí tính toàn bộ gradient chỉ cỡ một lượt lan truyền tiến, thay vì tính đạo hàm riêng rẽ cho từng trọng số.""",
      v=3, why="Hai giai đoạn tiến/ngược và ý \"tính đệ quy $\\delta$ từ tầng ra về tầng vào\" là định nghĩa của BP, nền cho mọi thuật toán huấn luyện mạng sâu."),
    S(42, "Thuật toán BP (2): sơ đồ hai chiều tín hiệu", "Hình: mũi tên liền là giai đoạn truyền tín hiệu, đi từ trái sang phải để kích hoạt mạng. Mũi tên chấm là giai đoạn lan truyền ngược: tính lỗi ở đầu ra rồi chuyển lỗi ngược qua chính các liên kết đó, từ phải sang trái.", v=2),
    S(43, "BP: ký hiệu mạng ba tầng", "Các slide sau dùng mạng ba tầng với ký hiệu: $m$ tín hiệu vào $x_j$ ($j=1..m$); $l$ nơ-ron ẩn $z_q$ ($q=1..l$); $n$ nơ-ron ra $y_i$ ($i=1..n$). Trọng số $w_{qj}$ nối từ $x_j$ tới $z_q$, $w_{iq}$ nối từ $z_q$ tới $y_i$; chỉ số đầu là nút đích, chỉ số sau là nút nguồn. $Out_q$ là đầu ra nơ-ron ẩn, $Out_i$ là đầu ra của mạng. Nhớ quy ước \"đích trước, nguồn sau\" để đọc đúng các công thức.", v=2),
    S(44, "BP: lan truyền tiến (1), tầng ẩn",
      """Với mỗi mẫu $x$, nơ-ron ẩn $z_q$ nhận tổng đầu vào $Net_q = \\sum_{j=1}^{m} w_{qj}x_j$, rồi cho ra $Out_q = f(Net_q)$ với $f$ là hàm kích hoạt.

Ví dụ: $x = (1, 2)$, $w_{q1}=0{,}5$, $w_{q2}=-0{,}25$ thì $Net_q = 0{,}5 - 0{,}5 = 0$; với sigmoid, $Out_q = 0{,}5$. Cần lưu lại cả $Net_q$ và $Out_q$, vì lượt ngược sẽ cần $f'(Net_q)$.""",
      v=3, why="Hai công thức Net và Out là bước đầu của mọi phép tính lan truyền tiến; câu thi tính đầu ra một nơ-ron dựa trên đúng hai dòng này."),
    S(45, "BP: lan truyền tiến (2), tầng ra", "Nơ-ron ra $y_i$ làm y như nơ-ron ẩn nhưng đầu vào là các $Out_q$: $Net_i = \\sum_{q=1}^{l} w_{iq}Out_q$ và $Out_i = f(Net_i)$. Thế $Out_q$ vào sẽ thấy đầu ra là hàm lồng $f(\\sum_q w_{iq} f(\\sum_j w_{qj}x_j))$: mạng nhiều tầng chính là hợp của nhiều hàm, và đó là lý do cần quy tắc dây chuyền khi lấy đạo hàm. Vectơ các $Out_i$ là đầu ra thực tế của mạng cho đầu vào $x$.", v=2),
    S(46, "BP: lan truyền ngược (1), hàm lỗi", "Với mỗi mẫu, chênh lệch giữa giá trị mong muốn $d$ và đầu ra $Out$ sinh ra tín hiệu lỗi, sau đó truyền ngược từ tầng ra về tầng vào để cập nhật trọng số. Hàm lỗi viết lại theo trọng số: $E(w) = \\tfrac12\\sum_i (d_i - Out_i)^2 = \\tfrac12\\sum_i [d_i - f(\\sum_q w_{iq}Out_q)]^2$. Dạng khai triển cho thấy rõ $E$ phụ thuộc $w_{iq}$ trực tiếp và phụ thuộc $w_{qj}$ qua $Out_q$.", v=2),
    S(47, "BP: lan truyền ngược (2), trọng số tầng ra",
      """Trọng số từ tầng ẩn sang tầng ra cập nhật theo $\\Delta w_{iq} = -\\eta\\,\\partial E/\\partial w_{iq}$. Theo quy tắc dây chuyền (chain rule), đạo hàm tách thành ba thừa số:
$$\\Delta w_{iq} = -\\eta\\frac{\\partial E}{\\partial Out_i}\\frac{\\partial Out_i}{\\partial Net_i}\\frac{\\partial Net_i}{\\partial w_{iq}} = \\eta\\,(d_i - Out_i)\\,f'(Net_i)\\,Out_q = \\eta\\,\\delta_i\\,Out_q.$$
Dấu trừ đã bị "ăn" vào $\\partial E/\\partial Out_i = -(d_i - Out_i)$.

Đại lượng $\\delta_i = (d_i - Out_i)\\,f'(Net_i)$ gọi là **tín hiệu lỗi** (error signal) của nơ-ron ra. Ví dụ với sigmoid: $d=1$, $Out=0{,}6$ thì $f'=0{,}6\\times0{,}4=0{,}24$, $\\delta = 0{,}4\\times0{,}24 = 0{,}096$; nếu $\\eta=0{,}5$ và $Out_q=0{,}5$ thì $\\Delta w_{iq}=0{,}024$.""",
      v=3, why="Công thức $\\delta_i=(d_i-Out_i)f'(Net_i)$ cho nơ-ron đầu ra là công thức BP hay ra thi nhất, thường kèm câu tính số với sigmoid."),
    S(48, "BP: lan truyền ngược (3), trọng số tầng ẩn", "Với trọng số từ tầng vào sang tầng ẩn, vẫn dùng tụt dốc gradient và quy tắc dây chuyền: $\\Delta w_{qj} = -\\eta\\,\\frac{\\partial E}{\\partial Out_q}\\frac{\\partial Out_q}{\\partial Net_q}\\frac{\\partial Net_q}{\\partial w_{qj}}$. Khó hơn tầng ra ở chỗ $Out_q$ không xuất hiện ở một số hạng mà trong **mọi** thành phần lỗi $d_i - Out_i$, vì nơ-ron ẩn nối tới tất cả nơ-ron ra. Slide viết $(d_i - y_i)$, trong đó $y_i$ chính là $Out_i$.", v=2),
    S(49, "BP: lan truyền ngược (4), tín hiệu lỗi nơ-ron ẩn",
      """Lấy tổng ảnh hưởng qua mọi nơ-ron ra, ta được:
$$\\Delta w_{qj} = \\eta\\sum_{i=1}^{n}[\\delta_i w_{iq}]\\,f'(Net_q)\\,x_j = \\eta\\,\\delta_q\\,x_j,\\qquad \\delta_q = f'(Net_q)\\sum_{i=1}^{n}\\delta_i w_{iq}.$$

Đọc công thức $\\delta_q$: lỗi của nơ-ron ẩn là tổng lỗi các nơ-ron ra mà nó nối tới, mỗi lỗi nhân với trọng số của liên kết, rồi nhân với đạo hàm hàm kích hoạt tại chính nó. Ví dụ một nơ-ron ra với $\\delta_i=0{,}096$, $w_{iq}=0{,}5$, và $Out_q=0{,}5$ (sigmoid, $f'=0{,}25$): $\\delta_q = 0{,}25\\times0{,}048 = 0{,}012$.

Lỗi hay gặp: dùng $(d - Out)$ cho nơ-ron ẩn. Nơ-ron ẩn không có giá trị mong muốn; lỗi của nó chỉ có được bằng cách gom ngược $\\delta$ từ tầng sau.""",
      v=3, why="Công thức $\\delta_q$ của nơ-ron ẩn là trái tim của lan truyền ngược và là chỗ phân biệt người hiểu BP với người chỉ thuộc công thức tầng ra."),
    S(50, "BP: lan truyền ngược (5), quy tắc delta tổng quát", "So hai công thức: nơ-ron ra có $\\delta_i$ tính từ $(d_i - Out_i)$, nơ-ron ẩn có $\\delta_q$ tính từ các $\\delta_i$ của tầng sau, trọng số $w_{iq}$ làm hệ số. Vì $\\delta$ được định nghĩa khác nhau cho hai loại nơ-ron nhưng cùng một dạng cập nhật, thủ tục này được gọi là quy tắc học delta tổng quát (generalized delta rule). Slide có lỗi gõ \"hte\" (the).", v=2),
    S(51, "BP: lan truyền ngược (6), dạng tổng quát",
      """Cách tính trên mở rộng được cho mạng bao nhiêu tầng ẩn cũng được, với một quy tắc cập nhật duy nhất:
$$\\Delta w_{ab} = \\eta\\,\\delta_a\\,x_b,$$
trong đó liên kết đi từ $b$ tới $a$; $x_b$ là đầu ra của nút nguồn $b$ (tín hiệu vào hoặc đầu ra nơ-ron ẩn); $\\delta_a$ là tín hiệu lỗi của nút đích $a$.

Dễ nhớ: **lỗi ở đầu đích × tín hiệu ở đầu nguồn × tốc độ học**. Nếu đầu nguồn bằng 0 thì liên kết đó không đổi trong lượt này, vì nó không góp gì vào lỗi.""",
      v=3, why="Một dòng $\\Delta w_{ab}=\\eta\\delta_a x_b$ tóm tắt toàn bộ BP; câu thi hay hỏi trọng số nào được cập nhật bằng tích của đại lượng nào."),
    S(52, "Giả mã BP tăng dần (1): khởi tạo và lan truyền tiến", "Thủ tục `Back_propagation_incremental(D, η)` cho mạng $Q$ tầng; ký hiệu ${}^qOut_i$ là đầu ra nơ-ron $i$ của tầng $q$, ${}^qw_{ij}$ là trọng số từ nơ-ron $j$ tầng $q-1$ tới nơ-ron $i$ tầng $q$. Bước 0: chọn ngưỡng lỗi chấp nhận được $E_{threshold}$, khởi tạo trọng số ngẫu nhiên nhỏ, đặt $E=0$. Bước 1: đưa mẫu thứ $k$ vào tầng vào, ${}^1Out_i = x_i^{(k)}$. Bước 2: lan truyền tiến ${}^qOut_i = f(\\sum_j {}^qw_{ij}\\,{}^{q-1}Out_j)$ tới tầng ra. \"Tăng dần\" (incremental) nghĩa là cập nhật trọng số sau từng mẫu.", v=2),
    S(53, "Giả mã BP tăng dần (2): lan truyền ngược và điều kiện dừng",
      """Bước 3: tính lỗi đầu ra ${}^Q\\delta_i = (d_i^{(k)} - {}^QOut_i)\\,f'({}^QNet_i)$ và cộng dồn $E \\mathrel{+}= \\tfrac12\\sum_i(d_i^{(k)} - {}^QOut_i)^2$.

Bước 4: lan truyền ngược, với $q = Q, Q-1, \\dots, 2$: cập nhật $\\Delta{}^qw_{ij} = \\eta\\,{}^q\\delta_i\\,{}^{q-1}Out_j$ và tính lỗi tầng trước ${}^{q-1}\\delta_i = f'({}^{q-1}Net_i)\\sum_j {}^qw_{ji}\\,{}^q\\delta_j$. Theo đạo hàm, ${}^{q-1}\\delta$ phải tính bằng trọng số **trước** khi cập nhật, nên khi cài đặt hãy tính $\\delta$ trước rồi mới cộng $\\Delta w$.

Bước 5: nếu đã dùng hết tập học (xong một epoch) thì sang bước 6, chưa thì quay lại bước 1 với mẫu kế tiếp. Bước 6: nếu $E < E_{threshold}$ thì dừng và trả trọng số; ngược lại đặt $E=0$, bắt đầu epoch mới.""",
      v=3, why="Giả mã đủ sáu bước, khái niệm epoch và điều kiện dừng theo ngưỡng lỗi là khung của mọi vòng lặp huấn luyện viết trong PyTorch/TensorFlow sau này."),
    S(54, "Ví dụ BP: mạng 2-3-2-1", "Từ đây slide chạy BP trên một mạng cụ thể: 2 đầu vào $x_1, x_2$; tầng ẩn thứ nhất 3 nơ-ron (1, 2, 3); tầng ẩn thứ hai 2 nơ-ron (4, 5); 1 nơ-ron ra (6) cho $Out_6$. Mỗi vòng tròn ghi $f(Net_k)$: nơ-ron tính tổng có trọng số rồi qua hàm kích hoạt. Mạng nối đầy đủ giữa các tầng kề nhau, không có bias để công thức gọn.", v=2),
    S(55, "Lan truyền tiến: nơ-ron 1", "Hai liên kết xanh từ $x_1$, $x_2$ vào nơ-ron 1 với trọng số $w_{1x_1}$, $w_{1x_2}$, nên $Out_1 = f(w_{1x_1}x_1 + w_{1x_2}x_2)$. Ký hiệu trọng số giữ quy ước đích trước, nguồn sau.", v=2),
    S(56, "Lan truyền tiến: nơ-ron 2", "Lặp lại cho nơ-ron 2: $Out_2 = f(w_{2x_1}x_1 + w_{2x_2}x_2)$.", v=1),
    S(57, "Lan truyền tiến: nơ-ron 3", "Tương tự cho nơ-ron 3: $Out_3 = f(w_{3x_1}x_1 + w_{3x_2}x_2)$. Xong tầng ẩn thứ nhất.", v=1),
    S(58, "Lan truyền tiến: nơ-ron 4", "Sang tầng ẩn thứ hai, đầu vào giờ là $Out_1, Out_2, Out_3$ chứ không còn là $x$: $Out_4 = f(w_{41}Out_1 + w_{42}Out_2 + w_{43}Out_3)$. Mỗi nơ-ron tầng này có 3 trọng số vì tầng trước có 3 nơ-ron.", v=2),
    S(59, "Lan truyền tiến: nơ-ron 5", "Tương tự: $Out_5 = f(w_{51}Out_1 + w_{52}Out_2 + w_{53}Out_3)$.", v=1),
    S(60, "Lan truyền tiến: nơ-ron ra 6", "Nơ-ron ra nhận hai đầu vào từ tầng ẩn thứ hai: $Out_6 = f(w_{64}Out_4 + w_{65}Out_5)$. Lượt tiến kết thúc; mạng này có tổng cộng $6 + 6 + 2 = 14$ trọng số.", v=2),
    S(61, "Tính lỗi tại nơ-ron ra",
      """So $Out_6$ với giá trị mong muốn $d$, ta có tín hiệu lỗi của nơ-ron ra:
$$\\delta_6 = -\\frac{\\partial E}{\\partial Net_6} = (d - Out_6)\\,f'(Net_6).$$
Đây đúng là công thức $\\delta_i$ của slide 47 áp vào nơ-ron 6. Ví dụ sigmoid, $d=1$, $Out_6=0{,}8$: $f'=0{,}8\\times0{,}2=0{,}16$, $\\delta_6 = 0{,}2\\times0{,}16 = 0{,}032$.

$\\delta_6$ dương nghĩa là đầu ra đang thấp hơn mong muốn; các bước sau sẽ đẩy trọng số theo hướng làm $Out_6$ tăng.""",
      v=3, why="Mọi lượt ngược bắt đầu từ $\\delta$ ở đầu ra; tính đúng giá trị này là bước đầu của mọi bài tập BP bằng tay."),
    S(62, "Lan truyền ngược: $\\delta_4$",
      """Mũi tên chấm đỏ mang $\\delta_6$ ngược về nơ-ron 4 qua liên kết $w_{64}$. Vì nơ-ron 4 chỉ nối tới nơ-ron 6, tổng trong công thức $\\delta_q$ chỉ còn một số hạng:
$$\\delta_4 = f'(Net_4)\\,(w_{64}\\,\\delta_6).$$
Tiếp ví dụ trước: $\\delta_6 = 0{,}032$, $w_{64}=0{,}5$, $Out_4 = 0{,}5$ (sigmoid, $f'=0{,}25$) cho $\\delta_4 = 0{,}25\\times0{,}016 = 0{,}004$. Lỗi nhỏ dần khi đi ngược: mỗi tầng nhân thêm $f'\\le0{,}25$, đó là mầm của hiện tượng gradient tiêu biến.""",
      v=3, why="Slide cho thấy cụ thể cách lỗi \"chảy ngược\" qua trọng số và bị nhân với $f'$, chuẩn bị cho chủ đề gradient tiêu biến ở chương 4."),
    S(63, "Lan truyền ngược: $\\delta_5$", "Tương tự, $\\delta_6$ chảy về nơ-ron 5 qua $w_{65}$: $\\delta_5 = f'(Net_5)\\,(w_{65}\\,\\delta_6)$.", v=2),
    S(64, "Lan truyền ngược: $\\delta_1$, gom từ hai nhánh",
      """Nơ-ron 1 nối tới cả nơ-ron 4 và 5, nên nhận lỗi từ hai nguồn (hai mũi tên đỏ) và cộng lại:
$$\\delta_1 = f'(Net_1)\\,(w_{41}\\,\\delta_4 + w_{51}\\,\\delta_5).$$
Đây là chỗ tổng $\\sum_i \\delta_i w_{iq}$ trong công thức tổng quát thực sự có nhiều số hạng. Ví dụ $\\delta_4 = 0{,}004$, $\\delta_5 = 0{,}002$, $w_{41}=1$, $w_{51}=2$, $f'(Net_1)=0{,}2$: $\\delta_1 = 0{,}2\\times(0{,}004+0{,}004) = 0{,}0016$.

Lỗi hay gặp là chỉ lấy một nhánh; phải cộng đủ mọi nơ-ron tầng sau mà nơ-ron đang xét nối tới.""",
      v=3, why="Trường hợp một nơ-ron ẩn nối tới nhiều nơ-ron tầng sau là dạng câu hỏi \"viết biểu thức $\\delta$ cho nơ-ron X\" hay gặp nhất."),
    S(65, "Lan truyền ngược: $\\delta_2$", "Giống $\\delta_1$, thay chỉ số: $\\delta_2 = f'(Net_2)\\,(w_{42}\\,\\delta_4 + w_{52}\\,\\delta_5)$.", v=1),
    S(66, "Lan truyền ngược: $\\delta_3$", "Và cho nơ-ron 3: $\\delta_3 = f'(Net_3)\\,(w_{43}\\,\\delta_4 + w_{53}\\,\\delta_5)$. Đến đây mọi nơ-ron đã có $\\delta$, sẵn sàng cập nhật trọng số.", v=1),
    S(67, "Cập nhật trọng số: vào nơ-ron 1",
      """Có đủ $\\delta$, áp quy tắc $\\Delta w_{ab} = \\eta\\,\\delta_a\\,x_b$ cho hai liên kết vào nơ-ron 1:
$$w_{1x_1} \\leftarrow w_{1x_1} + \\eta\\,\\delta_1\\,x_1,\\qquad w_{1x_2} \\leftarrow w_{1x_2} + \\eta\\,\\delta_1\\,x_2.$$
Ở tầng đầu, tín hiệu nguồn chính là đầu vào $x$. Ví dụ $\\eta = 0{,}5$, $\\delta_1 = 0{,}0016$, $x_1 = 1$: $w_{1x_1}$ tăng thêm $0{,}0008$.

Dấu cộng ở đây không mâu thuẫn với "đi ngược gradient": dấu trừ đã nằm trong định nghĩa $\\delta = -\\partial E/\\partial Net$.""",
      v=3, why="Slide cho dạng cập nhật cụ thể, cũng là chỗ hay nhầm dấu cộng/trừ; hiểu vì sao ở đây là dấu cộng giúp tránh sai trong câu tính một bước cập nhật."),
    S(68, "Cập nhật trọng số: vào nơ-ron 2", "Tương tự cho nơ-ron 2: $w_{2x_k} \\leftarrow w_{2x_k} + \\eta\\,\\delta_2\\,x_k$ với $k = 1, 2$.", v=1),
    S(69, "Cập nhật trọng số: vào nơ-ron 3", "Và nơ-ron 3: $w_{3x_k} \\leftarrow w_{3x_k} + \\eta\\,\\delta_3\\,x_k$.", v=1),
    S(70, "Cập nhật trọng số: vào nơ-ron 4", "Ở tầng ẩn thứ hai, tín hiệu nguồn là đầu ra tầng trước chứ không còn là $x$: $w_{4j} \\leftarrow w_{4j} + \\eta\\,\\delta_4\\,Out_j$ với $j = 1, 2, 3$. Đây là chỗ hay viết nhầm $x_j$ thay cho $Out_j$.", v=2),
    S(71, "Cập nhật trọng số: vào nơ-ron 5", "Tương tự: $w_{5j} \\leftarrow w_{5j} + \\eta\\,\\delta_5\\,Out_j$ với $j = 1, 2, 3$.", v=1),
    S(72, "Cập nhật trọng số: vào nơ-ron ra 6", "Cuối cùng hai liên kết vào nơ-ron ra: $w_{64} \\leftarrow w_{64} + \\eta\\,\\delta_6\\,Out_4$ và $w_{65} \\leftarrow w_{65} + \\eta\\,\\delta_6\\,Out_5$. Như vậy cả 14 trọng số đã được cập nhật cho một mẫu; với mẫu tiếp theo lại chạy lượt tiến, tính lỗi, lượt ngược, cập nhật.", v=2),
    S(73, "BP: khởi tạo trọng số", "Trọng số thường khởi tạo bằng giá trị ngẫu nhiên nhỏ. Nếu khởi tạo lớn, $Net$ lớn làm sigmoid sớm bão hoà (đầu ra sát 0 hoặc 1), khi đó $f'(Net)\\approx 0$ nên mọi $\\delta$ gần bằng 0 và mạng \"đứng\" ở điểm yên ngựa hay điểm dừng. Cũng không nên khởi tạo tất cả bằng nhau, vì các nơ-ron cùng tầng sẽ nhận cập nhật giống hệt và mãi giống nhau; ngẫu nhiên giúp phá đối xứng.", v=2),
    S(74, "BP: tốc độ học (learning rate)",
      """Tốc độ học $\\eta$ ảnh hưởng mạnh tới hiệu quả và khả năng hội tụ của BP:

- $\\eta$ lớn: hội tụ nhanh hơn, nhưng bước nhảy có thể vượt qua điểm tối ưu, dao động hoặc rơi vào điểm không tốt như điểm yên ngựa (saddle point).
- $\\eta$ nhỏ: ổn định nhưng học rất lâu.

Không có công thức chung: $\\eta$ thường chọn bằng thực nghiệm cho từng bài toán. Một giá trị tốt lúc đầu có thể không còn tốt về sau, nên mới có ý tưởng tốc độ học thích nghi (động), ví dụ giảm dần $\\eta$ theo epoch; chương 4 sẽ đi vào các cách này.""",
      v=3, why="Hệ quả của $\\eta$ quá lớn/quá nhỏ là câu hỏi khái niệm phổ biến và là siêu tham số đầu tiên phải chỉnh khi huấn luyện thật."),
    S(75, "BP: số nơ-ron tầng ẩn", "Kích thước tầng ẩn là câu hỏi thực tế quan trọng khi áp dụng mạng nhiều tầng, nhưng rất khó xác định chính xác số nơ-ron cần cho một độ chính xác mong muốn. Thường phải thử nghiệm (trial and test): ít quá thì học chưa đủ, nhiều quá thì dễ học quá; chọn bằng lỗi trên tập kiểm định.", v=2),
    S(76, "GD, SGD và mini-batch",
      """Ba biến thể chỉ khác nhau ở chỗ tính gradient trên bao nhiêu mẫu trước mỗi lần cập nhật (slide ký hiệu tốc độ học là $\\alpha$, cùng vai trò với $\\eta$):

- Tụt dốc gradient (gradient descent, GD): gradient cộng trên **toàn bộ** $m$ mẫu, rồi $w \\leftarrow w - \\alpha\\nabla loss$; lặp tới khi hội tụ.
- Tụt dốc gradient ngẫu nhiên (stochastic gradient descent, SGD): mỗi lần chỉ lấy gradient tại **một** mẫu $(x, y)$ rồi cập nhật ngay. Thủ tục BP tăng dần ở slide 52-53 chính là SGD.
- Mini-batch: gradient trên một nhóm nhỏ $n$ mẫu, thường 32, 64 hay 128 theo lecture note.

Ví dụ $m = 1000$ mẫu, một epoch: GD cập nhật 1 lần, SGD 1000 lần, mini-batch cỡ 100 là 10 lần. Mini-batch là mặc định trong các thư viện học sâu.""",
      v=3, why="Phân biệt GD, SGD, mini-batch và đếm số lần cập nhật mỗi epoch là dạng câu hỏi rất hay gặp; kiến thức dùng ngay khi đặt batch size trong mọi bài thực hành."),
    S(77, "So sánh GD và SGD",
      """Hình đường đồng mức: đường đen (GD) đi theo hướng dốc nhất nên quỹ đạo trơn, nhưng mỗi bước phải duyệt cả tập dữ liệu nên chậm. Đường đỏ (SGD) gấp khúc, có bước đi lệch vì gradient của một mẫu chỉ là ước lượng nhiễu của gradient thật, nhưng mỗi bước rất rẻ nên tổng thời gian tới gần cực tiểu thường ngắn hơn.

Mini-batch SGD nằm giữa: gradient ít nhiễu hơn SGD một mẫu, vẫn rẻ hơn GD, và tận dụng được tính song song của GPU. Nhiễu của SGD đôi khi còn có lợi, giúp thoát khỏi điểm yên ngựa.""",
      v=3, why="Câu so sánh \"GD đi đúng hướng dốc nhất nhưng chậm, SGD nhanh nhưng dao động\" là câu khái niệm có mặt trong nhiều đề trắc nghiệm."),
    S(78, "Chia phần: tổng kết", "Phần cuối tổng kết ưu nhược điểm của ANN, khi nào nên dùng, và vì sao học sâu bùng nổ trong thời gian gần đây.", v=1),
    S(79, "Ưu điểm của ANN", "Cấu trúc mạng nơ-ron hỗ trợ tính song song cao; đạt độ chính xác cao ở nhiều bài toán ảnh, video, âm thanh, văn bản; kiến trúc rất linh hoạt. Ưu điểm then chốt là tự trích xuất đặc trưng: hình dưới so hai đường ống, học máy truyền thống có bước trích đặc trưng do người làm rồi mới phân lớp, còn học sâu gộp trích đặc trưng và phân lớp vào một mạng.", v=2),
    S(80, "Nhược điểm của ANN", "Không có quy tắc chung để chọn cấu trúc mạng và tham số học tối ưu cho một bài toán. Không có cách tổng quát để nhìn vào hoạt động bên trong, nên ANN bị coi là \"hộp đen\" và rất khó giải thích kết quả cho người dùng. Nền tảng lý thuyết còn mỏng so với thành công thực tế.", v=2),
    S(81, "Khi nào nên dùng ANN", "Nên dùng ANN khi: dạng của hàm cần học không biết trước; không cần (hoặc không quan trọng) giải thích kết quả; chấp nhận thời gian huấn luyện khá lâu; và thu thập được nhiều dữ liệu có nhãn. Các lĩnh vực hợp: ảnh, video, tiếng nói, văn bản. Bốn điều kiện này là mặt trái của bốn nhược điểm ở slide trước.", v=2),
    S(82, "Vì sao học sâu bùng nổ bây giờ",
      """Các ý tưởng đã có từ lâu, trục thời gian bên trái: SGD, perceptron với trọng số học được (1958), lan truyền ngược cho mạng nhiều tầng (1986), mạng tích chập sâu nhận dạng chữ số (1995). Slide ghi SGD năm 1952; lecture note và bài báo gốc của Robbins và Monro là 1951.

Vậy vì sao đến khoảng 2012 (AlexNet thắng ImageNet, theo lecture note) mới bùng nổ? Ba lý do xuất hiện cùng lúc:
- Dữ liệu lớn: bộ dữ liệu lớn, dễ thu thập và lưu trữ (ImageNet, Wikipedia, mạng xã hội).
- Phần cứng: GPU song song hoá mạnh, rút ngắn huấn luyện nhiều lần.
- Phần mềm: kỹ thuật huấn luyện tốt hơn, mô hình mới, thư viện như TensorFlow.""",
      v=3, why="Bộ ba dữ liệu, phần cứng, phần mềm là câu trả lời chuẩn cho câu hỏi \"vì sao bây giờ\", hay ra thành câu trắc nghiệm chọn lý do đúng."),
    S(83, "Thư viện mã nguồn mở", "Bốn thư viện trên slide: Keras (giao diện bậc cao, nay chạy trên TensorFlow), TensorFlow (Google), PyTorch (Meta, phổ biến nhất trong nghiên cứu), Caffe2 (đã sáp nhập vào PyTorch). Học phần dùng chủ yếu PyTorch hoặc TensorFlow/Keras trên Colab.", v=1),
    S(84, "Tài liệu tham khảo", "Hai bài báo gốc của định lý xấp xỉ vạn năng ở slide 33: Cybenko (1989) cho hàm kích hoạt sigmoid, và Hornik (1991) mở rộng cho mạng truyền thẳng nhiều tầng tổng quát.", v=1),
]

QUESTIONS = [
    Q("Mạng ở slide 27 có 3 tín hiệu vào, 1 tầng ẩn 4 nơ-ron, 2 nơ-ron ra, nối đầy đủ và mỗi nơ-ron có bias. Mạng có bao nhiêu tham số (trọng số + bias)?",
      "26", ["20", "24", "30"],
      "Tầng ẩn: $4\\times(3+1)=16$; tầng ra: $2\\times(4+1)=10$; tổng 26. Đáp án 20 là quên toàn bộ bias, 24 là chỉ cộng bias cho tầng ẩn.",
      slide=27, chk="4*(3+1) + 2*(4+1) == 26"),
    Q("Với hàm sigmoid chuẩn $\\sigma(x)=1/(1+e^{-x})$, đạo hàm tại $x=0$ bằng bao nhiêu?",
      "0,25", ["0,5", "1", "0"],
      "$\\sigma(0)=0{,}5$ và $\\sigma'=\\sigma(1-\\sigma)=0{,}5\\times0{,}5=0{,}25$. 0,5 là giá trị của chính hàm, không phải đạo hàm.",
      slide=23, chk="abs((1/(1+exp(0)))*(1-1/(1+exp(0))) - 0.25) < 1e-12"),
    Q("Một trọng số $w=1{,}0$, tốc độ học $\\eta=0{,}1$, đạo hàm $\\partial E/\\partial w = 2$. Sau một bước tụt dốc gradient, $w$ bằng bao nhiêu?",
      "0,8", ["1,2", "0,98", "0,2"],
      "$w \\leftarrow w - \\eta\\,\\partial E/\\partial w = 1 - 0{,}1\\times2 = 0{,}8$. Đáp án 1,2 là quên dấu trừ (đi lên dốc); 0,2 là chỉ lấy $\\Delta w$ mà quên giá trị cũ.",
      slide=37, chk="abs((1.0 - 0.1*2) - 0.8) < 1e-12"),
    Q("Nơ-ron ra dùng sigmoid có $Out=0{,}6$, giá trị mong muốn $d=1$. Tín hiệu lỗi $\\delta=(d-Out)f'(Net)$ bằng bao nhiêu?",
      "0,096", ["0,4", "0,24", "-0,096"],
      "$f'=Out(1-Out)=0{,}24$, nên $\\delta = 0{,}4\\times0{,}24 = 0{,}096$. 0,4 là quên nhân đạo hàm; giá trị âm là đảo dấu $d - Out$.",
      slide=47, chk="abs((1-0.6)*0.6*(1-0.6) - 0.096) < 1e-12"),
    Q("Một tập huấn luyện có 1000 mẫu, huấn luyện bằng mini-batch kích thước 100. Trong một epoch, trọng số được cập nhật bao nhiêu lần?",
      "10 lần", ["1 lần", "100 lần", "1000 lần"],
      "Mỗi mini-batch cho một lần cập nhật: $1000/100 = 10$. GD cập nhật 1 lần mỗi epoch, SGD một mẫu cập nhật 1000 lần.",
      slide=76, chk="1000 // 100 == 10"),
    Q("Mô hình có lỗi trên tập huấn luyện rất thấp nhưng lỗi trên tập kiểm tra cao. Chẩn đoán nào đúng?",
      "Học quá (overfitting): độ lệch thấp, dao động cao",
      ["Học chưa đủ (underfitting): độ lệch cao, dao động thấp",
       "Học quá (overfitting): độ lệch cao, dao động thấp",
       "Mô hình tốt: độ lệch thấp và dao động thấp"],
      "Học thuộc cả nhiễu của dữ liệu huấn luyện là overfitting, ứng với độ lệch thấp, dao động cao. Underfitting cho lỗi cao trên cả hai tập.",
      slide=14),
    Q("Nếu mọi tầng của một mạng nhiều tầng đều dùng hàm kích hoạt tuyến tính thì mạng đó tương đương với gì?",
      "Một mô hình tuyến tính duy nhất, dù có bao nhiêu tầng",
      ["Một mạng phi tuyến, miễn là có từ hai tầng ẩn trở lên",
       "Một mạng hồi quy vì các tầng được ghép nối tiếp nhau",
       "Một bộ xấp xỉ vạn năng nếu số nơ-ron đủ lớn mỗi tầng"],
      "Hợp của các phép biến đổi tuyến tính vẫn là tuyến tính ($W_2W_1x$), nên chỉ tạo được biên phân lớp thẳng. Định lý xấp xỉ vạn năng cần hàm kích hoạt phi tuyến.",
      slide=25),
    Q("Vì sao hàm giới hạn cứng (bậc thang) không dùng được với thuật toán lan truyền ngược?",
      "Đạo hàm bằng 0 hầu khắp nơi và không tồn tại tại ngưỡng",
      ["Đầu ra của hàm không nằm trong khoảng từ 0 tới 1",
       "Hàm có đạo hàm liên tục nên gradient bị bùng nổ",
       "Hàm chỉ dùng được cho mạng hồi quy có vòng lặp"],
      "BP cần $f'(Net)$ để tính $\\delta$; hàm bậc thang có $f'=0$ ở mọi nơi trừ tại ngưỡng (gián đoạn), nên gradient không mang thông tin. Đầu ra của nó chính là 0 hoặc 1.",
      slide=21),
    Q("Trong mạng ví dụ 2-3-2-1 (slide 54), nơ-ron ẩn 1 nối tới nơ-ron 4 và 5. Tín hiệu lỗi $\\delta_1$ được tính thế nào?",
      "$\\delta_1 = f'(Net_1)\\,(w_{41}\\delta_4 + w_{51}\\delta_5)$",
      ["$\\delta_1 = (d - Out_1)\\,f'(Net_1)$",
       "$\\delta_1 = f'(Net_1)\\,w_{64}\\,\\delta_6$",
       "$\\delta_1 = w_{41}\\delta_4 + w_{51}\\delta_5$"],
      "Nơ-ron ẩn không có giá trị mong muốn, nên lỗi của nó là tổng $\\delta$ tầng sau nhân trọng số liên kết, rồi nhân $f'(Net_1)$. Phương án cuối quên thừa số đạo hàm.",
      slide=64),
    Q("Phát biểu nào đúng khi so sánh tụt dốc gradient (GD) với SGD?",
      "GD đi theo hướng dốc nhất nhưng mỗi bước chậm; SGD rẻ hơn mỗi bước nhưng đường đi dao động",
      ["SGD luôn đi theo hướng dốc nhất nên hội tụ trơn hơn GD; GD dao động do nhiễu",
       "GD và SGD cho cùng một quỹ đạo, chỉ khác nhau ở cách khởi tạo trọng số ban đầu",
       "SGD tính gradient trên toàn bộ tập dữ liệu, còn GD chỉ dùng một mẫu mỗi lần cập nhật"],
      "GD dùng gradient trên cả tập nên đúng hướng dốc nhất nhưng tốn kém; SGD dùng một mẫu nên gradient nhiễu, quỹ đạo gấp khúc nhưng mỗi bước rất nhanh. Phương án cuối đảo ngược định nghĩa.",
      slide=77),
]
