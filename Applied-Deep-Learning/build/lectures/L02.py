# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 13: ghi "ILSRC 2012", đúng là ILSVRC 2012.
# LỖI NGUỒN: slide 22: "differen" thiếu chữ t ("different").
# LỖI NGUỒN: slide 46: cộng sáu dòng phép tính liệt kê trên slide chỉ ra khoảng 271M phép nhân, không phải 353M.
# LỖI NGUỒN: slide 52: "double the number of convs" đúng ra là nhân đôi số bộ lọc (filters); "Sub-layer conv at the top" thực ra là lớp conv 7x7 thêm ở ĐẦU mạng (sát input, dưới cùng hình).
from lec_lib import S, Q

LECTURE = dict(
    id="L02", title="Mạng nơ-ron tích chập", en_title="Convolutional Neural Networks",
    note="HocSau_Chuong03_Mang_tich_chap.pdf",
    note_pages="Chương 2 (mạng nơ-ron nhân tạo) và Chương 3 (mạng tích chập)",
    intro=r"""Bài gồm bốn phần: slide 3-9 giới thiệu phép tích chập và ý tưởng chia sẻ trọng số; slide 10-16 lịch sử CNN từ Neocognitron tới AlexNet; slide 17-27 các lớp của CNN (lớp tích chập, stride, zero padding, lớp giảm mẫu); slide 28-56 các kiến trúc kinh điển LeNet-5, AlexNet, VGG, GoogLeNet và ResNet.
Học xong cần tính được kích thước đầu ra, số tham số và số phép nhân của một lớp tích chập, giải thích được vì sao VGG dùng bộ lọc 3×3, GoogLeNet dùng conv 1×1 và ResNet dùng kết nối tắt.
Đề thi hay ra công thức $(N-F+2P)/S+1$, bài đếm tham số và khối residual.""",
)

