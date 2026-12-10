# -*- coding: utf-8 -*-
"""Trang "Đồ án nhóm từng bước": đã làm gì, làm ra sao. Mọi số lấy từ results/tong_hop/tong_hop.md và nhat_ky_thi_nghiem.csv của repo đồ án."""


def fig(name, cap, w=None):
    return '<figure class="fig"><img loading="lazy" src="fig/%s.webp" alt="%s"%s><figcaption>%s</figcaption></figure>' % (
        name, cap, ' style="max-width:%dpx;width:100%%"' % w if w else "", cap)


TOC = [("b1", "Đặt câu hỏi và mục tiêu đo được"), ("b2", "Dữ liệu và cách chia"), ("b3", "Một decoder chung cho ba họ"),
       ("b4", "Hàm mất mát trong mã"), ("b5", "Huấn luyện và tối ưu"), ("b6", "Đo chất lượng ảnh sinh"),
       ("b7", "Bộ chạy, nhật ký và tái lập"), ("b8", "Chín thí nghiệm E1 đến E9"), ("b9", "Kết quả và cách đọc"),
       ("b10", "Làm việc nhóm, kiểm tra chéo và trình bày")]

BODY = ('<h1>Đồ án nhóm: AE → VAE → DCGAN trên MNIST<small>Đề tài 9 môn IT4653. Từng bước nhóm đã làm gì và làm ra sao</small></h1>'
        '<div class="callout red">Nhóm 4 người: Trần Hoàng Long (AE, VAE), Đào Duy Tân (DCGAN), Nguyễn Thu Tươi (đo chất lượng, thí nghiệm mở rộng), '
        'Trương Tuấn Nghĩa (bộ chạy, nhật ký, Fashion-MNIST, biên tập). Trang này kể lại toàn bộ quy trình; muốn xem từng slide bảo vệ kèm giải thích thì mở '
        '<a href="slides.html"><b>Giải thích 44 slide bảo vệ</b></a>.</div>'
        '<div class="callout"><b>Mục lục:</b> ' + " · ".join('<a href="#%s">%d. %s</a>' % (a, i + 1, t) for i, (a, t) in enumerate(TOC)) + '</div><div class="steps">'

# ---------------------------------------------------------------- 1
'''<section class="step" id="b1"><h2>Đặt câu hỏi và mục tiêu đo được</h2>
<p>Đề bài yêu cầu đi từ Autoencoder sang VAE rồi DCGAN. Nhóm biến yêu cầu đó thành một câu hỏi có thể đo: <b>nếu giữ nguyên decoder, dữ liệu và ngân sách huấn luyện, chỉ đổi hàm mục tiêu, thì ảnh sinh khác nhau thế nào và vì sao?</b></p>
<p>Từ câu hỏi lớn, nhóm tách ba câu nhỏ: (1) chiều ẩn $z$ ảnh hưởng ra sao tới tái tạo và không gian ẩn của AE, VAE; (2) ba họ xếp hạng thế nào về chất lượng ảnh sinh; (3) thành phần nào của DCGAN quyết định chất lượng và độ ổn định.</p>
<p>Trước khi chạy, nhóm viết sẵn năm mục tiêu M1 đến M5 có ngưỡng cụ thể, để "đạt hay không" do mã tính từ nhật ký chứ không do người chấm:</p>
<table class="t"><tr><th>Mục tiêu</th><th>Nội dung</th><th>Kết quả</th></tr>
<tr><td>M1</td><td>AE tái tạo tốt hơn VAE ở cả bốn giá trị $z$ (2, 8, 32, 128)</td><td>Không đạt: ở $z=2$ hai mô hình bằng nhau (MSE 0,0405)</td></tr>
<tr><td>M2</td><td>Sai số tái tạo giảm khi $z$ tăng từ 2 tới 32</td><td>Đạt</td></tr>
<tr><td>M3</td><td>Nội suy của VAE không kém AE về độ tin cậy của bộ phân loại</td><td>Đạt theo định nghĩa, nhưng chênh lệch nằm trong nhiễu</td></tr>
<tr><td>M4</td><td>FID ở $z=32$: GAN &lt; VAE &lt; AE</td><td>Đạt: 12,2 &lt; 38,2 &lt; 69,6</td></tr>
<tr><td>M5</td><td>Bỏ BatchNorm làm FID của DCGAN tăng ít nhất 20%</td><td>Đạt: tăng 111% (12,2 lên 25,7)</td></tr></table>
<p class="muted">Bài học: đặt mục tiêu trước khi thấy số giúp báo cáo trung thực. M1 trượt vẫn được giữ nguyên và giải thích, không sửa mục tiêu cho khớp kết quả.</p></section>'''

# ---------------------------------------------------------------- 2
'''<section class="step" id="b2"><h2>Dữ liệu và cách chia</h2>
<p><b>MNIST</b> là dữ liệu chính: 60 000 ảnh huấn luyện và 10 000 ảnh test, ảnh xám 28×28. Nhóm tách cố định 5 000 ảnh từ tập huấn luyện làm tập kiểm định (validation), còn 55 000 ảnh để huấn luyện. Phép chia dùng một <code>SPLIT_SEED</code> riêng, không phụ thuộc seed của lượt chạy, nên mọi mô hình ở mọi seed thấy đúng cùng ba tập.</p>
<p>Hai bộ phụ: <b>Fashion-MNIST</b> (E5, cùng kích thước, khó hơn vì có vân vải) và <b>CelebA</b> cắt về 64×64 (E6, ảnh màu khuôn mặt). Ảnh CelebA không được đưa lên repo vì giấy phép chỉ cho nghiên cứu, không cho phát hành lại.</p>
<p><b>Làm ra sao:</b> <code>src/data.py</code> đọc file IDX gốc, đưa toàn bộ MNIST lên GPU một lần (bộ nhỏ, khoảng 200 MB dạng float), rồi lấy batch bằng hoán vị có seed thay cho DataLoader. Ảnh cho AE, VAE giữ trong $[0,1]$ (để dùng BCE); cho GAN đổi thành $x\\cdot 2-1 \\in [-1,1]$ để khớp đầu ra tanh của generator.</p>
''' + '<div class="two">' + fig("io_that", "Ảnh MNIST thật (tập test)", 534) + fig("io_gan", "Ảnh do DCGAN sinh (epoch 30, seed 0)", 534) + '</div></section>'

# ---------------------------------------------------------------- 3
'''<section class="step" id="b3"><h2>Một decoder chung cho ba họ</h2>
<p>Đây là quyết định thiết kế quan trọng nhất. Nếu AE, VAE và GAN dùng ba mạng khác nhau thì khác biệt về ảnh có thể đến từ dung lượng mạng chứ không phải hàm mục tiêu. Vì vậy nhóm viết <b>một lớp <code>Decoder</code></b> và dùng nó cho cả ba: decoder của AE, decoder của VAE, và generator của DCGAN (thêm tanh ở cuối).</p>
''' + fig("H1", "Ba họ dùng chung một decoder; khác nhau ở cách huấn luyện") + '''
<p><b>Encoder</b> (AE, VAE): hai lớp Conv 4×4 stride 2 padding 1 đưa ảnh $1\\times28\\times28 \\to 32\\times14\\times14 \\to 64\\times7\\times7$, làm phẳng thành 3 136 số rồi qua Linear ra $\\mu$ (VAE có thêm một Linear ra $\\log\\sigma^2$). Kích thước tính bằng $(N+2P-F)/S+1 = (28+2-4)/2+1 = 14$, rồi 7.</p>
<p><b>Decoder</b>: Linear $z \\to 6\\,272 = 128\\times7\\times7$, rồi hai lớp ConvTranspose 4×4 stride 2: $7 \\to 14 \\to 28$ (công thức $(N-1)S-2P+F = 6\\cdot2-2+4=14$). Có BatchNorm và ReLU giữa các lớp; đầu ra là logit, AE/VAE áp sigmoid, GAN áp tanh.</p>
''' + fig("H2", "Encoder và decoder từng lớp (z = 32), số tham số đếm bằng cách chạy thử mô hình") + '''
<p><b>Discriminator</b> của GAN: Conv 4×4 stride 2 ra 64 kênh (LeakyReLU 0,2), Conv ra 128 kênh có BatchNorm, rồi Linear ra một logit. Không có sigmoid ở cuối vì dùng <code>BCEWithLogits</code> cho ổn định số học. Trọng số khởi tạo theo bài DCGAN: $\\mathcal N(0, 0{,}02)$.</p>
''' + fig("H3", "Generator (chính là decoder) và discriminator của DCGAN") + '''
<p><b>CVAE và CGAN</b> (E8) thêm nhãn bằng one-hot theo hai cách: phía nhận ảnh (encoder của CVAE, discriminator của CGAN) ghép thêm 10 kênh hằng, kênh của nhãn đúng bằng 1 ở mọi pixel; phía nhận $z$ (decoder, generator) ghép one-hot 10 chiều vào $z$ thành 42 chiều.</p>
''' + fig("H4", "CVAE và CGAN: nhãn đưa vào cả hai phía") + fig("H6", "Sơ đồ lớp của mã nguồn: Generator dùng lại Decoder, CVAE kế thừa VAE") + '</section>'

# ---------------------------------------------------------------- 4
'''<section class="step" id="b4"><h2>Hàm mất mát trong mã</h2>
<p><b>AE</b> chỉ học tái tạo: $L_{AE} = \\mathrm{BCE}(\\hat x, x)$, cộng trên 784 pixel, trung bình theo batch. Không có ràng buộc gì lên $z$, nên không gian ẩn có thể lổn nhổn và lấy mẫu ngẫu nhiên từ đó cho ảnh xấu.</p>
<p><b>VAE</b> thêm số hạng KL kéo phân phối mã về chuẩn: $$L_{VAE} = \\mathrm{BCE}(\\hat x, x) + \\mathrm{KL}\\big(\\mathcal N(\\mu,\\sigma^2)\\,\\|\\,\\mathcal N(0,I)\\big) = -\\mathrm{ELBO},$$ với $\\mathrm{KL} = -\\tfrac12\\sum_j (1+\\log\\sigma_j^2-\\mu_j^2-\\sigma_j^2)$. Để gradient đi qua phép lấy mẫu, mã dùng reparameterization: $z=\\mu+\\sigma\\odot\\varepsilon$, $\\varepsilon\\sim\\mathcal N(0,I)$.</p>
<p><b>DCGAN</b> chơi trò minimax. Discriminator tối thiểu $-[\\log D(x) + \\log(1-D(G(z)))]$; generator dùng dạng <i>không bão hòa</i> $-\\log D(G(z))$ thay cho $\\log(1-D(G(z)))$, vì lúc đầu D thắng dễ và dạng gốc gần như không có gradient. Ở cân bằng lý tưởng $D=1/2$ nên loss D tiến về $2\\log2\\approx1{,}386$ và loss G về $\\log2\\approx0{,}693$.</p>
''' + fig("loss_thuc_te", "Loss thật theo epoch (trung bình 3 seed, dải mờ là min đến max): AE, VAE tách BCE và KL, DCGAN tách loss D và G; nét chấm là 2 log 2 và log 2") + '''
<p class="muted">Đọc hình: KL của VAE ổn định quanh 26 nat/ảnh, đó là "giá" phải trả để mã giống phân phối chuẩn. Loss D của DCGAN dừng ở khoảng 0,83, thấp hơn 2 log 2, nghĩa là D vẫn thắng thế nhẹ: GAN không hội tụ tới cân bằng lý thuyết, đó là chuyện bình thường.</p></section>'''

# ---------------------------------------------------------------- 5
'''<section class="step" id="b5"><h2>Huấn luyện và tối ưu</h2>
<p>Cùng ngân sách cho mọi mô hình: <b>30 epoch, batch 128, ba seed (0, 1, 2)</b>, tối ưu Adam.</p>
<table class="t"><tr><th>Mô hình</th><th>Learning rate</th><th>β₁</th><th>Lý do</th></tr>
<tr><td>AE, VAE</td><td>$10^{-3}$</td><td>0,9</td><td>Mặc định của Adam, hội tụ nhanh với bài toán tái tạo</td></tr>
<tr><td>DCGAN (G và D)</td><td>$2\\cdot10^{-4}$</td><td>0,5</td><td>Theo bài DCGAN: lr lớn và β₁ = 0,9 làm trò chơi dao động</td></tr>
<tr><td>Biến thể E4 <code>lr_d_1e-3</code></td><td>D: $10^{-3}$</td><td>0,5</td><td>Thử cho D học nhanh gấp 5 lần G</td></tr></table>
''' + fig("lr_thuc_te", "Tác động của lr của D (E4): D học nhanh thì loss D thấp hơn, loss G cao hơn, nhưng FID chỉ chênh 0,9, cỡ một độ lệch chuẩn") + '''
<p><b>Làm ra sao:</b> <code>src/ae_vae/train.py</code> (hàm <code>train_ae_vae</code>) và <code>src/gan/train.py</code> (<code>train_dcgan</code>). Mỗi bước GAN: cập nhật D với ảnh thật (nhãn 1, hoặc 0,9 ở biến thể làm mượt nhãn) và ảnh giả <code>fake.detach()</code> (nhãn 0); rồi cập nhật G sao cho D gán ảnh giả là thật. Lượt nào loss không hữu hạn thì dừng và vẫn ghi vào nhật ký với trạng thái lỗi.</p></section>'''

# ---------------------------------------------------------------- 6
'''<section class="step" id="b6"><h2>Đo chất lượng ảnh sinh</h2>
<p>Mỗi mô hình sinh <b>10 000 ảnh</b> với cùng seed 777, so với 10 000 ảnh test thật.</p>
<ul><li><b>FID</b>: lấy đặc trưng 2 048 chiều của Inception-v3 (bản torchvision, huấn luyện trên ImageNet), khớp một Gaussian cho ảnh thật và một cho ảnh sinh, rồi tính khoảng cách Fréchet $\\|\\mu_r-\\mu_g\\|^2 + \\mathrm{Tr}\\big(\\Sigma_r+\\Sigma_g-2(\\Sigma_r\\Sigma_g)^{1/2}\\big)$. Thấp là tốt. Vì không dùng bản TensorFlow gốc nên số chỉ so sánh trong bài, không so với bài báo khác.</li>
<li><b>FD-MNIST</b>: cùng công thức nhưng đặc trưng lấy từ bộ phân loại CNN nhóm tự huấn luyện trên MNIST (128 chiều, độ chính xác test 0,9888). Đặc trưng này "hiểu" chữ số hơn Inception.</li>
<li><b>Phân bố nhãn</b>: bộ phân loại gán nhãn cho ảnh sinh; nếu thiếu lớp hay lệch nặng là dấu hiệu mode collapse. Entropy tối đa là $\\log_2 10\\approx3{,}32$ bit.</li>
<li><b>cond_acc</b> (E8): tỉ lệ ảnh sinh theo nhãn $y$ được bộ phân loại gán đúng $y$.</li>
<li><b>AUROC</b> (E7): dùng sai số tái tạo của AE làm điểm bất thường, đo khả năng tách chữ số bị loại khỏi tập huấn luyện.</li></ul>
''' + fig("H5", "Đo FID và FD-MNIST: cùng công thức Fréchet, khác bộ trích đặc trưng") + '</section>'

# ---------------------------------------------------------------- 7
'''<section class="step" id="b7"><h2>Bộ chạy, nhật ký và tái lập</h2>
<p>Nhóm không chạy notebook rời rạc mà viết một bộ chạy duy nhất <code>python -m src.runner</code> đọc kế hoạch <code>ke_hoach_lan_chay.csv</code> (163 dòng: 59 lượt chính và 104 lượt khảo sát E9). Mỗi lượt:</p>
<ol><li>đặt seed cho random, numpy, torch và bật chế độ tất định của PyTorch (<code>set_seed</code>);</li>
<li>huấn luyện, lưu <code>history.json</code> (loss từng epoch) và lưới ảnh mẫu theo epoch;</li>
<li>ghi đúng <b>một dòng</b> vào <code>nhat_ky_thi_nghiem.csv</code> bằng <code>log_run</code>: 26 cột gồm cấu hình, seed, commit git, thiết bị, phiên bản PyTorch, thời gian, các số đo. Lượt lỗi cũng được ghi.</li></ol>
<p>Chạy trên GPU Tesla T4 của Kaggle (tool <code>make_kaggle_kernel.py</code> đóng gói repo thành kernel). Nhật ký của các kernel được gộp bằng <code>tools/merge_logs.py</code>: chỉ thêm dòng mới, nếu cùng <code>run_id</code> mà số khác thì từ chối. Bảng trong báo cáo và slide sinh tự động bằng <code>tools/make_tables.py</code>, không gõ số tay.</p>
''' + fig("H7", "Luồng chạy: kế hoạch, huấn luyện trên Kaggle, đo, gộp nhật ký, sinh bảng cho báo cáo") + '''
<p><b>Kiểm tra tái lập:</b> 7 lượt được chạy lại trên một tài khoản Kaggle khác và cho đúng cùng số. Tổng cộng 132 dòng nhật ký, 59/59 lượt chính hoàn thành, 0 lượt hỏng, khoảng 3,9 giờ GPU.</p>
''' + fig("thoi_gian", "Thời gian mỗi lượt huấn luyện: AE, VAE khoảng 100 giây, DCGAN khoảng 220 giây, DCGAN trên CelebA 520 đến 580 giây", 600) + '</section>'

# ---------------------------------------------------------------- 8
'''<section class="step" id="b8"><h2>Chín thí nghiệm E1 đến E9</h2>
<table class="t"><tr><th>Mã</th><th>Câu hỏi</th><th>Cách làm</th><th>Số lượt</th></tr>
<tr><td>E1</td><td>Chiều ẩn ảnh hưởng tái tạo thế nào?</td><td>AE và VAE với $z\\in\\{2,8,32,128\\}$, 3 seed; đo MSE/pixel, BCE, KL, số chiều hoạt động</td><td>24</td></tr>
<tr><td>E2</td><td>Không gian ẩn có mượt không?</td><td>Bản đồ ẩn 2D ($z=2$); nội suy tuyến tính giữa 8 cặp ảnh test ($z=32$), 10 bước, đo độ tin cậy của bộ phân loại dọc đường</td><td>đo trên E1</td></tr>
<tr><td>E3</td><td>Ba họ xếp hạng ra sao?</td><td>FID, FD-MNIST, phân bố nhãn của AE, VAE, DCGAN ở $z=32$</td><td>đo trên E1, E4</td></tr>
<tr><td>E4</td><td>Thành phần nào của DCGAN quan trọng?</td><td>4 biến thể: baseline, bỏ BatchNorm, lr của D $10^{-3}$, nhãn thật 0,9; 3 seed</td><td>12</td></tr>
<tr><td>E5</td><td>Kết luận có giữ trên dữ liệu khó hơn?</td><td>Lặp E3 trên Fashion-MNIST</td><td>9</td></tr>
<tr><td>E6</td><td>Ảnh màu thì sao?</td><td>VAE và DCGAN trên CelebA 64×64, 1 seed, 20 epoch</td><td>2</td></tr>
<tr><td>E7</td><td>AE phát hiện bất thường được không?</td><td>Loại một chữ số khỏi tập huấn luyện, dùng sai số tái tạo làm điểm; AUROC cho từng chữ số</td><td>10</td></tr>
<tr><td>E8</td><td>Sinh theo nhãn</td><td>CVAE và CGAN, đo FID, cond_acc</td><td>2</td></tr>
<tr><td>E9</td><td>Đổi siêu tham số thì sao?</td><td>Kế hoạch 104 lượt (lr, batch, β, optimizer, TTUR...) chia cho 4 người</td><td><b>0/104, chưa chạy</b></td></tr></table>
<p class="muted">E9 mới có mã và kế hoạch; slide phụ lục ghi "đang chạy" nhưng nhật ký chưa có dòng nào. Mọi kết luận của đồ án chỉ dựa trên 59 lượt chính.</p></section>'''

# ---------------------------------------------------------------- 9
'''<section class="step" id="b9"><h2>Kết quả và cách đọc</h2>
<h3>E1: chiều ẩn</h3>
''' + fig("E1_tai_tao_theo_z", "MSE tái tạo theo z (thang log): VAE dừng giảm từ z = 32", 700) + '''
<p>Ở $z=2$ hai mô hình bằng nhau (0,0405). Từ $z=32$ AE tốt hơn hẳn: 0,00317 so với 0,00618; ở $z=128$ AE còn 0,000928 nhưng VAE gần như không đổi (0,00609). Lý do: số hạng KL khoảng 26 nat mỗi ảnh giới hạn lượng thông tin mã giữ được, VAE chỉ dùng khoảng <b>31 trên 128 chiều</b> (chiều "hoạt động" là chiều có $\\mathrm{Var}_x[\\mu_j] > 0{,}01$), các chiều còn lại bị KL ép về đúng tiên nghiệm (posterior collapse từng phần).</p>
<h3>E2: nội suy</h3>
''' + '<div class="two">' + fig("interp", "Nội suy 10 bước giữa hai chữ số, AE và VAE") + fig("latent_vae", "Bản đồ ẩn 2 chiều của 5 000 ảnh test, tô theo chữ số") + '</div>' + '''
<p>Độ tin cậy trung bình dọc đường: AE 0,948, VAE 0,953, chênh lệch nằm trong độ lệch giữa các seed. <b>Điểm thấp nhất giữa đường</b> (<code>min_conf</code>) lại tệ hơn ở VAE: 0,631 so với 0,724. Cách tính: với mỗi cặp ảnh lấy độ tin cậy nhỏ nhất ở các bước bên trong đường, rồi trung bình trên 8 cặp và 3 seed. Đồ thị độ tin cậy theo bước thì vẽ trung bình tại từng bước, nên điểm trũng trên đồ thị (khoảng 0,83 đến 0,85) cao hơn <code>min_conf</code>: mỗi cặp trũng ở một bước khác nhau. Kết luận của nhóm: không đủ bằng chứng nói VAE nội suy mượt hơn AE.</p>
<h3>E3: xếp hạng ba họ</h3>
''' + fig("E3_fid", "FID ở z = 32 (3 seed): GAN 12,2 < VAE 38,2 < AE 69,6", 600) + '''
<p>Thứ tự rõ và ổn định qua seed. AE sinh ảnh bằng cách lấy mẫu từ Gaussian khớp lên mã huấn luyện, phủ cả vùng decoder chưa thấy nên ảnh méo; VAE ép mã về chuẩn nên lấy mẫu an toàn hơn nhưng ảnh mờ do BCE trung bình hóa; GAN bị discriminator phạt trực tiếp khi ảnh không giống thật nên ảnh nét nhất. Cả ba sinh đủ 10 lớp, không thấy mode collapse.</p>
<h3>E4: biến thể DCGAN</h3>
''' + fig("E4_fid_bien_the", "FID của bốn biến thể DCGAN", 700) + '''
<p>Chỉ bỏ BatchNorm là làm FID tăng rõ: 12,2 lên 25,7 (tăng 111%, gấp 2,1 lần). Tăng lr của D (13,1) và làm mượt nhãn (12,5) chỉ chênh cỡ một độ lệch chuẩn, không đủ để kết luận. Không lượt nào hỏng.</p>
<h3>E5 đến E8</h3>
<ul><li><b>Fashion-MNIST</b>: FID vẫn GAN 22,6 &lt; VAE 70,7 &lt; AE 86,6. Nhưng FD-phân loại lại xếp AE (72,0) tốt hơn VAE (124): hai thước đo có thể xếp ngược nhau, nên nhóm báo cáo cả hai.</li>
<li><b>CelebA</b> (1 seed): DCGAN 92,5, VAE 119. VAE cho mặt cân đối nhưng mờ, DCGAN rõ tóc, mắt hơn nhưng nhiều mặt lệch.</li>
<li><b>Bất thường</b>: AUROC trung bình 0,704, dao động mạnh giữa các chữ số; chữ số 1 chỉ 0,109 (dưới 0,5): chữ số ít nét nên AE tái tạo nó còn tốt hơn chữ số bình thường. Đây là hiện tượng đã biết (Nalisnick 2019).</li>
<li><b>Sinh theo nhãn</b>: CGAN FID 6,47, cond_acc 0,992; CVAE FID 29,4, cond_acc 0,967.</li></ul>
''' + fig("E7_auroc", "AUROC phát hiện bất thường theo chữ số bị loại", 700) + '''
<h3>Hạn chế</h3>
<p>Mới ba seed mỗi cấu hình, nên chênh lệch cỡ một độ lệch chuẩn không đủ kết luận. FID dùng Inception của torchvision, chỉ so sánh trong bài. Ngân sách 30 epoch cố định, siêu tham số không chọn lại cho từng mô hình (E9 chưa chạy). Phân bố nhãn và cond_acc phụ thuộc sai số của bộ phân loại.</p></section>'''

# ---------------------------------------------------------------- 10
'''<section class="step" id="b10"><h2>Làm việc nhóm, kiểm tra chéo và trình bày</h2>
<ul><li><b>Phân công theo phần mã</b>: mỗi người chịu một thư mục (Long: <code>src/ae_vae/</code>, Tân: <code>src/gan/</code>, Tươi: <code>src/eval/</code>, Nghĩa: <code>runner.py</code>, <code>data.py</code>, <code>tools/</code>) và đọc kỹ để giải thích được khi bị hỏi.</li>
<li><b>Review chéo vòng tròn</b>: Tân xem bài Long, Long xem bài Tươi, Tươi xem bài Nghĩa, Nghĩa xem bài Tân.</li>
<li><b>Kiểm thử</b>: 60 test pytest chạy trên CPU với dữ liệu giả (kích thước tensor, KL không âm, reparameterization, FID của hai tập giống nhau bằng 0, nhật ký, bộ chạy).</li>
<li><b>Trình bày</b>: mỗi người nói một khối slide liền (Nghĩa 1 đến 8, Tân 9 đến 18, Long 19 đến 26, Tươi 27 đến 33, Nghĩa 34 đến 39); slide nào người nói không trực tiếp làm thì người làm đã đọc lại lời nói và sẽ trả lời câu hỏi.</li>
<li><b>Công cụ AI</b>: Claude Code hỗ trợ viết mã và tài liệu, đã khai trong README và báo cáo; mọi số liệu đều từ lượt chạy thật trên GPU.</li></ul>
<div class="row"><a class="btn" href="slides.html">Xem giải thích từng slide bảo vệ ▶</a><a class="btn alt" href="../quiz/index.html#P01">Câu hỏi về đồ án</a></div></section></div>''')
