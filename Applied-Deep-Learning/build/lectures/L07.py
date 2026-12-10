# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 2: "Back-propagation thought time" đúng ra là "Backpropagation through time".
# LỖI NGUỒN: slide 6: tiêu đề "Breft" đúng ra là "Brief"; "No notation of order in time" đúng ra là "notion".
# LỖI NGUỒN: slide 32: "Calcuate" đúng ra là "Calculate".
# LỖI NGUỒN: slide 44: GRU gộp cổng quên và cổng VÀO (input gate) thành cổng cập nhật, không phải "forget and output"; "ports" nên là "gates". Lecture note (trang 125) cũng ghi "cổng quên và cổng ra".
# LỖI NGUỒN: slide 44, 46-48: cổng reset trong hình ghi W_f nhưng công thức dùng W_r; hệ số tự do của cổng reset ghi b_t, đúng ra là b_r.
from lec_lib import S, Q

LECTURE = dict(
    id="L07", title="Mạng hồi quy", en_title="Recurrent Neural Networks",
    note="HocSau_Chuong07_Mang_hoi_quy.pdf", note_pages="Chương 7 (mạng hồi quy): 7.1 dự đoán chuỗi, 7.2 RNN thông thường, 7.3 BPTT, 7.4 LSTM và GRU",
    intro="""Bài gồm năm phần: slide 3-17 đặt bài toán dự đoán chuỗi (phân loại sắc thái, mô hình ngôn ngữ, sinh mô tả ảnh, dịch máy, năm kiểu one-to-one/one-to-many/many-to-one/many-to-many); slide 18-25 dựng RNN thông thường (vanilla RNN) và lan truyền xuôi; slide 26-33 huấn luyện bằng lan truyền ngược theo thời gian (BPTT) và vì sao gradient bị triệt tiêu; slide 34-50 là LSTM, GRU, RNN nhiều tầng và hai chiều; slide 51-58 là ứng dụng.
Học xong cần viết được công thức $h_t=\\tanh(W_x x_t + W_h h_{t-1})$, bốn phương trình LSTM và bốn phương trình GRU, giải thích được vì sao RNN thường khó học phụ thuộc xa còn LSTM dễ hơn, và đếm được số tham số. Hay ra thi: công thức cổng LSTM/GRU, tính một bước cập nhật $c_t$ hoặc $h_t$, phân loại kiểu bài toán chuỗi, nguyên nhân triệt tiêu gradient.""",
)

