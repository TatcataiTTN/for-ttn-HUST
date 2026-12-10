# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 19-28: ký hiệu bị đảo so với bài báo gốc VAE và lecture note: encoder phải là q_phi(z|x), decoder là p_theta(x|z); slide ghi encoder p_phi(z|x), decoder q_theta(x|z).
# LỖI NGUỒN: slide 23: "Only KL divergence ... only memorize the input data" không đúng: chỉ có KL thì mã ẩn dồn về prior N(0, I), KHÔNG mang thông tin về x, chứ không phải "học thuộc" dữ liệu.
# LỖI NGUỒN: slide 26: "scale it by the latent distribution's variance σ": σ là độ lệch chuẩn (standard deviation), không phải phương sai (phương sai là σ^2).
# LỖI NGUỒN: slide 53: thuật toán chép từ bài báo GAN gốc ghi phân phối nhiễu là p_g(z); ký hiệu đúng là p_z(z), còn p_g là phân phối của dữ liệu do G sinh ra.
from lec_lib import S, Q

LECTURE = dict(
    id="L11", title="Các mô hình sinh", en_title="Generative Models",
    note="HocSau_Chuong09_Cac_mo_hinh_sinh.pdf",
    note_pages="Chương 9 (mục 9.1 tổng quan, 9.2 Autoencoder, 9.3 VAE, 9.4 GAN và các biến thể)",
    intro="""Bài gồm ba phần: slide 3-8 giới thiệu mô hình sinh (học $p_{model}(x)$ gần $p_{data}(x)$), slide 9-31 đi từ Autoencoder sang Variational Autoencoder (VAE) với hàm mất mát hai thành phần và thủ thuật đổi tham số (reparameterization trick), slide 32-61 là GAN: trực giác qua chuỗi hình động, bài toán minimax, thuật toán huấn luyện và các biến thể pix2pix, conditional GAN, CycleGAN, ProGAN, StyleGAN.
Học xong cần viết được hàm mất mát VAE (tái tạo + KL, tức ELBO đổi dấu), giải thích vì sao cần $z=\\mu+\\sigma\\odot\\epsilon$, viết và đọc được hàm mục tiêu $\\min_G \\max_D V(D,G)$, nêu được các khó khăn khi huấn luyện GAN. Đây cũng là nền cho đồ án nhóm (AE, VAE, DCGAN trên MNIST); câu thi hay hỏi vai trò của KL, reparameterization, ý nghĩa D(x) và điểm cân bằng $D=1/2$.""",
)

