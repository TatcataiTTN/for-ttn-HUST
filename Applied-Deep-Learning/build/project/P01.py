# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 44: chú thích ghi "Kế hoạch E9, đang chạy", nhưng nhật ký có 0 dòng E9 (0/104 lượt); E9 mới có mã và kế hoạch.
from lec_lib import S, Q

LECTURE = dict(
    id="P01", title="Đồ án nhóm: AE, VAE và DCGAN trên MNIST", en_title="Group project: AE, VAE and DCGAN",
    note="Bao_cao_DeTai9.pdf", note_pages="Báo cáo đồ án",
    intro="""Đây là bộ slide bảo vệ bài tập lớn Đề tài 9 của nhóm bốn người (Trần Hoàng Long, Đào Duy Tân, Nguyễn Thu Tươi, Trương Tuấn Nghĩa): so sánh autoencoder (AE), VAE và DCGAN trên MNIST khi giữ chung một decoder, chung dữ liệu và chung ngân sách huấn luyện. Slide 1 đến 8: câu hỏi, phân công và năm mục tiêu đo được M1 đến M5; slide 9 đến 22: lý thuyết, hàm mất mát, cách đo FID, kiến trúc từng lớp, luồng chạy trên Kaggle và nhật ký; slide 23 đến 33: kết quả E1 đến E8 và phân tích; slide 34 đến 36: kết luận; từ slide 40 là phụ lục. Mỗi slide quan trọng có thêm đoạn **Làm ra sao** (module nào trong `src/`, số tính từ đâu) và **Nếu thầy hỏi**. Mọi số lấy từ slide, kịch bản hoặc tính lại từ `nhat_ky_thi_nghiem.csv` (132 dòng). Điểm cần nói thật: khảo sát siêu tham số E9 (slide 44) mới có mã và kế hoạch 104 lượt, chưa chạy lượt nào; mã viết với sự hỗ trợ của trợ lý AI Claude Code, đã khai trong README.""",
)

