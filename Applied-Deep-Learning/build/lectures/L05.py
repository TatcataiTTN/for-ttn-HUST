# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 10: hàng "TPU NVIDIA TITAN V" xếp TITAN V vào nhóm TPU, nhưng TITAN V là GPU của NVIDIA có thêm Tensor Core; TPU là chip ASIC của Google.
# LỖI NGUỒN: slide 11: chấm xanh "TPU" trên biểu đồ thực chất là GPU TITAN V dùng Tensor Core, không phải TPU của Google.
# LỖI NGUỒN: slide 28: "back propragation" đúng ra là "backpropagation"; "Torch.no_grad" đúng ra là `torch.no_grad` (chữ thường).
# LỖI NGUỒN: slide 40: tiêu đề "PyTorch: Static computation graphs" dễ gây hiểu nhầm; đồ thị tĩnh là cách làm của TensorFlow 1.x, PyTorch mặc định dùng đồ thị động.
from lec_lib import S, Q

LECTURE = dict(
    id="L05", title="Phần cứng và phần mềm cho học sâu", en_title="Hardware and Software for Deep Learning",
    note="HocSau_Chuong05_Phan_cung_va_phan_mem_cho_hoc_sau.pdf",
    note_pages="Chương 5: 5.2 Phần cứng, 5.3 Các nền tảng lập trình, 5.4 Công cụ tăng tốc và nén mạng",
    intro="""Bài gồm ba phần. Slide 3-18: phần cứng, so sánh CPU, GPU, TPU, thiết bị biên (edge device) và nút thắt truyền dữ liệu CPU/GPU. Slide 19-59: framework học sâu, từ đồ thị tính toán (computational graph) đến PyTorch (Tensor, autograd, nn, optim), TensorFlow 1.x và 2.x (GradientTape, Keras, @tf.function), rồi so sánh đồ thị tĩnh với đồ thị động. Slide 60-63: công cụ tăng tốc và nén mạng (TensorFlow Lite, TensorRT). Học xong cần giải thích được vì sao GPU hợp với học sâu, đọc hiểu một vòng huấn luyện PyTorch/TensorFlow và phân biệt rõ đồ thị tĩnh với động; câu hỏi thi hay rơi vào phần so sánh CPU/GPU, zero_grad và tĩnh/động.""",
)