SLIDES = [
    S(1, "Bìa: Bài 11, Các mô hình sinh",
      "Bài 11 chuyển từ các mô hình phân biệt (phân loại, phát hiện) sang mô hình sinh (generative model): mạng không chỉ nhận dạng dữ liệu mà còn tạo ra dữ liệu mới.", v=1),
    S(2, "Dàn ý bài học",
      "Ba phần: giới thiệu mô hình sinh, họ Autoencoder (gồm cả VAE), và mạng đối sinh GAN. Thứ tự này đi từ mô hình chỉ nén và tái tạo tới mô hình sinh thật sự.", v=1),
    S(3, "Phần 1: Giới thiệu mô hình sinh",
      "Slide chia phần. Câu hỏi trung tâm của phần này: làm sao một mạng nơ-ron học được phân phối của dữ liệu chỉ từ các mẫu không nhãn.", v=1),
    S(4, "Khuôn mặt nào là thật?",
      """Hai khuôn mặt trên slide đều trông như ảnh chụp, nhưng trang whichfaceisreal.com luôn đặt một ảnh thật cạnh một ảnh do StyleGAN sinh ra. Ví dụ này để thấy mô hình sinh hiện đại đã đạt chất lượng khó phân biệt bằng mắt; cuối bài (slide 60-61) ta sẽ gặp lại StyleGAN.""", v=1),
    S(5, "Học có giám sát và học không giám sát",
      """Học có giám sát (supervised learning) có mẫu dạng $(x, y)$ và học ánh xạ $x \\to y$: phân loại, hồi quy, phát hiện đối tượng, phân đoạn, dịch máy. Học không giám sát (unsupervised learning) chỉ có $x$, không nhãn (chữ đỏ trên slide nhấn điều này), mục tiêu là tìm cấu trúc ẩn: phân cụm, luật kết hợp, giảm chiều.

Mô hình sinh nằm ở cột phải: dữ liệu huấn luyện chỉ là ảnh, không cần ai gán nhãn. Lecture note gọi cách nhìn này là khác biệt giữa mô hình phân biệt, học $P(y|x)$, và mô hình sinh, học cả phân phối $P(x)$.""", v=2),
    S(6, "Mô hình sinh: học phân phối dữ liệu",
      """Mô hình sinh sâu (deep generative model) là mạng nhiều lớp được huấn luyện để xấp xỉ một phân phối xác suất phức tạp, nhiều chiều, chỉ dựa trên các mẫu. Hình giữa slide cho hai cách dùng:
- **Ước lượng mật độ (density estimation)**: từ các chấm mẫu trên trục, dựng lại đường cong mật độ $p(x)$.
- **Sinh mẫu (sample generation)**: dữ liệu huấn luyện lấy từ $p_{data}(x)$, ảnh sinh ra lấy từ $p_{model}(x)$; mong ảnh sinh trông như cùng một nguồn.

Câu hỏi ở cuối slide là bài toán của cả chương: học $p_{model}(x)$ sao cho giống $p_{data}(x)$. VAE trả lời bằng cách tối đa một cận dưới của log-likelihood, GAN trả lời bằng một trò chơi đối kháng, không cần viết ra $p_{model}$ tường minh.""",
      v=3, why="Mọi mô hình trong bài (VAE, GAN) đều là một cách trả lời câu hỏi học p_model gần p_data; câu định nghĩa mô hình sinh hay xuất hiện ở đề lý thuyết."),
    S(7, "Ứng dụng: khử thiên lệch dữ liệu",
      """Mô hình sinh học được các biến ẩn (màu da, tư thế, ánh sáng) của dữ liệu. Hình trái là một tập mặt người đồng đều về màu da và tư thế, hình phải đa dạng hơn. Biết phân phối ẩn, ta có thể lấy mẫu nhiều hơn ở vùng hiếm để tạo tập dữ liệu cân bằng (debias), giúp mô hình nhận dạng không thiên lệch về nhóm chiếm đa số.""", v=2),
    S(8, "Ứng dụng: phát hiện ngoại lai",
      """Ví dụ xe tự lái: 95% dữ liệu lái xe là trời nắng, đường cao tốc, đường thẳng, nằm ở đỉnh đường mật độ. Các trường hợp rìa (edge case) như tai nạn, thời tiết xấu, người đi bộ băng qua nằm ở đuôi phân phối. Khi mô hình sinh đã học $p(x)$, mẫu nào có mật độ rất thấp được coi là ngoại lai (outlier), cần lấy thêm dữ liệu hoặc xử lý riêng.""", v=2),
    S(9, "Phần 2: Autoencoder",
      "Slide chia phần. Autoencoder chưa phải mô hình sinh đúng nghĩa, nhưng là khung encoder-decoder mà VAE xây tiếp lên.", v=1),
    S(10, "Autoencoder: bộ mã hoá",
      """Bộ tự mã hoá (autoencoder, AE) là mô hình học không giám sát, học biểu diễn đặc trưng có số chiều nhỏ hơn từ dữ liệu không nhãn. Phần đầu là **bộ mã hoá (encoder)**: hình bên dưới cho ảnh chữ số 2 của MNIST đi qua các lớp hẹp dần (cột xanh lá) tới vector ẩn $z$ nhỏ (ô cam).

Câu hỏi bên phải slide "vì sao quan tâm tới $z$ ít chiều?": vì $z$ ít chiều buộc mạng giữ lại phần cốt lõi của ảnh (nét, dáng chữ) và bỏ nhiễu; với MNIST, ảnh 784 điểm ảnh có thể nén còn vài chục số.""", v=2),
    S(11, "Autoencoder: bộ giải mã",
      """Không có nhãn thì học $z$ thế nào? Ý tưởng: bắt $z$ đủ thông tin để dựng lại ảnh gốc. **Bộ giải mã (decoder)** (các cột tím, rộng dần) ánh xạ $z$ ngược về ảnh tái tạo $\\hat{x}$. Ảnh bên phải hơi nhoè so với ảnh gốc: một phần thông tin đã mất ở nút cổ chai.""", v=2),
    S(12, "Hàm mất mát tái tạo của Autoencoder",
      """Mạng được huấn luyện để $\\hat{x}$ giống $x$ nhất có thể, bằng sai số tái tạo (reconstruction loss), mũi tên dưới hình nối ảnh gốc với ảnh tái tạo:
$$\\mathcal{L}(x,\\hat{x}) = \\|x-\\hat{x}\\|^2$$
Điểm mấu chốt (chữ đỏ): hàm mục tiêu chỉ dùng chính $x$, **không cần nhãn**. Dữ liệu tự làm "nhãn" cho chính nó.

Với MNIST đã chuẩn hoá về $[0,1]$, thực tế hay dùng binary cross-entropy theo từng điểm ảnh thay cho MSE; cả hai đều là sai số tái tạo. Đồ án nhóm dùng đúng hàm này cho AE.""",
      v=3, why="Sai số tái tạo là thành phần chung của AE và VAE; câu 'AE có cần nhãn không' và 'hàm mất mát của AE là gì' rất hay gặp."),
    S(13, "Số chiều ẩn quyết định chất lượng tái tạo",
      """AE là một dạng nén dữ liệu. Ba khối ảnh trên slide cùng là các chữ số MNIST: cột trái tái tạo từ không gian ẩn **2 chiều**, cột giữa từ **5 chiều**, cột phải là ảnh gốc (ground truth). Với 2 chiều, nhiều chữ bị nhoè và nhầm (chữ 4 thành 9, 5 thành 3); với 5 chiều ảnh đã gần với bản gốc.

Số chiều càng nhỏ thì nút cổ chai (bottleneck) càng hẹp, nén càng mạnh và mất càng nhiều chi tiết. Chọn số chiều ẩn là đánh đổi giữa độ nén và độ trung thực; z 2 chiều tiện để vẽ không gian ẩn lên mặt phẳng nhưng tái tạo kém.""",
      v=3, why="Cho biết vì sao kích thước z là siêu tham số quan trọng; đồ án AE/VAE trên MNIST thường so sánh đúng các mức chiều ẩn như trên slide."),
    S(14, "Autoencoder để học biểu diễn",
      """Tóm lại hai vai trò: encoder có các lớp ẩn là nút cổ chai, ép mạng nén biểu diễn; decoder cùng hàm mục tiêu tái tạo ép biểu diễn ẩn phải mang càng nhiều thông tin về đầu vào càng tốt. Tên gọi cũng nói lên điều đó: autoencoding là tự động mã hoá dữ liệu.

Hạn chế cần nhớ (lecture note mục 9.2.2): không gian ẩn của AE không liên tục; các mã của dữ liệu thật thành những cụm rời rạc, khoảng trống giữa chúng vô nghĩa. Lấy một $z$ ngẫu nhiên đưa vào decoder thường ra ảnh rác, nên AE thường không dùng để sinh dữ liệu mới. VAE ra đời để sửa đúng điểm này.""",
      v=3, why="Lý do AE không sinh tốt và VAE cần thiết là câu so sánh AE với VAE kinh điển trong đề thi."),
    S(15, "Phần 2b: Variational Autoencoder (VAE)",
      "Slide chia phần sang VAE (Kingma và Welling, 2013): giữ khung encoder-decoder nhưng mã hoá mỗi đầu vào thành một phân phối thay vì một điểm.", v=1),
    S(16, "Nhìn lại Autoencoder: mỗi chiều ẩn là một giá trị",
      """Với AE thường, mỗi chiều của vector mã hoá là **một con số cố định** mô tả một thuộc tính ẩn. Hình dưới minh hoạ ảnh khuôn mặt được mã hoá thành các thuộc tính như Smile: 0,99, Skin tone: 0,85, Gender: -0,73, Beard: 0,85, Glasses: 0,002, Hair color: 0,68, rồi decoder dựng lại ảnh. Mã là một điểm duy nhất, không nói gì về các điểm lân cận.""", v=2),
    S(17, "VAE: mỗi thuộc tính ẩn là một phân phối",
      """Khác biệt cốt lõi của VAE: encoder không xuất ra một điểm $z$ mà xuất ra **hai vector**, vector trung bình $\\mu$ (mean vector) và vector độ lệch chuẩn $\\sigma$ (standard deviation vector), như hai ô vàng trong hình trên. Mỗi thuộc tính ẩn giờ là một phân phối chuẩn $\\mathcal{N}(\\mu_i, \\sigma_i^2)$: hình dưới vẽ cho Smile, Skin tone... mỗi cái một đường chuông thay vì một con số.

Cách làm này buộc không chỉ điểm $\\mu$ mà cả vùng xung quanh nó cũng phải giải mã ra ảnh hợp lý, nhờ vậy không gian ẩn trở nên trơn và liên tục. Thực tế encoder thường xuất $\\log\\sigma^2$ thay cho $\\sigma$ để đảm bảo phương sai luôn dương và tính toán ổn định.""",
      v=3, why="Mã hoá thành phân phối (mu, sigma) thay vì điểm là định nghĩa của VAE; đây là điểm phân biệt AE và VAE trong mọi câu hỏi so sánh."),
    S(18, "Bộ giải mã của VAE: lấy mẫu từ phân phối ẩn",
      """Khi giải mã, ta **lấy mẫu ngẫu nhiên** một giá trị từ phân phối của mỗi thuộc tính ẩn rồi đưa vector mẫu đó vào decoder. Hình minh hoạ hai lần lấy mẫu (mũi tên vàng và đỏ) từ cùng một bộ phân phối cho hai vector khác nhau (Smile 0,23 và 0,17; Beard 0,71 và 0,66...), nhưng cả hai đều giải mã ra gần cùng một khuôn mặt.

Đó chính là yêu cầu ghi ở góc phải: với **mọi** mẫu lấy từ phân phối ẩn, ta mong decoder tái tạo chính xác. Yêu cầu này là thứ làm không gian ẩn liên tục, và cũng là lý do VAE sinh được ảnh mới: sau huấn luyện, chỉ cần lấy $z \\sim \\mathcal{N}(0, I)$ rồi giải mã.""",
      v=3, why="Giải thích vì sao VAE sinh được dữ liệu mới còn AE thì không; cách sinh ảnh mới bằng VAE (lấy z từ prior rồi decode) hay được hỏi và dùng trực tiếp trong đồ án."),
    S(19, "Tối ưu VAE: encoder và decoder",
      """Sơ đồ VAE đầy đủ: ảnh $x$ qua encoder ra $\\mu, \\sigma$, lấy $z$, qua decoder ra $\\hat{x}$. Encoder tính phân phối hậu nghiệm xấp xỉ của $z$ khi biết $x$ (tham số $\\phi$), decoder tính phân phối của $x$ khi biết $z$ (tham số $\\theta$).

Lưu ý ký hiệu: trên slide ghi encoder là $p_\\phi(z|x)$ và decoder là $q_\\theta(x|z)$, nhưng quy ước chuẩn (bài báo VAE gốc và lecture note) là ngược lại: encoder $q_\\phi(z|x)$, decoder $p_\\theta(x|z)$. Khi làm bài nên dùng quy ước chuẩn.""", v=2),
    S(20, "Hàm mất mát VAE: tái tạo cộng hiệu chỉnh",
      """Hàm mất mát của VAE phụ thuộc cả tham số encoder $\\phi$ (ô xanh) và decoder $\\theta$ (ô tím):
$$\\mathcal{L}(\\phi,\\theta,x) = \\text{(reconstruction loss)} + \\text{(regularization term)}$$
Viết đầy đủ theo quy ước chuẩn:
$$\\mathcal{L} = -\\mathbb{E}_{z\\sim q_\\phi(z|x)}[\\log p_\\theta(x|z)] + D_{KL}\\big(q_\\phi(z|x)\\,\\|\\,p(z)\\big)$$
Hai số hạng này chính là **ELBO (evidence lower bound) đổi dấu**. Từ bất đẳng thức Jensen có $\\log p_\\theta(x) \\ge \\mathbb{E}_{q}[\\log p_\\theta(x|z)] - D_{KL}(q_\\phi(z|x)\\|p(z))$; ta không tính được $\\log p_\\theta(x)$ trực tiếp nên tối đa cận dưới của nó, tức tối thiểu $\\mathcal{L}$ ở trên. Khoảng hở giữa $\\log p_\\theta(x)$ và ELBO đúng bằng $D_{KL}(q_\\phi(z|x)\\|p_\\theta(z|x))$, nên ELBO càng chặt khi encoder càng xấp xỉ đúng hậu nghiệm thật.""",
      v=3, why="Công thức ELBO và hai thành phần của loss VAE là nội dung cốt lõi nhất của phần VAE, gần như chắc chắn ra thi và là hàm loss phải cài trong đồ án."),
    S(21, "Thành phần 1: sai số tái tạo",
      """Ô đỏ khoanh số hạng đầu: sai số tái tạo, ví dụ $\\|x-\\hat{x}\\|^2$ như mũi tên đỏ nối ảnh vào với ảnh ra. Vai trò giống hệt AE: buộc $z$ mang đủ thông tin để dựng lại $x$.

Về mặt xác suất, $-\\log p_\\theta(x|z)$ với decoder Gauss chính là MSE (sai khác hằng số), với decoder Bernoulli trên điểm ảnh $[0,1]$ chính là binary cross-entropy; MNIST thường dùng BCE cộng theo 784 điểm ảnh. Kỳ vọng $\\mathbb{E}_{z\\sim q}$ trong thực tế được xấp xỉ bằng **một mẫu** $z$ mỗi ảnh.""",
      v=3, why="Biết số hạng tái tạo tương ứng với MSE hay BCE tuỳ giả định về decoder giúp tránh nhầm khi cài loss VAE; câu hỏi 'thành phần nào của loss VAE làm gì' rất phổ biến."),
    S(22, "Thành phần 2: số hạng hiệu chỉnh KL",
      """Số hạng thứ hai là độ phân kỳ Kullback-Leibler $D(q_\\phi(z|x)\\,\\|\\,p(z))$ giữa phân phối ẩn suy ra từ dữ liệu (inferred latent distribution) và một **tiên nghiệm cố định (fixed prior)** $p(z)$, thường chọn $\\mathcal{N}(0, I)$. Nó kéo mọi phân phối mã hoá về gần gốc toạ độ và có dạng quả cầu đơn vị, khiến các mã chồng lấn nhau và lấp kín không gian ẩn.

Với encoder Gauss đường chéo và prior chuẩn tắc, KL có dạng đóng, cộng theo $J$ chiều ẩn:
$$D_{KL} = \\frac{1}{2}\\sum_{j=1}^{J}\\left(\\mu_j^2 + \\sigma_j^2 - 1 - \\log\\sigma_j^2\\right)$$
Kiểm tra nhanh: $\\mu=0, \\sigma=1$ cho KL bằng 0; $\\mu=1, \\sigma=1$ cho $\\frac{1}{2}(1+1-1-0)=0{,}5$. Mã nào lệch xa gốc hoặc co quá hẹp ($\\sigma\\to 0$, giống AE thường) đều bị phạt.""",
      v=3, why="Công thức KL dạng đóng là dòng code quan trọng nhất khi cài VAE và là dạng bài tính số dễ ra thi."),
    S(23, "Biểu diễn không gian ẩn: vai trò của từng thành phần",
      """Ba hình là không gian ẩn 2 chiều của MNIST, mỗi màu một chữ số:
- **Chỉ có sai số tái tạo** (trái): các chữ số tách thành cụm rời, có khoảng trống lớn giữa các cụm; giống AE thường, không gian không trơn nên khó lấy mẫu.
- **Chỉ có KL** (giữa): mọi điểm dồn thành một đám tròn quanh gốc, các màu trộn lẫn hoàn toàn; mã không mang thông tin gì về chữ số.
- **Kết hợp cả hai** (phải): các cụm nằm sát nhau quanh gốc nhưng vẫn tách theo chữ số, chuyển tiếp mượt giữa các vùng.

Slide ghi trường hợp chỉ có KL là "chỉ ghi nhớ dữ liệu đầu vào" (only memorize the input data), nhưng đúng ra là ngược lại: mã ẩn trùng với prior và không mã hoá gì về $x$, decoder không có thông tin để tái tạo. Thế giằng co giữa hai số hạng (tái tạo đẩy các mã ra xa, KL kéo về gần) tạo nên không gian ẩn tốt.""",
      v=3, why="Hình ba ô này là cách trực quan nhất để trả lời câu 'bỏ một trong hai số hạng loss VAE thì chuyện gì xảy ra', một câu hỏi rất hay gặp."),
    S(24, "Cài đặt VAE",
      """Ba bước cài đặt: giả định phân phối ẩn là Gauss; encoder xuất hai vector, trung bình và phương sai (trong hình: hai nơ-ron Mean $\\mu_1, \\mu_2$ và hai nơ-ron Variance $\\sigma_1, \\sigma_2$, nên không gian ẩn ở đây 2 chiều); decoder lấy mẫu $z_1, z_2$ từ các phân phối đó rồi giải mã ra $\\hat{x}_1 \\dots \\hat{x}_6$.

Trong code, encoder là phần thân chung rồi tách hai đầu tuyến tính song song: một đầu ra `mu`, một đầu ra `logvar` (cùng kích thước $J$). Với MNIST có thể dùng MLP 784-400-$J$ hoặc vài lớp tích chập; decoder đối xứng và kết thúc bằng sigmoid để ra điểm ảnh trong $[0,1]$.""",
      v=3, why="Cấu trúc hai đầu mu/logvar là chi tiết cài đặt bắt buộc của VAE, dùng thẳng trong đồ án và hay được hỏi khi vẽ sơ đồ VAE."),
    S(25, "Đồ thị tính toán VAE: không lan truyền ngược qua phép lấy mẫu",
      """Vấn đề: $z$ được **lấy mẫu** từ $\\mathcal{N}(\\mu, \\sigma^2)$. Phép lấy mẫu là ngẫu nhiên, không phải một hàm khả vi của $\\mu, \\sigma$, nên gradient của loss không đi ngược qua ô $z$ (ô cam trong hình) về encoder được. Nếu dừng ở đây, chỉ decoder học, encoder thì không.

Vì vậy cần một cách viết lại $z$ để phần ngẫu nhiên tách khỏi đường đi của gradient: đó là thủ thuật đổi tham số ở slide sau.""",
      v=3, why="Đặt đúng vấn đề mà reparameterization giải quyết; câu 'vì sao không backprop được qua lớp lấy mẫu' là câu lý thuyết kinh điển."),
    S(26, "Thủ thuật đổi tham số (reparameterization trick)",
      """Ý tưởng then chốt (Key Idea): thay vì viết $z \\sim \\mathcal{N}(\\mu, \\sigma^2)$ (bị gạch trên slide), ta coi $z$ là tổng của vector cố định $\\mu$ (nền xanh) với vector $\\sigma$ (nền cam) nhân với hằng số ngẫu nhiên lấy từ prior (nền xanh lá):
$$z = \\mu + \\sigma \\odot \\epsilon, \\quad \\epsilon \\sim \\mathcal{N}(0, I)$$
$z$ vẫn có đúng phân phối $\\mathcal{N}(\\mu, \\sigma^2)$, nhưng giờ là hàm tất định của $\\mu, \\sigma$; tính ngẫu nhiên nằm hết trong $\\epsilon$, không phụ thuộc tham số. Do đó $\\partial z/\\partial\\mu = 1$ và $\\partial z/\\partial\\sigma = \\epsilon$.

Ví dụ số: $\\mu=2$, $\\sigma=0{,}5$, lấy được $\\epsilon=-1$ thì $z=2+0{,}5\\cdot(-1)=1{,}5$. Lưu ý chữ trên slide "scale it by the latent distribution's variance σ": $\\sigma$ là **độ lệch chuẩn**, không phải phương sai. Nếu encoder xuất `logvar` thì $\\sigma = \\exp(0{,}5\\cdot\\text{logvar})$.""",
      v=3, why="Công thức z = mu + sigma*eps là câu hỏi số một của phần VAE, cả về lý thuyết lẫn cài đặt; nhầm sigma với phương sai là lỗi rất hay gặp."),
    S(27, "Đổi tham số: dạng ban đầu",
      """Hình dùng hai loại nút: hình thoi xanh là nút tất định (deterministic node), hình tròn cam là nút ngẫu nhiên (stochastic node). Ở dạng ban đầu, $z \\sim p_\\phi(z|x)$ là nút ngẫu nhiên nằm ngay giữa $\\phi, x$ bên dưới và hàm mất mát $f$ bên trên, nên dấu X đỏ chặn đường lan truyền ngược về $\\phi$.""", v=2),
    S(28, "Đổi tham số: dạng sau khi đổi",
      """So sánh hai đồ thị. Bên trái (dạng ban đầu) nút $z$ ngẫu nhiên chặn gradient. Bên phải (dạng đã đổi tham số) $z = g(\\phi, x, \\epsilon)$ trở thành nút **tất định** (hình thoi), còn phần ngẫu nhiên được đẩy sang một nút riêng $\\epsilon \\sim \\mathcal{N}(0,1)$ nằm ngoài nhánh tham số.

Mũi tên đỏ cho thấy gradient giờ đi được: từ $f$ xuống $\\partial f/\\partial z$, rồi theo quy tắc chuỗi tới $\\partial f/\\partial\\phi$. Không cần gradient theo $\\epsilon$ vì $\\epsilon$ không phải tham số. Nhờ đó cả encoder và decoder được huấn luyện đầu-cuối (end-to-end) bằng SGD/Adam như mạng bình thường.""",
      v=3, why="Hình hai đồ thị này là lời giải thích chuẩn cho câu hỏi 'reparameterization giúp gì', thường được yêu cầu vẽ lại hoặc mô tả trong bài thi."),
    S(29, "VAE: biến đổi trong không gian ẩn",
      """Cách diễn giải biến ẩn: giữ các chiều khác cố định, tăng hoặc giảm dần **một** chiều của $z$ rồi giải mã. Dãy mặt trên slide quay đầu từ trái sang phải khi chỉ một biến thay đổi, nghĩa là chiều đó đã học thuộc tính tư thế đầu (head pose). Mỗi chiều của $z$ mã hoá một đặc trưng ẩn có ý nghĩa; điều này chỉ làm được vì không gian ẩn của VAE liên tục.""", v=2),
    S(30, "VAE: tách rời các biến ẩn (disentanglement)",
      """Lưới mặt bên phải thay đổi hai chiều ẩn cùng lúc: trục ngang đổi tư thế đầu (head pose), trục dọc đổi nụ cười (smile). Hai thuộc tính thay đổi độc lập, đổi chiều này không làm hỏng chiều kia.

Lý tưởng là các biến ẩn hoàn toàn độc lập (không tương quan). Có thể thêm ràng buộc trên ma trận tương quan chéo để hệ số tương quan giữa các biến ẩn khác nhau xấp xỉ 0. Mục tiêu này gọi là **tách rời (disentanglement)**. Một biến thể chuẩn là $\\beta$-VAE: nhân số hạng KL với hệ số $\\beta > 1$ để ép mạnh hơn về prior có các chiều độc lập, đổi lại ảnh tái tạo mờ hơn.""",
      v=3, why="Disentanglement và beta-VAE là mở rộng tự nhiên của loss VAE; hiểu đánh đổi giữa trọng số KL và chất lượng tái tạo giúp chỉnh siêu tham số trong đồ án."),
    S(31, "Tóm tắt VAE",
      """Bốn ý của VAE: (1) hàm mục tiêu tái tạo cho phép học không cần nhãn (slide ghi "reproducible objective function", ý là hàm mục tiêu dựa trên tái tạo, reconstruction); (2) đổi tham số cho phép huấn luyện đầu-cuối; (3) diễn giải biến ẩn bằng cách thay đổi giá trị và quan sát; (4) sinh dữ liệu mới. Nhược điểm thường gặp: ảnh VAE hay bị mờ, đó là lý do chuyển sang GAN ở phần tiếp.""", v=2),
    S(32, "Phần 3: Mạng đối sinh (GANs)",
      "Slide chia phần sang mạng đối sinh (Generative Adversarial Networks, GAN; Goodfellow và cộng sự, 2014). GAN không tìm cách viết ra $p_{model}(x)$, mà học cách lấy mẫu từ nó qua một trò chơi giữa hai mạng.", v=1),
    S(33, "GAN: hai mạng đối đầu",
      """GAN gồm hai mạng nơ-ron đối nghịch:
- **Bộ sinh (generator) $G$**: nhận vector nhiễu $z$ (ô cam "noise") và biến nó thành dữ liệu giả $X_{fake}$ trông như thật, để đánh lừa bộ phân biệt.
- **Bộ phân biệt (discriminator) $D$**: nhận cả dữ liệu thật $X_{real}$ và dữ liệu giả, xuất ra $y$ là xác suất mẫu đó là thật.

Lecture note ví $G$ như người làm hàng giả, $D$ như chuyên gia thẩm định. Điểm khác VAE: $G$ không bao giờ nhìn thấy ảnh thật; nó chỉ học qua gradient mà $D$ truyền ngược về. Sau huấn luyện ta bỏ $D$, chỉ giữ $G$ để sinh ảnh từ $z$ ngẫu nhiên.""",
      v=3, why="Vai trò, đầu vào, đầu ra của G và D là kiến thức nền của mọi câu hỏi về GAN và của kiến trúc DCGAN trong đồ án."),
    S(34, "Trực giác GAN (1): bộ sinh tạo dữ liệu giả",
      "Chuỗi slide 34-51 minh hoạ GAN trên dữ liệu một chiều. Ở bước đầu, bộ sinh mới khởi tạo nên ba điểm giả (chấm hồng) rơi lung tung trên trục: hai điểm bên trái, một điểm bên phải.", v=1),
    S(35, "Trực giác GAN (2): bộ phân biệt nhìn dữ liệu giả",
      "Panel Discriminator bên trái xuất hiện và nhận đúng ba điểm giả do bộ sinh tạo ra.", v=1),
    S(36, "Trực giác GAN (3): thêm dữ liệu thật",
      "Bộ phân biệt giờ thấy thêm ba điểm thật (chấm xanh) nằm giữa trục, cạnh ba điểm giả. Nhiệm vụ của nó là phân biệt hai nhóm này.", v=1),
    S(37, "Trực giác GAN (4): bộ phân biệt bắt đầu dự đoán",
      "Khung đỏ cho biết đến lượt bộ phân biệt được huấn luyện. Đường nét đứt $P(real)=1$ là mức xác suất tối đa mà $D$ có thể gán cho một điểm.", v=1),
    S(38, "Trực giác GAN (5): dự đoán ban đầu còn lẫn",
      "Các cột xám là $D(x)$ tại từng điểm. Lúc đầu $D$ còn yếu: các điểm thật được gán cột cao hơn, nhưng điểm giả cũng vẫn nhận xác suất đáng kể.", v=1),
    S(39, "Trực giác GAN (6): bộ phân biệt tốt dần",
      "Sau vài bước cập nhật, cột ở ba điểm thật cao lên, cột ở các điểm giả thấp xuống: $D$ đang tách được thật với giả.", v=1),
    S(40, "Trực giác GAN (7): bộ phân biệt phân tách hoàn toàn",
      """Lúc này $D$ gán đúng $P(real)=1$ cho ba điểm thật và gần 0 cho các điểm giả. Đây là cái đích của $D$ trong hàm mục tiêu: $D(x)\\to 1$ với dữ liệu thật, $D(G(z))\\to 0$ với dữ liệu giả.""", v=2),
    S(41, "Trực giác GAN (8): đến lượt bộ sinh",
      "Khung đỏ chuyển sang Generator. Bộ sinh giờ \"thấy\" được vị trí dữ liệu thật thông qua tín hiệu của $D$ (thực tế là qua gradient của $D$, chứ $G$ không đọc trực tiếp ảnh thật).", v=1),
    S(42, "Trực giác GAN (9): bộ sinh chuẩn bị dịch chuyển",
      "Trạng thái giữ nguyên như slide trước: các điểm giả vẫn ở chỗ cũ, bộ sinh chuẩn bị cập nhật tham số để đẩy chúng về vùng mà $D$ cho là thật.", v=1),
    S(43, "Trực giác GAN (10): điểm giả tiến về dữ liệu thật",
      """Sau khi bộ sinh cập nhật, các điểm giả đã dịch vào gần ba điểm thật ở giữa trục. Bộ sinh đi theo hướng làm tăng $D(G(z))$, tức là chạy về vùng mà bộ phân biệt đang gán xác suất "thật" cao.""", v=2),
    S(44, "Trực giác GAN (11): bộ phân biệt nhìn lại",
      "Lượt của bộ phân biệt lần hai. Các cột cũ biến mất vì $D$ phải đánh giá lại với vị trí mới của điểm giả, giờ nằm sát dữ liệu thật.", v=1),
    S(45, "Trực giác GAN (12): phân biệt khó hơn",
      "Các cột mới cho thấy điểm giả sát bên cạnh dữ liệu thật nhận xác suất khá cao: bài toán của $D$ đã khó hơn hẳn so với vòng đầu.", v=1),
    S(46, "Trực giác GAN (13): bộ phân biệt điều chỉnh",
      "Bộ phân biệt cập nhật tiếp, hạ dần cột ở các điểm giả, giữ cột ở điểm thật sát mức 1.", v=1),
    S(47, "Trực giác GAN (14): ranh giới hẹp lại",
      "Kết thúc lượt của $D$: các cột ở điểm giả thấp hơn điểm thật nhưng khoảng cách đã nhỏ, vì hai nhóm điểm nằm rất gần nhau.", v=1),
    S(48, "Trực giác GAN (15): bộ sinh cải thiện lần nữa",
      "Lượt bộ sinh lần hai: các điểm giả co lại sát hơn vào cụm điểm thật.", v=1),
    S(49, "Trực giác GAN (16): điểm giả xen lẫn điểm thật",
      "Các điểm giả bắt đầu chồng lên điểm thật; nhìn trục số đã khó tách hai màu.", v=1),
    S(50, "Trực giác GAN (17): gần trùng phân phối thật",
      "Điểm giả gần như trùng vị trí với điểm thật. Phân phối sinh $p_g$ đang tiến về $p_{data}$.", v=1),
    S(51, "Trực giác GAN (18): tổng kết vòng lặp đối kháng",
      """Hai câu trên slide tóm tắt cả chuỗi hình: $D$ cố phân biệt thật và giả, $G$ cố làm dữ liệu giả tốt hơn để lừa $D$. Hai lượt luân phiên lặp lại cho tới khi điểm giả lẫn hẳn vào điểm thật (panel Generator). Ở điểm cân bằng lý tưởng $p_g = p_{data}$, $D$ không còn cách nào tốt hơn đoán $D(x)=1/2$ với mọi mẫu.""", v=2),
    S(52, "Huấn luyện GAN: trò chơi minimax",
      """GAN được huấn luyện đồng thời qua trò chơi minimax (minimax game):
$$\\min_{\\theta_g}\\max_{\\theta_d}\\Big[\\mathbb{E}_{x\\sim p_{data}}\\log D_{\\theta_d}(x) + \\mathbb{E}_{z\\sim p(z)}\\log\\big(1-D_{\\theta_d}(G_{\\theta_g}(z))\\big)\\Big]$$
- $D$ **tối đa** biểu thức: muốn $D(x)\\to 1$ (số hạng đầu về 0) và $D(G(z))\\to 0$ (số hạng sau về 0). Đây chính là binary cross-entropy với nhãn thật 1, giả 0, đổi dấu.
- $G$ **tối thiểu** biểu thức: $G$ không tác động được số hạng đầu, nên nó đẩy $D(G(z))\\to 1$.

Hai kết quả chuẩn từ bài báo gốc: với $G$ cố định, $D$ tối ưu là $D^*(x) = \\frac{p_{data}(x)}{p_{data}(x)+p_g(x)}$; thay vào thì $G$ tối thiểu hoá $2\\cdot JSD(p_{data}\\|p_g) - \\log 4$, đạt cực tiểu $-\\log 4 \\approx -1{,}386$ khi $p_g = p_{data}$ và lúc đó $D^*=1/2$ khắp nơi.

Lưu ý thực tế: đầu huấn luyện $D$ dễ thắng, $\\log(1-D(G(z)))$ bão hoà nên gradient cho $G$ rất nhỏ. Vì vậy người ta cho $G$ **tối đa** $\\log D(G(z))$ (dạng non-saturating), trong code chính là BCE của ảnh giả với nhãn "thật".""",
      v=3, why="Hàm mục tiêu minimax, ý nghĩa của từng số hạng và điểm cân bằng D = 1/2 là phần chắc chắn ra thi của GAN; mẹo non-saturating là cách mọi bản cài DCGAN dùng."),
    S(53, "Thuật toán huấn luyện GAN bằng SGD theo minibatch",
      """Đây là Algorithm 1 trong bài báo GAN gốc. Mỗi vòng lặp:
- Lặp $k$ bước cho $D$: lấy $m$ mẫu nhiễu $z^{(i)}$ và $m$ ảnh thật $x^{(i)}$, cập nhật $D$ bằng **đi lên** gradient của $\\frac{1}{m}\\sum_i[\\log D(x^{(i)}) + \\log(1-D(G(z^{(i)})))]$.
- Một bước cho $G$: lấy $m$ mẫu nhiễu mới, cập nhật $G$ bằng **đi xuống** gradient của $\\frac{1}{m}\\sum_i \\log(1-D(G(z^{(i)})))$.

Tác giả dùng $k=1$ (rẻ nhất) và momentum. Slide chép đúng bài báo nên ghi phân phối nhiễu là $p_g(z)$; ký hiệu rõ hơn là $p_z(z)$, vì $p_g$ thường để chỉ phân phối ảnh do $G$ sinh.

Khi cài **DCGAN** (Radford và cộng sự, 2015) cho MNIST như đồ án, vòng lặp giữ nguyên, chỉ thay kiến trúc theo các nguyên tắc của bài báo: bỏ pooling, $D$ dùng tích chập stride 2, $G$ dùng tích chập chuyển vị (transposed convolution) để phóng to; BatchNorm ở cả hai mạng (trừ lớp ra của $G$ và lớp vào của $D$); bỏ lớp kết nối đầy đủ ở giữa; $G$ dùng ReLU, lớp cuối Tanh; $D$ dùng LeakyReLU (độ dốc 0,2); Adam với tốc độ học 0,0002 và $\\beta_1=0{,}5$.""",
      v=3, why="Thuật toán luân phiên cập nhật D rồi G là khung của mọi vòng huấn luyện GAN; cùng các nguyên tắc DCGAN, đây là thứ cần nắm để cài và bảo vệ phần DCGAN trong đồ án."),
    S(54, "Biến đổi ảnh sang ảnh: dữ liệu có cặp và không cặp",
      """Bài toán dịch ảnh (image-to-image translation): biến ảnh miền $X$ thành ảnh miền $Y$. Hình trái là dữ liệu **có cặp (paired)**: mỗi bản phác hoạ giày $x_i$ đi kèm đúng ảnh chụp $y_i$. Hình phải là dữ liệu **không cặp (unpaired)**: một tập ảnh phong cảnh và một tập tranh Cézanne, không có tương ứng một-một. pix2pix dùng cho trường hợp có cặp, CycleGAN cho trường hợp không cặp.

(Số trang trong ảnh nhảy từ 53 lên 57 vì deck gốc đã lược bớt vài slide; nội dung không thiếu gì ở đây.)""", v=2),
    S(55, "pix2pix: GAN có điều kiện cho dữ liệu có cặp",
      """pix2pix huấn luyện một GAN có điều kiện (conditional GAN) để biến bản phác cạnh (edges) thành ảnh chụp. Hình minh hoạ:
- Trái: $G$ nhận bản phác $x$ và sinh $G(x)$; $D$ nhận **cặp** $\\{x, G(x)\\}$ và phải trả lời "fake".
- Phải: $D$ nhận cặp thật $\\{x, y\\}$ và phải trả lời "real".

Khác GAN không điều kiện: cả $G$ và $D$ đều **nhìn thấy bản phác đầu vào** (mũi tên nét đứt đưa $x$ sang $D$). Nhờ vậy $D$ không chỉ hỏi "ảnh này có thật không" mà hỏi "ảnh này có khớp với bản phác không". Trong bài báo gốc, loss của $G$ còn cộng thêm sai số L1 giữa $G(x)$ và $y$ để ảnh bám sát đích.""",
      v=3, why="Cách đưa điều kiện vào cả G và D là ý chính của mọi cGAN; câu 'D trong pix2pix nhận đầu vào gì' là câu hỏi thi điển hình."),
    S(56, "GAN có điều kiện (conditional GAN)",
      """Sơ đồ cGAN tổng quát: $G$ nhận nhiễu $Z$ cùng vector điều kiện $Y'$ (các thuộc tính male, black hair, blonde, make-up, sunglasses) và sinh ảnh giả $X'$. $D$ nhận ảnh thật $X$ với nhãn $Y$ của nó, hoặc ảnh giả $X'$ với điều kiện $Y'$, rồi trả lời Fake hay Real.

Hàm mục tiêu giống GAN gốc, chỉ thay $D(x)$ bằng $D(x|y)$ và $G(z)$ bằng $G(z|y)$. Thực tế điều kiện thường là one-hot nhãn được nối (concatenate) vào $z$ và vào đầu vào của $D$. Với MNIST, cGAN cho phép yêu cầu "sinh chữ số 7", điều GAN gốc không làm được.""",
      v=3, why="cGAN là cách kiểm soát nội dung sinh ra, mở rộng trực tiếp từ DCGAN trên MNIST; hiểu cách nối nhãn vào G và D là câu hỏi ứng dụng phổ biến."),
    S(57, "CycleGAN: dịch ảnh không cần cặp",
      """CycleGAN học chuyển đổi giữa hai miền khi dữ liệu không có cặp. Sơ đồ có hai bộ sinh: $G: X\\to Y$ và $F: Y\\to X$, cùng hai bộ phân biệt $D_X$, $D_Y$ kiểm tra ảnh có thuộc đúng miền không. Ví dụ dưới: ngựa thường thành ngựa vằn.

Chỉ có loss đối kháng thì $G$ có thể sinh một con ngựa vằn bất kỳ, không liên quan ảnh gốc. CycleGAN thêm **mất mát nhất quán chu trình (cycle consistency loss)**: dịch đi rồi dịch về phải được ảnh cũ,
$$F(G(x)) \\approx x, \\qquad G(F(y)) \\approx y$$
phạt bằng chuẩn L1 $\\|F(G(x))-x\\|_1 + \\|G(F(y))-y\\|_1$. Ràng buộc này buộc $G$ giữ nội dung (dáng ngựa, nền) và chỉ đổi đặc trưng của miền (vằn).""",
      v=3, why="Cycle consistency là ý tưởng duy nhất cần nhớ của CycleGAN và là câu phân biệt pix2pix với CycleGAN rất hay ra."),
    S(58, "Progressive GAN: tăng dần độ phân giải",
      """ProGAN của NVIDIA (Karras và cộng sự, ICLR 2018) huấn luyện lũy tiến: $G$ và $D$ bắt đầu ở độ phân giải **4×4**, ổn định rồi thêm lớp mới vào **cả hai** mạng để lên 8×8, 16×16... cho tới **1024×1024** (sơ đồ bên trái, theo trục "Training progresses"). Ảnh thật (Reals) đưa vào $D$ cũng được thu nhỏ đúng độ phân giải hiện tại.

Lý do hiệu quả: mạng học cấu trúc thô (bố cục khuôn mặt) trước khi phải lo chi tiết nhỏ, nên huấn luyện ổn định và nhanh hơn so với học thẳng ảnh lớn. Các khuôn mặt bên phải là kết quả 1024×1024.""",
      v=3, why="Huấn luyện từ thô đến tinh là ý chính của ProGAN, hay được hỏi kèm con số 4x4 tới 1024x1024 và là nền cho StyleGAN."),
    S(59, "Progressive GAN: kết quả",
      "Thêm các khuôn mặt độ phân giải cao do ProGAN sinh ra (Karras và cộng sự, ICLR 2018). Đây là những người không có thật; chất lượng đủ để nhầm với ảnh chụp.", v=1),
    S(60, "Bộ sinh theo phong cách (StyleGAN)",
      """StyleGAN (Karras và cộng sự, 2018) giữ cách huấn luyện của ProGAN nhưng đổi kiến trúc bộ sinh. Theo lecture note: $z$ đi qua một **mạng ánh xạ (mapping network)** MLP thành vector trung gian $w$ ít vướng víu hơn; $w$ được "tiêm" vào từng lớp của bộ sinh để điều khiển phong cách ở từng mức độ phân giải; thêm nhiễu ngẫu nhiên ở mỗi lớp để tạo chi tiết như tàn nhang, sợi tóc.

Ảnh trên slide là các khuôn mặt StyleGAN sinh ra, đủ mọi lứa tuổi, giới tính, phụ kiện; đây cũng là nguồn ảnh của trang whichfaceisreal ở slide 4.""",
      v=3, why="Mapping network và style injection là hai cải tiến làm nên StyleGAN, cũng là ví dụ tiêu biểu về không gian ẩn tách rời trong GAN."),
    S(61, "Trộn phong cách trong StyleGAN",
      """Hàng trên là ảnh nguồn (source), cột trái là ảnh đích (destination). Mỗi ô lấy phong cách **thô** (coarse styles: tư thế, dáng mặt, kính) của ảnh nguồn chép sang ảnh đích, còn màu da, tóc và các chi tiết mịn giữ theo đích. Vì $w$ được tiêm theo từng lớp, chỉ cần đổi $w$ ở các lớp độ phân giải thấp là đổi được thuộc tính thô.""", v=2),
    S(62, "Tổng kết bài",
      """Hai họ mô hình sinh của bài: **AE và VAE** học không gian ẩn ít chiều và lấy mẫu trong đó để dựng lại dữ liệu; VAE tối thiểu hàm mất mát tái tạo cộng KL (ELBO đổi dấu) và cần reparameterization. **GAN** cho bộ sinh và bộ phân biệt cạnh tranh qua bài toán minimax; ảnh sắc nét hơn VAE nhưng huấn luyện khó (sụp đổ mode, gradient biến mất, mất ổn định) và không có encoder để suy ra $z$ từ $x$.""", v=2),
    S(63, "Tài liệu tham khảo",
      "Bài dựa trên MIT 6.S191 (introtodeeplearning.com) và Stanford CS231n 2020, bài 11. Đọc thêm lecture note chương 9 cho phần thuật ngữ tiếng Việt và các khó khăn khi huấn luyện GAN.", v=1),
]