SLIDES = [
    S(1, "Bìa: Mạng nơ-ron tích chập",
      r"""Bài 2 của môn: mạng nơ-ron tích chập (convolutional neural network, CNN), loại mạng làm nền cho gần như mọi bài toán thị giác máy tính. Trên ảnh bìa chỉ hiện chữ "Lesson 2"; tên bài nằm ở lớp chữ.""", v=1),
    S(2, "Mục lục",
      r"""Bài đi theo bốn phần: giới thiệu phép tích chập, lịch sử CNN, các lớp cấu thành CNN và các kiến trúc CNN phổ biến. Phần ba và phần bốn là phần nặng nhất, chứa gần hết công thức và số liệu hay ra thi.""", v=1),
    S(3, "Phần 1: Giới thiệu",
      r"""Slide chia phần. Phần này trả lời hai câu: phép tích chập là gì, và vì sao đem nó vào mạng nơ-ron lại tiết kiệm tham số.""", v=1),
    S(4, "Phép tích chập của hai hàm",
      r"""Tích chập (convolution) nhận hai hàm $f$ và $g$, trả về hàm thứ ba $f*g$. Tại mỗi thời điểm $t$, ta lật $g$, dịch nó tới $t$, nhân với $f$ rồi lấy tích phân: $(f*g)(t)=\int f(\tau)\,g(t-\tau)\,d\tau$.
Hình dưới là hai xung chữ nhật: diện tích vùng tô vàng (phần hai xung chồng lên nhau) chính là giá trị $f*g$ tại $t$, nên kết quả là một tam giác.

Với ảnh số, tích phân thành tổng trên lưới pixel. Lưu ý: các thư viện học sâu thực ra tính tương quan chéo (cross-correlation), không lật bộ lọc; vì trọng số bộ lọc là học được nên khác biệt này không ảnh hưởng gì.""", v=2),
    S(5, "Ý tưởng của mạng tích chập",
      r"""CNN gồm nhiều lớp tích chập và khai thác cấu trúc không gian của dữ liệu: pixel gần nhau thì liên quan với nhau. Hai ý cốt lõi là **kết nối địa phương** (mỗi nơ-ron chỉ nhìn một vùng nhỏ) và **chia sẻ trọng số** (cùng một khối nơ-ron được sao chép, dùng lại ở mọi vị trí).
Vì thế mạng có thể có rất nhiều nơ-ron và rất nhiều lớp, nhưng số trọng số phải học lại nhỏ hơn hẳn.

Ví dụ: một nơ-ron kết nối đầy đủ với ảnh 32×32×3 cần $32\cdot32\cdot3=3072$ trọng số; một bộ lọc 5×5×3 chỉ cần $75$ trọng số cộng một bias, dù nó quét toàn bộ ảnh.""",
      v=3, why="Giải thích được vì sao CNN ít tham số hơn mạng kết nối đầy đủ là câu hỏi khái niệm rất hay gặp; mọi phép đếm tham số ở cuối bài đều dựa vào ý này."),
    S(6, "Hình dung CNN trong không gian hai chiều",
      r"""Hình của colah: hàng dưới cùng là pixel $x_{i,j}$. Mỗi khối A chỉ nối với một ô nhỏ các pixel lân cận, và mọi khối A dùng chung một bộ trọng số. Lớp B nhìn một nhóm A, nên mỗi B "thấy" vùng ảnh rộng hơn; trên cùng F tổng hợp tất cả để ra kết quả.
Càng lên cao, vùng tiếp nhận (receptive field) của mỗi nơ-ron càng rộng: lớp dưới bắt chi tiết cục bộ, lớp trên ghép thành cấu trúc lớn.""", v=2),
    S(7, "Khối nơ-ron: bộ lọc (filter) hay nhân (kernel)",
      r"""Khối A có thể là một mạng nhỏ (hình giữa), nhưng trong CNN thường gặp nó chỉ là một nơ-ron tuyến tính: tổng có trọng số của một vùng ảnh. Khối này gọi là bộ lọc (filter) hay nhân (kernel).
Hình phải trên: đặt tâm kernel lên pixel nguồn, nhân từng cặp rồi cộng, được giá trị $-8$ cho pixel đích. Hình dưới: kernel có 8 ở giữa và $-1$ xung quanh, tổng hệ số bằng 0, nên vùng màu phẳng cho ra 0 và chỉ đường biên còn sáng trên bản đồ đặc trưng (feature map).""", v=2),
    S(8, "Tích chập trong xử lý ảnh: làm mờ",
      r"""Kernel làm mờ 3×3 có các hệ số 0,0625 ở góc, 0,125 ở cạnh và 0,25 ở tâm (lớp chữ ngắt "0.0625" thành "0.062 5"). Đây chính là $\frac{1}{16}[1\,2\,1;\ 2\,4\,2;\ 1\,2\,1]$, tổng hệ số bằng 1 nên độ sáng trung bình giữ nguyên.
Mỗi pixel đầu ra là trung bình có trọng số của 9 pixel lân cận, nên ảnh bên phải mờ đi. Trong xử lý ảnh cổ điển kernel do người thiết kế; trong CNN các hệ số này được học từ dữ liệu bằng lan truyền ngược.""", v=2),
    S(9, "Cách bộ lọc tính một giá trị",
      r"""Ảnh 5×5 nhị phân, bộ lọc 3×3 có hệ số ghi bằng số nhỏ màu đỏ: $[1\,0\,1;\ 0\,1\,0;\ 1\,0\,1]$. Đặt bộ lọc ở góc trên trái (vùng vàng), nhân từng cặp rồi cộng:
$$1\cdot1+1\cdot0+1\cdot1+0\cdot0+1\cdot1+1\cdot0+0\cdot1+0\cdot0+1\cdot1=4$$
Đó là ô hồng đầu tiên. Trượt bộ lọc sang phải và xuống dưới mỗi lần một ô, ta được đủ bảng 3×3: $[4\,3\,4;\ 2\,4\,3;\ 2\,3\,4]$. Đầu ra 3×3 vì $(5-3)/1+1=3$.

Lỗi hay gặp: quên rằng bộ lọc chỉ nhân với vùng đang phủ, hoặc đếm sai số vị trí trượt.""",
      v=3, why="Tự tay tính một ô của bản đồ đặc trưng là dạng bài thi cơ bản; nó cũng là nền cho công thức kích thước đầu ra ở slide 20."),
    S(10, "Phần 2: Lịch sử CNN",
      r"""Slide chia phần. Phần này điểm các mốc: Fukushima 1980, LeCun 1998, AlexNet 2012 và các ứng dụng hiện nay.""", v=1),
    S(11, "Neocognitron của Fukushima (1980)",
      r"""Ý tưởng CNN bắt nguồn từ Neocognitron của Fukushima, mô phỏng vùng thị giác của não. Kiến trúc "bánh mì kẹp" (sandwich) xếp xen kẽ hai loại tế bào S-C-S-C...:
- **Tế bào đơn giản (simple cells)**: có tham số thay đổi được, tương ứng lớp tích chập ngày nay.
- **Tế bào phức tạp (complex cells)**: thực hiện gộp, không có tham số, tương ứng lớp giảm mẫu (pooling).

Trong hình, mỗi ô nhỏ chỉ nhìn một vùng của tầng trước, và các tầng nhỏ dần về bên phải. Neocognitron chưa được huấn luyện bằng lan truyền ngược; điểm đó phải đợi tới LeCun.""",
      v=3, why="Lecture note có bài tập hỏi thẳng simple cells và complex cells tương ứng với lớp nào; đây cũng là gốc của cặp lớp tích chập và giảm mẫu."),
    S(12, "LeNet: LeCun và cộng sự (1998)",
      r"""LeCun dựa trên ý tưởng của Fukushima, dùng thuật toán lan truyền ngược (backpropagation) để huấn luyện CNN cho bài toán nhận dạng chữ viết. Hình: ảnh chữ "K" qua các lớp tích chập (convolutions), giảm mẫu (subsampling), rồi các lớp kết nối đầy đủ (fully connected) ra kết quả.
Theo lecture note, công trình đầu tiên có từ 1989; bài báo năm 1998 là bản LeNet-5 sẽ phân tích ở slide 30.""", v=2),
    S(13, "AlexNet thắng ILSVRC 2012",
      r"""Năm 2012, AlexNet của Krizhevsky, Sutskever và Hinton thắng cuộc thi ImageNet, bỏ xa đội thứ hai dùng phương pháp thị giác máy truyền thống. Hình kiến trúc tách hai nhánh vì mạng được chia ra chạy trên hai GPU. Slide ghi "ILSRC", đúng ra là ILSVRC (ImageNet Large Scale Visual Recognition Challenge).""", v=1),
    S(14, "Ứng dụng: phân lớp và truy vấn ảnh",
      r"""Bên trái là phân lớp: dưới mỗi ảnh có 5 dự đoán của AlexNet, vạch hồng là nhãn đúng. Bên phải là truy vấn ảnh (image retrieval): cột đầu là ảnh hỏi, các ảnh còn lại là ảnh có vector đặc trưng ở lớp cuối gần nó nhất.""", v=1),
    S(15, "Ứng dụng: phát hiện đối tượng và phân đoạn ảnh",
      r"""CNN còn dùng để phát hiện đối tượng (khung bao kèm nhãn, ví dụ Faster R-CNN 2015) và phân đoạn ảnh (gán nhãn cho từng pixel, Farabet 2012). Hai bài toán này sẽ học kỹ ở chương ứng dụng học sâu trong thị giác máy.""", v=1),
    S(16, "Ứng dụng: ước lượng tư thế và chơi game",
      r"""Hàng trên: ước lượng tư thế người (pose estimation), mạng dự đoán vị trí các khớp rồi nối thành khung xương. Hàng dưới: CNN đọc khung hình trò chơi Atari để chọn hành động (Guo và cộng sự 2014).""", v=1),
    S(17, "Phần 3: Các lớp của CNN",
      r"""Slide chia phần. Đây là phần trọng tâm: lớp tích chập, stride, padding, nhiều bộ lọc và lớp giảm mẫu.""", v=1),
    S(18, "Lớp tích chập (Conv)",
      r"""Khác nơ-ron kết nối đầy đủ, mỗi nơ-ron tích chập (bộ lọc) chỉ kết nối địa phương với một vùng nhỏ của đầu vào. Bộ lọc trượt từ trái sang phải, từ trên xuống dưới; ở mỗi vị trí nó cho ra một số, và các số đó xếp thành một bản đồ kích hoạt (activation map).
Hình: ảnh 32×32×3, bộ lọc 5×5×3. Mỗi giá trị là tích vô hướng của $5\cdot5\cdot3=75$ cặp số cộng hệ số độ lệch (bias). Bản đồ kích hoạt cỡ 28×28×1 vì $(32-5)/1+1=28$.

Dòng đỏ là điều cần nhớ: **độ sâu bộ lọc luôn bằng độ sâu đầu vào**. Lỗi hay gặp là nghĩ bộ lọc 5×5 trượt riêng trên từng kênh màu và cho ra 3 bản đồ; thực ra một bộ lọc chỉ cho một bản đồ.""",
      v=3, why="Quy tắc độ sâu bộ lọc bằng độ sâu đầu vào là chìa khóa của mọi bài đếm tham số và tính kích thước khối."),
    S(19, "Trượt bộ lọc với stride 1",
      r"""Ba lưới minh họa bộ lọc 3×3 (ô xanh) trượt trên đầu vào 7×7, mỗi bước dịch một ô: bước trượt (stride) bằng 1. Trên một hàng, bộ lọc đặt được ở 5 vị trí trước khi chạm mép phải; có 5 hàng như vậy, nên đầu ra 5×5.""", v=2),
    S(20, "Công thức kích thước đầu ra",
      r"""Với đầu vào cạnh $N$, bộ lọc cạnh $F$, bước trượt $S$, không đệm, kích thước đầu ra là $(N-F)/S+1$.
Ví dụ trên slide: $N=7, F=3$. Stride 1 cho $(7-3)/1+1=5$, stride 2 cho $(7-3)/2+1=3$. Stride 3 cho $2{,}33$: không phải số nguyên, nghĩa là bộ lọc không trượt khớp hết ảnh, cấu hình này không dùng được.

Khi có đệm (padding) $P$ thì công thức thành $(N-F+2P)/S+1$. Câu thi hay cho cả bốn số rồi hỏi kích thước đầu ra.""",
      v=3, why="Công thức này dùng ở mọi bài tính kích thước tensor của CNN (LeNet, AlexNet, VGG ở các slide sau), gần như chắc chắn có trong đề."),
    S(21, "Viền không (zero padding)",
      r"""Không đệm thì mỗi lớp tích chập làm ảnh co lại, và pixel ở biên ít được bộ lọc "nhìn" hơn pixel ở giữa. Cách chữa là thêm viền số 0 (zero padding) quanh đầu vào.
Hình: đầu vào 7×7 thêm viền rộng 1 (các ô xám ghi 0) thành 9×9. Với bộ lọc 3×3, stride 1: $(7+2\cdot1-3)/1+1=7$, đầu ra giữ nguyên 7×7.

Quy tắc nhanh: stride 1 và $P=(F-1)/2$ thì kích thước không đổi, tức $F=3$ cần $P=1$, $F=5$ cần $P=2$, $F=7$ cần $P=3$.""",
      v=3, why="Quy tắc P=(F-1)/2 giải thích cấu hình 'conv 3x3, pad 1' của VGG và ResNet; câu tính kích thước có padding rất hay ra thi."),
    S(22, "Thêm bộ lọc thứ hai",
      r"""Thêm một bộ lọc nữa (màu xanh lá) cùng kích thước 5×5×3: nó trượt y như bộ lọc đầu và cho ra bản đồ kích hoạt thứ hai, cũng 28×28. Hai bộ lọc có trọng số khác nhau, nên mỗi cái học phát hiện một loại đặc trưng riêng (ví dụ biên ngang, biên dọc). Trên slide chữ "differen" thiếu t, đúng là "different".""", v=2),
    S(23, "Nhiều bộ lọc tạo khối đầu ra",
      r"""Với 6 bộ lọc ta có 6 bản đồ kích hoạt; xếp chồng chúng theo chiều sâu được một "ảnh mới" cỡ 28×28×6. Như vậy **số bộ lọc quyết định độ sâu đầu ra**, và khối này lại là đầu vào cho lớp tích chập tiếp theo.
Số tham số của lớp: mỗi bộ lọc $5\cdot5\cdot3=75$ trọng số cộng 1 bias, nhân 6 bộ lọc được $6\cdot76=456$. Con số này không phụ thuộc kích thước ảnh 32×32; đó là lợi ích của chia sẻ trọng số.""",
      v=3, why="Công thức số tham số = số bộ lọc × (F·F·D_vào + 1) là bài đếm tham số chuẩn trong đề thi."),
    S(24, "CNN: chồng các lớp tích chập và ReLU",
      r"""Một CNN là chuỗi lớp tích chập xếp chồng, xen giữa là hàm kích hoạt như ReLU. Lần theo hình:
- 32×32×3, qua 6 bộ lọc 5×5×3, thành 28×28×6.
- 28×28×6, qua 10 bộ lọc 5×5×**6**, thành 24×24×10.

Chữ 6 in đậm nhắc lại quy tắc: lớp thứ hai nhận khối sâu 6 nên bộ lọc phải sâu 6. Lớp này có $10\cdot(5\cdot5\cdot6+1)=1510$ tham số.
ReLU đặt giữa các lớp là bắt buộc: không có hàm phi tuyến thì chồng bao nhiêu lớp tích chập cũng chỉ tương đương một phép biến đổi tuyến tính.""",
      v=3, why="Lần kích thước qua nhiều lớp và đếm tham số với độ sâu bộ lọc đúng là dạng bài tính toán phổ biến nhất của chương."),
    S(25, "Lớp giảm mẫu (pooling)",
      r"""Lớp giảm mẫu, còn gọi là lớp gộp (pooling), hạ độ phân giải của khối dữ liệu để giảm bộ nhớ và khối lượng tính toán. Nó làm việc **độc lập trên từng bản đồ kích hoạt**, nên chỉ chiều cao, chiều rộng giảm còn độ sâu giữ nguyên: hình trên, 224×224×64 thành 112×112×64.
Lớp này không có tham số học. Max pooling còn giúp biểu diễn bất biến với dịch chuyển nhỏ (translation invariance) hay biến dạng nhỏ: đặc trưng dịch một pixel trong ô 2×2 thì giá trị lớn nhất vẫn như cũ.

Kích thước đầu ra vẫn tính theo $(N-F)/S+1$, ví dụ $(224-2)/2+1=112$.""",
      v=3, why="Ba tính chất 'không tham số, giữ độ sâu, giảm H và W' của pooling là câu trắc nghiệm khái niệm rất hay gặp."),
    S(26, "Max pooling 2×2, stride 2",
      r"""Bản đồ 4×4 được chia thành bốn ô 2×2 tô màu không chồng nhau (stride 2 bằng cỡ cửa sổ). Mỗi ô lấy giá trị lớn nhất:
- đỏ $\{1,1,5,6\}$ cho 6, xanh lá $\{2,4,7,8\}$ cho 8;
- vàng $\{3,2,1,2\}$ cho 3, xanh dương $\{1,0,3,4\}$ cho 4.

Đầu ra 2×2 đúng như công thức $(4-2)/2+1=2$. Nếu là average pooling (LeNet dùng) thì lấy trung bình, ví dụ ô đỏ cho 3,25. Khi lan truyền ngược, gradient chỉ đi về phần tử đạt max trong mỗi ô.""",
      v=3, why="Tính tay đầu ra max pooling trên một ma trận nhỏ là câu thi dễ lấy điểm; cách gradient đi qua max dùng lại ở bài huấn luyện mạng."),
    S(27, "Toàn cảnh một CNN phân lớp ảnh",
      r"""Ảnh chiếc xe đi qua chuỗi CONV, RELU, CONV, RELU, POOL lặp ba lần, cuối cùng là lớp kết nối đầy đủ (FC) cho điểm từng lớp; "car" cao nhất. Mỗi cột ô xám là các bản đồ kích hoạt: lớp đầu còn giống ảnh biên, càng sâu càng trừu tượng và càng nhỏ sau mỗi POOL. Khuôn mẫu chung là [(CONV, RELU) × N, POOL] × M, rồi FC.""", v=2),
    S(28, "Phần 4: Các kiến trúc CNN phổ biến",
      r"""Slide chia phần. Từ đây ta áp các công thức vừa học để đọc kiến trúc của những mạng nổi tiếng.""", v=1),
    S(29, "Danh sách kiến trúc",
      r"""Năm kiến trúc sẽ học: LeNet-5 (1998), AlexNet (2012), VGG (2014), GoogLeNet (2014), ResNet (2015). Mỗi mạng gắn với một ý tưởng: mạng tích chập đầu tiên, mạng lớn trên GPU, bộ lọc nhỏ, khối Inception, kết nối tắt.""", v=1),
    S(30, "LeNet-5",
      r"""Lần theo kích thước bằng công thức ở góc phải dưới, $(N+2P-F)/S+1$:
- 32×32×1, conv 6 bộ lọc 5×5 stride 1, thành 28×28×6 vì $(32-5)/1+1=28$.
- avg pool $f=2, s=2$, thành 14×14×6.
- conv 16 bộ lọc 5×5, thành 10×10×16; avg pool, thành 5×5×16, tức 400 số.
- FC 120, FC 84, rồi 10 đầu ra $\hat y$ cho 10 chữ số.

Cả mạng khoảng 60 nghìn tham số; theo lecture note LeNet-5 dùng sigmoid/tanh và pooling trung bình. Riêng lớp FC $400\to120$ đã có $400\cdot120+120=48120$ tham số. Để ý khuôn mẫu sẽ lặp lại ở mọi mạng sau: chiều cao, chiều rộng giảm dần còn độ sâu tăng dần.""",
      v=3, why="LeNet-5 là bài lần kích thước và đếm tham số kinh điển; đề thi hay cho một tầng của nó rồi hỏi kích thước hoặc số tham số."),
    S(31, "AlexNet: thông tin chung",
      r"""AlexNet (Krizhevsky, Sutskever, Hinton, 2012) là một trong những CNN lớn nhất thời đó: khoảng 60 triệu tham số, gấp cỡ 1000 lần 60 nghìn của LeNet-5. Theo lecture note, AlexNet dùng ReLU thay sigmoid, max pooling, và được huấn luyện 5 đến 6 ngày trên hai GPU GTX 580 3GB. Bài báo gốc còn dùng dropout và tăng cường dữ liệu để chống quá khớp.""", v=2),
    S(32, "ILSVRC: cuộc thi ImageNet",
      r"""ILSVRC là "thế vận hội" thường niên của thị giác máy. Biểu đồ đo sai số top-5 (đoán đúng nếu nhãn thật nằm trong 5 dự đoán cao nhất), đọc từ phải sang trái theo thời gian: 28,2% (2010) và 25,8% (2011) với phương pháp nông; AlexNet 16,4% (2012, CNN đầu tiên thắng, khung đỏ); 11,7% (2013); VGG 7,3% và GoogLeNet 6,7% (2014); ResNet 3,57% (2015). Đường cam nét đứt cho thấy sai số giảm đi cùng độ sâu tăng: 8, 19, 22 rồi 152 lớp.""", v=2),
    S(33, "AlexNet: kích thước từng tầng",
      r"""Áp công thức $(N-F+2P)/S+1$ cho từng tầng:
- 227×227×3, conv 96 bộ lọc 11×11, $s=4$, $P=0$: $(227-11)/4+1=55$, thành 55×55×96.
- max pool 3×3, $s=2$: $(55-3)/2+1=27$, thành 27×27×96.
- conv 256 bộ lọc 5×5, $P=2$: giữ 27×27×256; max pool: $(27-3)/2+1=13$.
- ba conv 3×3, $P=1$ (384, 384, 256 bộ lọc) giữ 13×13; max pool cuối: 6×6×256.

Bài báo gốc ghi đầu vào 224×224, nhưng $(224-11)/4+1=54{,}25$ không nguyên, nên slide (lấy từ Andrew Ng) dùng 227. Pool 3×3 với stride 2 là pooling chồng lấn: các cửa sổ phủ lên nhau một cột.""",
      v=3, why="Bảng kích thước AlexNet là bài luyện công thức đầu ra có stride và padding khác nhau; câu 227 hay 224 cũng thường được hỏi."),
    S(34, "AlexNet: phần kết nối đầy đủ",
      r"""Khối 6×6×256 được duỗi thành vector $9216$ số, qua hai lớp FC 4096 rồi softmax 1000 lớp. Riêng lớp FC đầu có $9216\cdot4096\approx37{,}7$ triệu trọng số, hơn nửa tổng 60 triệu của cả mạng: tham số của CNN cổ điển dồn chủ yếu ở phần FC.""", v=2),
    S(35, "ILSVRC 2013: ZFNet",
      r"""Khung đỏ chỉ ILSVRC 2013: ZFNet vẫn 8 lớp, chỉ chỉnh siêu tham số của AlexNet (bộ lọc đầu nhỏ hơn, stride nhỏ hơn), sai số giảm từ 16,4% xuống 11,7%.""", v=1),
    S(36, "ILSVRC 2014: mạng sâu hơn",
      r"""Khung đỏ chuyển sang năm 2014: hai mạng sâu hơn hẳn là VGG (19 lớp, 7,3%) và GoogLeNet (22 lớp, 6,7%). Ta học VGG trước.""", v=1),
    S(37, "VGGNet: thông tin chung",
      r"""VGG của Simonyan và Zisserman (bản arXiv 2014, hội nghị ICLR 2015), á quân phân lớp ILSVRC 2014. Mạng sâu hơn AlexNet nhiều và có khoảng 140 triệu tham số (VGG-16 tính chính xác ở slide 40 là khoảng 138 triệu).""", v=2),
    S(38, "VGGNet: thiết kế đơn giản",
      r"""VGG chỉ dùng hai loại lớp: conv 3×3, stride 1, pad 1 (giữ nguyên kích thước, đúng quy tắc $P=(F-1)/2$) và max pool 2×2, stride 2 (giảm nửa chiều cao, chiều rộng).
Cột trái là VGG-16: 13 lớp conv chia năm khối, số bộ lọc nhân đôi sau mỗi lần pool (64, 128, 256, 512, 512), rồi FC 4096, FC 4096, FC 1000 và softmax. Đếm lớp có trọng số: $13+3=16$; pool không tính.

So sánh: AlexNet 8 lớp, VGG 16 đến 19 lớp; sai số top-5 giảm từ 11,7% (ZFNet 2013) xuống 7,3% (VGG 2014).""",
      v=3, why="Quy tắc 'conv 3x3 giữ kích thước, pool 2x2 giảm nửa, số kênh nhân đôi' là khuôn thiết kế được dùng lại ở hầu hết mạng sau; cách đếm 16 lớp cũng hay bị hỏi."),
    S(39, "Vì sao dùng bộ lọc 3×3",
      r"""Ba lớp conv 3×3 stride 1 xếp chồng có cùng vùng tiếp nhận với một lớp 7×7: mỗi lớp mở rộng thêm 2 ô, $3\to5\to7$. Hình dưới: ô xanh dương ở lớp cuối nhìn 3×3 ô xanh lục, vùng đó lại nhìn 5×5, và cuối cùng phủ 7×7 ô vàng ở đầu vào.
Lợi ích thứ nhất: sâu hơn, có ba ReLU thay vì một, nên phi tuyến hơn. Lợi ích thứ hai: ít tham số hơn. Với $C$ kênh vào và ra, bỏ qua bias:
ba lớp 3×3 cần $3\cdot(3^2C^2)=27C^2$, còn một lớp 7×7 cần $7^2C^2=49C^2$.
Với $C=64$: $110592$ so với $200704$, giảm khoảng 45%.""",
      v=3, why="So sánh 27C² và 49C² là câu tính toán quen thuộc; ý 'chồng bộ lọc nhỏ thay bộ lọc lớn' còn xuất hiện lại trong Inception và ResNet."),
    S(40, "VGG-16: bộ nhớ và tham số từng tầng",
      r"""Mỗi dòng có hai con số. Bộ nhớ là số giá trị kích hoạt $H\cdot W\cdot C$; tham số của conv 3×3 là $(3\cdot3\cdot C_{in})\cdot C_{out}$ (slide bỏ qua bias), của FC là số vào nhân số ra; pool không có tham số.
Hai quan sát quan trọng:
- **Bộ nhớ dồn ở các lớp đầu**: hai conv đầu mỗi lớp $224\cdot224\cdot64\approx3{,}2$ triệu giá trị.
- **Tham số dồn ở FC**: riêng FC đầu có $7\cdot7\cdot512\cdot4096=102760448$, khoảng 74% của tổng $\approx138$ triệu. Cả 13 lớp conv cộng lại chỉ khoảng 14,7 triệu.

Kiểm tay một dòng: conv thứ hai $(3\cdot3\cdot64)\cdot64=36864$.""",
      v=3, why="Đếm tham số và bộ nhớ từng tầng VGG là dạng bài thi tiêu biểu; nhận xét 'tham số nằm ở FC' giải thích vì sao GoogLeNet và ResNet bỏ các lớp FC lớn."),
    S(41, "ILSVRC 2014 (nhắc lại)",
      r"""Biểu đồ nhắc lại năm 2014 để chuyển sang mạng thắng cuộc năm đó: GoogLeNet 22 lớp, sai số 6,7%.""", v=1),
    S(42, "GoogLeNet: thông tin chung",
      r"""GoogLeNet ("Going Deeper with Convolutions", Szegedy và cộng sự, arXiv 2014, CVPR 2015) vô địch ILSVRC 2014. Mạng sâu hơn AlexNet nhiều nhưng ít tham số hơn 12 lần (khoảng 5 triệu so với 60 triệu), vì tác giả tập trung giảm độ phức tạp tính toán. Chữ L viết hoa trong tên là để tôn vinh LeNet.""", v=2),
    S(43, "GoogLeNet: 22 lớp, khối Inception",
      r"""Hình trái là toàn bộ GoogLeNet: 22 lớp có trọng số, phần lớn là các khối Inception (cụm ô vàng song song) lặp lại. Mạng không dùng các lớp kết nối đầy đủ lớn như AlexNet, VGG: cuối mạng là average pooling toàn cục rồi chỉ một lớp tuyến tính ra 1000 lớp. Nhờ vậy chỉ còn khoảng 5 triệu tham số mà sai số top-5 vẫn đạt 6,7%.
Hai nhánh nhô ra giữa hình là bộ phân lớp phụ (auxiliary classifier), chỉ dùng khi huấn luyện để bơm thêm gradient về các lớp đầu.""",
      v=3, why="Bỏ FC lớn để cắt tham số là lý do GoogLeNet nhẹ hơn VGG cả chục lần; câu so sánh số tham số giữa các mạng rất hay ra."),
    S(44, "Khối Inception ngây thơ",
      r"""Ý tưởng: thay vì chọn một cỡ bộ lọc, chạy song song bốn nhánh (1×1 với 128 bộ lọc, 3×3 với 192, 5×5 với 96, max pool 3×3) trên cùng đầu vào 28×28×256, rồi nối các đầu ra theo chiều sâu (filter concatenation). Các nhánh dùng padding để cùng giữ 28×28, nên đầu ra sâu $128+192+96+256=672$.
Số phép nhân của một conv là $H_{out}\cdot W_{out}\cdot C_{out}\cdot F\cdot F\cdot C_{in}$:
- 1×1: $28\cdot28\cdot128\cdot256\approx25{,}7$M
- 3×3: $28\cdot28\cdot192\cdot9\cdot256\approx346{,}8$M
- 5×5: $28\cdot28\cdot96\cdot25\cdot256\approx481{,}7$M

Tổng khoảng 854M phép nhân cho một khối: quá nặng. Thêm nữa, nhánh pool giữ nguyên 256 kênh nên độ sâu chỉ tăng qua mỗi khối.""",
      v=3, why="Công thức đếm phép nhân của lớp tích chập và con số 854M là bài tính toán chuẩn của phần GoogLeNet."),
    S(45, "Bottleneck: tích chập 1×1",
      r"""Lời giải là lớp "cổ chai" (bottleneck) conv 1×1. Conv 1×1 không nhìn lân cận; tại mỗi pixel nó trộn các kênh, giống một lớp kết nối đầy đủ áp lên vector kênh. Vì thế nó giữ nguyên chiều cao, chiều rộng nhưng đổi được độ sâu, ví dụ 256 kênh xuống 64.
Trong hình, các ô hồng 1×1 đặt **trước** conv 3×3 và 5×5 để giảm kênh đầu vào của chúng, và đặt **sau** max pool để giảm số kênh của nhánh pool.""",
      v=3, why="Conv 1×1 giảm số kênh xuất hiện lại trong ResNet-50+, MobileNet và nhiều mạng khác; câu hỏi 'conv 1×1 dùng để làm gì' rất hay gặp."),
    S(46, "Khối Inception có bottleneck: số phép tính",
      r"""Đếm lại với các lớp 1×1 64 bộ lọc (mỗi lớp $28\cdot28\cdot64\cdot256\approx12{,}8$M):
- ba lớp 1×1 64: khoảng 38,5M; lớp 1×1 128: khoảng 25,7M;
- 3×3 192 trên 64 kênh: $28\cdot28\cdot192\cdot9\cdot64\approx86{,}7$M;
- 5×5 96 trên 64 kênh: $28\cdot28\cdot96\cdot25\cdot64\approx120{,}4$M.

Trên slide ghi tổng 353M, nhưng cộng đúng sáu dòng liệt kê thì chỉ được khoảng 271M (con số trên slide có lẽ chép từ CS231n, vốn ghi 358M). Dù dùng số nào, kết luận không đổi: giảm hơn hai lần so với 854M của khối ngây thơ. Độ sâu đầu ra cũng giảm còn $128+192+96+64=480$.""",
      v=3, why="Đây là ví dụ định lượng cho lợi ích của bottleneck; tự cộng lại được các dòng giúp tránh tin nhầm con số in sẵn khi đi thi."),
    S(47, "ILSVRC 2015: cuộc cách mạng độ sâu",
      r"""Khung đỏ chỉ ResNet năm 2015: nhảy từ 22 lên 152 lớp, sai số top-5 còn 3,57%. Slide gọi đây là "cuộc cách mạng độ sâu".""", v=1),
    S(48, "ResNet: thông tin chung",
      r"""ResNet ("Deep Residual Learning for Image Recognition", He, Zhang, Ren, Sun, 2015) sâu tới 152 lớp. Mạng càng sâu càng khó huấn luyện, và càng chịu ảnh hưởng của hiện tượng triệt tiêu và bùng nổ gradient (vanishing/exploding gradient). ResNet đề xuất học phần dư (residual learning), cho phép huấn luyện hiệu quả các mạng sâu hơn nhiều so với trước.""", v=2),
    S(49, "ResNet: thành tích",
      r"""ResNet vô địch phân lớp ILSVRC 2015 với sai số top-5 3,57%, thấp hơn mức khoảng 5,1% của con người. Mạng thắng mọi hạng mục ILSVRC 2015 và COCO 2015. Hình trái: các cặp conv 3×3 nối bởi đường cong vòng qua, đó là kết nối tắt sẽ giải thích ở slide 51.""", v=2),
    S(50, "Hiện tượng suy giảm của mạng sâu",
      r"""Thí nghiệm: hai mạng thường (không có kết nối tắt) 20 lớp và 56 lớp. Hình trái là lỗi huấn luyện, hình phải là lỗi kiểm tra; ở **cả hai** hình đường đỏ 56 lớp đều nằm trên đường xanh 20 lớp.
Vì lỗi cao hơn ngay trên tập huấn luyện nên đây **không phải quá khớp** (quá khớp thì lỗi huấn luyện thấp, lỗi kiểm tra cao). Slide gọi là "degeneracy"; bài báo gốc gọi là vấn đề suy giảm (degradation problem).

Lập luận then chốt: mạng 56 lớp ít nhất phải tốt bằng mạng 20 lớp, chỉ cần chép 20 lớp đó và cho 36 lớp còn lại làm ánh xạ đồng nhất. Bộ tối ưu không tìm ra lời giải đó, nghĩa là vấn đề nằm ở tối ưu hóa.""",
      v=3, why="Phân biệt suy giảm với quá khớp qua lỗi huấn luyện là câu khái niệm hay ra; đây là động lực trực tiếp của khối residual."),
    S(51, "Khối residual",
      r"""Gọi $H(x)$ là ánh xạ ta muốn một cụm lớp học được. Mạng thường (hình trái) học thẳng $H(x)$. Khối residual (hình phải) để các lớp conv học phần dư $F(x)=H(x)-x$, rồi cộng lại đầu vào qua kết nối tắt đồng nhất (identity shortcut): đầu ra là $F(x)+x$, sau đó mới qua ReLU.
Trực giác: nếu ánh xạ tốt nhất gần với đồng nhất, đẩy $F(x)$ về 0 dễ hơn nhiều so với bắt một chồng lớp phi tuyến tự học ra $x$. Ngoài ra, khi lan truyền ngược qua phép cộng, $\partial(F(x)+x)/\partial x=\partial F/\partial x+1$: số hạng 1 cho gradient đi thẳng về các lớp trước, giảm triệt tiêu gradient.

Kết nối tắt đồng nhất không thêm tham số nào. Lỗi hay gặp: viết nhầm đầu ra là $F(x)$ hoặc $H(x)-x$.""",
      v=3, why="Công thức F(x)=H(x)-x và đầu ra F(x)+x là kiến thức gần như chắc chắn có trong đề; kết nối tắt còn dùng lại trong Transformer và nhiều mạng hiện đại."),
    S(52, "Kiến trúc ResNet đầy đủ",
      r"""ResNet đầy đủ (đọc hình từ dưới lên):
- Đầu mạng có một lớp conv 7×7, 64 bộ lọc, stride 2 và một lớp pool.
- Thân mạng là chồng các khối residual, mỗi khối hai conv 3×3.
- Định kỳ nhân đôi số bộ lọc (64 lên 128...) và giảm nửa chiều cao, chiều rộng bằng conv stride 2 (ô ghi "128, /2").
- Cuối mạng là average pooling toàn cục và chỉ một lớp FC 1000 ra kết quả phân lớp, không có FC lớn.

Slide dịch hơi lệch hai chỗ: "double the number of convs" đúng ra là nhân đôi số **bộ lọc**; "sub-layer conv at the top" thực ra là lớp conv thêm ở **đầu** mạng, nằm sát input ở đáy hình.""",
      v=3, why="Khuôn 'nhân đôi kênh khi giảm nửa kích thước' cùng global average pooling là thiết kế chuẩn của CNN hiện đại, hay được hỏi khi so sánh ResNet với VGG."),
    S(53, "ResNet sâu: các độ sâu và khối bottleneck",
      r"""Khi thi ImageNet, tác giả dùng các độ sâu 34, 50, 101 và 152. Từ ResNet-50 trở lên, mỗi khối dùng cấu trúc bottleneck giống GoogLeNet: conv 1×1 giảm kênh (ví dụ 256 xuống 64), conv 3×3 trên 64 kênh, rồi conv 1×1 trả lại 256 kênh. Nhờ vậy mạng sâu hơn nhiều mà số phép tính vẫn chấp nhận được.""", v=2),
    S(54, "Tổng kết ILSVRC 2010-2017",
      r"""Biểu đồ đầy đủ theo năm: sai số top-5 giảm từ 28,2% (2010) xuống 3,6% với ResNet (2015, làm tròn của 3,57%), 3% (2016, Shao và cộng sự) và 2,3% với SENet (2017). Cột cuối là con người, 5,1%. Từ 2015 máy đã vượt mức người trên bài toán này, và các mạng thắng cuộc từ đó vẫn ở độ sâu 152 lớp: lợi ích đến từ thiết kế khối chứ không chỉ từ độ sâu.""", v=2),
    S(55, "Mạng gần đây: độ chính xác và số tham số",
      r"""Trục ngang là số tham số (triệu), trục dọc là độ chính xác top-1 trên ImageNet. Đường đỏ EfficientNet nằm trên và bên trái mọi họ mạng khác. Bảng góc phải: EfficientNet-B1 đạt 78,8% với 7,8M tham số, hơn ResNet-152 (77,8%, 60M); EfficientNet-B7 đạt 84,4% với 66M, ngang GPipe (84,3%) vốn cần 556M. Bài học: mạng tốt hơn nhờ thiết kế, không nhờ to hơn.""", v=2),
    S(56, "So sánh độ chính xác và chi phí tính toán",
      r"""Hình trái xếp độ chính xác top-1 tăng dần, từ AlexNet khoảng 55% tới Inception-v4 khoảng 80%. Hình phải thêm trục ngang là số phép tính (G-Ops), kích thước bong bóng là số tham số: VGG-16 và VGG-19 có bong bóng to nhất và tốn nhiều phép tính nhất nhưng chỉ khoảng 70%, trong khi họ ResNet đạt cao hơn với ít phép tính hơn nhiều. Slide kết luận ResNet là kiến trúc tiêu biểu nhất nhờ ý tưởng học phần dư.""", v=2),
    S(57, "Tài liệu tham khảo",
      r"""Hai nguồn chính: khóa MIT 6.S191 (introtodeeplearning.com) và khóa Stanford CS231n, nơi lấy nhiều hình và số liệu của bài. Lecture 9 của CS231n đọc thêm rất tốt cho phần kiến trúc CNN.""", v=1),
]