SLIDES = [
    S(1, "Bìa: Phần cứng và phần mềm cho học sâu",
      "Bài 5 chuyển từ thuật toán sang công cụ: máy nào chạy mô hình học sâu và thư viện nào giúp ta viết mô hình nhanh, đúng.", v=1),
    S(2, "Mục lục: ba phần của bài",
      "Ba phần: phần cứng cho học sâu (CPU và GPU), các framework học sâu, và công cụ tăng tốc, nén mô hình để triển khai.", v=1),
    S(3, "Phần 1: Phần cứng cho học sâu (CPU và GPU)",
      "Slide chia phần. Câu hỏi của phần này: vì sao gần như mọi mô hình học sâu đều được huấn luyện trên GPU chứ không phải CPU.", v=1),
    S(4, "Một máy tính huấn luyện học sâu",
      "Ảnh chụp bên trong một máy tính để bàn tự lắp: hai card GeForce GTX cắm song song, phía phải là khay ổ cứng. Đây là cấu hình thường gặp của một máy học sâu cá nhân; slide 18 sẽ quay lại đúng bức ảnh này để nói chuyện truyền dữ liệu.", v=1),
    S(5, "So sánh CPU và GPU",
      """Bảng đặt cạnh nhau một CPU Intel Core i7-7700K và một GPU NVIDIA RTX 2080 Ti. CPU chỉ có 4 nhân (8 luồng nhờ hyperthreading) nhưng xung nhịp cao, 4,2 GHz; GPU có tới 3584 nhân, xung nhịp chỉ 1,6 GHz, kèm bộ nhớ riêng 11 GB GDDR6.

Cột cuối mới là điểm chính: CPU đạt khoảng 540 GFLOPs FP32, GPU khoảng 13,4 TFLOPs FP32, tức nhanh hơn chừng 25 lần trong khi giá chỉ gấp khoảng 3 lần (1199 USD so với 385 USD).

Cách hiểu: nhân CPU mạnh, linh hoạt, giỏi việc tuần tự (sequential); nhân GPU đơn giản, "kém thông minh" hơn nhưng rất nhiều, giỏi việc song song (parallel). Lecture note ví CPU như một bếp trưởng giỏi, GPU như cả đội phụ bếp mỗi người làm một việc đơn giản.""",
      v=3, why="So sánh CPU/GPU theo số nhân, tốc độ, kiểu tác vụ là câu lý thuyết gần như chắc chắn có trong đề; các con số FLOPs cũng hay được dùng cho câu tính tỉ lệ."),
    S(6, "Ví dụ: phép nhân ma trận",
      """Đây là lý do GPU hợp với học sâu. Nhân ma trận cỡ $A\\times B$ với ma trận $B\\times C$ cho kết quả $A\\times C$. Mỗi chấm xanh trong ma trận kết quả là tích vô hướng của một hàng (vạch xanh lá) với một cột (vạch cam), và các chấm này **không phụ thuộc nhau**.

Vì vậy ta có thể giao mỗi phần tử kết quả cho một nhân GPU tính cùng lúc. Lớp kết nối đầy đủ, lớp tích chập (sau khi biến đổi về dạng ma trận) đều quy về phép nhân ma trận, nên phần lớn thời gian huấn luyện là loại tính toán song song hoá rất tốt này.""",
      v=3, why="Giải thích được vì sao nhân ma trận song song hoá tốt là chìa khoá trả lời câu hỏi 'vì sao dùng GPU cho học sâu'."),
    S(7, "GigaFLOPs trên mỗi đô la theo thời gian",
      """Biểu đồ cho số GFLOPs mua được với 1 đô la từ 2004 đến 2017. Chấm xanh (CPU) gần như nằm ngang dưới mức 2; chấm cam (GPU) tăng vọt từ khoảng 2010, đúng giai đoạn được đánh dấu "Deep Learning Explosion". Mốc GTX 580 là card dùng để huấn luyện AlexNet; GTX 1080 Ti đạt khoảng 15 GFLOPs/USD. Sức tính toán rẻ đi chính là một trong các lý do học sâu bùng nổ.""", v=2),
    S(8, "CPU và GPU trong thực tế",
      """Biểu đồ đo thời gian forward + backward cho một batch $N=16$ (đơn vị ms) trên năm mạng: VGG-16, VGG-19, ResNet-18, ResNet-50, ResNet-200. Cột xanh là CPU Intel E5-2620 v3, cột vàng là GPU Pascal Titan X có cuDNN 5.1.

Các mũi tên ghi mức tăng tốc của GPU (có cuDNN) so với CPU: 66 lần, 67 lần, 71 lần, 64 lần và 76 lần. Ví dụ ResNet-200 mất hơn 22000 ms trên CPU, tức hơn 22 giây cho một batch 16 ảnh, trong khi cột GPU gần như sát trục.

Lưu ý: mức tăng thực tế (64-76 lần) lớn hơn tỉ lệ FLOPs lý thuyết vì so sánh ở đây là hai máy khác với slide 5 và có thêm thư viện tối ưu.""",
      v=3, why="Các con số 64x đến 76x là bằng chứng định lượng cho việc dùng GPU, hay xuất hiện trong câu hỏi đọc biểu đồ."),
    S(9, "Vai trò của cuDNN",
      """Cùng biểu đồ, nhưng giờ so hai cột của cùng một GPU: cột đỏ là CUDA "chưa tối ưu" (no cuDNN), cột vàng là có cuDNN 5.1. cuDNN nhanh hơn 2,8 lần (VGG-16), 3,0 lần (VGG-19), 3,1 lần (ResNet-18), 3,4 lần (ResNet-50), 2,8 lần (ResNet-200).

Bài học: có GPU thôi chưa đủ, phải dùng thư viện đã tối ưu sẵn cho các phép toán mạng nơ-ron. May là các framework như PyTorch, TensorFlow đã gọi cuDNN bên dưới, ta không phải tự viết.""",
      v=3, why="Phân biệt được tăng tốc do phần cứng (slide 8) và tăng tốc do thư viện tối ưu cuDNN; dễ bị hỏi 'cuDNN là gì, nhanh hơn bao nhiêu'."),
    S(10, "So sánh CPU, GPU và TPU",
      """Bảng thêm hai hàng. TITAN V có 5120 nhân CUDA và 640 Tensor Core, 12 GB HBM2, giá 2999 USD, đạt khoảng 14 TFLOPs FP32 nhưng tới khoảng 112 TFLOPs FP16 khi dùng Tensor Core. Google Cloud TPU có 64 GB HBM, thuê 4,50 USD mỗi giờ, khoảng 180 TFLOPs.

Trên slide, TITAN V được xếp vào nhóm "TPU", nhưng đúng ra TITAN V là **GPU** của NVIDIA có thêm Tensor Core (khối chuyên nhân ma trận độ chính xác thấp). TPU (Tensor Processing Unit) là mạch ASIC do Google thiết kế riêng cho phép toán tensor, chỉ dùng qua Google Cloud.

Ý chung: phần cứng chuyên dụng cho học sâu đổi tính linh hoạt lấy hiệu năng trên mỗi watt và mỗi đô la. Lecture note ví TPU như một nhà máy chế biến chỉ làm đúng một món nhưng làm cực nhanh.""",
      v=3, why="Ba loại CPU/GPU/TPU và đặc điểm của từng loại là nội dung cốt lõi của mục 5.2; cần nhớ TPU là ASIC của Google, không phải GPU."),
    S(11, "GigaFLOPs trên mỗi đô la, thêm Tensor Core",
      "Biểu đồ slide 7 có thêm một chấm xanh lá ở 9/2017: TITAN V dùng Tensor Core, khoảng 37 GFLOPs/USD, gấp hơn hai lần GTX 1080 Ti. Chú thích ghi \"TPU\" nhưng thực ra đó là GPU có Tensor Core; ý của slide là phần cứng chuyên dụng cho nhân ma trận kéo giá tính toán xuống rất nhanh.", v=2),
    S(12, "NVIDIA DGX-2",
      "DGX-2 là một \"siêu máy\" học sâu đóng sẵn: 16 GPU Tesla V100 32 GB (tổng 512 GB HBM2), nối với nhau qua 12 NVSwitch với băng thông 2,4 TB/s, hai CPU Xeon Platinum, 1,5 TB RAM và 30 TB SSD NVMe. Đây là đầu kia của dải phần cứng, dùng để huấn luyện mô hình rất lớn.", v=1),
    S(13, "Tính toán biên của NVIDIA: dòng Jetson",
      """Thiết bị biên (edge device) chạy mô hình ngay tại nơi thu dữ liệu, như camera, robot, xe tự lái, thay vì gửi lên đám mây; lợi ích là độ trễ thấp, dữ liệu không rời thiết bị, tiết kiệm băng thông. Dòng Jetson của NVIDIA trên slide: Jetson Nano (129 USD, Maxwell, 128 nhân CUDA), TX2 (từ 249 USD, Pascal, 256 nhân), Xavier NX (từ 399 USD, Volta, 384 nhân CUDA và 48 Tensor Core), AGX Xavier (từ 599 USD, tới 512 nhân CUDA và 64 Tensor Core).""", v=2),
    S(14, "Google Coral",
      "Google Coral là họ thiết bị biên mang chip Edge TPU: bo mạch phát triển (bên trái), module SoM, card M.2/mini PCIe và USB Accelerator màu trắng. Edge TPU chuyên tăng tốc suy diễn (inference) cho mô hình TensorFlow Lite, không dùng để huấn luyện.", v=1),
    S(15, "Tính toán biên của ARM",
      """ARM thiết kế kiến trúc cho hầu hết chip điện thoại. Hình trái là ARM ML Processor (một NPU): mỗi khối có bộ MAC cố định (Fixed-function MAC Engine, chuyên phép nhân-cộng) và bộ xử lý lớp lập trình được, nhân lên 16 khối, dùng chung bộ nhớ cục bộ. Hình phải là GPU di động Mali-G72 với tới 32 lõi shader. Ý chính: trên điện thoại, phép nhân-cộng của mạng nơ-ron được giao cho phần cứng riêng để tiết kiệm pin.""", v=2),
    S(16, "Dải giải pháp NPU của ARM",
      "Biểu đồ xếp các ứng dụng theo thông lượng cần thiết (TOP/s): việc nhẹ như phát hiện rung, nhận dạng từ khoá chạy trên Cortex-M; nhận dạng giọng nói, cử chỉ cần Cortex-M kèm Ethos-U55; phân loại vật thể, nhận dạng thời gian thực cần Cortex-A, Mali và NPU Ethos-N.", v=1),
    S(17, "Lập trình GPU: CUDA, OpenCL, HIP",
      """Ba cách viết mã chạy trên GPU:
- **CUDA**: chỉ cho GPU NVIDIA; viết mã giống C chạy thẳng trên GPU, kèm thư viện tối ưu sẵn cuBLAS (đại số tuyến tính), cuFFT, cuDNN (mạng nơ-ron).
- **OpenCL**: tương tự CUDA nhưng chạy trên nhiều loại phần cứng; trên GPU NVIDIA thường chậm hơn CUDA.
- **HIP**: dự án của AMD (ROCm) tự động chuyển mã CUDA sang dạng chạy được trên GPU AMD.

Thực tế người làm học sâu hiếm khi tự viết CUDA; framework đã gói sẵn các thư viện này.""", v=2),
    S(18, "Giao tiếp CPU và GPU",
      """Quay lại ảnh slide 4: mô hình nằm trên GPU (khung trái), còn dữ liệu nằm trên ổ cứng (khung phải). Mỗi batch phải đọc từ đĩa, xử lý trên CPU rồi chép sang bộ nhớ GPU. Nếu khâu này chậm, GPU ngồi chờ và cả quá trình huấn luyện bị **nghẽn ở khâu đọc dữ liệu**, dù GPU rất mạnh.

Ba cách khắc phục trên slide:
- đọc toàn bộ dữ liệu vào RAM nếu vừa;
- dùng SSD thay cho HDD;
- dùng nhiều luồng CPU để nạp trước (prefetch) batch tiếp theo trong lúc GPU đang tính batch hiện tại.

Trong PyTorch, cách thứ ba chính là tham số `num_workers` của `DataLoader`; trong TensorFlow là `tf.data` với `prefetch`.""",
      v=3, why="Nút thắt nạp dữ liệu là lỗi rất hay gặp khi tự huấn luyện mô hình, và câu 'giải pháp nào không giúp giảm nghẽn' là dạng câu thi quen thuộc."),
    S(19, "Phần 2: Các framework học sâu",
      "Slide chia phần. Từ đây bài chuyển sang phần mềm: framework là gì, vì sao cần, và cách PyTorch, TensorFlow tổ chức việc tính toán.", v=1),
    S(20, "Rất nhiều framework học sâu",
      """Sơ đồ cho thấy dòng chảy lịch sử: các dự án học thuật thế hệ đầu (Caffe của UC Berkeley, Torch của NYU/Facebook, Theano của Đại học Montreal) được các tập đoàn lớn kế thừa thành Caffe2, **PyTorch** (Facebook) và **TensorFlow** (Google). Ngoài ra còn PaddlePaddle (Baidu), MXNet (Amazon), CNTK (Microsoft), Chainer, JAX (Google). Hai khung đỏ nhấn mạnh hai cái tên đang thống trị, cũng là trọng tâm của bài.""", v=2),
    S(21, "Đồ thị tính toán",
      """Mọi framework đều biểu diễn mô hình dưới dạng **đồ thị tính toán** (computational graph): mỗi nút là một phép toán, mỗi cạnh là dữ liệu chảy giữa các phép toán.

Ví dụ trên slide là bộ phân loại tuyến tính với SVM loss: đầu vào $x$ và trọng số $W$ đi qua nút nhân để cho điểm số $s = Wx$; nút hinge loss tính $L_i=\\sum_{j\\ne y_i}\\max(0, s_j-s_{y_i}+1)$; nhánh dưới tính số hạng điều chuẩn $R(W)$; nút cộng gộp lại thành $L$.

Có đồ thị rồi, việc tính gradient chỉ là áp dụng quy tắc chuỗi ngược theo các cạnh, từ $L$ về $W$. Đây chính là lan truyền ngược (backpropagation) đã học, nhưng nay được máy làm tự động.""",
      v=3, why="Đồ thị tính toán là khái niệm nền cho mọi phần sau (autograd, đồ thị tĩnh và động); hiểu nó thì mới hiểu framework tính gradient thế nào."),
    S(22, "Đồ thị tính toán của một mạng thực tế",
      "Hình là đồ thị TensorBoard vẽ cho một mạng hai lớp phân loại 10 lớp: Input qua Reshape, lớp ReLU (MatMul, BiasAdd, Rectified Linear), lớp Logit, Softmax, Cross Entropy; khối Gradients thu đạo hàm từ mọi nút và khối SGD Trainer cập nhật từng trọng số với learning_rate 0,01. Mạng thật có rất nhiều nút, nên tự tính gradient bằng tay là không khả thi.", v=2),
    S(23, "Tự tính gradient bằng NumPy",
      """Ví dụ nhỏ: $a = x \\odot y$, $b = a + z$, $c = \\sum b$, với $x, y, z$ là ma trận $3\\times 4$. Đồ thị ở giữa vẽ đúng ba phép toán này.

Nửa dưới đoạn mã là lan truyền ngược viết tay: $\\partial c/\\partial b$ là ma trận toàn số 1; phép cộng chuyển nguyên gradient cho cả $a$ và $z$; phép nhân từng phần tử cho $\\partial c/\\partial x = $ `grad_a` nhân `y` và $\\partial c/\\partial y = $ `grad_a` nhân `x`.

Ưu điểm của NumPy: API gọn, dễ viết mã số. Nhược điểm: phải **tự tính gradient** cho từng phép toán và **không chạy được trên GPU**. Hai nhược điểm này chính là thứ framework học sâu giải quyết.""",
      v=3, why="Ví dụ này dùng để giải thích vì sao cần framework; câu hỏi 'NumPy thiếu gì so với PyTorch' rất dễ ra."),
    S(24, "PyTorch: viết giống NumPy",
      "Phần forward bằng PyTorch (bên phải) gần như chép lại NumPy (khung xanh bên trái): chỉ đổi `np.random.randn` thành `torch.randn`, `np.sum` thành `torch.sum`. Người đã quen NumPy chuyển sang PyTorch rất nhẹ nhàng.", v=2),
    S(25, "PyTorch tự động tính gradient",
      """Hai chỗ đóng khung xanh là toàn bộ khác biệt. Khi tạo `x` ta thêm `requires_grad=True` để báo PyTorch theo dõi mọi phép toán liên quan đến `x`. Sau khi tính xong `c`, chỉ cần gọi `c.backward()`, PyTorch tự đi ngược đồ thị và ghi gradient $\\partial c/\\partial x$ vào `x.grad`.

So với slide 23, sáu dòng tự tính gradient bằng tay biến mất. Đây là **tự động lấy đạo hàm** (automatic differentiation, autograd). Lưu ý: chỉ tensor có `requires_grad=True` mới có `.grad`; ở đây `y` và `z` không bật nên `y.grad` là `None`.""",
      v=3, why="requires_grad và backward() là hai thứ phải biết để đọc bất kỳ mã PyTorch nào; câu thi hay hỏi gradient được lưu ở đâu."),
    S(26, "Framework học sâu dùng để làm gì",
      """Slide tóm lại ba lợi ích của framework, đúng bằng ba nhược điểm của NumPy vừa thấy:
- phát triển và thử nghiệm ý tưởng mới nhanh;
- **tự động tính gradient**;
- chạy hiệu quả trên GPU, vì framework gói sẵn cuDNN, cuBLAS, OpenCL.

Nhớ ba ý này là trả lời được câu "vì sao không viết mạng nơ-ron bằng NumPy thuần".""",
      v=3, why="Ba lợi ích của framework là câu hỏi lý thuyết ngắn rất hay gặp, và nối phần phần cứng (cuDNN) với phần phần mềm."),
    S(27, "PyTorch: Tensor",
      """`torch.Tensor` giống mảng NumPy nhưng chạy được trên GPU; chọn thiết bị bằng `device` (ở đây là `'cpu'`, đổi thành `'cuda'` để chạy GPU). Ý "data model and API are too much the same" của slide là API gần như giống hệt NumPy.

Đoạn mã huấn luyện mạng hai lớp chỉ bằng Tensor, với $N=64$ mẫu, $D_{in}=1000$, $H=100$, $D_{out}=10$. Forward: $h = xW_1$, ReLU bằng `clamp(min=0)`, $\\hat y = h_{relu}W_2$, loss là tổng bình phương sai số. Backward vẫn **viết tay**: `grad_y_pred` bằng $2(\\hat y - y)$, rồi lần lượt tính `grad_w2`, `grad_h`, đặt gradient bằng 0 ở chỗ $h<0$ (đạo hàm ReLU), cuối cùng `grad_w1`. Hai dòng cuối là một bước gradient descent với learning rate $10^{-6}$.

Ở mức này PyTorch mới chỉ thay NumPy để chạy GPU; chưa có autograd.""",
      v=3, why="Đoạn mã là khung chung của mọi vòng huấn luyện (forward, loss, backward, cập nhật); các slide sau chỉ thay dần từng phần bằng công cụ của PyTorch."),
    S(28, "PyTorch: Autograd",
      """Bật `requires_grad=True` cho `w1`, `w2`, cả phần backward viết tay ở slide 27 rút lại còn `loss.backward()`. Gradient nằm trong `w1.grad`, `w2.grad`.

Hai chi tiết hay bị hỏi:
- Bước cập nhật đặt trong `with torch.no_grad():` (slide ghi "Torch.no_grad", đúng ra là `torch.no_grad` chữ thường). Lý do: phép trừ cập nhật trọng số không phải một phần của mô hình, không được đưa vào đồ thị tính toán.
- Sau khi cập nhật phải gọi `w1.grad.zero_()`, `w2.grad.zero_()`. PyTorch **cộng dồn** (accumulate) gradient qua các lần gọi `backward()`; nếu quên đặt về 0, gradient của vòng lặp trước bị cộng vào vòng sau và việc huấn luyện sai. Slide nói cơ chế cộng dồn này tiện cho RNN, nơi gradient từ nhiều bước thời gian cần được cộng lại.

(Trên slide "back propragation" là gõ nhầm của "backpropagation".)""",
      v=3, why="Quên zero_grad là lỗi kinh điển của người mới dùng PyTorch, và 'vì sao phải đặt gradient về 0' là câu thi rất hay ra."),
    S(29, "PyTorch: nn",
      """`torch.nn` là lớp bọc cấp cao: thay vì tự khai báo `w1`, `w2`, ta xếp các lớp vào `torch.nn.Sequential`: `Linear(D_in, H)`, `ReLU()`, `Linear(H, D_out)`. Loss dùng hàm có sẵn `torch.nn.functional.mse_loss`.

Vòng lặp còn ba việc: gọi `model(x)` để forward, `loss.backward()`, rồi trong `torch.no_grad()` duyệt `model.parameters()` để trừ learning rate nhân gradient; cuối vòng gọi `model.zero_grad()` để xoá gradient của mọi tham số một lần.

Mỗi lớp `Linear` có cả trọng số và bias, nên mạng này có $1000\\cdot 100 + 100 + 100\\cdot 10 + 10 = 101110$ tham số.""",
      v=3, why="nn.Sequential và model.parameters() là cách viết mạng chuẩn trong PyTorch; câu đếm số tham số của mạng Linear hay xuất hiện."),
    S(30, "PyTorch: tự định nghĩa module",
      """Khi mạng không chỉ là một chuỗi lớp, ta viết lớp con của `torch.nn.Module`: khai báo các lớp con trong `__init__` (ở đây `linear1`, `linear2`), và mô tả cách tính trong `forward`. Module có thể chứa trọng số hoặc chứa module khác, lồng nhau tuỳ ý; PyTorch tự lo autograd, ta không phải viết backward. Đoạn mã cũng bắt đầu dùng `torch.optim.SGD` với `lr=1e-4`, chuẩn bị cho slide sau.""", v=2),
    S(31, "PyTorch: optim",
      """`torch.optim` chứa sẵn các thuật toán tối ưu: SGD, Adam, RMSprop... Khung đỏ tạo một bộ tối ưu Adam, đưa vào danh sách tham số `model.parameters()` và learning rate $10^{-4}$.

Vòng lặp chuẩn của PyTorch có đúng bốn bước, nên thuộc lòng thứ tự:
- `y_pred = model(x)` và tính `loss` (forward);
- `loss.backward()` (tính gradient);
- `optimizer.step()` (cập nhật tham số theo thuật toán đã chọn);
- `optimizer.zero_grad()` (xoá gradient cho vòng sau).

Muốn đổi Adam sang SGD chỉ cần sửa một dòng tạo optimizer, phần còn lại giữ nguyên.""",
      v=3, why="Bốn bước forward, backward, step, zero_grad là khung của mọi đoạn mã huấn luyện PyTorch, dùng ngay trong bài tập và đồ án."),
    S(32, "PyTorch: mô hình huấn luyện sẵn",
      "Thư viện `torchvision` cung cấp sẵn các mô hình đã huấn luyện trên ImageNet: một dòng `torchvision.models.alexnet(pretrained=True)` là có AlexNet kèm trọng số, tương tự với VGG-16, ResNet-101. Đây là điểm xuất phát cho học chuyển giao (transfer learning). Ở các bản torchvision mới, tham số `pretrained=True` được thay bằng `weights=...`.", v=2),
    S(33, "PyTorch: Visdom",
      "Visdom là công cụ của Facebook vẽ biểu đồ theo dõi quá trình tính toán (đường loss, ảnh, scatter, heatmap) trên trình duyệt, như các ô trong hình. Theo slide, nó chưa vẽ được cấu trúc đồ thị tính toán.", v=1),
    S(34, "PyTorch: tensorboardX",
      "tensorboardX là lớp bọc Python cho phép mã PyTorch ghi log rồi xem bằng TensorBoard, công cụ trực quan hoá trên web của TensorFlow; hình là màn hình SCALARS với hai đường đã làm mượt. Cài bằng `pip install tensorboardx`; các bản PyTorch sau này đã có sẵn `torch.utils.tensorboard` với cùng chức năng.", v=1),
    S(35, "Đồ thị động của PyTorch: tạo tensor",
      "Slide 35-39 đi chậm qua cách PyTorch dựng đồ thị. Bước đầu, khung đỏ chỉ tạo bốn tensor `x`, `w1`, `w2`, `y`; bên trái mới có bốn ô rời nhau, chưa có phép toán nào nên chưa có cạnh nào.", v=2),
    S(36, "Đồ thị động: dựng đồ thị khi chạy forward",
      "Dòng `y_pred = x.mm(w1).clamp(min=0).mm(w2)` vừa **tính** vừa **dựng đồ thị**: nút `mm` nối `x` với `w1`, rồi `clamp`, rồi `mm` với `w2` cho ra `y_pred`. Đồ thị lớn dần theo đúng thứ tự mã Python chạy; đây là nghĩa của define-by-run.", v=2),
    S(37, "Đồ thị động: thêm phần tính loss",
      "Dòng tính loss nối thêm các nút: trừ cho `y`, `pow` bình phương, `sum` ra `loss`. Đến đây đồ thị của một lần forward đã đầy đủ, từ bốn tensor đầu vào tới giá trị loss.", v=2),
    S(38, "Đồ thị động: lan truyền ngược",
      """Gọi `loss.backward()`, PyTorch đi ngược đồ thị vừa dựng, từ `loss` qua `sum`, `pow`, phép trừ, hai nút `mm` và `clamp`, theo đường mũi tên xanh, tới hai lá có `requires_grad=True` là `w1` và `w2`, rồi tính gradient trên đường đó.

Để ý: nhánh về `x` và `y` không cần tính vì hai tensor này không yêu cầu gradient. Framework chỉ tính những gì cần, đây là lý do bật `requires_grad` đúng chỗ giúp tiết kiệm bộ nhớ và thời gian.""",
      v=3, why="Hình đường đi ngược từ loss đến trọng số là cách trực quan nhất để hiểu autograd hoạt động thế nào trong đồ thị động."),
    S(39, "Đồ thị động: dựng lại ở mỗi vòng lặp",
      """Sau `backward()`, đồ thị bị huỷ, bên trái chỉ còn bốn tensor. Sang vòng lặp kế tiếp (khung đỏ `for t in range(500)`), PyTorch dựng lại toàn bộ đồ thị từ đầu. Đó là ý nghĩa của **đồ thị tính toán động** (dynamic computation graph, define-by-run).

Nghe có vẻ phí: 500 vòng lặp dựng 500 lần cùng một đồ thị. Nhưng đổi lại, mỗi vòng có thể dùng một đồ thị khác nhau: `if`, `for` của Python quyết định đồ thị, rất tiện cho RNN với câu dài ngắn khác nhau, và có thể debug bằng `print` hay `pdb` ngay giữa forward.""",
      v=3, why="Định nghĩa đồ thị động (dựng lại mỗi vòng) cùng ưu, nhược điểm của nó là nửa đầu của câu so sánh tĩnh/động, câu lý thuyết quan trọng nhất của bài."),
    S(40, "Đồ thị tính toán tĩnh",
      """Cách làm ngược lại là **đồ thị tĩnh** (static graph, define-and-run), hai bước:
- Bước 1: dựng một lần đồ thị mô tả toàn bộ phép tính, kể cả đường lan truyền ngược (hình bên phải có sẵn mũi tên xanh). Trong mã là `graph = build_graph()`.
- Bước 2: dùng lại đúng đồ thị đó ở mọi vòng lặp, chỉ đưa vào batch dữ liệu mới: `run_graph(graph, x=x_batch, y=y_batch)`.

Tiêu đề slide ghi "PyTorch: Static computation graphs" nhưng nên hiểu đây là khái niệm chung để so với slide 39; PyTorch mặc định là đồ thị động, còn đồ thị tĩnh là cách của TensorFlow 1.x (slide 41).""",
      v=3, why="Hai bước dựng một lần, chạy nhiều lần là định nghĩa của đồ thị tĩnh; phân biệt với đồ thị động là câu thi gần như chắc chắn có."),
    S(41, "TensorFlow trước 2.0: dựng rồi mới chạy",
      """TensorFlow 1.x làm đúng hai bước của slide 40. Khung đỏ (bước 1) chỉ **khai báo** đồ thị: `tf.placeholder` là chỗ trống chờ dữ liệu, các phép `tf.matmul`, `tf.maximum` (ReLU), loss và `tf.gradients(loss, [w1, w2])` lúc này chưa tính ra số nào.

Khung xanh (bước 2) mở `tf.Session()`, đưa dữ liệu NumPy thật qua `feed_dict` và gọi `sess.run` để lấy giá trị loss cùng hai gradient. Muốn huấn luyện thì gọi `sess.run` nhiều lần trên cùng một đồ thị.

Cái khó của cách này: viết mã mà chưa thấy giá trị, lỗi chỉ lộ ra lúc chạy Session nên rất khó debug. (Ví dụ này để cả `w1`, `w2` là placeholder cho gọn; mã thật thường khai báo trọng số bằng `tf.Variable`.)""",
      v=3, why="placeholder, Session, feed_dict là dấu hiệu nhận ra mã đồ thị tĩnh TF 1.x; câu hỏi so sánh TF 1.x và 2.x thường dựa vào đặc điểm này."),
    S(42, "TensorFlow 2.0: Eager Execution",
      """TensorFlow 2.0 đổi mặc định sang **thực thi tức thì** (Eager Execution): mỗi phép toán chạy ngay và trả về giá trị cụ thể, không cần dựng đồ thị trước rồi chạy sau. Về bản chất đây là kiểu đồ thị động giống PyTorch.

Lợi ích: dễ bắt đầu, dễ debug vì in ra được giá trị ở bất kỳ dòng nào. Theo lecture note, TF chuyển hướng như vậy một phần để cạnh tranh với PyTorch, và giữ lại hiệu năng đồ thị tĩnh qua `@tf.function` (slide 54).""",
      v=3, why="Eager là mặc định từ TF 2.0 là chi tiết hay bị hỏi kiểu đúng/sai; nó là cầu nối giữa hai phong cách tĩnh và động."),
    S(43, "So sánh mã TensorFlow 2.0 và 1.13",
      "Đặt hai đoạn mã cạnh nhau: phần khai báo dữ liệu đổi từ `tf.placeholder` (TF 1.13, bên phải) sang `tf.convert_to_tensor` cho dữ liệu và `tf.Variable` cho trọng số (TF 2.0, bên trái). Phần dữ liệu NumPy đưa qua `feed_dict` cũng không cần nữa vì tensor đã mang giá trị thật ngay từ đầu.", v=2),
    S(44, "So sánh mã TensorFlow 2.0 và 1.13 (tiếp)",
      "Cùng hai đoạn mã, giờ nối phần tính toán: phần forward và `tf.gradients` của TF 1.13 tương ứng với khối `with tf.GradientTape() as tape:` của TF 2.0, còn dòng `sess.run(...)` tương ứng với `tape.gradient(loss, [w1, w2])`. Không còn Session, mã chạy từ trên xuống như Python bình thường.", v=2),
    S(45, "TensorFlow 2.0: chuyển dữ liệu thành tensor",
      "Slide 45-51 đi qua mạng hai lớp viết bằng TF 2.0. Bước đầu (khung đỏ): `tf.convert_to_tensor` biến mảng NumPy thành tensor kiểu `float32`, còn trọng số khai báo bằng `tf.Variable` để TF biết đây là đại lượng cần huấn luyện và có thể thay đổi giá trị.", v=2),
    S(46, "TensorFlow 2.0: GradientTape",
      """`tf.GradientTape()` là "cuộn băng ghi": mọi phép toán chạy bên trong khối `with` được ghi lại, tạo nên một đồ thị tính toán động. Ra khỏi khối, ta gọi `tape.gradient(loss, [w1, w2])` để băng "tua ngược" và tính gradient của loss theo hai trọng số.

Đây là bản tương đương của autograd PyTorch: `requires_grad=True` cộng `loss.backward()` bên PyTorch ứng với `tf.Variable` cộng `tape.gradient` bên TF. Lỗi hay gặp: tính loss **ngoài** khối `with`, khi đó băng không ghi gì và gradient trả về `None`.""",
      v=3, why="GradientTape là cơ chế tính gradient của TF 2.x; đặt cạnh autograd của PyTorch giúp nhớ cả hai và hay được hỏi đối chiếu."),
    S(47, "TensorFlow 2.0: ghi lại các phép forward",
      "Khung đỏ chỉ vào bốn dòng trong khối `with`: `h`, `y_pred`, `diff`, `loss`. Mọi phép trong đó được băng ghi lại; hình bên trái là đồ thị tương ứng, giống hệt đồ thị PyTorch ở slide 37.", v=2),
    S(48, "TensorFlow 2.0: tape.gradient",
      "Dòng `tape.gradient(loss, [w1, w2])` dùng đồ thị đã ghi để đi ngược từ `loss` về `w1`, `w2`, đúng đường mũi tên xanh như slide 38 của PyTorch. Theo mặc định, băng bị giải phóng sau một lần gọi `gradient`.", v=2),
    S(49, "TensorFlow 2.0: vòng huấn luyện",
      "Bọc mọi thứ trong `for t in range(50)`: mỗi vòng ghi băng mới, tính gradient, rồi cập nhật trọng số bằng `w1.assign(w1 - learning_rate * gradients[0])`, tương tự cho `w2`, với learning rate $10^{-6}$. Phải dùng `assign` vì `tf.Variable` được cập nhật tại chỗ, không gán lại bằng `=`.", v=2),
    S(50, "TensorFlow 2.0: dùng optimizer có sẵn",
      "Thay hai dòng `assign` viết tay bằng bộ tối ưu có sẵn: tạo `tf.optimizers.SGD(1e-6)` một lần ngoài vòng lặp, rồi trong vòng gọi `optimizer.apply_gradients(zip(gradients, [w1, w2]))`. Hàm `zip` ghép từng gradient với đúng biến của nó. Vai trò giống `optimizer.step()` bên PyTorch.", v=2),
    S(51, "TensorFlow 2.0: hàm mục tiêu có sẵn",
      "Loss viết tay được thay bằng `tf.losses.MeanSquaredError()(y_pred, y)`. Quy ước của Keras là đối số đầu tiên là nhãn thật, thứ hai là dự đoán; với MSE thứ tự không đổi kết quả vì bình phương hiệu là đối xứng, nhưng với cross-entropy thì đảo thứ tự sẽ sai.", v=2),
    S(52, "Keras: lớp bọc cấp cao",
      """Keras là API cấp cao chạy trên TensorFlow; trước là thư viện bên thứ ba, nay đã gộp vào TF thành `tf.keras`. Mô hình được khai báo như một chuỗi lớp: `tf.keras.Sequential()`, thêm `Dense(H, input_shape=(D,), activation=tf.nn.relu)` rồi `Dense(D)`.

Vòng huấn luyện không phải liệt kê trọng số nữa: gradient lấy theo `model.trainable_variables`, và optimizer áp dụng lên đúng danh sách đó. Learning rate ở đây là $10^{-1}$, lớn hơn nhiều ví dụ trước vì `Dense` có cách khởi tạo trọng số chuẩn thay cho `tf.random.uniform`.""",
      v=3, why="Keras là cách viết mô hình phổ biến nhất trong TensorFlow, tương đương nn.Sequential của PyTorch; hay được dùng trong bài tập và câu hỏi đối chiếu."),
    S(53, "Keras: compile và fit",
      """Nửa trên chú thích lại đoạn mã slide 52: khai báo mô hình là chuỗi lớp, gọi `model(x)` để lấy đầu ra, áp gradient cho mọi biến huấn luyện được.

Nửa dưới cho thấy điểm mạnh nhất của Keras: **tự lo vòng huấn luyện**. Chỉ cần `model.compile(loss=..., optimizer=...)` rồi `model.fit(x, y, epochs=50, batch_size=N)`; vòng lặp, GradientTape, apply_gradients đều ẩn bên trong. Với `batch_size=N` thì mỗi epoch là đúng một bước cập nhật trên toàn bộ 64 mẫu, khớp với vòng 50 lần ở nửa trên. `fit` trả về `history` chứa loss qua từng epoch.""",
      v=3, why="compile/fit là hai lời gọi cơ bản nhất của Keras; cần hiểu chúng thay thế vòng lặp tay thế nào để đọc mã và trả lời câu hỏi về epoch, batch."),
    S(54, "TensorFlow 2.0: @tf.function",
      """Decorator `@tf.function` biên dịch (ngầm) một hàm Python thành **đồ thị tĩnh** để chạy nhanh hơn. Slide so sánh cùng một mô hình: `model_static` có decorator, `model_dynamic` không có.

Đọc kỹ hai kết quả đo:
- chạy 10 lần: dynamic 0,0252 s, static 0,0393 s, tức bản tĩnh lại **chậm** hơn, vì lần gọi đầu phải tốn thời gian dựng đồ thị (tracing);
- chạy 1000 lần: dynamic 2,3648 s, static 1,1724 s, bản tĩnh nhanh hơn khoảng 2 lần, chi phí dựng ban đầu đã được chia đều.

Chú thích trên slide nói rõ: đồ thị tĩnh *về lý thuyết* nhanh hơn, nhưng mức lợi phụ thuộc loại mô hình, loại lớp và đồ thị. TF 2.x vì vậy có cả hai: eager khi phát triển, `@tf.function` khi cần tốc độ.""",
      v=3, why="@tf.function là cách TF 2.x lấy lại đồ thị tĩnh; hai cặp số đo là chất liệu tốt cho câu hỏi tính tỉ lệ tăng tốc và câu bẫy về chi phí dựng đồ thị."),
    S(55, "TensorFlow: mô hình huấn luyện sẵn",
      "Hai nguồn mô hình đã huấn luyện cho TensorFlow: `tf.keras.applications` (VGG, ResNet, MobileNet... kèm trọng số ImageNet) và kho TF-Slim trong repo tensorflow/models, tương tự `torchvision.models` bên PyTorch.", v=1),
    S(56, "TensorFlow: TensorBoard",
      "TensorBoard là công cụ trực quan hoá: trong mã ta ghi log các đại lượng cần theo dõi (loss, phân bố trọng số...), rồi chạy server tensorboard và xem trên trình duyệt. Hình cho thấy đường loss giảm mạnh trong khoảng 10 bước đầu rồi đi ngang gần 0, và phân bố giá trị của `w1`, `w2` dần giãn ra trong quá trình huấn luyện.", v=2),
    S(57, "Tĩnh và động: tối ưu đồ thị",
      """Ưu điểm lớn của đồ thị tĩnh: vì có toàn bộ đồ thị **trước khi chạy**, framework có thể tối ưu nó. Ví dụ trên slide là **hợp nhất phép toán** (operation fusion): chuỗi Conv, ReLU, Conv, ReLU, Conv, ReLU ta viết (bên trái) được gộp thành ba nút Conv+ReLU (bên phải).

Gộp lại thì kết quả của Conv không phải ghi ra bộ nhớ rồi đọc lại cho ReLU, giảm số lần gọi kernel và lượng truyền bộ nhớ. Đồ thị động không làm được việc này một cách tổng thể vì framework chỉ thấy từng phép toán khi nó được chạy. TensorRT ở slide 62 dùng đúng kỹ thuật này (layer fusion).""",
      v=3, why="Tối ưu đồ thị (fusion) là lý do chính khiến đồ thị tĩnh nhanh hơn, xuất hiện lại ở TensorRT; là ý bắt buộc trong câu so sánh tĩnh/động."),
    S(58, "Tĩnh và động: tuần tự hoá và triển khai",
      """Ưu điểm thứ hai của đồ thị tĩnh: dựng xong thì có thể **tuần tự hoá** (serialize) đồ thị ra file và chạy nó mà không cần đoạn mã đã dựng nó, ví dụ chạy bằng C++ trên server hay trên điện thoại không có Python. Với đồ thị động, dựng đồ thị và chạy đan xen nhau nên lúc nào cũng phải giữ mã Python.

Tóm tắt phần dưới slide: PyTorch dùng đồ thị động; TensorFlow trước 2.0 mặc định đồ thị tĩnh, từ 2.0 mặc định đồ thị động.

Bảng nhớ nhanh: tĩnh thì tối ưu được, triển khai dễ, nhưng khó debug; động thì linh hoạt, debug dễ, hợp nghiên cứu.""",
      v=3, why="Tuần tự hoá để triển khai và mặc định tĩnh/động của từng framework là các ý hay ra trong câu trắc nghiệm so sánh."),
    S(59, "PyTorch tĩnh: ONNX và Caffe2",
      "PyTorch cũng có đường sang đồ thị tĩnh khi cần triển khai: xuất mô hình ra định dạng ONNX (Open Neural Network Exchange, định dạng trao đổi chung giữa các framework) rồi chạy bằng Caffe2 hoặc runtime khác. Bảng dưới tóm cả hai bên: PyTorch động mặc định, tĩnh qua ONNX/Caffe2; TensorFlow động bằng Eager, tĩnh bằng `@tf.function`. Hai framework đã gần nhau hơn rất nhiều.", v=2),
    S(60, "Phần 3: Công cụ tăng tốc và nén mạng",
      "Slide chia phần. Huấn luyện xong, mô hình thường quá lớn và chậm cho điện thoại hay thiết bị biên; phần này giới thiệu công cụ làm mô hình gọn và suy diễn nhanh hơn.", v=1),
    S(61, "TensorFlow Lite",
      """TensorFlow Lite là bộ công cụ tối ưu mô hình TensorFlow để nhỏ gọn hơn và suy diễn nhanh hơn trên thiết bị di động. Sơ đồ chia hai nơi:
- **Workstation**: mô hình huấn luyện bằng TensorFlow được đưa qua **Converter** thành file định dạng TensorFlow Lite. Ở bước này có thể áp dụng **lượng tử hoá** (quantization), ví dụ đổi trọng số FP32 sang INT8, giảm kích thước khoảng 4 lần.
- **Mobile**: file đó được chạy bởi **TensorFlow Lite Interpreter**, một trình thông dịch gọn nhẹ, đi qua giao diện tăng tốc phần cứng (GPU, NPU của máy) nếu có.

Cần nhớ: TFLite chỉ dùng để suy diễn, không huấn luyện trên điện thoại.""",
      v=3, why="Luồng Converter trên máy trạm, Interpreter trên thiết bị là cấu trúc hay bị hỏi; lượng tử hoá đi kèm là kỹ thuật nén cốt lõi của mục 5.4."),
    S(62, "NVIDIA TensorRT",
      """TensorRT là nền tảng của NVIDIA biến mạng đã huấn luyện thành một bộ suy diễn tối ưu (Optimized Inference Engine) cho GPU của hãng. Vòng tròn giữa hình là năm kỹ thuật:
- hợp nhất lớp và tensor (Layer & Tensor Fusion), chính là ý slide 57;
- hiệu chỉnh độ chính xác (Precision Calibration) để chạy FP16 hoặc INT8;
- tự chọn kernel nhanh nhất cho từng GPU (Kernel Auto-Tuning);
- quản lý bộ nhớ tensor động (Dynamic Tensor Memory);
- chạy nhiều luồng song song (Multi-Stream Execution).

Hình dưới trái: TensorRT nhận mô hình từ TensorFlow, PyTorch, MXNet, Caffe2..., xuất ra chạy trên Tesla P4, V100, Drive PX 2, Jetson TX2, NVIDIA DLA. Bảng dưới phải là mức tăng tốc NVIDIA công bố: 21 lần (nhận dạng tiếng nói, Deep Speech 2), 36 lần (dịch máy GNMT), 20 lần (gợi ý), 8 lần (tổng hợp tiếng nói WaveNet), 27 lần (ảnh, ResNet-50).""",
      v=3, why="TensorRT gom các kỹ thuật tăng tốc suy diễn chính (fusion, giảm độ chính xác, chọn kernel); dễ ra câu hỏi kỹ thuật nào thuộc TensorRT."),
    S(63, "Các công cụ khác",
      "Thêm vài công cụ: PocketFlow của Tencent tự động nén mô hình (tỉa, lượng tử hoá), và NCNN của Tencent, framework suy diễn cho di động. Biểu đồ so thông lượng (ảnh/giây) trên điện thoại: Caffe-android-lib và mini-Caffe khoảng 4, TF-lite khoảng 9, TVM khoảng 5, NCNN khoảng 20, Pipe-it khoảng 23 và 31. Cùng một mô hình, chọn đúng công cụ suy diễn có thể nhanh hơn vài lần.", v=2),
    S(64, "Tài liệu tham khảo",
      "Bài dựa trên khoá CS231n của Stanford, bài so sánh TensorFlow, Keras, PyTorch của Databricks, tài liệu TensorRT của NVIDIA và bài keynote về chip ARM tại Design And Reuse 2018.", v=1),
]