SLIDES = [
    S(1, "Bìa: Mạng hồi quy", "Bài 7 của môn: mạng hồi quy (Recurrent Neural Network, RNN), loại mạng dành cho dữ liệu dạng chuỗi như văn bản, âm thanh, video.", v=1),
    S(2, "Mục lục",
      """Năm phần: bài toán dự đoán chuỗi, mạng RNN, lan truyền ngược theo thời gian (BPTT), LSTM và GRU, ứng dụng. Trên slide ghi "Back-propagation thought time", đúng ra là "through time".""", v=1),
    S(3, "Chia phần: Dự đoán chuỗi", "Phần 1 trả lời câu hỏi: vì sao cần một kiểu mạng mới khi dữ liệu là chuỗi có độ dài thay đổi.", v=1),
    S(4, "Đầu vào và đầu ra có độ dài thay đổi",
      """Mọi mạng đã học (MLP, CNN) đều nhận một véc-tơ hoặc ảnh có kích thước cố định và trả ra đầu ra cố định. Câu văn, đoạn âm thanh, video thì mỗi mẫu dài một khác.
Cách cũ là ép chuỗi về véc-tơ cố định bằng mã hoá hay trích đặc trưng, nhưng làm vậy dễ mất thứ tự và ngữ nghĩa. RNN xử lý trực tiếp chuỗi dài bao nhiêu cũng được.""", v=2),
    S(5, "Ví dụ: phân loại sắc thái văn bản",
      """Phân loại sắc thái (sentiment classification): đọc một nhận xét và gán nhãn tích cực hay tiêu cực. Câu thứ ba "The movie has its dull parts, but overall, it is worth watching" cho thấy cái khó: có cụm tiêu cực ("dull parts") nhưng kết luận lại tích cực nhờ "but overall".
Mô hình túi từ (bag of words) bỏ mất thứ tự nên dễ đoán sai câu này. Ta cần mô hình đọc tuần tự và nhớ ngữ cảnh, với đầu vào dài ngắn khác nhau.""", v=2),
    S(6, "Nhắc lại mạng truyền thẳng",
      """Mạng truyền thẳng (feedforward) đi một chiều vào, ẩn, ra; đầu ra chỉ phụ thuộc đầu vào hiện tại, số bước tính cố định. Dòng đỏ "No memories" là điểm mấu chốt: mạng không có bộ nhớ, không biết thứ tự thời gian, quên sạch mẫu trước.
Tiêu đề slide ghi "Breft", đúng ra là "Brief"; "notation of order" đúng ra là "notion of order".""", v=2),
    S(7, "Mạng hồi quy: kết nối tạo chu trình",
      """Khác mạng truyền thẳng, trong RNN các kết nối giữa nơ-ron có thể tạo thành chu trình có hướng. Hình: mũi tên đỏ "Recurrent Network" đưa đầu ra của tầng ẩn thứ hai quay lại làm đầu vào của tầng ẩn thứ nhất ở bước sau. Nhờ vòng lặp đó, thông tin từ các bước trước được giữ lại.""", v=2),
    S(8, "Mạng có bộ nhớ: trạng thái ẩn",
      """Ý chính của RNN: đầu ra phụ thuộc cả đầu vào hiện tại lẫn quá khứ gần. Luồng tính thành "Input + prev_hidden -> hidden -> output"; phần tô đỏ prev_hidden là trạng thái ẩn (hidden state) của bước trước, đóng vai trò bộ nhớ.

Mỗi bước, mạng gộp đầu vào mới với trạng thái cũ để tạo trạng thái mới, rồi từ trạng thái mới sinh đầu ra. Câu trích "The past that does not pass away" nói đúng tinh thần: quá khứ không mất đi mà được nén vào $h$.
Lưu ý: kích thước véc-tơ trạng thái ẩn là cố định, dù chuỗi dài bao nhiêu; vì thế bộ nhớ này có giới hạn.""",
      v=3, why="Định nghĩa RNN qua trạng thái ẩn là nền cho mọi công thức phía sau (vanilla RNN, LSTM, GRU); câu hỏi khái niệm \"RNN khác MLP ở đâu\" rất hay gặp."),
    S(9, "RNN cho phân loại sắc thái",
      """Đọc lần lượt "The", "food", "was", "really", "good"; sau mỗi từ, RNN cập nhật trạng thái ẩn $h_1,\\dots,h_5$ (slide gọi là "Memory", "Context"). Chỉ trạng thái cuối $h_5$ đưa vào bộ phân loại để ra ngón cái lên hay xuống. Đây là kiểu nhiều vào, một ra (many-to-one): $h_5$ phải tóm tắt được cả câu.""", v=2),
    S(10, "Mô hình ngôn ngữ",
      """Mô hình ngôn ngữ (language model) ước lượng xác suất từ kế tiếp khi biết các từ trước. Công thức góc phải là mô hình n-gram kiểu back-off $P_{bo}(w_i \\mid w_{i-n+1}\\dots w_{i-1})$: chỉ nhìn $n-1$ từ trước, cửa sổ cố định.
Ví dụ minh hoạ là tài khoản @RNN_Bible đăng những câu "Kinh Thánh" do char-rnn sinh ra: văn phong rất giống thật dù nội dung vô nghĩa.""", v=2),
    S(11, "Mô hình ngôn ngữ RNN mức ký tự",
      """Character RNN: mỗi bước nhận một ký tự và dự đoán ký tự kế tiếp. Hình: nhận ký tự bắt đầu thì đoán "R", rồi lấy "R" làm đầu vào để đoán "I", cứ thế ra "RIGHT". Mũi tên chấm cho thấy ký tự vừa sinh được đưa vòng xuống làm đầu vào bước sau; khác n-gram, ngữ cảnh không bị giới hạn bởi cửa sổ cố định.""", v=2),
    S(12, "Character RNN: ví dụ \"hello\"",
      """Ví dụ kinh điển của Karpathy: bảng chữ cái chỉ có 4 ký tự h, e, l, o; mạng được dạy đọc "hell" để đoán "ello". Đi từ dưới lên:
- Đầu vào là mã one-hot $x_i$ (ví dụ "h" là 1,0,0,0).
- Trạng thái ẩn $h_i$ có 3 chiều, tính từ $W_{xh}x_i$ và $W_{hh}h_{i-1}$.
- Tầng ra nhân $W_{hy}$ cho 4 điểm số, qua softmax thành xác suất (ô màu cam).

Ở bước 1 đáp án là "e" nhưng xác suất của "e" mới 0,13 trong khi "o" được 0,84: mạng đang đoán sai, hàm mất mát lớn. Ở bước 3 đáp án "l" được 0,68, bước 4 "o" được 0,79. Các số này khớp softmax, ví dụ cột 4: $e^{2.2}/(e^{0.2}+e^{-1.5}+e^{-0.1}+e^{2.2})\\approx 0.79$.

Công thức bên phải: theo quy tắc chuỗi, $p(y_1,\\dots,y_n)=\\prod_i p(y_i\\mid y_1,\\dots,y_{i-1})$, và RNN xấp xỉ mỗi thừa số bằng $P_W(y_i\\mid h_i)$ vì $h_i$ đã nén toàn bộ lịch sử.""",
      v=3, why="Ví dụ hello cho số cụ thể để tính softmax và mất mát entropy chéo từng bước, dạng bài tính tay hay ra thi; công thức tích xác suất là định nghĩa mô hình ngôn ngữ dùng lại ở bài NLP."),
    S(13, "Sinh mô tả ảnh", "Bài toán sinh mô tả ảnh (image captioning): cho một bức ảnh, sinh câu mô tả, ví dụ \"The dog is hiding\". Đầu vào cố định (một ảnh), đầu ra là chuỗi từ.", v=1),
    S(14, "Sinh mô tả ảnh: CNN nối RNN",
      """CNN trích đặc trưng ảnh, dùng làm trạng thái khởi đầu $h_0$ của RNN. Bước đầu nhận token "START", sinh "The"; từ vừa sinh làm đầu vào bước sau, sinh tiếp "dog", "is", "hiding", tới khi bộ phân loại ra "STOP" thì dừng. Token STOP cho phép độ dài câu tự do; đây là kiểu một vào, nhiều ra (one-to-many).""", v=2),
    S(15, "Dịch máy", "Ví dụ Google Translate dịch bài thơ \"Correspondances\" của Baudelaire từ tiếng Pháp sang tiếng Anh. Câu nguồn và câu đích dài khác nhau, thứ tự từ cũng khác.", v=1),
    S(16, "Dịch máy: sequence to sequence",
      """Kiểu chuỗi sang chuỗi (sequence to sequence): một RNN đọc hết câu nguồn "Correspondances", "La", "nature"... mà không sinh gì, sau đó mới bắt đầu sinh "Matches", "Nature", "is"... Dấu chấm gạch ở giữa cho thấy hai pha tách rời, nên độ dài vào và ra không cần bằng nhau. Chi tiết encoder-decoder ở slide 58.""", v=2),
    S(17, "Năm kiểu dự đoán với RNN",
      """Hình của Karpathy: ô đỏ là đầu vào, xanh lá là trạng thái ẩn, xanh dương là đầu ra.
- **one to one**: mạng thường, phân lớp ảnh.
- **one to many**: một vào, chuỗi ra; sinh mô tả ảnh.
- **many to one**: chuỗi vào, một ra; phân loại sắc thái câu.
- **many to many** (lệch): đọc hết rồi mới sinh, độ dài vào ra có thể khác; dịch máy.
- **many to many** (đồng bộ): mỗi bước vào một, ra một, cùng độ dài; phân loại video mức từng khung hình (frame).

Hai kiểu many-to-many dễ nhầm: dịch máy có độ trễ vì phải đọc hết câu, còn gán nhãn từng frame thì ra ngay ở mỗi bước. Độ dài chuỗi thay đổi được, nhưng kích thước véc-tơ trạng thái ẩn luôn cố định.""",
      v=3, why="Câu hỏi \"bài toán X thuộc kiểu nào\" gần như luôn có trong đề; hai kiểu many-to-many là bẫy quen thuộc."),
    S(18, "Chia phần: Mạng hồi quy RNN", "Phần 2 viết công thức cụ thể cho RNN thông thường và lan truyền xuôi.", v=1),
    S(19, "Công thức hồi quy tổng quát",
      """Hình trái: tầng ẩn nhận $x_t$, có mũi tên vòng tự nối vào chính nó, sinh $h_t$; bộ phân loại lấy $h_t$ ra $y_t$.

Công thức hồi quy trong khung đỏ: $h_t=f_W(x_t,h_{t-1})$. Trạng thái mới là hàm của đầu vào hiện tại và trạng thái cũ, với **cùng một hàm $f_W$, cùng bộ trọng số $W$ ở mọi bước thời gian**. Nhờ chia sẻ trọng số, số tham số không tăng theo độ dài chuỗi, và quy luật học được ở vị trí đầu câu áp dụng được ở cuối câu.
Lỗi hay gặp: nghĩ mỗi bước có $W$ riêng; khi đó không còn là RNN và không xử lý được chuỗi dài tuỳ ý.""",
      v=3, why="Công thức $h_t=f_W(x_t,h_{t-1})$ và ý chia sẻ trọng số là định nghĩa của RNN, gốc của mọi biến thể LSTM/GRU."),
    S(20, "Duỗi RNN theo thời gian",
      """Duỗi (unroll) vòng lặp ra thành chuỗi bản sao: ở $t=1$ tầng ẩn nhận $h_0$ và $x_1$, ra $h_1$ và $y_1$; $h_1$ chuyển sang $t=2$, và cứ thế. Mạng duỗi trông như một mạng truyền thẳng rất sâu, sâu bằng độ dài chuỗi, nhưng mọi "tầng" dùng chung trọng số. Cách nhìn này là cơ sở của BPTT. $h_0$ thường khởi tạo bằng véc-tơ 0.""", v=2),
    S(21, "Vanilla RNN (Elman)",
      """RNN thông thường (vanilla RNN, mạng Elman 1990) chọn $f_W$ đơn giản nhất: ghép hai véc-tơ $x_t$ và $h_{t-1}$ thành một cột, nhân với ma trận $W$, rồi cho qua tanh:
$$h_t=\\tanh\\left(W\\begin{pmatrix}x_t\\\\ h_{t-1}\\end{pmatrix}\\right)$$
Hình trái là một nơ-ron hình chữ S nhận hai mũi tên $h_{t-1}$ và $x_t$. Toàn bộ "bộ nhớ" chỉ là một tầng tuyến tính cộng một phi tuyến; ở thực tế thường cộng thêm hệ số tự do (bias), slide bỏ qua cho gọn.""",
      v=3, why="Phương trình vanilla RNN là công thức bắt buộc phải thuộc; LSTM và GRU đều được dựng bằng cách thêm cổng vào chính dạng này."),
    S(22, "Hàm tanh và quan hệ với sigmoid",
      """Đồ thị: tanh (đỏ) chạy từ -1 đến 1 và đối xứng qua gốc, sigmoid $\\sigma$ (xanh) chạy từ 0 đến 1. Công thức $\\tanh(a)=\\frac{e^a-e^{-a}}{e^a+e^{-a}}=2\\sigma(2a)-1$: tanh chỉ là sigmoid giãn trục ngang và kéo về khoảng $[-1,1]$.
RNN dùng tanh cho trạng thái ẩn vì giá trị có tâm 0, có cả âm lẫn dương, và bị chặn nên không phình to qua nhiều bước.""", v=2),
    S(23, "Đạo hàm tanh và vùng bão hoà",
      """Đạo hàm $\\frac{d}{da}\\tanh(a)=1-\\tanh^2(a)$. Đường tím trên đồ thị: đỉnh bằng 1 tại $a=0$, và tụt rất nhanh về 0 khi $|a|$ lớn hơn khoảng 2.
Ví dụ số: nếu $\\tanh(a)=0{,}9$ thì đạo hàm chỉ còn $1-0{,}81=0{,}19$; nếu $\\tanh(a)=0{,}99$ thì còn khoảng $0{,}02$. Vùng hai đầu phẳng gọi là vùng bão hoà. Đạo hàm luôn $\\le 1$, nên mỗi lần gradient đi ngược qua một bước tanh nó chỉ có thể giữ nguyên hoặc nhỏ đi; đây là một nguồn gây triệt tiêu gradient ở slide 31.""",
      v=3, why="Công thức $1-\\tanh^2$ xuất hiện trong mọi phương trình lan truyền ngược của RNN; bài tính giá trị đạo hàm tại một điểm là dạng câu thi dễ ra."),
    S(24, "Tách ma trận W thành W_x và W_h",
      """Viết lại phép nhân khối: ma trận $W$ cỡ $m\\times(n+m)$ chia thành hai khối, $W_x$ cỡ $m\\times n$ (xanh lá) nhân với $x_t$ có $n$ chiều, và $W_h$ cỡ $m\\times m$ (xanh dương) nhân với $h_{t-1}$ có $m$ chiều. Do đó
$$h_t=\\tanh(W_x x_t+W_h h_{t-1}).$$
Hai cách viết tương đương hoàn toàn. Đếm tham số: với $n=100$, $m=128$, $W$ có $128\\times 228=29184$ phần tử (chưa tính bias). $W_h$ luôn vuông vì nối trạng thái ẩn với chính nó; ma trận này là thủ phạm của triệt tiêu và bùng nổ gradient ở phần sau.""",
      v=3, why="Kích thước $W_x$, $W_h$ là cơ sở để đếm số tham số RNN/LSTM/GRU, dạng bài tính hay ra; tách $W_h$ ra cũng cần để hiểu triệt tiêu gradient."),
    S(25, "Lan truyền xuôi trong RNN",
      """Ghép đủ ba phương trình cho mỗi bước $t$:
- $h_t=\\tanh W\\binom{x_t}{h_{t-1}}$: cập nhật trạng thái ẩn.
- $y_t=\\mathrm{softmax}(W_y h_t)$: phân phối xác suất trên các lớp hay các từ.
- $e_t=-\\log(y_t(GT_t))$: mất mát entropy chéo, lấy log xác suất mà mạng gán cho đáp án đúng $GT_t$ (ground truth).

Đường nét đứt nối các khối là ký hiệu **trọng số dùng chung (shared weights)**: mọi khối tanh dùng chung $W$, mọi khối đầu ra dùng chung $W_y$. Đường cong xanh cho thấy $h_1$ được chuyển xuống làm đầu vào của bước 2. Mất mát của cả chuỗi là tổng $e_1+e_2+e_3$.""",
      v=3, why="Ba phương trình xuôi này là dữ liệu đầu vào cho BPTT, và công thức $e_t$ dùng trong bài tính mất mát từ xác suất softmax."),
    S(26, "Chia phần: Lan truyền ngược theo thời gian", "Phần 3: huấn luyện RNN bằng lan truyền ngược theo thời gian (Backpropagation Through Time, BPTT) và vấn đề gradient.", v=1),
    S(27, "BPTT và BPTT cắt cụt",
      """BPTT là cách phổ biến nhất để huấn luyện RNN, và thực chất chỉ là lan truyền ngược thường áp lên mạng đã duỗi: coi mạng duỗi là một mạng truyền thẳng lớn nhận cả chuỗi làm đầu vào.
Điểm riêng: một trọng số như $W_h$ có nhiều bản sao trong mạng duỗi (mỗi bước một bản). Gradient được tính tại từng bản sao, rồi **cộng lại (hoặc lấy trung bình)** để cập nhật một trọng số chung.

Chuỗi dài, ví dụ 1000 ký tự, thì phải lưu 1000 trạng thái và nhân hơn 1000 lần ma trận khi đi ngược: tốn bộ nhớ, chậm, gradient dễ bất ổn. Thực tế dùng **BPTT cắt cụt (truncated BPTT)**: chạy xuôi $k_1$ bước, lan truyền ngược chỉ $k_2$ bước gần nhất, rồi lặp lại. Trạng thái ẩn vẫn được chuyển tiếp qua các đoạn, chỉ gradient là bị cắt.""",
      v=3, why="Câu hỏi \"gradient của trọng số dùng chung được tính thế nào\" và \"truncated BPTT là gì\" là hai câu lý thuyết hay gặp nhất của phần huấn luyện RNN."),
    S(28, "Lan truyền xuôi trên mạng duỗi",
      """Nhắc lại chiều xuôi trước khi đi ngược: các mũi tên đi từ dưới lên, $h_0,x_1\\to h_1\\to y_1\\to e_1$, rồi $h_1$ vòng sang bước 2. Mọi giá trị trung gian $h_t$, $y_t$ cần lưu lại vì chiều ngược sẽ dùng chúng.""", v=2),
    S(29, "Lan truyền ngược trên mạng duỗi",
      """Cùng sơ đồ nhưng mũi tên đảo chiều: từ mỗi mất mát $e_t$, gradient chạy xuống $y_t$, $h_t$, qua tanh, rồi tách ra tới $W$, $x_t$ và $h_{t-1}$. Đường cong xanh giờ đi ngược: gradient ở $h_2$ còn chảy về $h_1$, nên $h_1$ nhận gradient từ cả $e_1$ lẫn các mất mát phía sau.""", v=2),
    S(30, "Công thức lan truyền ngược qua một bước",
      """Xét một bước với $h_t=\\tanh(W_x x_t+W_h h_{t-1})$. Gradient $\\partial e/\\partial h_t$ đến từ phía trên (lỗi ở $y_t$ và từ bước sau). Đi qua tanh thì nhân từng phần tử với đạo hàm $1-\\tanh^2(\\cdot)$, rồi chia ba nhánh như hình trái:
- tới $W_h$: $\\frac{\\partial e}{\\partial W_h}=\\left(\\frac{\\partial e}{\\partial h_t}\\odot(1-\\tanh^2(\\cdot))\\right)h_{t-1}^T$
- tới $W_x$: tương tự nhưng nhân với $x_t^T$
- về bước trước: $\\frac{\\partial e}{\\partial h_{t-1}}=W_h^T\\left((1-\\tanh^2(\\cdot))\\odot\\frac{\\partial e}{\\partial h_t}\\right)$

Ký hiệu $\\odot$ là nhân từng phần tử. Phương trình thứ ba là quan trọng nhất: mỗi lần lùi một bước thời gian, gradient bị nhân với $W_h^T$ và với đạo hàm tanh.""",
      v=3, why="Ba công thức này là BPTT viết tường minh; phương trình $\\partial e/\\partial h_{t-1}$ là chìa khoá giải thích triệt tiêu gradient và lý do ra đời LSTM."),
    S(31, "Triệt tiêu gradient do bão hoà tanh",
      """Muốn biết $e_n$ phụ thuộc vào $h_k$ ở rất xa phía trước ($k\\ll n$), ta phải áp phương trình $\\partial e/\\partial h_{t-1}$ liên tiếp $n-k$ lần, tức là nhân $n-k$ thừa số.
Mỗi thừa số chứa $1-\\tanh^2$. Đồ thị nhắc lại: khi đầu ra tanh lớn (gần $\\pm 1$) thì đạo hàm gần 0, gọi là vùng bão hoà. Chỉ cần nhiều bước rơi vào vùng này, tích các thừa số co về 0 rất nhanh; thông tin từ bước $k$ gần như không còn ảnh hưởng tới việc cập nhật trọng số.""",
      v=3, why="Đây là nguyên nhân thứ nhất của triệt tiêu gradient trong RNN, câu hỏi \"vì sao RNN khó học phụ thuộc xa\" luôn đòi nêu được ý này."),
    S(32, "Triệt tiêu gradient do ma trận W_h",
      """Nguyên nhân thứ hai nằm ở $W_h^T$, bị nhân lặp lại $n-k$ lần. Trực giác với trường hợp vô hướng: nếu $W_h=0{,}5$ thì sau 20 bước gradient còn $0{,}5^{20}\\approx 10^{-6}$; nếu $W_h=1{,}5$ thì thành $1{,}5^{20}\\approx 3300$.
Slide nêu: giá trị riêng lớn nhất của $W_h$ nhỏ hơn 1 thì gradient bị triệt tiêu (vanishing gradient). Ngược lại, lớn hơn 1 có thể gây bùng nổ gradient (exploding gradient). Nói chặt chẽ, điều kiện đủ cho triệt tiêu dùng giá trị suy biến lớn nhất (chuẩn phổ) của $W_h$; giá trị riêng là cách nói gần đúng thường dùng trong bài giảng.
Bùng nổ thường xử lý bằng cắt gradient (gradient clipping); triệt tiêu thì cần đổi kiến trúc, chính là LSTM/GRU. Trên slide có lỗi gõ "Calcuate", đúng là "Calculate".""",
      v=3, why="Phân biệt triệt tiêu và bùng nổ gradient theo độ lớn của $W_h$, cùng cách xử lý tương ứng, là nội dung thi kinh điển của chương RNN."),
    S(33, "Ưu nhược điểm của RNN",
      """Ưu điểm:
- Xử lý được đầu vào dài bao nhiêu cũng được.
- Về lý thuyết, bước $t$ dùng được thông tin từ rất nhiều bước trước.
- Kích thước mô hình không tăng theo độ dài chuỗi, vì dùng chung trọng số.
- Cùng trọng số cho mọi bước nên mọi vị trí được xử lý đối xứng như nhau.

Nhược điểm:
- Tính tuần tự, bước $t$ phải đợi bước $t-1$, không song song hoá theo thời gian được nên chậm.
- Thực tế khó lấy thông tin từ nhiều bước trước, hệ quả trực tiếp của triệt tiêu gradient ở slide 31-32.

Nhược điểm thứ nhất về sau dẫn tới Transformer; nhược điểm thứ hai dẫn tới LSTM và GRU ngay phần sau.""",
      v=3, why="Bảng ưu nhược điểm hay ra dưới dạng câu \"phát biểu nào sai về RNN\"; nó cũng giải thích vì sao cần LSTM/GRU và sau này là Transformer."),
    S(34, "Chia phần: LSTM và GRU", "Phần 4: hai biến thể có cổng (gated) của RNN, sinh ra để giảm triệt tiêu gradient và học được phụ thuộc xa (long-term dependencies).", v=1),
    S(35, "LSTM: thêm trạng thái tế bào",
      """Mạng bộ nhớ dài-ngắn hạn (Long Short-Term Memory, LSTM) của Hochreiter và Schmidhuber (1997). So với vanilla RNN, khối LSTM có thêm một đường thứ hai: ngoài $h_{t-1}\\to h_t$ còn có $c_{t-1}\\to c_t$, gọi là trạng thái tế bào (cell state). Hình cho thấy đường $c$ chạy thẳng xuyên qua khối như băng chuyền; $x_t$ và $h_{t-1}$ chỉ "tác động" lên nó. Mục tiêu ghi trên slide: dùng ô nhớ để tránh gradient bị triệt tiêu.""", v=2),
    S(36, "Ô nhớ LSTM: cập nhật cộng dồn",
      """Dựng LSTM từng bước. Bước đầu chỉ có ô nhớ:
- $g_t=\\tanh W_g\\binom{x_t}{h_{t-1}}$: nội dung mới đề xuất, giống hệt một bước vanilla RNN.
- $c_t=c_{t-1}+g_t$: ô nhớ **cộng dồn** nội dung mới vào giá trị cũ (vòng có dấu cộng trong hình).
- $h_t=\\tanh c_t$: đầu ra là ô nhớ đã nén về $[-1,1]$.

Điểm mấu chốt là phép cộng: $\\partial c_t/\\partial c_{t-1}=1$, gradient đi ngược qua ô nhớ không bị nhân với $W_h$ hay đạo hàm tanh. So với vanilla RNN, nơi trạng thái mới được tính lại hoàn toàn qua ma trận và tanh, đây là thay đổi nhỏ nhưng quyết định.""",
      v=3, why="Ý tưởng cập nhật cộng dồn là lý do cốt lõi giúp LSTM chống triệt tiêu gradient; hiểu bước này thì các cổng phía sau chỉ là tinh chỉnh."),
    S(37, "Ô nhớ LSTM: sơ đồ trước khi thêm cổng", "Cùng sơ đồ slide trước nhưng bỏ các công thức $c_t$, $h_t$, chỉ giữ $g_t$; đây là bước chuyển để slide sau chèn cổng vào trên đường từ $g_t$ tới ô nhớ.", v=1),
    S(38, "Cổng vào (input gate)",
      """Cộng thẳng $g_t$ vào ô nhớ ở mọi bước thì ô nhớ sẽ đầy rác. Thêm cổng vào (input gate):
$$i_t=\\sigma\\left(W_i\\binom{x_t}{h_{t-1}}+b_i\\right),\\qquad c_t=c_{t-1}+i_t\\odot g_t$$
Cổng dùng sigmoid nên mỗi phần tử nằm trong $(0,1)$, nhân từng phần tử (chấm tròn trong hình) với $g_t$: phần tử nào $i_t\\approx 0$ thì nội dung mới bị chặn, $\\approx 1$ thì cho qua hết.
Phân biệt vai trò hai hàm: **sigmoid để làm cổng** (tỉ lệ cho qua), **tanh để tạo nội dung** (giá trị có dấu).""",
      v=3, why="Công thức cổng vào và quy tắc \"sigmoid cho cổng, tanh cho nội dung\" là kiến thức bắt buộc khi viết hay đọc phương trình LSTM."),
    S(39, "Cổng ra (output gate)",
      """Thêm cổng ra (output gate) quyết định phần nào của ô nhớ được lộ ra làm trạng thái ẩn:
$$o_t=\\sigma\\left(W_o\\binom{x_t}{h_{t-1}}+b_o\\right),\\qquad h_t=o_t\\odot\\tanh c_t$$
Nhờ đó ô nhớ có thể giữ một thông tin lâu dài (ví dụ chủ ngữ số nhiều) mà không phải lúc nào cũng đưa ra ngoài; chỉ khi cần (gặp động từ) cổng ra mới mở. Lưu ý $h_t$ vẫn là thứ được truyền sang bước sau và đưa lên tầng phân loại; $c_t$ là bộ nhớ nội bộ.""",
      v=3, why="Phương trình $h_t=o_t\\odot\\tanh c_t$ hay bị viết nhầm (quên tanh hoặc nhầm thành $o_t\\odot c_t$), là chi tiết đề thi hay kiểm tra."),
    S(40, "Cổng quên (forget gate): LSTM hoàn chỉnh",
      """Cổng cuối cùng là cổng quên (forget gate), nằm phía dưới hình:
$$f_t=\\sigma\\left(W_f\\binom{x_t}{h_{t-1}}+b_f\\right),\\qquad c_t=f_t\\odot c_{t-1}+i_t\\odot g_t$$
Giờ ô nhớ cũ không còn được giữ nguyên mặc định mà bị nhân với $f_t$: $f_t\\approx 1$ giữ lại, $f_t\\approx 0$ xoá đi (ví dụ gặp dấu chấm câu, chủ ngữ mới).

Ví dụ số với một phần tử: $c_{t-1}=2$, $f_t=0{,}5$, $i_t=0{,}8$, $g_t=-0{,}5$ thì $c_t=0{,}5\\cdot 2+0{,}8\\cdot(-0{,}5)=0{,}6$. Ba cổng $i,f,o$ đều dùng sigmoid, có trọng số và bias riêng, cùng nhận $x_t$ và $h_{t-1}$.""",
      v=3, why="Phương trình $c_t=f_t\\odot c_{t-1}+i_t\\odot g_t$ là công thức trung tâm của LSTM, gần như chắc chắn xuất hiện trong đề, kể cả dạng tính một bước bằng số."),
    S(41, "Tóm tắt lan truyền xuôi LSTM",
      """Viết gọn cả bốn đại lượng bằng một phép nhân ma trận: xếp chồng $W_g,W_i,W_f,W_o$ thành một ma trận lớn, nhân với $\\binom{x_t}{h_{t-1}}$, rồi áp tanh cho khối đầu và sigmoid cho ba khối sau. Sau đó
- $c_t=f_t\\odot c_{t-1}+i_t\\odot g_t$
- $h_t=o_t\\odot\\tanh c_t$

Hình dưới (từ CS231n) đúng là cách cài đặt: "stack" ghép $h_{t-1}$ và $x_t$, một phép nhân với $W$ tách ra f, i, g, o. Hệ quả để đếm tham số: với đầu vào $n$ chiều, trạng thái $m$ chiều, $W$ có cỡ $4m\\times(n+m)$, cộng $4m$ bias, gấp 4 lần vanilla RNN. Ví dụ $n=100,m=128$: $4\\times(128\\cdot 228+128)=117248$ tham số.""",
      v=3, why="Dạng xếp chồng cho thấy LSTM tốn gấp 4 lần tham số so với RNN thường; bài đếm tham số LSTM là câu tính toán quen thuộc."),
    S(42, "Lan truyền ngược trong LSTM",
      """Mũi tên đỏ trên cùng là đường gradient từ $c_t$ về $c_{t-1}$: nó chỉ đi qua dấu cộng và một phép nhân từng phần tử với $f_t$, **không qua phép nhân ma trận và không qua tanh**. Cụ thể $\\partial c_t/\\partial c_{t-1}=f_t$ (theo đường trực tiếp).
So với vanilla RNN, nơi mỗi bước lùi gradient bị nhân $W_h^T$ và $1-\\tanh^2$, ở đây nếu mạng học được $f_t$ gần 1 thì gradient đi qua hàng chục, hàng trăm bước mà gần như giữ nguyên độ lớn. Đường này hay được gọi là "đường cao tốc gradient", ý tưởng gần với kết nối tắt của ResNet.""",
      v=3, why="Câu hỏi \"vì sao LSTM giảm được triệt tiêu gradient\" chỉ được điểm khi nêu đúng ý gradient qua $c$ chỉ là nhân từng phần tử với $f_t$, không qua $W$ và tanh."),
    S(43, "LSTM có giải quyết hẳn triệt tiêu gradient?",
      """Câu trả lời của slide là: không hoàn toàn. LSTM giúp giữ thông tin qua nhiều bước dễ hơn; ví dụ nếu $f=1$ và $i=0$ thì ô nhớ được giữ nguyên vô thời hạn. Với vanilla RNN, mạng phải tự học một ma trận $W_h$ đặc biệt mới giữ được thông tin, việc này khó hơn nhiều.
Nhưng LSTM **không bảo đảm** hết triệt tiêu hay bùng nổ gradient: khi cổng quên nhỏ, gradient qua $c$ vẫn co lại; các đường đi qua $h$ vẫn có ma trận. LSTM chỉ cho mô hình một cách dễ hơn để học phụ thuộc xa.""",
      v=3, why="Đề hay cài phương án \"LSTM loại bỏ hoàn toàn triệt tiêu gradient\"; slide này cho câu trả lời chuẩn để loại phương án đó."),
    S(44, "Gated Recurrent Unit (GRU)",
      """GRU (Cho và cộng sự, 2014) là phiên bản gọn hơn LSTM:
- Không có trạng thái tế bào riêng; gộp $c$ và $h$ thành một trạng thái $h$.
- Chỉ có hai cổng: cổng cập nhật $z_t$ (update gate) và cổng đặt lại $r_t$ (reset gate).

Trên slide ghi GRU gộp cổng "forget" và "output" thành cổng "update" (lecture note cũng ghi "cổng quên và cổng ra"); theo bài báo gốc và các tài liệu chuẩn thì **cổng cập nhật thay cho cặp cổng quên và cổng vào**: $z_t$ vừa quyết định giữ bao nhiêu cái cũ, vừa nhận bao nhiêu cái mới. Trong hình, cổng reset ghi trọng số $W_f$ nhưng công thức ở các slide sau dùng $W_r$; hiểu là cùng một ma trận.""",
      v=3, why="Hai cổng của GRU và việc cổng cập nhật thay cho cặp quên/vào là câu so sánh LSTM-GRU rất hay ra; cần biết slide ghi chưa chính xác chỗ này."),
    S(45, "GRU (1): xuất phát từ vanilla RNN", "Dựng GRU từng bước giống LSTM: bắt đầu từ một nơ-ron vanilla RNN $h_t=\\tanh W\\binom{x_t}{h_{t-1}}$, chưa có cổng nào.", v=1),
    S(46, "GRU (2): cổng đặt lại",
      """Thêm cổng đặt lại (reset gate):
$$r_t=\\sigma\\left(W_r\\binom{x_t}{h_{t-1}}+b_r\\right),\\qquad h'_t=\\tanh W\\begin{pmatrix}x_t\\\\ r_t\\odot h_{t-1}\\end{pmatrix}$$
Cổng nhân từng phần tử vào $h_{t-1}$ **trước khi** tính trạng thái đề xuất $h'_t$. Nếu $r_t\\approx 0$, $h'_t$ gần như chỉ dựa vào $x_t$, tức là "quên" quá khứ khi tính nội dung mới; hữu ích khi gặp ranh giới câu hay đoạn.
Trên slide hệ số tự do ghi $b_t$, đúng ra là $b_r$ (bias của cổng reset, không phụ thuộc thời điểm $t$).""",
      v=3, why="Cổng reset tác động lên $h_{t-1}$ bên trong tanh, khác hẳn cổng quên LSTM tác động lên ô nhớ; đây là điểm dễ nhầm khi so sánh hai kiến trúc."),
    S(47, "GRU (3): cổng cập nhật",
      """Thêm cổng cập nhật $z_t=\\sigma\\left(W_z\\binom{x_t}{h_{t-1}}+b_z\\right)$, cùng dạng sigmoid như mọi cổng khác. Trong hình mũi tên từ $z_t$ đi xuống, chưa nối vào đâu: slide sau sẽ dùng $z_t$ để trộn $h_{t-1}$ với $h'_t$.""", v=2),
    S(48, "GRU (4): trộn trạng thái cũ và mới",
      """Phương trình cuối:
$$h_t=(1-z_t)\\odot h_{t-1}+z_t\\odot h'_t$$
$h_t$ là trung bình có trọng số giữa trạng thái cũ và trạng thái đề xuất; một cổng $z_t$ làm việc của cả cổng quên ($1-z_t$) và cổng vào ($z_t$) bên LSTM. Khi $z_t\\approx 0$, $h_t\\approx h_{t-1}$: thông tin được chép nguyên sang bước sau, gradient cũng đi thẳng, cùng cơ chế chống triệt tiêu như LSTM.

Ví dụ: $h_{t-1}=0{,}8$, $h'_t=-0{,}4$, $z_t=0{,}25$ thì $h_t=0{,}75\\cdot 0{,}8+0{,}25\\cdot(-0{,}4)=0{,}5$. Lưu ý quy ước: có tài liệu (bài báo gốc của Cho) viết ngược vai trò, $h_t=z_t\\odot h_{t-1}+(1-z_t)\\odot h'_t$; khi làm bài theo đúng công thức đề cho. GRU có 3 khối trọng số ($W_r,W_z,W$) nên ít tham số hơn LSTM (4 khối).""",
      v=3, why="Công thức nội suy $h_t$ của GRU hay ra dạng tính một bước bằng số, và bẫy quy ước $z$ hay $1-z$ đứng trước $h_{t-1}$."),
    S(49, "RNN nhiều tầng",
      """Có thể chồng nhiều tầng RNN: chuỗi trạng thái ẩn của tầng dưới làm chuỗi đầu vào của tầng trên. Hình có ba tầng ẩn (xám đậm dần) trên 6 bước $x_1..x_6$, đầu ra $y_t$ lấy từ tầng cao nhất. Tầng thấp học đặc trưng cục bộ, tầng cao học đặc trưng trừu tượng hơn; thực tế thường dùng 2 đến 4 tầng LSTM/GRU.""", v=2),
    S(50, "RNN hai chiều",
      """RNN hai chiều (bidirectional RNN) chạy hai RNN độc lập: một đọc xuôi $x_1\\to x_6$ (hàng xám dưới), một đọc ngược $x_6\\to x_1$ (hàng cam). Đầu ra $y_t$ nhận cả hai trạng thái, thường là ghép nối, nên mỗi vị trí biết cả ngữ cảnh trái lẫn phải.
Chỉ dùng được khi có sẵn toàn bộ chuỗi, như nhận dạng tiếng nói ghi sẵn hay gán nhãn từ trong câu; không dùng cho sinh văn bản từng từ, vì lúc sinh chưa có "tương lai".""", v=2),
    S(51, "Chia phần: Ứng dụng RNN", "Phần 5: một số ứng dụng cụ thể, gồm phân loại chuỗi, sinh văn bản, sinh mô tả ảnh và dịch máy.", v=1),
    S(52, "Phân loại chuỗi: dùng trạng thái cuối",
      """Cách đơn giản nhất: đầu ra ở các bước giữa ($h_1$, $h_2$...) bị bỏ qua (ô "Ignore"), chỉ $h_n$ của từ cuối "good" vào bộ phân loại tuyến tính. Nhược điểm: với câu dài, $h_n$ thiên về các từ cuối, thông tin đầu câu dễ phai.""", v=2),
    S(53, "Phân loại chuỗi: gộp mọi trạng thái",
      """Cải tiến: gộp toàn bộ $h_1,\\dots,h_n$ thành một véc-tơ, ở đây là $h=\\mathrm{Sum}(\\dots)$ (cũng có thể lấy trung bình hoặc max), rồi mới phân loại. Mọi vị trí đều góp trực tiếp vào quyết định, gradient cũng chảy thẳng về từng bước, đỡ phụ thuộc vào trí nhớ của $h_n$. Đây là cách làm trong hướng dẫn LSTM phân loại sắc thái của deeplearning.net.""", v=2),
    S(54, "Phân loại chuỗi với Bi-RNN",
      """Thay RNN một chiều bằng Bi-RNN (mũi tên hai đầu giữa các khối): mỗi $h_t$ giờ chứa ngữ cảnh cả hai phía, rồi vẫn gộp bằng tổng và phân loại tuyến tính. Với phân loại cả câu, toàn bộ câu có sẵn từ đầu nên Bi-RNN luôn dùng được và thường tốt hơn.""", v=2),
    S(55, "Character RNN: chất lượng theo số vòng lặp",
      """Văn bản sinh bởi char-RNN học trên tiểu thuyết "Chiến tranh và hoà bình". Ở vòng lặp 100: chuỗi ký tự lộn xộn nhưng đã có dấu cách. Vòng 300: xuất hiện dấu ngoặc kép, chữ hoa. Vòng 700: nhiều từ tiếng Anh thật. Vòng 2000: tên nhân vật Natasha, Pierre, Princess Mary, câu gần đúng ngữ pháp. Mạng tự học chính tả rồi cú pháp chỉ từ việc đoán ký tự kế tiếp.""", v=2),
    S(56, "Sinh mô tả ảnh: kiến trúc", "Nhắc lại sơ đồ slide 14: CNN mã hoá ảnh thành $h_0$, RNN sinh từng từ từ token START tới STOP, từ vừa sinh làm đầu vào bước kế.", v=1),
    S(57, "Sinh mô tả ảnh: kết quả mẫu",
      """Kết quả thật của mô hình CNN+RNN, xếp theo bốn mức màu ở chân hình: cột xanh lá mô tả đúng ("A person riding a motorcycle on a dirt road"), cột cam sai nhỏ ("Two hockey players are fighting over the puck"), cột vàng chỉ hơi liên quan, cột đỏ sai hẳn ("A yellow school bus" cho một chiếc ô tô vàng). Câu luôn đúng ngữ pháp, lỗi nằm ở chỗ nhận diện nội dung ảnh.""", v=1),
    S(58, "Dịch máy nơ-ron: seq2seq và encoder-decoder",
      """Hai bài báo nền tảng năm 2014.
- **Sequence-to-sequence** (Sutskever, Vinyals, Le): một LSTM đọc câu nguồn A, B, C tới token <EOS>; ngay sau đó bắt đầu sinh W, X, Y, Z, mỗi từ vừa sinh làm đầu vào bước kế, tới khi sinh <EOS>.
- **Encoder-decoder** (Cho và cộng sự, cũng là bài báo giới thiệu GRU): bộ mã hoá (encoder) nén cả câu $x_1..x_T$ thành một véc-tơ ngữ cảnh $c$; bộ giải mã (decoder) sinh $y_1..y_{T'}$, mỗi bước đều nhìn $c$ (các mũi tên chấm từ $c$).

Độ dài $T$ và $T'$ khác nhau được, đây là kiểu many-to-many lệch ở slide 17. Điểm yếu: cả câu dài bị ép vào một véc-tơ $c$ cố định; cơ chế chú ý (attention) và Transformer ở bài sau ra đời để gỡ nút thắt này.""",
      v=3, why="Kiến trúc encoder-decoder là nền cho attention và Transformer ở bài NLP; câu hỏi \"thông tin câu nguồn được truyền sang decoder bằng gì\" hay xuất hiện."),
    S(59, "Tài liệu tham khảo", "Bài dựa trên CS231n, CS224n (bài 6 về mô hình ngôn ngữ RNN, bài 7 về LSTM/GRU) và bài giảng Training RNNs của Roger Grosse (CSC321); hai bài CS224n là nguồn đọc thêm tốt nhất cho triệt tiêu gradient.", v=1),
]