QUESTIONS = [
    Q("Đầu vào 227×227×3 qua lớp conv 96 bộ lọc 11×11, stride 4, không padding. Khối đầu ra có kích thước nào?",
      "55×55×96", ["54×54×96", "55×55×3", "57×57×96"],
      r"""$(227-11+0)/4+1=55$, độ sâu bằng số bộ lọc là 96. Ra 54 là nhầm dùng đầu vào 224; độ sâu 3 là nhầm độ sâu đầu ra bằng độ sâu đầu vào.""",
      slide=33, chk="(227-11+2*0)//4+1 == 55 and (227-11) % 4 == 0"),
    Q("Đầu vào 28×28×6 qua lớp conv gồm 10 bộ lọc 5×5 (mỗi bộ lọc có một bias). Lớp này có bao nhiêu tham số?",
      "1.510", ["1.500", "260", "760"],
      r"""Mỗi bộ lọc sâu 6 nên có $5\cdot5\cdot6+1=151$ tham số, nhân 10 được 1.510. Số 1.500 là quên bias; 260 là quên độ sâu; 760 là lấy nhầm độ sâu 3.""",
      slide=24, chk="10*(5*5*6+1) == 1510"),
    Q("Với C = 64 kênh vào và ra (bỏ qua bias), số tham số của ba lớp conv 3×3 xếp chồng so với một lớp conv 7×7 là bao nhiêu?",
      "110.592 so với 200.704", ["200.704 so với 110.592", "36.864 so với 200.704", "110.592 so với 3.136"],
      r"""Ba lớp 3×3: $3\cdot9\cdot64^2=110592$; một lớp 7×7: $49\cdot64^2=200704$. 36.864 là chỉ tính một lớp 3×3; 3.136 là quên một thừa số C.""",
      slide=39, chk="3*(3*3*64*64) == 110592 and 7*7*64*64 == 200704"),
    Q("Trong khối Inception ngây thơ, nhánh conv 5×5 với 96 bộ lọc chạy trên đầu vào 28×28×256 (giữ kích thước 28×28). Nhánh này cần khoảng bao nhiêu phép nhân?",
      "Khoảng 482 triệu", ["Khoảng 120 triệu", "Khoảng 854 triệu", "Khoảng 19 triệu"],
      r"""$28\cdot28\cdot96\cdot5\cdot5\cdot256\approx481{,}7$ triệu. 120 triệu là khi đầu vào đã qua bottleneck còn 64 kênh; 854 triệu là tổng cả khối; 19 triệu là quên thừa số $5\cdot5$.""",
      slide=44, chk="abs(28*28*96*5*5*256/1e6 - 482) < 1"),
    Q("Một lớp tích chập nhận khối 32×32×3 và có 6 bộ lọc 5×5. Phát biểu nào đúng?",
      "Mỗi bộ lọc sâu 3 và cho ra đúng một bản đồ kích hoạt",
      ["Mỗi bộ lọc sâu 1 và trượt riêng trên từng kênh màu", "Mỗi bộ lọc cho ra ba bản đồ, một bản đồ cho mỗi kênh",
       "Khối đầu ra sâu 3, bằng độ sâu của khối đầu vào"],
      r"""Độ sâu bộ lọc luôn bằng độ sâu đầu vào, và mỗi bộ lọc cộng gộp cả ba kênh thành một bản đồ. Vì vậy đầu ra sâu 6 (bằng số bộ lọc), không phải 3.""",
      slide=18),
    Q("Phát biểu nào đúng về lớp max pooling 2×2, stride 2?",
      "Không có tham số, giữ độ sâu, giảm nửa chiều cao và rộng",
      ["Có 4 tham số học cho mỗi bản đồ, giữ nguyên độ sâu", "Không có tham số, giảm cả độ sâu đi một nửa",
       "Gộp các bản đồ theo chiều sâu, giữ nguyên cao và rộng"],
      r"""Pooling làm việc độc lập trên từng bản đồ kích hoạt và chỉ lấy giá trị lớn nhất, nên không có tham số và độ sâu không đổi; ví dụ 224×224×64 thành 112×112×64.""",
      slide=25),
    Q("Trong GoogLeNet, lớp conv 1×1 kiểu cổ chai (bottleneck) được dùng để làm gì?",
      "Giảm số kênh trước conv 3×3, 5×5 để bớt phép tính",
      ["Giảm chiều cao và chiều rộng của bản đồ đặc trưng", "Thay cho lớp max pooling để giữ vị trí đặc trưng",
       "Mở rộng vùng tiếp nhận mà không thêm tham số nào"],
      r"""Conv 1×1 giữ nguyên H, W và chỉ trộn kênh, nên dùng để hạ độ sâu (ví dụ 256 xuống 64), giúp khối Inception giảm từ 854M xuống vài trăm triệu phép nhân. Nó không giảm H, W và không mở rộng vùng tiếp nhận.""",
      slide=45),
    Q("Mạng thường 56 lớp có lỗi trên tập huấn luyện cao hơn mạng 20 lớp. He và cộng sự giải thích hiện tượng này thế nào?",
      "Mạng sâu khó tối ưu hơn, không phải do quá khớp",
      ["Mạng 56 lớp bị quá khớp vì có nhiều tham số hơn", "Tập huấn luyện quá nhỏ so với số tham số của mạng",
       "Mạng 56 lớp thiếu lớp kết nối đầy đủ ở phía cuối"],
      r"""Quá khớp làm lỗi huấn luyện thấp và lỗi kiểm tra cao; ở đây lỗi huấn luyện cũng cao hơn, nên vấn đề là tối ưu hóa (degradation). Đó là lý do ResNet đưa ra khối residual.""",
      slide=50),
    Q("Khối residual có đầu vào x và nhánh tích chập học hàm F(x). Đầu ra của khối (trước ReLU cuối) là gì?",
      "F(x) + x", ["F(x) − x", "F(x) · x", "H(x) − x"],
      r"""Nhánh conv học phần dư $F(x)=H(x)-x$, kết nối tắt cộng lại $x$ nên đầu ra là $F(x)+x=H(x)$. $H(x)-x$ chính là $F(x)$, tức phần dư, không phải đầu ra.""",
      slide=51),
    Q("Trong Neocognitron của Fukushima, tế bào phức tạp (complex cells) tương ứng với thành phần nào của CNN ngày nay?",
      "Lớp giảm mẫu (pooling), không có tham số",
      ["Lớp tích chập, có tham số học được", "Lớp kết nối đầy đủ ở cuối mạng", "Hàm kích hoạt ReLU sau mỗi lớp"],
      r"""Simple cells có tham số thay đổi được, ứng với lớp tích chập; complex cells thực hiện gộp và không có tham số, ứng với lớp giảm mẫu.""",
      slide=11),
]