QUESTIONS = [
    Q("Encoder của một VAE cho $\\mu = 2$, $\\sigma = 0{,}5$ ở một chiều ẩn, và lần lấy mẫu này được $\\epsilon = -1$. Theo thủ thuật đổi tham số, $z$ bằng bao nhiêu?",
      "1,5", ["1,0", "2,5", "1,75"],
      "$z = \\mu + \\sigma\\epsilon = 2 + 0{,}5\\cdot(-1) = 1{,}5$. Đáp án 1,75 là nhầm $\\sigma$ với phương sai ($\\sigma^2 = 0{,}25$); 2,5 là quên dấu của $\\epsilon$.",
      slide=26, chk="abs((2 + 0.5*(-1)) - 1.5) < 1e-9"),
    Q("Một chiều ẩn của VAE có $\\mu = 1$, $\\sigma = 1$, prior $\\mathcal{N}(0,1)$. Số hạng KL của chiều này, $\\frac{1}{2}(\\mu^2+\\sigma^2-1-\\log\\sigma^2)$, bằng bao nhiêu?",
      "0,5", ["0", "1", "1,5"],
      "$\\frac{1}{2}(1+1-1-\\log 1) = 0{,}5$. KL chỉ bằng 0 khi $\\mu=0$ và $\\sigma=1$, tức phân phối mã hoá trùng prior.",
      slide=22, chk="abs(0.5*(1**2 + 1**2 - 1 - log(1**2)) - 0.5) < 1e-9"),
    Q("Ở điểm cân bằng lý tưởng của GAN ($p_g = p_{data}$, $D(x) = 1/2$ với mọi $x$), giá trị hàm mục tiêu $V(D,G)$ xấp xỉ bằng bao nhiêu?",
      "-1,386 (tức -log 4)", ["0 (tức log 1)", "-0,693 (tức -log 2)", "+1,386 (tức log 4)"],
      "$V = \\log\\frac{1}{2} + \\log(1-\\frac{1}{2}) = -2\\log 2 = -\\log 4 \\approx -1{,}386$. Đáp án $-\\log 2$ chỉ tính một số hạng.",
      slide=52, chk="abs((log(0.5) + log(1 - 0.5)) - (-1.386)) < 1e-3"),
    Q("Với một ảnh thật, $D(x) = 0{,}8$; với một ảnh giả, $D(G(z)) = 0{,}2$. Hàm mất mát của bộ phân biệt (BCE, bằng $-[\\log D(x) + \\log(1-D(G(z)))]$) xấp xỉ bằng bao nhiêu?",
      "0,446", ["0,223", "1,833", "0,916"],
      "$-(\\log 0{,}8 + \\log 0{,}8) = -2\\log 0{,}8 \\approx 0{,}446$. Đáp án 1,833 là dùng nhầm $\\log 0{,}2$ cho ảnh giả thay vì $\\log(1-0{,}2)$; 0,223 chỉ tính một số hạng.",
      slide=53, chk="abs(-(log(0.8) + log(1 - 0.2)) - 0.446) < 1e-3"),
    Q("Autoencoder nén ảnh MNIST 28×28 xuống vector ẩn 32 chiều. Tỉ lệ nén (số chiều đầu vào chia số chiều ẩn) là bao nhiêu?",
      "24,5", ["28", "32", "0,875"],
      "Ảnh có $28\\cdot 28 = 784$ điểm ảnh, $784/32 = 24{,}5$. Đáp án 28 là quên rằng ảnh có hai chiều; 0,875 là lấy $28/32$.",
      slide=13, chk="28*28/32 == 24.5"),
    Q("Vì sao VAE cần thủ thuật đổi tham số $z = \\mu + \\sigma\\odot\\epsilon$?",
      "Phép lấy mẫu ngẫu nhiên chặn gradient về encoder; tách nhiễu ra thì z là hàm khả vi của mu, sigma",
      ["Để giảm số chiều của z xuống thấp hơn số chiều của mu và sigma khi giải mã",
       "Để số hạng KL có dạng đóng, nếu không thì KL không tính được trên GPU",
       "Để decoder nhận trực tiếp mu thay vì một mẫu, giúp ảnh tái tạo nét hơn"],
      "Lấy mẫu $z\\sim\\mathcal{N}(\\mu,\\sigma^2)$ không khả vi theo $\\mu,\\sigma$; viết lại thì tính ngẫu nhiên nằm ở $\\epsilon$ và gradient đi qua phép cộng, nhân. KL dạng đóng là nhờ giả định Gauss, không phải nhờ đổi tham số.",
      slide=28),
    Q("Huấn luyện VAE mà chỉ giữ số hạng KL, bỏ hẳn sai số tái tạo, thì không gian ẩn trông thế nào?",
      "Mọi mã dồn về prior quanh gốc, các lớp trộn lẫn, mã không mang thông tin về đầu vào",
      ["Các lớp tách thành cụm rời rạc có khoảng trống lớn, giống autoencoder thường",
       "Mạng ghi nhớ từng ảnh huấn luyện nên tái tạo hoàn hảo nhưng không sinh được ảnh mới",
       "Không gian ẩn vẫn tốt như khi dùng đủ hai số hạng, chỉ hội tụ chậm hơn"],
      "Hình giữa slide 23: chỉ KL thì $q(z|x)$ trùng $\\mathcal{N}(0,I)$ với mọi $x$, các màu trộn lẫn. Cụm rời rạc là trường hợp chỉ có sai số tái tạo.",
      slide=23),
    Q("Trong hàm mục tiêu $\\min_G\\max_D V(D,G)$ của GAN, bộ phân biệt $D$ muốn đạt điều gì?",
      "D(x) tiến tới 1 với dữ liệu thật và D(G(z)) tiến tới 0 với dữ liệu giả",
      ["D(x) tiến tới 0 với dữ liệu thật và D(G(z)) tiến tới 1 với dữ liệu giả",
       "D(x) và D(G(z)) cùng tiến tới 1/2 để giữ cân bằng với bộ sinh",
       "D(G(z)) tiến tới 1 để bộ sinh nhận được gradient lớn"],
      "$D$ tối đa $\\log D(x) + \\log(1-D(G(z)))$, đạt lớn nhất khi $D(x)=1$ và $D(G(z))=0$. $D=1/2$ là trạng thái cân bằng khi $G$ đã hoàn hảo, không phải mục tiêu của $D$; đẩy $D(G(z))\\to 1$ là mục tiêu của $G$.",
      slide=52),
    Q("Điểm khác biệt chính giữa CycleGAN và pix2pix là gì?",
      "CycleGAN học từ dữ liệu không cặp nhờ mất mát nhất quán chu trình F(G(x)) ≈ x",
      ["CycleGAN dùng một bộ sinh, pix2pix dùng hai bộ sinh và hai bộ phân biệt",
       "CycleGAN cần dữ liệu có cặp, pix2pix học được từ hai tập ảnh không cặp",
       "CycleGAN bỏ bộ phân biệt, chỉ dùng sai số L1 giữa ảnh dịch và ảnh đích"],
      "pix2pix cần cặp $\\{x, y\\}$; CycleGAN dùng hai bộ sinh $G, F$, hai bộ phân biệt $D_X, D_Y$ và ràng buộc dịch đi rồi dịch về phải ra ảnh cũ.",
      slide=57),
    Q("Hiện tượng sụp đổ mode (mode collapse) khi huấn luyện GAN là gì?",
      "Bộ sinh chỉ tạo ra một vài kiểu mẫu lừa được D thay vì phủ hết sự đa dạng của dữ liệu",
      ["Bộ phân biệt quá giỏi nên gradient trả về bộ sinh gần bằng 0 và G ngừng học",
       "Hàm mất mát dao động mạnh và hai mạng phá hoại lẫn nhau thay vì cùng tiến bộ",
       "Không gian ẩn bị dồn về prior nên các ảnh sinh ra đều mờ như ảnh của VAE"],
      "Theo lecture note mục 9.4.2, mode collapse là G chỉ sinh ít loại mẫu (ví dụ chỉ chữ số 1 trên MNIST). Gradient biến mất và mất ổn định là hai khó khăn khác.",
      slide=62),
]