QUESTIONS = [
    Q("Trong ví dụ character RNN \"hello\" (slide 12), ở bước 3 mô hình gán xác suất 0,68 cho ký tự đúng \"l\". Mất mát entropy chéo $e_3=-\\log(y_3(GT_3))$ (log tự nhiên) xấp xỉ bao nhiêu?",
      "0,39", ["0,68", "0,32", "1,90"],
      "$e_3=-\\ln 0{,}68\\approx 0{,}386$. 0,68 là chính xác suất, 0,32 là $1-0{,}68$, còn 1,9 là điểm số (logit) trước softmax, không phải mất mát.",
      slide=25, chk="abs(-log(0.68) - 0.39) < 0.01"),
    Q("Vanilla RNN với $x_t$ có 100 chiều, $h_t$ có 128 chiều, $h_t=\\tanh W\\binom{x_t}{h_{t-1}}$. Không tính bias, ma trận $W$ có bao nhiêu phần tử?",
      "29184", ["16384", "12800", "58368"],
      "$W$ cỡ $m\\times(n+m)=128\\times 228=29184$. 16384 chỉ là $W_h$ ($128^2$), 12800 chỉ là $W_x$, 58368 là đếm gấp đôi.",
      slide=24, chk="128*(100+128) == 29184"),
    Q("Một tầng LSTM có đầu vào 100 chiều, trạng thái ẩn 128 chiều. Tính cả bias, số tham số của các cổng và khối $g$ (theo dạng xếp chồng ở slide 41) là bao nhiêu?",
      "117248", ["29312", "87936", "116736"],
      "LSTM có 4 khối $W_g,W_i,W_f,W_o$, mỗi khối $128\\times 228$ cộng 128 bias: $4\\times 29312=117248$. 29312 là của vanilla RNN, 87936 là 3 khối (cỡ GRU), 116736 là quên bias.",
      slide=41, chk="4*(128*(100+128)+128) == 117248"),
    Q("RNN vô hướng có $W_h=0{,}5$, giả sử tanh luôn ở vùng gần tuyến tính (đạo hàm xấp xỉ 1). Gradient lan ngược 20 bước bị nhân với hệ số xấp xỉ bao nhiêu?",
      "khoảng 9,5·10⁻⁷", ["khoảng 10 (bằng 0,5×20)", "khoảng 0,025", "bằng 1, không đổi"],
      "Mỗi bước lùi nhân thêm $W_h$, sau 20 bước là $0{,}5^{20}\\approx 9{,}5\\cdot 10^{-7}$: triệt tiêu gradient. Nhầm nhân thành cộng sẽ ra 10, chia sẽ ra 0,025.",
      slide=32, chk="abs(0.5**20 - 9.5e-7) < 1e-8"),
    Q("Một phần tử của LSTM có $c_{t-1}=2$, $f_t=0{,}5$, $i_t=0{,}8$, $g_t=-0{,}5$. Giá trị $c_t$ là bao nhiêu?",
      "0,6", ["1,4", "1,6", "2,0"],
      "$c_t=f_t c_{t-1}+i_t g_t=0{,}5\\cdot 2+0{,}8\\cdot(-0{,}5)=1-0{,}4=0{,}6$. 1,4 là quên dấu âm của $g_t$, 1,6 là bỏ cổng quên ($2-0{,}4$), 2,0 là coi $f$ và $i$ như không tác dụng.",
      slide=40, chk="abs(0.5*2 + 0.8*(-0.5) - 0.6) < 1e-9"),
    Q("GRU theo công thức slide 48: $h_t=(1-z_t)\\odot h_{t-1}+z_t\\odot h'_t$. Với $h_{t-1}=0{,}8$, $h'_t=-0{,}4$, $z_t=0{,}25$ thì $h_t$ bằng bao nhiêu?",
      "0,5", ["-0,1", "0,4", "0,2"],
      "$0{,}75\\cdot 0{,}8+0{,}25\\cdot(-0{,}4)=0{,}6-0{,}1=0{,}5$. Đáp án -0,1 là đảo vai trò $z$ và $1-z$; 0,4 là cộng thẳng hai trạng thái; 0,2 là chỉ lấy $z\\cdot h_{t-1}$.",
      slide=48, chk="abs(0.75*0.8 + 0.25*(-0.4) - 0.5) < 1e-9"),
    Q("Bài toán sinh mô tả ảnh bằng CNN + RNN thuộc kiểu dự đoán chuỗi nào?",
      "Một vào, nhiều ra (one-to-many)", ["Nhiều vào, một ra (many-to-one)", "Nhiều vào, nhiều ra đồng bộ", "Một vào, một ra (one-to-one)"],
      "Đầu vào là một ảnh cố định, đầu ra là chuỗi từ dài tuỳ ý. Many-to-one là phân loại sắc thái, many-to-many đồng bộ là gán nhãn từng frame video.",
      slide=17),
    Q("Vì sao LSTM giảm được hiện tượng triệt tiêu gradient so với vanilla RNN?",
      "Gradient từ $c_t$ về $c_{t-1}$ chỉ nhân từng phần tử với $f_t$, không qua $W_h$ và tanh",
      ["LSTM thay tanh bằng ReLU nên đạo hàm của mọi bước luôn đúng bằng 1",
       "LSTM không cần BPTT vì mỗi bước được huấn luyện độc lập với nhau",
       "LSTM bảo đảm loại bỏ hoàn toàn cả triệt tiêu lẫn bùng nổ gradient"],
      "Đường ô nhớ $c_t=f_t\\odot c_{t-1}+i_t\\odot g_t$ cho $\\partial c_t/\\partial c_{t-1}=f_t$, không có ma trận hay tanh. LSTM vẫn dùng tanh, vẫn huấn luyện bằng BPTT, và slide 43 nói rõ nó không bảo đảm hết triệt tiêu/bùng nổ.",
      slide=42),
    Q("Cổng cập nhật $z_t$ của GRU đảm nhận vai trò của những cổng nào trong LSTM?",
      "Cổng quên và cổng vào", ["Cổng quên và cổng ra", "Cổng vào và cổng ra", "Chỉ riêng cổng ra"],
      "Trong $h_t=(1-z_t)\\odot h_{t-1}+z_t\\odot h'_t$, $1-z_t$ quyết định giữ bao nhiêu cái cũ (như cổng quên), $z_t$ quyết định nhận bao nhiêu cái mới (như cổng vào). Slide 44 ghi \"forget và output\" là chưa chính xác.",
      slide=44),
    Q("Truncated BPTT với tham số $k_1$, $k_2$ nghĩa là gì?",
      "Chạy xuôi $k_1$ bước, rồi lan truyền ngược chỉ $k_2$ bước gần nhất",
      ["Chia chuỗi thành $k_1$ đoạn rời và huấn luyện $k_2$ mạng riêng biệt",
       "Lan truyền ngược toàn bộ chuỗi nhưng chỉ cập nhật $k_2$ trọng số",
       "Bỏ trạng thái ẩn sau $k_1$ bước và khởi tạo lại $h$ bằng 0"],
      "BPTT cắt cụt giới hạn độ sâu của chiều ngược để tiết kiệm bộ nhớ và thời gian; trạng thái ẩn vẫn được chuyển tiếp, mọi trọng số vẫn được cập nhật, và chỉ có một mạng dùng chung trọng số.",
      slide=27),
]