QUESTIONS = [
    Q("Theo bảng ở slide 5, tốc độ FP32 của GPU RTX 2080 Ti (≈13,4 TFLOPs) gấp khoảng bao nhiêu lần CPU i7-7700K (≈540 GFLOPs)?",
      "Khoảng 25 lần", ["Khoảng 3 lần", "Khoảng 250 lần", "Khoảng 2,5 lần"],
      "13400/540 ≈ 24,8, tức khoảng 25 lần. 'Khoảng 3 lần' là tỉ lệ giá (1199/385 USD), còn 250 và 2,5 là nhầm đơn vị giữa GFLOPs và TFLOPs.",
      slide=5, chk="round(13400/540) == 25"),
    Q("Cũng theo slide 5, GPU RTX 2080 Ti cho khoảng bao nhiêu GFLOPs trên mỗi đô la?",
      "Khoảng 11,2 GFLOPs/USD", ["Khoảng 1,4 GFLOPs/USD", "Khoảng 89 GFLOPs/USD", "Khoảng 0,09 GFLOPs/USD"],
      "13400 GFLOPs chia 1199 USD ≈ 11,2. Con số 1,4 là của CPU (540/385); 89 là lấy giá chia TFLOPs (1199/13,4); 0,09 là nghịch đảo của 11,2.",
      slide=5, chk="abs(13400/1199 - 11.2) < 0.05 and abs(540/385 - 1.4) < 0.05"),
    Q("Vì sao GPU phù hợp để huấn luyện mạng nơ-ron hơn CPU?",
      "Các phép nhân ma trận gồm rất nhiều phép tính độc lập, GPU có hàng nghìn nhân để chạy song song",
      ["Mỗi nhân GPU có xung nhịp cao hơn và xử lý tác vụ tuần tự nhanh hơn nhân CPU",
       "GPU dùng chung bộ nhớ RAM hệ thống nên không tốn thời gian chuyển dữ liệu",
       "GPU có ít nhân hơn nhưng mỗi nhân có bộ nhớ đệm lớn, giảm lỗi tính toán"],
      "Mỗi phần tử của ma trận kết quả tính độc lập, nên hàng nghìn nhân đơn giản của GPU tính song song được. Nhân GPU thực ra chậm hơn (1,6 GHz so với 4,2 GHz), GPU có bộ nhớ riêng (11 GB GDDR6) và phải chép dữ liệu từ CPU sang.",
      slide=6),
    Q("Khi huấn luyện, GPU thường xuyên rảnh vì chờ dữ liệu. Biện pháp nào dưới đây KHÔNG giúp giảm nghẽn này?",
      "Thay ổ SSD bằng ổ HDD dung lượng lớn hơn",
      ["Đọc toàn bộ tập dữ liệu vào RAM trước khi huấn luyện",
       "Dùng nhiều luồng CPU để nạp trước batch tiếp theo",
       "Chuyển dữ liệu từ ổ HDD sang ổ SSD nhanh hơn"],
      "Slide 18 nêu ba giải pháp: đọc hết vào RAM, dùng SSD thay HDD, dùng nhiều luồng CPU prefetch. Đổi SSD sang HDD làm việc đọc chậm hơn, nghẽn càng nặng.",
      slide=18),
    Q("Trong PyTorch, vì sao phải gọi `optimizer.zero_grad()` (hoặc `w.grad.zero_()`) ở mỗi vòng lặp?",
      "Vì PyTorch cộng dồn gradient qua các lần gọi backward, không xoá thì gradient vòng trước bị cộng vào",
      ["Vì nếu không xoá, đồ thị tính toán của vòng trước bị giữ lại và chạy lại hai lần forward",
       "Vì optimizer.step() chỉ cập nhật được tham số khi gradient của nó đang bằng không",
       "Vì backward() ghi gradient đè lên giá trị trọng số, cần xoá để khôi phục trọng số cũ"],
      "Slide 28: PyTorch accumulate gradient qua các lần backward (tiện cho RNN). Đồ thị đã tự huỷ sau backward; step() cần gradient khác 0 mới cập nhật được; gradient lưu ở .grad chứ không đè lên trọng số.",
      slide=28),
    Q("Mạng `Sequential(Linear(1000, 100), ReLU(), Linear(100, 10))` ở slide 29 có bao nhiêu tham số huấn luyện được (kể cả bias)?",
      "101 110", ["101 000", "100 110", "1 110"],
      "Lớp 1 có 1000×100 trọng số + 100 bias, lớp 2 có 100×10 + 10; tổng 101 110. 101 000 là quên bias, 100 110 là bỏ sót trọng số lớp 2, 1 110 là chỉ đếm số nơ-ron.",
      slide=29, chk="1000*100 + 100 + 100*10 + 10 == 101110"),
    Q("Phát biểu nào đúng với đồ thị tính toán động (define-by-run)?",
      "Đồ thị được dựng lại trong mỗi lần forward, nên có thể dùng if/for của Python và debug bằng print",
      ["Đồ thị được dựng một lần rồi dùng lại ở mọi vòng lặp, nên framework tối ưu được trước khi chạy",
       "Đồ thị có thể tuần tự hoá ra file và chạy mà không cần giữ lại mã Python đã dựng nó",
       "Đồ thị là mặc định của TensorFlow 1.x và phải chạy thông qua tf.Session với feed_dict"],
      "Ba phương án nhiễu đều là đặc điểm của đồ thị tĩnh (slide 40, 57, 58, 41). Đồ thị động dựng lại ở mỗi vòng (slide 39), là mặc định của PyTorch và TF 2.x.",
      slide=39),
    Q("Theo kết quả đo ở slide 54 với number=1000 (dynamic 2,3648 s; static 1,1724 s), bản dùng @tf.function nhanh hơn khoảng bao nhiêu lần?",
      "Khoảng 2 lần", ["Chậm hơn khoảng 1,6 lần", "Khoảng 20 lần", "Gần như bằng nhau"],
      "2,3648/1,1724 ≈ 2,02. 'Chậm hơn khoảng 1,6 lần' là kết quả khi chỉ chạy 10 lần (0,0393/0,0252), lúc chi phí dựng đồ thị chưa được chia đều.",
      slide=54, chk="round(2.3648411540000325/1.1723986679999143) == 2 and round(0.03932226699998864/0.02520249200000535, 1) == 1.6"),
    Q("Một mô hình có 25 triệu tham số lưu ở FP32. Sau khi lượng tử hoá toàn bộ trọng số sang INT8 (bằng TensorFlow Lite hoặc TensorRT), kích thước trọng số còn khoảng bao nhiêu?",
      "25 MB", ["50 MB", "100 MB", "12,5 MB"],
      "FP32 dùng 4 byte mỗi tham số: 25 triệu × 4 = 100 MB; INT8 dùng 1 byte: 25 MB, giảm 4 lần. 50 MB là FP16, 100 MB là chưa nén.",
      slide=61, chk="25e6*4/1e6 == 100 and 25e6*1/1e6 == 25"),
    Q("Trong sơ đồ TensorFlow Lite ở slide 61, thành phần nào chạy trên điện thoại?",
      "TensorFlow Lite Interpreter cùng giao diện tăng tốc phần cứng",
      ["TensorFlow Lite Converter cùng mô hình TensorFlow gốc",
       "Toàn bộ TensorFlow để huấn luyện tiếp trên thiết bị",
       "TensorRT Optimizer cùng bộ chọn kernel tự động"],
      "Converter chạy trên máy trạm để tạo file .tflite; trên điện thoại chỉ có Interpreter gọn nhẹ và lớp tăng tốc phần cứng. TFLite chỉ để suy diễn; TensorRT là công cụ khác, dành cho GPU NVIDIA.",
      slide=61),
]