SLIDES = [
    S(1, "Bìa: Mô hình sinh ảnh AE, VAE và DCGAN",
      """Bìa bộ slide bảo vệ Đề tài 9 môn IT4653: so sánh ba họ mô hình sinh ảnh trên MNIST, kiểm lại trên Fashion-MNIST và CelebA. Bộ slide có 44 trang, phần nói chính khoảng 20 phút, chia cho bốn người nói thành năm khối liền.""", v=1),

    S(2, "Mục lục: bốn chương và phụ lục",
      """Mục lục đi đúng bốn chương của báo cáo: giới thiệu (slide 4 đến 8), lý thuyết và phương pháp (9 đến 22), thí nghiệm (23 đến 33), kết luận (34 đến 36). Phụ lục từ slide 40 chỉ mở khi được hỏi: ảnh bổ sung và kế hoạch khảo sát siêu tham số.""", v=1),

    S(3, "Tổng quan: ba câu hỏi và câu trả lời",
      """Đây là cả bài trong một slide. Ý chính nằm ở dòng tiêu đề phụ: ba họ dùng **cùng một decoder** và cùng ngân sách, nên khác biệt về ảnh chỉ còn đến từ hàm mục tiêu.

- Câu 1 (E1, E2): AE tái tạo tốt hơn VAE rõ từ chiều ẩn $z=32$; VAE ngừng cải thiện vì chỉ dùng khoảng 31 trên 128 chiều (chính xác là 30,7, trung bình 3 seed, slide 25); nội suy của VAE không mượt hơn AE.
- Câu 2 (E3, E5): FID xếp GAN 12,2 < VAE 38,2 < AE 69,6, thứ tự giữ nguyên trên Fashion-MNIST.
- Câu 3 (E4): trong bốn biến thể DCGAN, chỉ bỏ BatchNorm làm FID tăng rõ, gấp 2,1 lần.

**Làm ra sao:** số 59 là số lượt huấn luyện trong kế hoạch `ke_hoach_lan_chay.csv` (24 lượt E1, 12 E4, 10 E7, 9 E5, 2 E6, 2 E8), mỗi cấu hình MNIST chạy seed 0, 1, 2. "4 trên 5 mục tiêu đạt" do hàm trong mã sinh báo cáo tính từ nhật ký, không gõ tay (slide 35).

**Nếu thầy hỏi** "kết luận quan trọng nhất là gì": GAN cho ảnh tốt nhất theo FID dù dùng đúng decoder của AE, VAE; vậy lợi thế nằm ở hàm mục tiêu đối kháng, không ở dung lượng mạng.""",
      v=3, why="Slide tóm tắt mọi con số chính; thuộc slide này là trả lời được phần lớn câu hỏi tổng quát của hội đồng."),

    S(4, "Mở chương 1: Giới thiệu và mục tiêu đo được",
      """Slide mở chương 1 gồm ba mục: bối cảnh, phân công, mục tiêu đo được. Người trình bày phần này là Trương Tuấn Nghĩa.""", v=1),

    S(5, "1.1 Bối cảnh và động lực",
      """Slide trả lời câu "vì sao năm 2026 còn học mô hình từ 2014": ý tưởng gốc vẫn sống trong mô hình mới. ELBO của VAE là gốc của hàm mục tiêu diffusion biến phân; decoder biến nhiễu thành ảnh giống ý của rectified flow; FID vẫn là thước đo chuẩn dù có hạn chế.

Ô xanh lá là phần quan trọng nhất về phương pháp: những gì **giữ cố định** để so sánh công bằng. Một decoder chung; MNIST chia cố định 55 000 / 5 000 / 10 000 (hoán vị với `SPLIT_SEED = 12345` trong `src/data.py`, không phụ thuộc seed của lượt chạy); 30 epoch, batch 128; ba seed; khi đo thì mọi mô hình sinh đúng 10 000 ảnh với cùng nhiễu.""", v=2),

    S(6, "1.1 Lộ trình phát triển của AE, VAE, GAN",
      """Hình xếp ba họ thành các làn theo năm. Chấm đỏ có dấu tích là mốc nhóm đã cài hoặc dùng: deep AE (Hinton 2006), VAE và CVAE (2014), GAN và CGAN (2014), DCGAN (2016), nhãn thật 0,9 (label smoothing, dùng trong E4) và FID (2017). Các chấm xanh như β-VAE, VQ-VAE, WGAN, StyleGAN là hướng phát triển, nhóm chưa làm.

Nét đứt chỉ ý tưởng kế thừa: AE sang VAE giữ cặp encoder, decoder; VAE sang diffusion qua ELBO; VQ-VAE sang latent diffusion qua ý nén ảnh vào không gian ẩn. Trục năm giãn ở đoạn 2013 đến 2018 cho đỡ chật.""", v=2),

    S(7, "1.2 Đóng góp và phân công",
      """Bảng có hai cột cần phân biệt: **Làm** (ai viết phần nào) và **Trình bày** (ai nói khối slide nào). Trần Hoàng Long làm AE, VAE, E1, E2 (`src/ae_vae/`); Đào Duy Tân làm DCGAN và E4 (`src/gan/`); Nguyễn Thu Tươi làm phần đo chất lượng và E6 đến E8 (`src/eval/`); Trương Tuấn Nghĩa làm bộ chạy, nhật ký, E5 và biên tập (`src/runner.py`, `src/run_log.py`, `tools/`).

Vì mỗi người nói một khối liền, có slide người nói không phải người làm; cột cuối ghi người làm đã kiểm tra lời nói và sẽ trả lời nếu thầy hỏi phần đó. Dòng chân trang khai rõ: Claude Code (trợ lý AI) hỗ trợ viết mã, đã ghi trong README và báo cáo; mỗi người vẫn phải giải thích được phần mã của mình.""", v=2),

    S(8, "1.3 Mục tiêu đo được M1 đến M5",
      """Năm mục tiêu được viết **trước khi chạy**, mỗi mục là một phép so sánh có thể đúng hoặc sai, để kết quả không bị diễn giải sau cho vừa ý.

- M1: `recon_mse` trung bình của AE nhỏ hơn VAE ở cả bốn giá trị $z \\in \\{2, 8, 32, 128\\}$.
- M2: sai số giảm khi $z$ đi 2, 8, 32, ở cả AE và VAE.
- M3: độ tin cậy trung bình dọc đường nội suy của VAE không thấp hơn AE.
- M4: FID ở $z=32$ xếp GAN < VAE < AE.
- M5: bỏ BatchNorm làm FID trung bình tăng ít nhất 20%, tức $\\text{FID}_{nobn} \\ge 1{,}2\\,\\text{FID}_{base}$.

**Làm ra sao:** hàm đánh giá mục tiêu trong `tai_lieu_nop/nguon/bao_cao/gen_assets.py` đọc nhật ký, lấy trung bình 3 seed rồi trả về đúng hoặc sai cho từng mục; ô "đạt" trong báo cáo do hàm này điền.

**Nếu thầy hỏi** "ngưỡng 20% ở đâu ra": chú thích nói thật là M1 đến M4 lấy từ giả thuyết của kế hoạch ngày 22/11/2026, còn ngưỡng 20% của M5 đặt sau một lượt chạy thử, nên M5 không hoàn toàn "đặt trước".""",
      v=3, why="M1 đến M5 là khung để chấm kết luận ở slide 35; hội đồng hay hỏi mục tiêu đặt thế nào và chấm ra sao."),

    S(9, "Mở chương 2: Cơ sở lý thuyết, dữ liệu và phương pháp",
      """Slide mở chương 2: lý thuyết (2.1), dữ liệu (2.2), phương pháp (2.3). Đào Duy Tân nói từ lý thuyết đến tối ưu, Trần Hoàng Long nói tiếp phần mã nguồn và nhật ký.""", v=1),

    S(10, "2.1 Autoencoder và VAE",
      """Autoencoder (bộ tự mã hóa) nén ảnh $x$ thành mã $z=f_\\phi(x)$ rồi dựng lại $\\hat x = g_\\theta(z)$, chỉ cực tiểu sai số tái tạo BCE. Vì không có phân phối nào áp lên $z$, AE không tự sinh ảnh được: nhóm phải khớp một Gaussian lên mã của tập huấn luyện rồi lấy mẫu từ đó.

VAE coi encoder là phân phối $q_\\phi(z|x)=\\mathcal N(\\mu,\\sigma^2)$ và cộng thêm số hạng KL tới prior $\\mathcal N(0,I)$. Tổng BCE + KL bằng $-\\text{ELBO}$, mà $\\log p(x) = \\text{ELBO} + KL(q(z|x)\\,\\|\\,p(z|x)) \\ge \\text{ELBO}$. Phép đổi biến (reparameterization) $z=\\mu+\\sigma\\odot\\varepsilon$ đưa tính ngẫu nhiên vào $\\varepsilon$ nên gradient đi được về $\\mu,\\sigma$.

**Làm ra sao:** `src/ae_vae/train.py`: `bce_loss` là `binary_cross_entropy_with_logits` cộng trên 784 pixel, chia cho batch; `kl_divergence` dùng dạng đóng $-\\tfrac12\\sum_j(1+\\log\\sigma_j^2-\\mu_j^2-\\sigma_j^2)$. `VAE.reparameterize` trong `models.py` viết đúng `mu + exp(0.5*logvar)*eps`. Sinh ảnh từ AE: `fit_gaussian` trong `src/sampling.py` lấy trung bình và hiệp phương sai (cộng $10^{-6}I$) của mã tập train, `sample_gaussian` lấy mẫu qua phân rã Cholesky.

**Nếu thầy hỏi** "ảnh MNIST là xám liên tục, BCE có đúng là log-likelihood không": nói thật là BCE với nhãn liên tục chỉ là hàm tái tạo hợp lý, không phải likelihood Bernoulli đúng nghĩa; nhóm ghi điều này trong docstring và báo cáo.""",
      v=3, why="ELBO, KL dạng đóng và reparameterization là kiến thức thi của chương mô hình sinh, và là cơ sở giải thích kết quả E1."),

    S(11, "2.1 GAN và DCGAN",
      """GAN là trò chơi hai người: bộ phân biệt (discriminator) D cố gắng tách ảnh thật khỏi ảnh giả, bộ sinh (generator) G cố gắng đánh lừa D. Với G cố định, D tối ưu là $D^*(x)=p_{data}/(p_{data}+p_g)$; thay vào, mục tiêu đạt cực tiểu khi $p_g=p_{data}$.

Dòng ba là chi tiết thực hành: lúc đầu D thắng dễ, $D(G(z))\\approx 0$, nên $\\log(1-D(G(z)))$ gần như phẳng và G không học được. Đổi sang cực tiểu $-\\log D(G(z))$ (loss không bão hòa) cho gradient lớn đúng lúc G còn kém. DCGAN thêm BatchNorm, LeakyReLU 0,2 ở D, Adam với lr $2\\cdot10^{-4}$ và $\\beta_1=0{,}5$.

**Làm ra sao:** `src/gan/train.py`: mỗi batch một bước D với `BCE(D(x), nhãn thật) + BCE(D(G(z).detach()), 0)`, rồi một bước G với `BCE(D(G(z)), 1)`, đúng loss không bão hòa. Mỗi bước ghi `loss_d`, `loss_g` vào `losses.csv`; nếu loss thành NaN hoặc vô cùng thì lượt được ghi `diverged` chứ không bị xóa.

**Nếu thầy hỏi** "vì sao dùng BCE-with-logits": D trả về logit chưa qua sigmoid, hàm gộp sigmoid với log trong một phép tính nên ổn định số học hơn.""",
      v=3, why="Minimax, D tối ưu và loss không bão hòa là câu hỏi lý thuyết GAN kinh điển; E4 kiểm trực tiếp vai trò của BatchNorm nêu ở đây."),

    S(12, "2.1 Hàm mất mát của ba họ",
      """Bảng gom bốn hàm mất mát; ba đồ thị bên dưới là loss **thật** của nhóm trên tập huấn luyện, $z=32$, trung bình 3 seed.

- Đồ thị trái (AE): BCE giảm nhanh ở vài epoch đầu, từ khoảng 101 xuống 54 nat mỗi ảnh ở epoch 30.
- Đồ thị giữa (VAE): BCE dừng quanh 72 nat, cao hơn AE; KL (đường cam) đứng quanh 26 nat. Phần chênh này là "giá" của số hạng KL.
- Đồ thị phải (DCGAN): loss D quanh 0,83 và loss G quanh 1,66 ở epoch 30, đi ngang chứ không về mức cân bằng lý thuyết. Hai nét chấm là $2\\log 2\\approx 1{,}386$ (loss D khi $D=1/2$ khắp nơi) và $\\log 2\\approx 0{,}693$ (loss G).

**Làm ra sao:** số lấy từ `results/<run_id>/history.json` (khóa `train_bce`, `train_kl`, `loss_d`, `loss_g` theo epoch) của các lượt `E1-AE-z32-s*`, `E1-VAE-z32-s*`, `E4-DCGAN-z32-baseline-s*`; dải mờ là khoảng giữa seed thấp nhất và cao nhất.

**Nếu thầy hỏi** "loss GAN không giảm thì GAN có học không": loss GAN không phải thước đo chất lượng vì đối thủ cũng đang học; nhóm dùng FID và lưới ảnh theo epoch để theo dõi, không dùng loss.""",
      v=3, why="Phân biệt loss tái tạo (giảm đều) với loss đối kháng (đi ngang) là ý hay bị hỏi; các con số 54, 72, 26 nat còn dùng lại ở E1."),

    S(13, "2.1 Chỉ số đánh giá: FID và FD-MNIST",
      """FID đo khoảng cách giữa hai phân phối ảnh, ảnh thật và ảnh sinh, trong không gian đặc trưng. Đưa mỗi tập ảnh qua một mạng cố định, khớp Gaussian (trung bình $\\mu$, hiệp phương sai $\\Sigma$), rồi tính
$$FD=\\|\\mu_r-\\mu_g\\|^2+\\mathrm{Tr}\\big(\\Sigma_r+\\Sigma_g-2(\\Sigma_r\\Sigma_g)^{1/2}\\big).$$
Hai cột phải của sơ đồ cho thấy FID và FD-MNIST **cùng công thức**, chỉ khác bộ trích đặc trưng: Inception-v3 cho 2 048 chiều, hoặc bộ phân loại MNIST của nhóm (cột trái, 421 642 tham số) cho 128 chiều.

**Làm ra sao:** `src/eval/fid.py`: ảnh xám nhân thành 3 kênh, phóng lên 299 × 299, chuẩn hóa theo ImageNet rồi lấy đặc trưng sau avgpool; `frechet_distance` tính căn ma trận bằng phân rã trị riêng của ma trận đối xứng $\\Sigma_1^{1/2}\\Sigma_2\\Sigma_1^{1/2}$ thay cho `scipy.linalg.sqrtm`. `src/eval/metrics.py`: `N_EVAL = 10000`, `EVAL_SEED = 777`; thống kê ảnh thật tính một lần trên 10 000 ảnh test rồi lưu cache (`real_stats_cached`). Bộ phân loại (`src/eval/classifier.py`) huấn luyện 5 epoch seed 0, độ chính xác test 0,9888, còn dùng để đếm nhãn ảnh sinh (mode collapse), đo `cond_acc` và độ tin cậy dọc đường nội suy.

**Nếu thầy hỏi** "sao không so FID với bài báo": nhóm dùng Inception của torchvision chứ không phải bản TensorFlow gốc, và FID lệch theo số mẫu, nên số chỉ so tương đối giữa các mô hình trong bài.""",
      v=3, why="FID là thước đo chính của mọi kết luận về chất lượng ảnh; công thức Fréchet và giới hạn của nó là câu hỏi gần như chắc chắn gặp."),

    S(14, "2.2 Dữ liệu: MNIST, Fashion-MNIST, CelebA",
      """Hai lưới ảnh bên trái là 8 ảnh đầu mỗi lớp trong tập test của MNIST và Fashion-MNIST. MNIST: 60 000 ảnh huấn luyện gốc được tách cố định thành 55 000 để học và 5 000 để kiểm định; 10 000 ảnh test chỉ dùng để báo cáo, không dùng chọn gì. Ảnh xám 28 × 28, giá trị [0, 1].

**Làm ra sao:** `src/data.py` đọc file IDX gốc, hoán vị bằng `SPLIT_SEED`, rồi chép toàn bộ dữ liệu lên GPU một lần (MNIST nhỏ nên không cần DataLoader); `iterate_batches` xáo bằng `torch.Generator` có seed và bỏ batch cuối thiếu để batch luôn đủ 128 cho BatchNorm. CelebA (E6) lấy 30 000 ảnh đầu, cắt giữa 140 × 140 rồi thu về 64 × 64; ảnh CelebA không đưa lên repo vì giấy phép.""", v=2),

    S(15, "2.3 Đầu vào và đầu ra của từng mô hình",
      """Slide nói rõ mỗi mô hình nhận gì, trả gì. Ảnh vào là $1\\times28\\times28$ trong [0, 1]; riêng GAN đổi sang [−1, 1] bằng `x*2-1` cho khớp tanh của G. Bộ sinh nhận nhiễu $z$ 32 chiều; mô hình có nhãn nhận thêm one-hot của chữ số. Sau 30 epoch mỗi mô hình sinh 10 000 ảnh; hàng ảnh bên phải là ảnh đầu của AE, VAE, GAN ở seed 0.

Cột số tham số kiểm được bằng tay. Encoder AE: Conv $1\\to32$ có $16\\cdot32+32=544$, Conv $32\\to64$ có $32\\cdot64\\cdot16+64=32\\,832$, Linear $3136\\to32$ có $100\\,384$, cộng 133 760. Decoder 339 521. AE $=133\\,760+339\\,521=473\\,281$. VAE thêm một Linear cho $\\log\\sigma^2$ (100 384) thành 573 665. DCGAN: G 339 521 (chính là decoder), D 138 817.

**Làm ra sao:** số tham số không gõ tay: `count_params` trong `src/ae_vae/models.py` đếm `p.numel()` và ghi vào `history.json`, `config_json` của nhật ký (`n_params_g`, `n_params_d`). Mỗi lượt để lại `model.pt`, `history.json`, lưới `samples_epochNN.png` ở epoch 1, 5, 10, 20, 30 và một dòng nhật ký.

**Nếu thầy hỏi** "VAE nhiều tham số hơn AE thì có công bằng không": phần chênh 100 384 nằm ở đầu ra $\\log\\sigma^2$ của encoder; decoder, tức phần sinh ảnh, giống hệt nhau.""",
      v=3, why="Đầu vào, đầu ra và số tham số là thứ hội đồng hay hỏi để kiểm nhóm có hiểu mã; các phép đếm này tự làm lại được."),

    S(16, "2.3 Kiến trúc AE, VAE: encoder và decoder",
      """Sơ đồ từng lớp vẽ bằng draw.io. Encoder: hai lớp Conv $4\\times4$, stride 2, padding 1 đưa $28\\to14\\to7$ theo công thức $(H+2p-k)/s+1=(28+2-4)/2+1=14$; làm phẳng $64\\cdot7\\cdot7=3136$ chiều; một Linear ra $\\mu$ (VAE thêm Linear ra $\\log\\sigma^2$). Decoder đi ngược: Linear $z\\to6272=128\\cdot7\\cdot7$, BatchNorm, ReLU, ConvTranspose $128\\to64$ lên 14, rồi $64\\to1$ lên 28 theo $(H-1)s-2p+k=(7-1)\\cdot2-2+4=14$. Đầu ra là logit: AE, VAE qua sigmoid, G qua tanh.

Phần lớn tham số của decoder nằm ở Linear đầu ($32\\cdot6272+6272=206\\,976$) và ConvTranspose đầu ($128\\cdot64\\cdot16+64=131\\,136$; ô trên hình ghi 131 264 vì gộp cả 128 tham số của BatchNorm). Hình cũng ghi rõ BatchNorm chỉ có ở decoder, encoder không có.

**Làm ra sao:** lớp `Encoder`, `Decoder` trong `src/ae_vae/models.py`, cấu hình `ARCHS["mnist"]`. Kích thước và số tham số ghi trên sơ đồ được sinh bằng cách chạy thử chính các lớp này, không gõ tay. `Decoder(use_bn=False)` thay BatchNorm bằng `Identity`, dùng cho biến thể `no_bn` của E4.

**Nếu thầy hỏi** "vì sao không dùng MaxPool": giống DCGAN, nhóm giảm kích thước bằng tích chập stride 2 để mạng tự học cách lấy mẫu xuống, và dùng tích chập chuyển vị để lấy mẫu lên.""",
      v=3, why="Kiến trúc dùng chung là điều kiện để so sánh công bằng ba họ; công thức kích thước Conv và ConvTranspose là dạng bài tính hay ra thi."),

    S(17, "2.3 Kiến trúc DCGAN: generator và discriminator",
      """G chính là decoder vừa xem cộng tanh, nên ba họ khác nhau ở hàm mục tiêu chứ không ở dung lượng. D đi ngược: Conv $4\\times4$ stride 2 từ 1 lên 64 kênh ($28\\to14$), LeakyReLU 0,2; Conv lên 128 kênh ($14\\to7$), BatchNorm, LeakyReLU; làm phẳng 6 272 chiều; Linear ra **một logit**, không có sigmoid. Tổng D: $1088+131\\,456+6273=138\\,817$ tham số (ô giữa gồm Conv 131 200 và BatchNorm 256), chưa bằng nửa G. Lớp đầu của D không có BatchNorm, đúng như khuyến nghị của DCGAN.

**Làm ra sao:** `src/gan/models.py`: `Generator` gói `Decoder` rồi `torch.tanh`; `Discriminator` dựng theo `ARCHS["mnist"]["disc"] = (64, 128)`. `init_weights` khởi tạo theo Radford 2016: Conv và Linear $\\mathcal N(0;0{,}02)$, BatchNorm trọng số $\\mathcal N(1;0{,}02)$, bias 0.

**Nếu thầy hỏi** "D nhỏ hơn G có làm GAN lệch không": không thấy lượt nào hỏng trong 12 lượt E4; khi tăng sức D bằng lr lớn hơn (slide 18) thì D thắng thế nhưng FID gần như không đổi.""",
      v=3, why="Kiến trúc D, G và cách khởi tạo DCGAN là phần Đào Duy Tân phải giải thích được từng lớp khi bảo vệ."),

    S(18, "2.3 Tối ưu: Adam, learning rate, β₁",
      """Cả ba họ dùng Adam, batch 128, 30 epoch, $\\beta_2=0{,}999$. AE, VAE dùng mặc định $10^{-3}$, $\\beta_1=0{,}9$ vì đây là bài toán cực tiểu một hàm cố định. GAN theo bài DCGAN: lr $2\\cdot10^{-4}$, $\\beta_1=0{,}5$, vì lr $10^{-3}$ quá lớn và $\\beta_1=0{,}9$ làm huấn luyện dao động (động lượng lớn phản ứng chậm khi đối thủ thay đổi).

Đồ thị là biến thể E4 tăng lr của D lên $10^{-3}$ (D học nhanh gấp 5 lần G), trung bình 3 seed: loss D cuối 0,632 thấp hơn baseline 0,833, loss G cuối 2,68 cao hơn 1,66 ở cả 30 epoch, tức D thắng thế; nhưng FID chỉ từ 12,2 lên 13,1. Tiêu đề phụ ghi "FID tăng", nhưng mức tăng này nằm trong độ lệch giữa các seed (±0,9), nên chỉ nên nói là "không tốt hơn".

**Làm ra sao:** `make_optimizer` trong `src/hparams.py` tạo Adam với `betas=(beta1, 0.999)`; biến thể `lr_d_1e-3` trong `VARIANTS` của `src/gan/train.py` chỉ đổi đúng một thứ là lr của D.""", v=2),

    S(19, "2.3 Kiến trúc CVAE và CGAN: thêm nhãn",
      """Mô hình có điều kiện nhận thêm nhãn $y$ theo hai cách. Ở phía sinh ảnh (decoder của CVAE, G của CGAN), one-hot 10 chiều được ghép vào $z$, nên Linear đầu nhận $32+10=42$ chiều. Ở phía nhìn ảnh (encoder của CVAE, D của CGAN), nhãn thành 10 kênh ảnh hằng: kênh $y$ toàn số 1, chín kênh còn lại toàn số 0, ghép vào ảnh thành 11 kênh. Hàm mất mát giữ nguyên.

**Làm ra sao:** `label_planes` và `one_hot` trong `src/ae_vae/models.py`; `CVAE` kế thừa `VAE`; CGAN là `Generator`, `Discriminator` với `n_classes=10`. Khi huấn luyện CGAN, ảnh giả dùng nhãn của chính batch ảnh thật, nên D phải học "ảnh này có đúng là chữ số $y$ không". Số tham số tăng tương ứng: CVAE 641 505, CGAN 402 241 + 149 057.""", v=2),

    S(20, "2.3 Mã nguồn: sơ đồ lớp các module",
      """Sơ đồ lớp UML cho thấy cách dùng lại mã. Hai khối dùng chung là `Encoder` và `Decoder`. `AE` và `VAE` đều chứa một Encoder và một Decoder, VAE có thêm `reparameterize`. `Generator` dùng lại đúng lớp `Decoder` rồi thêm tanh; `Discriminator` là lớp riêng. `CVAE` kế thừa `VAE`, chỉ đổi số kênh vào của encoder và số chiều vào của decoder. `Classifier` và lớp trích đặc trưng Inception phục vụ phần đo.

Hàm `build_model(kind, z_dim)` tạo AE, VAE hoặc CVAE theo tên; `init_weights` khởi tạo G và D. Vì decoder là **cùng một lớp Python**, chứ không phải ba lớp viết giống nhau, nên lời "cùng decoder" là đúng theo mã.""", v=2),

    S(21, "2.3 Luồng chạy, kế hoạch và tái lập",
      """Sơ đồ đi từ một lệnh chạy tới bảng trong báo cáo qua ba bước.

- Huấn luyện trên GPU Kaggle: kế hoạch `ke_hoach_lan_chay.csv` có 163 dòng, gồm 59 lượt chính và 104 lượt khảo sát E9. Lệnh `python -m src.runner train --experiment E1 ...` chạy từng dòng; lượt đã có kết quả `ok` trong nhật ký thì bỏ qua, nên bị ngắt giữa chừng chạy lại vẫn an toàn.
- Đo: `python -m src.runner eval` nạp checkpoint, sinh 10 000 ảnh với seed 777, tính FID, FD-MNIST, phân bố nhãn, `cond_acc`; `python -m src.runner e2` làm bản đồ ẩn và nội suy.
- Tổng hợp: gộp nhật ký các tài khoản bằng `tools/merge_logs.py`, rồi `tools/make_tables.py` tính trung bình ± độ lệch chuẩn 3 seed và sinh bảng.

**Làm ra sao (tái lập):** `set_seed` trong `src/run_log.py` đặt seed cho `random`, `numpy`, `torch`, bật `torch.use_deterministic_algorithms`, `cudnn.deterministic = True`, `cudnn.benchmark = False` và biến `CUBLAS_WORKSPACE_CONFIG`. Bộ chạy từ chối ghi vào nhật ký chính thức nếu chạy rút gọn (`--epochs`) hay dữ liệu giả (`--fake-data`). Con số "7 trên 7" là 7 lượt kiểm chứng chạy lại ở tài khoản khác trước khi chạy chính thức (biên bản họp ngày 25/11). Trong nhật ký chính thức còn có bằng chứng mạnh hơn: toàn bộ phần mở rộng E5 đến E8 được chạy hai lần ở hai tài khoản Kaggle, 36 cặp dòng cho cùng chỉ số tới nhiều chữ số thập phân, chỉ thời gian chạy khác.

**Nếu thầy hỏi** "chế độ tất định có chắc cho cùng số trên máy khác không": chỉ chắc trên cùng loại GPU và cùng phiên bản PyTorch (ở đây Tesla T4, PyTorch 2.11); khác phần cứng có thể lệch ở chữ số cuối.""",
      v=3, why="Tái lập và nhật ký là yêu cầu chấm của đề bài; slide này trả lời câu hỏi số liệu có thật và chạy lại được không."),

    S(22, "2.3 Nhật ký chạy và thời gian huấn luyện",
      """Bốn ô số tóm tắt nhật ký: 132 dòng, 26 cột, đủ 59 lượt theo kế hoạch, 0 lượt hỏng, tổng thời gian ghi khoảng 3,9 giờ GPU Tesla T4. Biểu đồ trái là thời gian mỗi lượt huấn luyện: AE, VAE khoảng 100 giây, DCGAN khoảng 220 giây vì mỗi batch có hai lần cập nhật, DCGAN trên CelebA lâu nhất; hai chấm 522 và 579 giây của nó thực ra là cùng một lượt chạy ở hai tài khoản Kaggle. Bảng phải trích vài dòng: dòng huấn luyện ghi thời gian, dòng `-eval` ghi FID; bỏ BatchNorm seed 0 cho FID 26,0 so với 13,0 của baseline.

**Làm ra sao:** `log_run` trong `src/run_log.py` thêm đúng một dòng với các cột cố định `LOG_COLUMNS` (cấu hình, seed, commit git, GPU, phiên bản torch, `recon_mse`, `kl`, `active_units`, `auroc`, `fid`, `fid_clf`...), từ chối cột lạ. Tính lại từ file: tổng cột `train_time_s` là 3,87 giờ; 132 dòng gồm 96 `run_id` khác nhau (59 lượt huấn luyện, 37 lượt đo) cộng 36 dòng chạy lại phần mở rộng. Khảo sát E9 chưa có dòng nào.""", v=2),

    S(23, "Mở chương 3: Thí nghiệm, phân tích và thảo luận",
      """Slide mở chương 3: mục 3.1 trình bày kết quả E1 đến E8, mục 3.2 giải thích vì sao và nêu hạn chế. Trần Hoàng Long nói E1, E2; Nguyễn Thu Tươi nói từ E3 tới hết chương.""", v=1),

    S(24, "3.1 Chiều ẩn (E1): sai số tái tạo",
      """E1 huấn luyện AE và VAE ở bốn chiều ẩn $z=2, 8, 32, 128$, mỗi cấu hình 3 seed, tổng 24 lượt. Đồ thị là sai số tái tạo trên tập test theo $z$.

- AE giảm đều: 0,0405 ($z=2$), 0,0143, 0,00317, rồi 0,000928 ± 0,000051 ở $z=128$.
- VAE giảm tới $z=32$ (0,00618) rồi đứng ở 0,00609 ± 0,00008 khi $z=128$: tăng chiều ẩn gấp 4 lần không giúp gì.
- Ở $z=2$ hai mô hình bằng nhau trong nhiễu: AE 0,0405 ± 0,0006, VAE 0,0405 ± 0,0007. Đây là lý do M1 không đạt.

**Làm ra sao:** `evaluate_recon` trong `src/ae_vae/train.py` tính `recon_mse` là MSE trung bình trên pixel khi giải mã từ $z=\\mu$ (không lấy mẫu), nên AE và VAE so được với nhau; ± là độ lệch chuẩn mẫu giữa 3 seed. Ví dụ AE $z=128$: ba seed 0,000972; 0,000941; 0,000871, trung bình 0,000928.

**Nếu thầy hỏi** "sao đo bằng MSE mà huấn luyện bằng BCE": MSE từ $\\mu$ là thước đo chung, không phụ thuộc phép lấy mẫu ngẫu nhiên của VAE; nhật ký cũng ghi BCE mỗi ảnh (AE $z=32$: 54,7; VAE: 71,8).""",
      v=3, why="Kết quả trung tâm của câu hỏi 1; số 0,0405 ở z = 2 quyết định M1 không đạt, hay bị hỏi lại."),

    S(25, "3.1 Chiều ẩn (E1): KL và số chiều hoạt động",
      """Slide giải thích vì sao VAE ngừng cải thiện. Cột trái: KL mỗi ảnh tăng theo $z$ (6,3; 17,3; 26,4 nat ở $z=2, 8, 32$) rồi dừng ở 26,2 nat khi $z=128$. Cột giữa: ở $z=32$ VAE dùng 31,7 chiều, ở $z=128$ chỉ 30,7 chiều; các chiều còn lại sập về prior, gọi là posterior collapse từng chiều. Nhóm suy luận KL đặt một "ngân sách thông tin" cho mã: thêm chiều không thêm thông tin. Cột phải là chi phí: một lượt GAN khoảng 225 giây, gấp khoảng 2,2 lần VAE (100 giây), vì mỗi batch có hai lần cập nhật.

**Làm ra sao:** chiều hoạt động (active unit, theo Burda 2016) đếm số chiều $j$ có $\\mathrm{Var}_x[\\mu_j(x)]>0{,}01$ trên 10 000 ảnh test: dòng `int((mu_all.var(0) > 0.01).sum())` trong `evaluate_recon`. Chiều nào có $\\mu_j$ gần như không đổi theo ảnh thì không mang thông tin về ảnh. Ba seed ở $z=128$ cho 31, 31, 30, trung bình 30,7. Thời gian: trung bình `train_time_s` của 3 seed, $224{,}6/100{,}1\\approx2{,}2$.

**Nếu thầy hỏi** "ngưỡng 0,01 từ đâu": theo Burda 2016; đổi ngưỡng sẽ đổi số đếm, nhưng khoảng cách 31 so với 128 đủ lớn để kết luận.""",
      v=3, why="Posterior collapse và cách đếm chiều hoạt động là bằng chứng cho giải thích ở slide 32 và là câu hỏi hay gặp về VAE."),

    S(26, "3.1 Bản đồ ẩn và nội suy (E2)",
      """E2 kiểm giả thuyết quen thuộc "VAE có không gian ẩn liên tục nên nội suy mượt hơn AE". Hình là hai trong tám cặp ảnh test, $z=32$, seed 0: cặp 6 sang 1 và cặp 2 sang 6, mỗi hàng giải mã 10 điểm chia đều trên đoạn thẳng nối mã của hai ảnh. Nhìn các ô giữa: VAE cho nét mờ, như hai chữ số chồng lên nhau; AE chuyển nét gắt hơn nhưng vẫn ra hình giống chữ số.

Kết quả không ủng hộ giả thuyết: độ tin cậy trung bình AE 0,948 ± 0,009, VAE 0,953 ± 0,003, chênh lệch nhỏ hơn độ lệch giữa các seed; điểm thấp nhất giữa đường của VAE còn thấp hơn, 0,631 ± 0,024 so với 0,724 ± 0,064.

**Làm ra sao:** `src/ae_vae/latent.py`. `choose_pairs` chọn 8 cặp ảnh test khác nhãn, cố định theo seed 0, dùng chung cho AE, VAE và mọi seed huấn luyện. `interpolate` mã hóa hai ảnh (VAE dùng $\\mu$), tạo $z(t)=(1-t)z_1+tz_2$ với 10 giá trị $t$ từ 0 đến 1, giải mã qua sigmoid. `path_stats` đưa cả 80 ảnh qua bộ phân loại, lấy xác suất lớp lớn nhất: `mean_conf` là trung bình mọi bước; `min_conf` bỏ hai đầu mút (là ảnh thật được tái tạo), lấy giá trị nhỏ nhất của 8 bước giữa cho từng cặp rồi trung bình 8 cặp. Ví dụ VAE: ba seed cho `min_conf` 0,610; 0,658; 0,625, trung bình 0,631. Kết quả lưu ở `results/E2/e2_stats.json`.

**Nếu thầy hỏi** "M3 đạt mà sao nói không mượt hơn": M3 chỉ đòi VAE không kém AE, và 0,953 ≥ 0,948 nên đạt; nhưng chênh lệch nằm trong nhiễu, nên nhóm không kết luận VAE tốt hơn.""",
      v=3, why="Cách đo độ mượt nội suy bằng bộ phân loại là phần tự thiết kế của nhóm, cần giải thích rõ min_conf và mean_conf tính thế nào."),

    S(27, "3.1 FID của ba họ (E3) và biến thể GAN (E4)",
      """Hình trái là E3: FID ở $z=32$, trung bình 3 seed, GAN 12,2 ± 0,8, VAE 38,2 ± 1,0, AE 69,6 ± 1,0; FD-MNIST xếp cùng thứ tự (33,0; 148; 182). Hình phải là bốn biến thể DCGAN của E4: baseline 12,2; lr của D $10^{-3}$ 13,1 ± 0,9; nhãn thật 0,9 12,5 ± 1,2; bỏ BatchNorm 25,7 ± 2,1. Chấm đen là FID từng seed.

Chỉ bỏ BatchNorm vượt hẳn nhiễu: $25{,}66/12{,}18\\approx2{,}1$ lần, tức tăng khoảng 111%, vượt xa ngưỡng 20% của M5. Hai biến thể còn lại chênh dưới một độ lệch chuẩn, không kết luận được.

**Làm ra sao:** mỗi lượt đo là một dòng `...-eval` trong nhật ký, cột `fid` và `fid_clf`, sinh bởi `evaluate_checkpoint` trong `src/eval/metrics.py`. AE sinh ảnh bằng Gaussian khớp mã train, VAE và GAN lấy $z\\sim\\mathcal N(0,I)$. Ví dụ baseline ba seed: 12,98; 12,26; 11,31.

**Nếu thầy hỏi** "FID 12,2 là tốt hay xấu": chỉ nói được là tốt hơn tương đối trong bài; vì dùng Inception của torchvision, không đem so với số FID trong bài báo.""",
      v=3, why="Đây là câu trả lời có số cho câu hỏi 2 và 3, cơ sở chấm M4 và M5."),

    S(28, "3.1 So sánh ba họ (E3): ảnh sinh",
      """Ba lưới ảnh cùng epoch 30, seed 0, $z=32$ và cùng nhiễu cố định (`GRID_SEED = 2024`). GAN cho nét đậm, rõ; VAE ra đúng chữ số nhưng mờ; AE có nhiều ảnh đứt nét, không ra chữ số, vì AE lấy $z$ từ Gaussian khớp lên mã train, mà mã AE không có hình dạng Gaussian nên nhiều mẫu rơi vào vùng decoder chưa thấy. Mắt nhìn khớp với thứ tự FID, đây là cách kiểm chéo để không tin mù quáng một con số.""", v=2),

    S(29, "3.1 Bốn biến thể GAN (E4): độ ổn định",
      """E4 là thí nghiệm loại bỏ (ablation): mỗi biến thể đổi đúng một thứ so với baseline, 4 biến thể × 3 seed = 12 lượt. Không lượt nào hỏng, và cả 12 lượt đều sinh đủ 10 chữ số, nên không thấy mode collapse (sụp mode). Hình là lưới ảnh theo epoch với cùng nhiễu: hàng trên baseline đã ra chữ số ở epoch 5; hàng dưới bỏ BatchNorm, epoch 1 có sọc ngang, epoch 5 còn méo, epoch 10 mới rõ.

**Làm ra sao:** "không hỏng" nghĩa là loss hữu hạn suốt 30 epoch (`status = ok`). "Đủ 10 chữ số" lấy từ `label_stats` trong `src/eval/metrics.py`: phân loại 10 000 ảnh sinh, đếm nhãn, `n_classes` là số lớp chiếm ít nhất 1%; mọi biến thể có `n_classes = 10`, entropy nhãn 3,28 đến 3,30 bit (tối đa $\\log_2 10\\approx3{,}32$). Ở baseline, tỉ lệ mỗi lớp từ 7,8% đến 13,3%.

**Nếu thầy hỏi** "bộ phân loại có thể gán nhãn cho ảnh rác thì sao": đúng, nên nhóm xem lưới ảnh bằng mắt song song với histogram nhãn, và nêu sai số bộ phân loại trong hạn chế.""",
      v=3, why="Mode collapse và vai trò BatchNorm là chủ đề hay hỏi về GAN; slide cho cách kiểm định lượng thay vì chỉ nhìn ảnh."),

    S(30, "3.1 Mở rộng (E5): Fashion-MNIST",
      """E5 chạy lại đúng ba mô hình trên Fashion-MNIST (cùng khổ 28 × 28 nhưng có vân vải) để xem kết luận có giữ khi dữ liệu khó hơn. Thứ tự FID giữ nguyên: GAN 22,6, VAE 70,7, AE 86,6. Nhưng thước đo trên bộ phân loại Fashion-MNIST lại xếp AE (72,0) tốt hơn VAE (124), nên nhóm báo cáo cả hai thay vì chọn con số đẹp. Mắt nhìn: VAE đúng dáng áo, giày nhưng mất vân; GAN giữ họa tiết; AE nhiều hình méo.

**Làm ra sao:** cùng lệnh `runner train/eval`, chỉ đổi cột `dataset` trong kế hoạch; bộ phân loại riêng cho Fashion-MNIST được huấn luyện và lưu cache cùng cách.""", v=2),

    S(31, "3.1 Mở rộng (E7, E8): bất thường và sinh theo nhãn",
      """E7: huấn luyện AE $z=32$ trên chín chữ số, chữ số thứ mười là "bất thường"; điểm bất thường là sai số tái tạo. AUROC trung bình 10 chữ số là 0,704, nhưng chữ số 1 chỉ 0,109, dưới mức đoán mò 0,5: chữ số lạ mà đơn giản (ít nét) lại được tái tạo tốt hơn chữ số quen, giống hiện tượng Nalisnick 2019 mô tả. E8: CGAN sinh đúng chữ số yêu cầu ở 99,25% ảnh, CVAE 96,72%, một seed.

**Làm ra sao:** `src/eval/anomaly.py`: `exclude_digit` bỏ chữ số khỏi train; `reconstruction_errors` tính MSE từng ảnh test; `auroc` tính bằng hạng (Mann-Whitney U), bằng xác suất một ảnh bất thường có điểm cao hơn một ảnh bình thường. Độ lệch ±0,246 của E7 là giữa các chữ số, không phải giữa seed. `cond_acc` là tỉ lệ ảnh sinh theo nhãn $y$ mà bộ phân loại gán đúng $y$, với nhãn cân bằng 0, 1, ..., 9 lặp lại.""", v=2),

    S(32, "3.2 Phân tích: vì sao có các kết quả trên",
      """Bảng tách rõ ba cột: kết quả, bằng chứng đo được, và giải thích có nhãn **[suy luận]**.

- AE tái tạo tốt hơn VAE từ $z=32$: KL dừng quanh 26 nat, VAE chỉ dùng khoảng 31 trên 128 chiều, nên KL giới hạn lượng thông tin mã giữ về ảnh.
- Nội suy VAE không tốt hơn: decoder huấn luyện bằng BCE trả về nét trung bình; điểm giữa đoạn thẳng có chuẩn nhỏ hơn mã điển hình nên lệch khỏi vùng prior có mật độ cao.
- GAN có FID thấp nhất: BCE từng pixel thưởng cho ảnh trung bình (mờ), còn D phân biệt được ảnh mờ với ảnh thật nên phạt chúng.
- Bỏ BatchNorm làm FID tăng: mất cơ chế giữ thang kích hoạt theo batch, thấy ở sọc ngang epoch 1.

Cả bốn khớp với số đo nhưng **chưa kiểm bằng thí nghiệm riêng**. Cách kiểm đã nêu: β-VAE cho giải thích 1, nội suy cầu (slerp) cho giải thích 2, tách BatchNorm ở G và D cho giải thích 4.

**Nếu thầy hỏi** "vì sao điểm giữa có chuẩn nhỏ": với $z$ có $d$ chiều lấy từ $\\mathcal N(0,I)$, chuẩn tập trung quanh $\\sqrt{d}$; trung điểm của hai vectơ độc lập có phân phối $\\mathcal N(0,I/2)$, chuẩn khoảng $\\sqrt{d/2}$, tức nằm trong vùng ít mẫu huấn luyện. Đây là lý lẽ chuẩn của White 2016 khi đề xuất nội suy cầu; nhóm chưa đo chuẩn của mã thật.""",
      v=3, why="Phân biệt bằng chứng với suy luận là điểm hội đồng đánh giá cao; đây cũng là nơi dễ bị hỏi vặn nhất."),

    S(33, "3.2 Lỗi và hạn chế",
      """Nhóm tự nêu bốn hạn chế. Ba seed mỗi cấu hình quá ít để kết luận khi chênh lệch cỡ một độ lệch chuẩn (như lr của D hay nhãn 0,9). FID dùng Inception của torchvision nên chỉ so trong bài, và gộp độ nét với độ phủ thành một số. Ngân sách cố định 30 epoch, siêu tham số không chọn lại cho từng mô hình (AE $z=32$ vẫn giảm sai số kiểm định 4,2% từ epoch 20 đến 30). Bộ phân loại có sai số (độ chính xác test 0,9888), nên histogram nhãn và `cond_acc` lệch cỡ đó. Có thể thêm một hạn chế mà slide không ghi: E6, E7, E8 chỉ một seed.""", v=2),

    S(34, "Mở chương 4: Kết luận và hướng phát triển",
      """Slide mở chương 4: đối chiếu năm mục tiêu và hướng phát triển. Trương Tuấn Nghĩa trình bày.""", v=1),

    S(35, "4. Kết luận: đối chiếu năm mục tiêu",
      """Bốn trên năm mục tiêu đạt.

- M1 **không đạt**: ở $z=2$, trung bình ba seed AE 0,040519, VAE 0,040514, VAE nhỏ hơn một chút nên điều kiện "AE nhỏ hơn ở mọi $z$" sai; hai số bằng nhau trong nhiễu.
- M2 đạt: cả AE và VAE giảm khi $z$ đi 2, 8, 32.
- M3 đạt theo định nghĩa (0,953 ≥ 0,948) nhưng chênh lệch nằm trong nhiễu.
- M4 đạt: GAN 12,2 < VAE 38,2 < AE 69,6.
- M5 đạt: $25{,}66/12{,}18-1\\approx1{,}11$, tăng 111% so với ngưỡng 20%.

**Làm ra sao:** hàm đánh giá mục tiêu trong `gen_assets.py` so trung bình 3 seed đọc từ nhật ký; với M1 và M3 nó còn ghi chú khi chênh lệch nhỏ hơn độ lệch chuẩn. Nhóm không đổi định nghĩa M1 sau khi thấy kết quả để "cứu" nó.

**Nếu thầy hỏi** "M1 trượt có phải lỗi không": không, ở $z=2$ cả hai mô hình đều bị nút cổ chai hai chiều, KL của VAE chỉ 6,3 nat nên ràng buộc gần như không ảnh hưởng tái tạo. Giả thuyết ban đầu quá mạnh.""",
      v=3, why="Slide kết luận được chấm kỹ nhất; nói rõ vì sao M1 trượt và M3 đạt sát nút cho thấy nhóm trung thực với số liệu."),

    S(36, "4. Hướng phát triển",
      """Năm hướng, tất cả là đề xuất **chưa làm**, mỗi hướng gắn với một con số đo được. Nội suy cầu thay nội suy tuyến tính, vì E2 cho thấy điểm giữa đường lệch khỏi prior. β-VAE, KL annealing để kiểm giải thích "ngân sách KL" khi VAE chỉ dùng 30,7 trên 128 chiều. Precision, recall và đặc trưng hiện đại vì FID và FD xếp AE, VAE ngược nhau trên Fashion-MNIST. Diffusion hoặc flow trên cùng decoder. Phát hiện bất thường bằng tỉ số likelihood để xử lý chữ số 1 có AUROC 0,109. Kịch bản gợi ý làm trước β-VAE và nội suy cầu vì chạy được ngay trên mã hiện có.""", v=2),

    S(37, "Tài liệu tham khảo (1/2)",
      """Danh mục [1] đến [16]: các bài gốc của AE (Hinton 2006), VAE (Kingma, Welling 2014; Rezende 2014), GAN (Goodfellow 2014), DCGAN (Radford 2016), BatchNorm, LeakyReLU, Adam, FID (Heusel 2017) và các bài về giới hạn của FID.""", v=1),

    S(38, "Tài liệu tham khảo (2/2)",
      """Danh mục [17] đến [32]: dữ liệu (MNIST, Fashion-MNIST, CelebA), CGAN, CVAE, Nalisnick 2019 về phát hiện bất thường, posterior collapse, β-VAE, precision/recall và các bài diffusion, rectified flow dùng ở slide 5.""", v=1),

    S(39, "Cảm ơn và hỏi đáp",
      """Slide kết thúc, nhóm nhận câu hỏi. Bảng câu hỏi dự kiến trong kịch bản phân người trả lời: Trần Hoàng Long trả lời về ELBO và reparameterization, Đào Duy Tân về loss không bão hòa và mode collapse, Nguyễn Thu Tươi về FID và AUROC, Trương Tuấn Nghĩa về tái lập và hướng phát triển.""", v=1),

    S(40, "Phụ lục: mục lục",
      """Mục lục phụ lục, chỉ mở khi được hỏi: A là kết quả bổ sung (ảnh sinh theo chiều ẩn E1, bản đồ ẩn $z=2$ của E2, ảnh CelebA của E6); B là kế hoạch khảo sát siêu tham số E9.""", v=1),

    S(41, "PL E1: ảnh sinh theo chiều ẩn",
      """Lưới ảnh sinh của AE và VAE ở bốn giá trị $z$, cùng nhiễu, epoch 30, seed 0. AE ở $z=128$ sinh nhiều nét rời, không thành chữ số, dù tái tạo của nó tốt nhất. VAE ở $z=128$ vẫn ra chữ số. Suy luận của nhóm: AE không có prior nên phải khớp Gaussian lên mã 128 chiều của tập train; Gaussian này phủ cả vùng mà decoder chưa từng thấy. VAE ép mã về $\\mathcal N(0,I)$ nên lấy mẫu từ prior an toàn. Đây là minh họa rõ nhất rằng tái tạo tốt không có nghĩa là sinh ảnh tốt.""", v=2),

    S(42, "PL E2: bản đồ ẩn ở z = 2",
      """Mỗi điểm là mã 2 chiều của một ảnh test (5 000 ảnh chọn ngẫu nhiên theo seed 0), tô màu theo chữ số; hai ô dùng cùng giới hạn trục. Một số chữ số như 0, 1, 7 thành cụm rõ, vùng giữa chồng lên nhau. Mã VAE gọn quanh gốc tọa độ hơn mã AE, đúng tác dụng của số hạng KL kéo $q(z|x)$ về $\\mathcal N(0,I)$. Hình sinh bởi `latent_scatter` trong `src/ae_vae/latent.py` từ checkpoint E1, không huấn luyện lại.""", v=2),

    S(43, "PL E6: ảnh sinh CelebA",
      """E6 thử ảnh mặt người màu 64 × 64, kiến trúc thêm hai lớp stride 2 ($64\\to32\\to16\\to8\\to4$), một seed, 20 epoch; VAE $z=128$, DCGAN $z=100$. VAE cho mặt cân đối nhưng mờ như ảnh trung bình; DCGAN rõ tóc, mắt, nền hơn nhưng nhiều mặt lệch, màu loang. FID: VAE 118,8, DCGAN 92,5, cùng chiều với MNIST. Trên CelebA không có bộ phân loại nên chỉ có FID; BCE với ảnh màu liên tục chỉ là hàm tái tạo gần đúng.""", v=2),

    S(44, "PL E9: kế hoạch khảo sát siêu tham số",
      """Slide trả lời trước câu "đổi siêu tham số thì sao". Nhóm thiết kế 104 lượt, mỗi biến thể đổi đúng một tham số quanh cấu hình gốc, 3 seed, chọn theo tập kiểm định 5 000 ảnh thay vì tập test: Trần Hoàng Long 42 lượt (lr, batch, β, AdamW, SGD, RMSprop cho VAE, AE), Đào Duy Tân 27 (lr, β₁, TTUR, batch, RMSprop, $z=100$ cho GAN), Trương Tuấn Nghĩa 15 (60 epoch và lịch cosine), Nguyễn Thu Tươi 20 (bất thường với $z=8$, 128; FID theo số ảnh).

**Nói thật về trạng thái:** chú thích slide ghi "đang chạy", nhưng nhật ký có **0 dòng E9**; bảng tổng hợp sinh tự động ghi "E9 0/104". E9 mới có mã (`src/hparams.py`: `parse_variant`, `make_optimizer`, `set_epoch_lr`; bộ chạy lọc theo người bằng `--nguoi`) và 104 dòng kế hoạch. Khi bảo vệ nên nói là "đã có mã và kế hoạch, chưa có kết quả". Kịch bản nhắc một lần chạy thử cho thấy SGD lr $10^{-2}$ phân kỳ ngay epoch đầu vì loss cộng trên 784 pixel; lượt thử này không nằm trong nhật ký chính thức.

Giới hạn của thiết kế: đổi từng tham số một thì không thấy tương tác giữa các tham số.""", v=2),
]

QUESTIONS = [
    Q("Encoder của AE ($z=32$) làm phẳng bản đồ đặc trưng $64\\times7\\times7$ rồi đi qua một lớp Linear ra $\\mu$. Lớp Linear này có bao nhiêu tham số?",
      "100 384", ["100 352", "3 136", "200 768"],
      "Linear $3136\\to32$ có $3136\\cdot32$ trọng số cộng 32 bias, bằng 100 384. Quên bias cho 100 352; 200 768 là hai lớp Linear như ở encoder VAE.",
      slide=15, chk="64*7*7*32 + 32 == 100384"),
    Q("Lớp Conv $4\\times4$, stride 2, padding 1 nhận ảnh $28\\times28$. Kích thước không gian đầu ra là bao nhiêu?",
      "14 × 14", ["13 × 13", "12 × 12", "7 × 7"],
      "$(H+2p-k)/s+1=(28+2-4)/2+1=14$. Không đệm thì ra 13; 7 là đầu ra của lớp Conv thứ hai.",
      slide=16, chk="(28 + 2*1 - 4)//2 + 1 == 14"),
    Q("FID trung bình 3 seed: baseline 12,18, bỏ BatchNorm 25,66. Ngưỡng M5 là tăng ít nhất 20%. Kết luận nào đúng?",
      "Tăng khoảng 111%, M5 đạt", ["Tăng khoảng 52%, M5 đạt", "Tăng khoảng 13,5%, M5 không đạt", "Tăng khoảng 211%, M5 đạt"],
      "$25{,}66/12{,}18-1\\approx1{,}11$, tức tăng 111%. 13,5 là hiệu tuyệt đối, không phải phần trăm; 211% là nhầm tỉ số 2,11 thành mức tăng.",
      slide=35, chk="abs((25.66/12.18 - 1)*100 - 111) < 1"),
    Q("Kế hoạch chính gồm E1 (AE, VAE × 4 giá trị z × 3 seed), E4 (4 biến thể × 3 seed), E7 (10 chữ số × 1 seed), E5 (3 mô hình × 3 seed), E6 (2 lượt), E8 (2 lượt). Tổng số lượt huấn luyện là bao nhiêu?",
      "59", ["36", "132", "163"],
      "$24+12+10+9+2+2=59$. 36 là riêng phần bắt buộc E1 và E4; 132 là số dòng nhật ký (gồm cả lượt đo và lượt chạy lại); 163 là cả kế hoạch tính 104 lượt E9.",
      slide=3, chk="2*4*3 + 4*3 + 10 + 3*3 + 2 + 2 == 59"),
    Q("Một lượt DCGAN mất trung bình 224,6 giây, một lượt VAE 100,1 giây trên T4. Tỉ số thời gian gần nhất với giá trị nào, và vì sao?",
      "Khoảng 2,2 lần, vì mỗi batch có hai cập nhật D và G", ["Khoảng 1,2 lần, vì G nhỏ hơn decoder của VAE", "Khoảng 3,4 lần, vì D lớn gấp đôi G", "Khoảng 2,2 lần, vì GAN chạy nhiều epoch hơn"],
      "$224{,}6/100{,}1\\approx2{,}24$. Cả hai chạy 30 epoch; G chính là decoder, D chỉ 138 817 tham số; thời gian tăng vì mỗi batch có bước D và bước G.",
      slide=25, chk="abs(224.6/100.1 - 2.2) < 0.1"),
    Q("Trong E1, nhóm đếm \"chiều hoạt động\" của VAE như thế nào?",
      "Số chiều có phương sai của μ_j theo ảnh test lớn hơn 0,01", ["Số chiều có σ_j trung bình lớn hơn 0,01", "Số chiều có KL riêng lớn hơn 1 nat mỗi ảnh", "Số chiều có |μ_j| trung bình lớn hơn 0,01"],
      "`evaluate_recon` tính `mu_all.var(0) > 0.01` (Burda 2016): chiều mà μ gần như không đổi theo ảnh thì không mang thông tin, đã sập về prior. σ lớn hay |μ| lớn không nói chiều đó phụ thuộc ảnh.",
      slide=25),
    Q("Trong E2, `min_conf` của một mô hình được tính thế nào?",
      "Với mỗi cặp, lấy độ tin cậy nhỏ nhất ở 8 bước giữa, rồi trung bình 8 cặp", ["Lấy độ tin cậy nhỏ nhất trong cả 80 ảnh của 8 cặp", "Lấy độ tin cậy ở đúng điểm giữa t = 0,5 của mỗi cặp", "Với mỗi cặp, lấy nhỏ nhất ở cả 10 bước, kể cả hai đầu mút"],
      "`path_stats` bỏ hai đầu mút (ảnh thật được tái tạo), lấy min theo bước cho từng cặp rồi lấy trung bình theo cặp; sau đó lấy trung bình ± độ lệch chuẩn 3 seed.",
      slide=26),
    Q("Vì sao FID 12,2 của nhóm không được đem so với FID trong các bài báo?",
      "Nhóm dùng Inception-v3 của torchvision và FID phụ thuộc số mẫu", ["MNIST là ảnh xám nên FID luôn bằng không", "FID chỉ tính được cho GAN, không cho AE", "Nhóm tính FID trên tập kiểm định thay vì tập test"],
      "Trọng số Inception khác bản TensorFlow gốc và FID thiên lệch theo số mẫu (Chong, Forsyth 2020), nên số chỉ so tương đối trong bài với cùng 10 000 ảnh, seed 777. Thống kê ảnh thật lấy trên tập test.",
      slide=13),
    Q("Trong E7, chữ số 1 có AUROC 0,109. Cách hiểu nào đúng?",
      "Ảnh chữ số 1 chưa thấy lại có sai số tái tạo nhỏ hơn ảnh bình thường", ["Mô hình phát hiện chữ số 1 gần như hoàn hảo", "Lượt huấn luyện của chữ số 1 bị hỏng nên phải bỏ", "AUROC dưới 0,5 là lỗi tính, phải lấy 1 − 0,109"],
      "AUROC là xác suất ảnh bất thường có điểm cao hơn ảnh bình thường; 0,109 nghĩa là ngược lại: chữ số 1 ít nét nên tái tạo dễ. Đây là hiện tượng đã biết (Nalisnick 2019), nhóm báo cáo đúng số, không đảo.",
      slide=31),
    Q("Trạng thái thật của khảo sát siêu tham số E9 lúc bảo vệ là gì?",
      "Có mã và kế hoạch 104 lượt, nhật ký chưa có lượt nào", ["Đã chạy xong 104 lượt, kết quả ở phụ lục", "Đã chạy 59 trên 104 lượt, phần còn lại đang chạy", "Chưa có mã, mới có ý tưởng trong slide"],
      "Kế hoạch có 104 dòng E9 và `src/hparams.py` đã cài, nhưng nhật ký 132 dòng không có dòng E9 nào (bảng tổng hợp ghi E9 0/104), dù chú thích slide 44 ghi \"đang chạy\". 59 là số lượt của kế hoạch chính.",
      slide=44),
]
