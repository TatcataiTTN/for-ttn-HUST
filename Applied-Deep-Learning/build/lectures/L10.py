# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 26, 27: chú thích "cửa sổ kích thươc 2" thiếu dấu, đúng là "kích thước".
# LỖI NGUỒN: slide 31: "the context vector fo the kth in V" đúng là "of the k-th word in V".
# LỖI NGUỒN: slide 33: J_t ở đây là hàm cần CỰC ĐẠI (log-likelihood dạng lấy mẫu âm), ngược chiều với J ở slide 28 là hàm mất mát cần cực tiểu; muốn dùng làm loss phải đổi dấu.
# LỖI NGUỒN: slide 43: "normaly" đúng là "normally".
# LỖI NGUỒN: slide 44: dòng "Usually 25-1000 dimensions (equivalent to" bị cắt chữ, lớp chữ cho biết là "word2vec)".
# LỖI NGUỒN: slide 47, 48: code theo API gensim 3.x; từ gensim 4.0 phải viết model.wv['topic'], model.wv.most_similar(...), model.epochs (không còn model.iter), tham số kích thước là vector_size.
# LỖI NGUỒN: lecture note Chương 8, công thức (8.5) thiếu dấu trừ trong log sigma(-u^T v_c) của mẫu âm; công thức (8.6) của GloVe thiếu bình phương và dấu trừ trước log X_ij. Slide 33 và 45 ghi đúng.
from lec_lib import S, Q

LECTURE = dict(
    id="L10", title="Xử lý ngôn ngữ tự nhiên và word embedding", en_title="NLP and Word Embeddings",
    note="HocSau_Chuong08_Ung_dung_hoc_sau_trong_xu_ly_ngon_ngu_tu_nhien.pdf",
    note_pages="Chương 8, mục 8.1 (tổng quan XLNNTN), 8.2 (biểu diễn từ và văn bản), 8.3 (word2vec, skip-gram, CBOW, GloVe)",
    intro="""Bài gồm ba phần: slide 3-15 điểm qua các bài toán và mức phân tích của xử lý ngôn ngữ tự nhiên; slide 16-45 là phần chính, đi từ WordNet và one-hot tới biểu diễn từ bằng vector dày (word2vec skip-gram, CBOW, lấy mẫu âm), ma trận đồng xuất hiện, SVD và GloVe; slide 46-51 giới thiệu thư viện Gensim và các mô hình tiền huấn luyện.
Học xong cần giải thích được vì sao one-hot không đo được độ tương đồng, viết được hàm mục tiêu và công thức softmax $P(o|c)$ của word2vec, sinh được cặp huấn luyện skip-gram, dựng được ma trận đồng xuất hiện theo cửa sổ và nêu được ý của hàm mất mát GloVe.
Phần hay ra thi: số tham số $2dV$, vì sao cần lấy mẫu âm, phân biệt skip-gram với CBOW, phép tương tự king - man + woman, và công thức GloVe.""",
)

SLIDES = [
    S(1, "Bìa: Học sâu cho xử lý ngôn ngữ tự nhiên, word embedding",
      "Bài 10 chuyển sang dữ liệu văn bản. Câu hỏi xuyên suốt: làm sao biến một từ thành một vector số để mạng nơ-ron xử lý được, mà vector đó vẫn giữ được nghĩa của từ.", v=1),
    S(2, "Dàn ý bài học",
      "Ba phần: tổng quan về xử lý ngôn ngữ tự nhiên, biểu diễn từ và văn bản (phần trọng tâm, gồm word2vec và GloVe), rồi các mô hình NLP tiền huấn luyện để dùng ngay.", v=1),
    S(3, "Phần 1: Tổng quan về xử lý ngôn ngữ tự nhiên",
      "Slide chia phần. Phần này điểm nhanh các bài toán NLP để thấy biểu diễn từ là nền móng chung của tất cả.", v=1),
    S(4, "Xử lý ngôn ngữ tự nhiên là gì",
      """Xử lý ngôn ngữ tự nhiên (natural language processing, NLP; lecture note viết tắt XLNNTN) là nhánh của trí tuệ nhân tạo nghiên cứu tương tác giữa máy tính và ngôn ngữ của con người.

Mục tiêu là để máy đọc, hiểu và rút ra ý nghĩa từ văn bản hay lời nói. Khó ở chỗ ngôn ngữ nhập nhằng: cùng một từ có nhiều nghĩa, cùng một ý có nhiều cách nói.""", v=2),
    S(5, "Các mức phân tích trong NLP",
      """Slide xếp các mức phân tích từ thấp lên cao:
- **Morphology (hình thái học)**: từ được cấu tạo thế nào, tiền tố, hậu tố.
- **Syntax (cú pháp)**: quan hệ ngữ pháp giữa các từ, cụm từ.
- **Semantics (ngữ nghĩa)**: nghĩa của từ, cụm từ, câu.
- **Discourse (diễn ngôn)**: quan hệ giữa các câu, các ý.
- **Pragmatic (thực chứng)**: mục đích của phát ngôn, cách dùng ngôn ngữ khi giao tiếp.
- **World knowledge (tri thức thế giới)**: hiểu biết ngầm về thế giới mà người nói mặc định người nghe có.

Càng lên cao càng cần ngữ cảnh rộng và càng khó tự động hoá.""", v=2),
    S(6, "Các ứng dụng của NLP",
      "Danh sách ứng dụng: nhận dạng giọng nói, khai phá văn bản (phân cụm, phân lớp, tóm tắt, mô hình hoá chủ đề, hỏi đáp), gia sư ngôn ngữ (sửa ngữ pháp, chính tả) và dịch máy. Mọi ứng dụng này đều cần bước đầu tiên giống nhau: biểu diễn từ thành vector.", v=1),
    S(7, "Ví dụ ứng dụng: dịch máy",
      "Ảnh chụp Google Dịch chuyển một đoạn tiếng Anh về NLP trong y tế sang tiếng Việt. Dịch máy (machine translation) dùng mô hình chuỗi sang chuỗi, sẽ học kỹ ở bài sau; bài này lo phần biểu diễn từ làm đầu vào cho các mô hình đó.", v=1),
    S(8, "Ví dụ ứng dụng: hệ thống hội thoại",
      "Bên trái là trợ lý ảo Siri trả lời câu hỏi đùa, bên phải là Google trả lời thẳng câu hỏi \"who is the director of interstellar\" bằng thẻ Christopher Nolan thay vì chỉ trả danh sách trang web. Đây là chatbot, trợ lý ảo và hỏi đáp tự động.", v=1),
    S(9, "Ví dụ ứng dụng: trích xuất thông tin",
      "Thẻ Google Knowledge Graph về phim Interstellar (2014) và hộp thông tin Wikipedia về University of Virginia là kết quả của trích xuất thông tin (information extraction): từ văn bản tự do rút ra các trường có cấu trúc như đạo diễn, ngày phát hành, năm thành lập 1819.", v=1),
    S(10, "Tách từ (tokenization)",
      """Tách từ (tokenization) chia văn bản thành câu rồi thành từ (token). Ví dụ trên slide tách được hai câu, câu thứ nhất thành There + was + an + earthquake + near + D.C.

Cái khó nằm ở dấu chấm: dấu chấm trong "D.C." và "etc." không phải dấu hết câu. Câu thứ hai tách "I've" thành "I" + "ve"; các bộ tách từ thường giữ dấu nháy, cho ra "I" + "'ve". Với tiếng Việt còn khó hơn vì một từ có thể gồm nhiều âm tiết ("học sâu").""", v=2),
    S(11, "Gán nhãn từ loại (POS tagging)",
      """Gán nhãn từ loại (part-of-speech tagging) xác định từ loại của từng từ. Câu "A dog is chasing a boy on the playground" được gán Det, Noun, Aux, Verb, Det, Noun, Prep, Det, Noun.

Bài toán không tầm thường vì một từ có thể mang nhiều từ loại tuỳ ngữ cảnh, ví dụ "chasing" có thể là động từ hoặc danh động từ.""", v=2),
    S(12, "Phân tích cú pháp (syntactic parsing)",
      """Phân tích cú pháp dựng cây ngữ pháp cho câu dựa trên nhãn từ loại ở slide trước. Đọc cây từ trên xuống: Det + Noun ghép thành Noun Phrase "A dog"; Aux + Verb thành Complex Verb "is chasing"; Prep + Noun Phrase thành Prep Phrase "on the playground"; các cụm gộp dần thành Verb Phrase và cuối cùng là Sentence.

Cây cú pháp cho biết ai làm gì với ai: "a dog" là chủ ngữ, "a boy" là tân ngữ.""", v=2),
    S(13, "Nhận diện thực thể có tên (NER)",
      """Nhận diện thực thể có tên (named entity recognition) tìm các cụm từ là tên riêng và phân vào loại định trước: người, tổ chức, địa điểm, thời gian, số lượng, tiền tệ.

Trong câu ví dụ, "Board of Visitors" (đỏ) là tổ chức, "U.S." (vàng) là địa điểm, ba tên Thomas Jefferson, James Madison, James Monroe (đen) là người. NER thường được làm như bài toán gán nhãn chuỗi, giống POS tagging.""", v=2),
    S(14, "Trích rút quan hệ (relation extraction)",
      """Trích rút quan hệ xác định quan hệ giữa các thực thể đã nhận diện ở slide trước. Từ cùng câu đó, ta rút được hai bộ ba: Thomas Jefferson Is_Member_Of Board of Visitors, và Thomas Jefferson Is_President_Of U.S.

Lecture note gọi đây là phân tích ngữ nghĩa ở mức nông: chỉ lấy các quan hệ cục bộ, chưa biểu diễn toàn bộ nghĩa câu.""", v=2),
    S(15, "Phân tích ngữ nghĩa (semantic parsing)",
      """Phân tích ngữ nghĩa ở mức sâu chuyển cả câu thành biểu thức logic. Câu ví dụ thành: tồn tại $x$ sao cho Is_Person($x$), Is_President_Of($x$, 'U.S.') và Is_Member_Of($x$, 'Board of Visitors').

Khác với slide 14, biểu thức này dùng được cho suy diễn logic, ví dụ trả lời câu hỏi "có tổng thống Mỹ nào trong Board of Visitors không".""", v=2),
    S(16, "Phần 2: Biểu diễn từ và văn bản",
      "Slide chia phần, mở phần trọng tâm của bài: biểu diễn mỗi từ bằng một vector sao cho các từ gần nghĩa có vector gần nhau.", v=1),
    S(17, "WordNet: từ điển đồng nghĩa và thượng vị",
      """Cách cổ điển để máy \"biết nghĩa\" là dùng WordNet: một mạng từ gồm các tập đồng nghĩa (synset) và quan hệ thượng vị (hypernym, khái niệm bao trùm).

Bên trái, code NLTK liệt kê các synset chứa "good": danh từ (goodness, commodity), tính từ (estimable, honorable, beneficial, just), trạng từ (well, thoroughly). Bên phải là chuỗi thượng vị của "panda": procyonid, carnivore, placental, mammal, vertebrate,... cho tới entity.""", v=2),
    S(18, "Nhược điểm của WordNet",
      """WordNet có nhiều hạn chế:
- Thiếu sắc thái: "sacrifice" được coi đồng nghĩa với "death", nhưng chỉ đúng trong vài ngữ cảnh.
- Thiếu nghĩa mới: từ công nghệ, tiếng lóng giới trẻ không được cập nhật.
- Phụ thuộc chủ quan của người soạn, tốn nhiều công sức xây và sửa.
- Không tính được độ tương đồng định lượng giữa hai từ.

Điểm cuối là lý do chính để chuyển sang biểu diễn vector.""", v=2),
    S(19, "Biểu diễn one-hot",
      """Biểu diễn one-hot (one-hot encoding) coi mỗi từ là một ký hiệu rời rạc: vector có độ dài bằng kích thước từ điển $V$, một vị trí bằng 1 (chỉ số của từ đó), mọi vị trí khác bằng 0.

Trên slide từ điển có 15 từ: "motel" có số 1 ở vị trí 11, "hotel" có số 1 ở vị trí 8. Cách này dễ làm, không cần học gì, và chính là đầu vào của lớp embedding ở các mô hình về sau: nhân vector one-hot với ma trận trọng số tương đương lấy ra một hàng của ma trận.""",
      v=3, why="One-hot là điểm xuất phát của mọi phương pháp biểu diễn từ và là đầu vào của skip-gram/CBOW ở slide 31, 37; nhược điểm của nó là lý do word embedding ra đời."),
    S(20, "Nhược điểm one-hot: không đo được tương đồng",
      """Khi người dùng tìm "Hanoi hotel", ta muốn trả cả kết quả "Hanoi motel" vì hai từ gần nghĩa. Nhưng với one-hot, tích vô hướng của hai vector khác nhau luôn bằng 0: số 1 nằm ở hai vị trí khác nhau nên không bao giờ nhân trùng.

Nói cách khác, mọi cặp từ khác nhau đều trực giao, độ tương đồng cosine bằng 0. "hotel" cách "motel" đúng bằng "hotel" cách "banana". Biểu diễn này không chứa chút thông tin nào về nghĩa.""",
      v=3, why="Câu hỏi \"vì sao one-hot không biểu diễn được quan hệ gần nghĩa\" rất hay gặp; câu trả lời chuẩn là các vector one-hot đôi một trực giao."),
    S(21, "Nhược điểm one-hot: vector quá dài",
      """Nhược điểm thứ hai là kích thước: vector dài bằng từ điển. Slide nêu ví dụ: ngôn ngữ hằng ngày khoảng 20K từ, dịch máy 50K, khoa học vật liệu 500K, Google web crawl 13M từ.

Hai hướng giải quyết: dựa vào WordNet (đã thấy là không hoàn hảo), hoặc **học** cách mã hoá độ tương đồng ngay trong vector. Phần còn lại của bài đi theo hướng thứ hai.""", v=2),
    S(22, "Biểu diễn từ bằng ngữ cảnh",
      """Ý tưởng nền của mọi word embedding là ngữ nghĩa phân bố (distributional semantics): nghĩa của một từ được quyết định bởi các từ hay xuất hiện gần nó. Câu nổi tiếng của J. R. Firth (1957): "You shall know a word by the company it keeps".

Ngữ cảnh của một từ là tập các từ nằm trong một cửa sổ kích thước cố định quanh nó. Ba dòng phía dưới cho thấy "banking" đi cùng "debt", "crises", "regulation", "system". Gom mọi ngữ cảnh như vậy lại, ta dựng được nghĩa của "banking" mà không cần ai định nghĩa bằng tay.""",
      v=3, why="Giả thuyết phân bố là cơ sở lý thuyết của word2vec, GloVe và cả các mô hình ngôn ngữ hiện đại; đề hay hỏi ý tưởng này bằng lời."),
    S(23, "Vector từ (word vector) dày",
      """Mỗi từ được biểu diễn bằng một vector dày (dense vector), số chiều nhỏ (vài chục tới vài trăm), mọi thành phần đều khác 0 và là số thực. Yêu cầu: từ nào hay xuất hiện trong ngữ cảnh giống nhau thì vector giống nhau.

Ví dụ trên slide, "banking" là vector 8 chiều (0,286; 0,792; -0,177; ...). Từng chiều không có nghĩa riêng dễ đọc; nghĩa nằm ở vị trí tương đối giữa các vector. Các tên gọi word vector, word embedding (nhúng từ), word representation là một.

So với one-hot: one-hot dài $V$ và thưa, vector từ ngắn $d \\ll V$ và dày.""",
      v=3, why="Định nghĩa word embedding và sự khác biệt thưa/dày, $V$ chiều/$d$ chiều so với one-hot là kiến thức nền cho mọi bài NLP sau."),
    S(24, "Trực quan hoá vector từ",
      """Bên trái là vector 9 chiều của "expect" (các số chỉ để minh hoạ, trùng với vector "banking" ở slide trước). Bên phải là các vector từ chiếu xuống 2 chiều: các dạng của "to be" (be, is, are, was, were, being, been) nằm sát nhau, "have/has/had" một cụm, các động từ "give, keep, make, get, take" một cụm.

Không ai dạy mô hình ngữ pháp; các cụm này tự hiện ra chỉ từ việc học theo ngữ cảnh.""", v=2),
    S(25, "Word2vec: ý tưởng",
      """Word2vec (Mikolov et al. 2013) là phương pháp học vector từ từ một kho văn bản lớn (corpus). Các bước:
- Mỗi từ trong từ điển cố định có một vector, khởi tạo ngẫu nhiên.
- Duyệt từng vị trí $t$ trong văn bản; tại đó có một **từ trung tâm** $c$ (center) và các **từ ngữ cảnh bên ngoài** $o$ (outside).
- Dùng độ tương đồng của vector $c$ và $o$ để tính xác suất $o$ xuất hiện khi có $c$ (hoặc ngược lại).
- Chỉnh các vector để xác suất này lớn nhất.

Đây là bài toán tự giám sát: nhãn chính là các từ có sẵn trong văn bản, không cần gán nhãn tay.""",
      v=3, why="Đây là tóm tắt word2vec hay được hỏi dưới dạng \"trình bày ý tưởng word2vec\"; các bước dẫn thẳng tới hàm mục tiêu ở slide 28-29."),
    S(26, "Word2vec: ví dụ cửa sổ kích thước 2",
      """Từ trung tâm ở vị trí $t$ là "into". Với cửa sổ kích thước 2, các từ ngữ cảnh là hai từ bên trái (problems, turning) và hai từ bên phải (banking, crises).

Mô hình cần tính bốn xác suất $P(w_{t-2}|w_t)$, $P(w_{t-1}|w_t)$, $P(w_{t+1}|w_t)$, $P(w_{t+2}|w_t)$, tức xác suất thấy "problems", "turning", "banking", "crises" khi biết từ trung tâm là "into". Mục tiêu huấn luyện là làm các xác suất này cao. Lưu ý chú thích trên hình ghi "kích thươc", đúng là "kích thước".""",
      v=3, why="Hình này định nghĩa chính xác từ trung tâm, từ ngữ cảnh và cửa sổ $m$; đề thường cho một câu và cửa sổ rồi hỏi các cặp (trung tâm, ngữ cảnh)."),
    S(27, "Word2vec: trượt sang vị trí kế tiếp",
      "Cửa sổ trượt sang phải một từ: giờ từ trung tâm là \"banking\", ngữ cảnh là turning, into (trái) và crises, as (phải). Lặp lại cho mọi vị trí $t=1..T$ trong corpus, mỗi vị trí đóng góp $2m$ xác suất vào hàm mục tiêu.", v=2),
    S(28, "Word2vec: hàm mục tiêu",
      """Gom mọi xác suất ở slide 26-27 lại. Hàm hợp lý (likelihood) là tích theo mọi vị trí $t$ và mọi từ ngữ cảnh trong cửa sổ bán kính $m$:
$$L(\\theta)=\\prod_{t=1}^{T}\\prod_{-m\\le j\\le m,\\ j\\ne 0}P(w_{t+j}\\mid w_t;\\theta)$$
Tích của hàng triệu xác suất nhỏ sẽ tràn số dưới, nên ta lấy log, đổi dấu và chia trung bình cho $T$ để được hàm mất mát (loss function):
$$J(\\theta)=-\\frac{1}{T}\\log L(\\theta)=-\\frac{1}{T}\\sum_{t=1}^{T}\\sum_{-m\\le j\\le m,\\ j\\ne 0}\\log P(w_{t+j}\\mid w_t;\\theta)$$
Cực tiểu $J$ tương đương cực đại $L$; đây đúng là negative log-likelihood, cùng họ với cross-entropy đã gặp ở bài phân loại. Chú ý điều kiện $j\\ne 0$: không dự đoán chính từ trung tâm.""",
      v=3, why="Công thức hàm mục tiêu word2vec là câu hỏi viết công thức kinh điển; cần nhớ cả hai tầng tổng, điều kiện $j\\ne 0$ và lý do lấy log, chia $T$."),
    S(29, "Word2vec: tính P(o|c) bằng softmax",
      """Để tính $P(w_{t+j}|w_t)$, mỗi từ $w$ có **hai** vector: $v_w$ khi $w$ là từ trung tâm, $u_w$ khi $w$ là từ ngữ cảnh. Với từ trung tâm $c$ và từ ngữ cảnh $o$:
$$P(o\\mid c)=\\frac{\\exp(u_o^{T}v_c)}{\\sum_{w\\in V}\\exp(u_w^{T}v_c)}$$
Tích vô hướng $u_o^T v_c$ đo độ giống nhau: càng lớn thì $o$ càng hợp làm ngữ cảnh của $c$. Hàm exp biến mọi điểm thành số dương, mẫu số chuẩn hoá để tổng xác suất trên toàn từ điển bằng 1.

Đây chính là softmax: góc dưới slide nhắc lại ví dụ đầu ra (1,3; 5,1; 2,2; 0,7; 1,1) qua softmax thành (0,02; 0,90; 0,05; 0,01; 0,02), giá trị lớn nhất 5,1 chiếm 90% xác suất. Dùng hai vector cho mỗi từ giúp tối ưu dễ hơn; cuối cùng thường lấy $v$ hoặc trung bình $u$ và $v$ làm vector từ.""",
      v=3, why="Công thức softmax $P(o|c)$ là trái tim của word2vec, xuất hiện lại ở slide 33 khi giải thích vì sao phải lấy mẫu âm; đề hay cho vài tích vô hướng rồi bắt tính xác suất."),
    S(30, "Word2vec: tham số và huấn luyện bằng SGD",
      """Tham số $\\theta$ là toàn bộ vector $v$ (từ aardvark tới zebra) xếp chồng lên toàn bộ vector $u$. Có $V$ từ, mỗi từ hai vector $d$ chiều, nên $\\theta\\in\\mathbb{R}^{2dV}$. Ví dụ $V=10\\,000$, $d=300$ cho $2\\cdot 300\\cdot 10\\,000=6$ triệu tham số.

Huấn luyện bằng SGD: $\\theta^{new}=\\theta^{old}-\\alpha\\nabla_\\theta J(\\theta)$, với $\\alpha$ là tốc độ học. Hình bên phải là đường đi của gradient descent trên mặt $z=x^2+2y^2$, tiến dần về cực tiểu. Thực tế mỗi bước chỉ lấy một cửa sổ (hoặc một lô nhỏ), nên gradient rất thưa: chỉ vector của các từ có mặt trong cửa sổ được cập nhật.""",
      v=3, why="Câu tính số tham số $2dV$ rất dễ ra thi (hay quên hệ số 2 do mỗi từ có hai vector)."),
    S(31, "Skip-gram: kiến trúc mạng",
      """Skip-gram viết word2vec thành một mạng nơ-ron ba tầng (hình bên phải):
- Tầng vào: vector one-hot $V$ chiều của từ trung tâm $x_k$.
- Tầng ẩn: $N$ chiều, không có hàm kích hoạt. Ma trận $W_{V\\times N}$; vì đầu vào là one-hot nên $h$ chính là hàng thứ $k$ của $W$, tức vector trung tâm $v_c$.
- Tầng ra: $C$ khối, mỗi khối $V$ chiều ứng với một vị trí ngữ cảnh, đều dùng chung ma trận $W'_{N\\times V}$ rồi qua softmax. Cột thứ $k$ của $W'$ là vector ngữ cảnh $u$ của từ thứ $k$.

Hai ma trận được khởi tạo ngẫu nhiên. Sau huấn luyện, $W$ chính là bảng word embedding. Slide ghi "fo the kth", đúng là "of the k-th word".""",
      v=3, why="Ánh xạ \"hàng của W = vector trung tâm, cột của W' = vector ngữ cảnh\" và kích thước các ma trận là câu hỏi kiến trúc quen thuộc."),
    S(32, "Skip-gram: sinh mẫu huấn luyện",
      """Bảng minh hoạ cách skip-gram tạo dữ liệu từ câu "The quick brown fox jumps over the lazy dog" với cửa sổ 2. Từ trung tâm tô xanh, mỗi từ trong cửa sổ tạo một cặp (trung tâm, ngữ cảnh):
- "The" ở đầu câu chỉ có 2 cặp: (the, quick), (the, brown).
- "quick" có 3 cặp vì bên trái chỉ còn một từ.
- "brown" và "fox" có đủ 4 cặp.

Cả câu 9 từ cho $2+3+4\\cdot 5+3+2=30$ cặp. Mỗi cặp là một mẫu phân loại: vào là từ trung tâm, nhãn là từ ngữ cảnh. Cặp xuất hiện càng nhiều trong corpus thì mô hình càng học xác suất cao cho nó.""",
      v=3, why="Đề hay cho một câu ngắn và kích thước cửa sổ rồi hỏi số cặp huấn luyện; nhớ các từ ở đầu, cuối câu có ít cặp hơn."),
    S(33, "Skip-gram: lấy mẫu âm (negative sampling)",
      """Vấn đề: mẫu số softmax $\\sum_{w\\in V}\\exp(u_w^Tv_c)$ phải cộng qua cả từ điển, chi phí $O(V)$ cho **mỗi** cặp huấn luyện; với $V$ hàng trăm nghìn thì quá chậm.

Lấy mẫu âm (negative sampling) đổi bài toán softmax $V$ lớp thành vài bài phân loại nhị phân: cặp thật $(c,o)$ phải có $\\sigma(u_o^Tv_c)$ gần 1, còn $K$ từ ngẫu nhiên $j$ (mẫu âm) phải có $\\sigma(u_j^Tv_c)$ gần 0, tức $\\sigma(-u_j^Tv_c)$ gần 1:
$$J_t(\\theta)=\\log\\sigma(u_o^Tv_c)+\\sum_{i=1}^{K}\\mathbb{E}_{j\\sim P(w)}\\left[\\log\\sigma(-u_j^Tv_c)\\right]$$
Chú ý dấu: $J_t$ ở đây là đại lượng cần **cực đại**, ngược chiều với $J$ ở slide 28; muốn dùng làm loss thì lấy $-J_t$.

Mẫu âm rút theo $P(w)=U(w)^{3/4}/Z$, với $U(w)$ là phân phối unigram (tần suất từ) và $Z$ chuẩn hoá. Luỹ thừa 3/4 làm phân phối bớt nhọn: từ hiếm được rút nhiều hơn so với tần suất gốc, từ quá phổ biến như "the" bớt áp đảo. Chi phí mỗi cặp chỉ còn $O(K)$, với $K$ cỡ 5 đến 20.""",
      v=3, why="Vì sao cần lấy mẫu âm, công thức với $\\sigma(-u_j^Tv_c)$ và phân phối mũ 3/4 là ba ý thi gần như chắc chắn hỏi về word2vec."),
    S(34, "Kết quả word2vec: quan hệ tuyến tính",
      """Ba hình cho thấy vector word2vec mã hoá quan hệ thành các **hướng** trong không gian:
- Male-Female: mũi tên man → woman song song và gần bằng king → queen.
- Verb tense: walking → walked song song với swimming → swam.
- Country-Capital: mỗi nước nối với thủ đô bằng các đoạn gần song song (Vietnam - Hanoi, Japan - Tokyo, ...).

Từ đó có phép tương tự (analogy): $v_{king}-v_{man}+v_{woman}\\approx v_{queen}$. Để giải "man : woman = king : ?", ta tính vector bên trái rồi tìm từ có cosine lớn nhất với nó (bỏ qua ba từ đã cho).""",
      v=3, why="Phép tương tự king - man + woman ≈ queen là ví dụ kinh điển nhất về word embedding, hay ra thi dạng \"vector nào gần nhất với ...\"."),
    S(35, "Kết quả word2vec: các cụm theo chủ đề",
      """Vector từ của một corpus về đồ gia dụng chiếu xuống 2 chiều, mỗi màu một cụm: thiết bị bếp (refrigerator, oven, microwave), chiếu sáng (bulb, led, light, fan), dụng cụ (drill, saw, tool, battery), phòng tắm (sink, toilet, bathtub), sân vườn (garden, hose, sprinkler), sơn (paint, color, finish).

Đáng chú ý là tên hãng cũng vào đúng cụm: lg, ge cạnh tủ lạnh, lò nướng; bosch, dewalt cạnh máy khoan. Mô hình học được điều đó chỉ từ việc các từ này hay đi cùng nhau.""", v=2),
    S(36, "Kết quả word2vec: corpus công thức nấu ăn",
      "Hình chiếu 2 chiều của vector từ học từ các công thức nấu ăn. Có thể tìm thấy những cụm như số đếm (two, three, four, five, six, ten, twenty), đơn vị đo (teaspoon, tablespoon, cup, pint, quart), nguyên liệu nướng (baked, boiled, pudding). Hình dày đặc nên chỉ cần nhớ thông điệp: từ cùng vai trò nằm gần nhau.", v=1),
    S(37, "Word2vec: mô hình CBOW",
      """CBOW (Continuous Bag of Words) làm ngược skip-gram: dùng các từ ngữ cảnh để đoán từ trung tâm.

Trong hình, $C$ vector one-hot của các từ ngữ cảnh $x_{1k},\\dots,x_{Ck}$ cùng nhân với một ma trận chung $W_{V\\times N}$; các vector thu được lấy trung bình thành tầng ẩn $h$ ($N$ chiều). Sau đó $W'_{N\\times V}$ và softmax cho ra phân phối trên $V$ từ, nhãn đúng là từ trung tâm. "Bag of words" vì trung bình không quan tâm thứ tự các từ ngữ cảnh.

So sánh: skip-gram một từ vào, nhiều từ ra, tốt hơn với từ hiếm; CBOW nhiều từ vào, một từ ra, huấn luyện nhanh hơn vì mỗi vị trí chỉ có một bài dự đoán.""",
      v=3, why="Phân biệt skip-gram (trung tâm đoán ngữ cảnh) với CBOW (ngữ cảnh đoán trung tâm) là câu trắc nghiệm gần như năm nào cũng có."),
    S(38, "Mục: từ và vector đồng xuất hiện",
      "Slide chia mục. Chuyển từ cách học theo từng cửa sổ (word2vec) sang cách đếm thống kê trên toàn corpus (ma trận đồng xuất hiện), rồi kết hợp hai cách thành GloVe.", v=1),
    S(39, "Ma trận đồng xuất hiện",
      """Thay vì học dần, ta có thể **đếm**. Có hai loại ma trận:
- Ma trận từ - văn bản (term-document matrix): đếm số lần mỗi từ xuất hiện trong mỗi văn bản.
- Ma trận từ - từ (term-term matrix, còn gọi word-word co-occurrence hay word-context matrix): đếm số lần hai từ xuất hiện cùng nhau.

Ma trận đồng xuất hiện (co-occurrence matrix) là cách cụ thể hoá trực tiếp ý \"biết từ qua bạn đồng hành\" ở slide 22.""", v=2),
    S(40, "Ma trận từ - văn bản: mỗi cột là một văn bản",
      """Mỗi ô là số lần từ $w$ xuất hiện trong văn bản $d$. Bảng đếm 4 từ trong 4 vở kịch Shakespeare; ví dụ "clown" xuất hiện 117 lần trong Twelfth Night, "soldier" 36 lần trong Henry V.

Mỗi văn bản là một cột, tức vector đếm trong $\\mathbb{N}^{|V|}$. Cột As You Like It (1, 2, 37, 6) giống cột Twelfth Night (1, 2, 58, 117) hơn là giống Henry V (15, 36, 5, 0): hai hài kịch nhiều "fool", "clown", hai kịch lịch sử nhiều "battle", "soldier". Văn bản giống nhau khi vector giống nhau, đây là nền của truy hồi thông tin.""", v=2),
    S(41, "Ma trận từ - văn bản: mỗi hàng là một từ",
      """Đọc cùng bảng theo hàng: mỗi từ là một vector trong $\\mathbb{N}^{D}$ với $D$ là số văn bản. "fool" = (37, 58, 1, 5) và "clown" = (6, 117, 0, 0) đều lớn ở hai hài kịch, nhỏ ở hai kịch lịch sử, nên hai từ gần nghĩa theo thước đo này.

Hạn chế: văn bản là ngữ cảnh quá rộng, và số chiều bằng số văn bản.""", v=2),
    S(42, "Ma trận đồng xuất hiện theo cửa sổ",
      """Thay vì cả văn bản, dùng ngữ cảnh nhỏ hơn: một đoạn văn, hoặc cửa sổ ±4 từ quanh từ đang xét. Ma trận đối xứng: không phân biệt từ ngữ cảnh nằm bên trái hay bên phải.

Corpus ví dụ gồm ba câu: "I like deep learning.", "I like NLP.", "I enjoy flying." Slide sau dựng ma trận cho corpus này.""", v=2),
    S(43, "Ví dụ ma trận đồng xuất hiện, cửa sổ 1",
      """Với cửa sổ 1 (thực tế thường 5 đến 10; slide ghi "normaly", đúng là "normally"), ta chỉ đếm hai từ đứng liền nhau. Từ điển có 8 mục: I, like, enjoy, deep, learning, NLP, flying và dấu chấm.

Kiểm tra hai hàng được khoanh đỏ:
- Hàng **I**: "I like" xuất hiện 2 lần (câu 1 và câu 2), "I enjoy" 1 lần, nên (I, like) = 2, (I, enjoy) = 1, còn lại 0.
- Hàng **like**: cạnh "I" 2 lần, cạnh "deep" 1 lần, cạnh "NLP" 1 lần, tổng hàng bằng 4.

Ma trận đối xứng: ô (like, I) cũng bằng 2. Hàng của "deep" là (like 1, learning 1), dấu chấm đứng sau learning, NLP, flying nên hàng "." có ba số 1. Mỗi hàng là một vector biểu diễn từ.""",
      v=3, why="Dựng ma trận đồng xuất hiện cho một corpus nhỏ là dạng bài tự luận và trắc nghiệm hay gặp; cần nắm cửa sổ, tính đối xứng và cách đếm."),
    S(44, "Nhược điểm ma trận đồng xuất hiện và SVD",
      """Ma trận đồng xuất hiện có kích thước $|V|\\times|V|$: lớn lên theo từ điển, rất thưa, tốn bộ nhớ, giống nhược điểm của one-hot.

Giải pháp là giảm chiều: phân tích SVD $X=W\\Sigma C$ rồi chỉ giữ $k$ giá trị kỳ dị lớn nhất $\\sigma_1,\\dots,\\sigma_k$. Khi đó $W$ cỡ $|V|\\times k$, $\\Sigma$ cỡ $k\\times k$, $C$ cỡ $k\\times|V|$, và mỗi hàng của $W$ là vector $k$ chiều cho một từ. Thường chọn $k$ từ 25 đến 1000, tương đương số chiều của word2vec (dòng chữ trên slide bị cắt sau "equivalent to").

Ví dụ $|V|=10\\,000$, $k=300$: thay vì 100 triệu ô, mỗi từ chỉ còn 300 số. Nhược điểm là SVD trên ma trận lớn tốn $O(|V|^3)$ phép tính và khó cập nhật khi thêm từ mới.""",
      v=3, why="SVD trên ma trận đồng xuất hiện là cầu nối giữa phương pháp đếm và phương pháp học, đồng thời giải thích động cơ của GloVe."),
    S(45, "GloVe: kết hợp word2vec và ma trận đồng xuất hiện",
      """GloVe (Global Vectors, Pennington et al. 2014) lấy ưu điểm của cả hai: dùng thống kê toàn cục của ma trận đồng xuất hiện $X$ như phương pháp đếm, nhưng học vector bằng tối ưu như word2vec. Hàm mất mát:
$$J=\\sum_{i,j=1}^{V}f(X_{ij})\\left(w_i^T\\tilde w_j+b_i+\\tilde b_j-\\log X_{ij}\\right)^2$$
Ý nghĩa: học sao cho tích vô hướng của vector từ $w_i$ và vector ngữ cảnh $\\tilde w_j$ (cộng hai độ lệch) xấp xỉ log số lần đồng xuất hiện. Đây là bình phương sai số có trọng số.

Hàm trọng số $f$ (hình bên phải) tăng dần rồi bão hoà ở 1: trong bài báo gốc $f(x)=(x/x_{max})^{3/4}$ khi $x<x_{max}$ và bằng 1 khi vượt, $x_{max}=100$. Nó có hai vai trò: $f(0)=0$ nên bỏ qua các cặp không bao giờ đi cùng (tránh $\\log 0$), và chặn trên để các cặp quá phổ biến như "of the" không áp đảo.

Ưu điểm theo slide: huấn luyện nhanh, mở rộng được cho corpus lớn, vẫn tốt khi corpus nhỏ và vector ngắn. Nếu đọc lecture note, công thức (8.6) in thiếu bình phương và dấu trừ trước log; dùng công thức trên slide.""",
      v=3, why="Công thức GloVe và vai trò của $f(X_{ij})$ là câu hỏi hay ra; cần nhớ mục tiêu \"tích vô hướng xấp xỉ log đồng xuất hiện\"."),
    S(46, "Phần 3: Các mô hình NLP tiền huấn luyện",
      "Slide chia phần. Trong thực tế ít khi tự huấn luyện embedding từ đầu; ta dùng thư viện và vector đã huấn luyện sẵn trên corpus rất lớn.", v=1),
    S(47, "Gensim: huấn luyện Word2Vec",
      """Gensim là thư viện Python cho word embedding và mô hình chủ đề, cài bằng `pip install gensim`. Code trên slide tải corpus `text8` (văn bản Wikipedia đã làm sạch), chia hai phần, rồi huấn luyện `Word2Vec(data_part1, min_count=0, workers=cpu_count())` với kích thước vector mặc định 100.

`min_count=0` giữ cả những từ chỉ xuất hiện một lần. Lưu ý phiên bản: code viết cho gensim 3.x; từ gensim 4.0 phải lấy vector bằng `model.wv['topic']` thay vì `model['topic']`, tham số kích thước gọi là `vector_size`.""", v=2),
    S(48, "Gensim: tìm từ gần nhất, lưu và cập nhật mô hình",
      """`most_similar('topic')` trả các từ có cosine lớn nhất với "topic": discussion (0,759), consensus, discussions, interpretation, viewpoint... toàn từ cùng trường nghĩa.

Phần dưới lưu và nạp lại mô hình, rồi huấn luyện tiếp với dữ liệu mới: `build_vocab(..., update=True)` bổ sung từ mới vào từ điển trước khi `train`. Vector của "topic" thay đổi sau khi học thêm. Với gensim 4 dùng `model.wv.most_similar` và `epochs=model.epochs` (không còn `model.iter`).""", v=2),
    S(49, "Gensim: dùng mô hình tiền huấn luyện",
      """`gensim.downloader` tải sẵn ba loại vector 300 chiều: fastText trên Wikipedia + tin tức (có subword, xử lý được từ chưa gặp), word2vec trên Google News, và GloVe trên Wikipedia + Gigaword.

Ví dụ `most_similar('support')` với word2vec Google News cho supporting (0,625), backing, supports, assistance, supportive. Chú ý mô hình gom cả biến thể hình thái (supports, supporting) lẫn từ đồng nghĩa (backing, assistance), vì chúng đều xuất hiện trong ngữ cảnh giống nhau.""", v=2),
    S(50, "Mô hình tiền huấn luyện: BERT và XLNet",
      "Hai mô hình ngôn ngữ tiền huấn luyện dựa trên Transformer, kèm link GitHub và bài báo: BERT của Google và XLNet. Khác word2vec/GloVe (mỗi từ một vector cố định), các mô hình này cho vector theo ngữ cảnh: \"bank\" trong \"river bank\" và \"bank account\" có hai vector khác nhau.", v=1),
    S(51, "Tài liệu tham khảo",
      "Bài giảng dựa trên khoá Stanford CS224n (NLP with Deep Learning), phiên bản 2019. Các bài giảng đầu của CS224n trình bày word2vec và GloVe rất kỹ, nên đọc thêm nếu muốn tự đạo hàm gradient của skip-gram.", v=1),
]

QUESTIONS = [
    Q("Vì sao biểu diễn one-hot không thể hiện được việc \"hotel\" và \"motel\" gần nghĩa?",
      "Hai vector one-hot khác nhau luôn trực giao, tích vô hướng bằng 0",
      ["Vector one-hot quá ngắn nên không đủ chỗ chứa thông tin nghĩa",
       "One-hot chỉ dùng được cho danh từ riêng, không dùng cho danh từ chung",
       "Hai từ có số 1 ở vị trí gần nhau nên bị coi là trùng nhau"],
      "Số 1 của hai từ nằm ở hai vị trí khác nhau nên tích vô hướng (và cosine) luôn bằng 0 với mọi cặp từ khác nhau. Vector one-hot thực ra rất dài (bằng cả từ điển), không phải quá ngắn.",
      slide=20),
    Q("Mô hình word2vec có từ điển $V=10\\,000$ từ, vector $d=300$ chiều. Tổng số tham số $\\theta$ là bao nhiêu?",
      "6 000 000", ["3 000 000", "3 000 000 000", "60 000"],
      "Mỗi từ có hai vector ($v_w$ khi là từ trung tâm, $u_w$ khi là từ ngữ cảnh), nên $\\theta\\in\\mathbb{R}^{2dV}$: $2\\cdot300\\cdot10\\,000=6$ triệu. Quên hệ số 2 sẽ ra 3 triệu.",
      slide=30, chk="2*300*10000 == 6000000"),
    Q("Skip-gram với cửa sổ kích thước 2 trên câu 9 từ \"The quick brown fox jumps over the lazy dog\" (không xét câu khác) sinh ra bao nhiêu cặp (trung tâm, ngữ cảnh)?",
      "30", ["36", "32", "18"],
      "Hai từ đầu/cuối câu có 2 cặp, từ thứ hai/kế cuối có 3 cặp, 5 từ giữa có đủ 4 cặp: $2+3+4\\cdot5+3+2=30$. Con số 36 là $9\\cdot4$, quên rằng các từ ở mép câu thiếu ngữ cảnh.",
      slide=32, chk="2+3+4*5+3+2 == 30"),
    Q("Với từ trung tâm $c$, ba từ trong từ điển có tích vô hướng $u_w^Tv_c$ lần lượt là 2, 1, 0. Theo softmax của word2vec, $P(o|c)$ của từ có tích vô hướng bằng 2 xấp xỉ bao nhiêu?",
      "0,665", ["0,667", "0,245", "0,881"],
      "$P=e^2/(e^2+e^1+e^0)=7{,}389/11{,}107\\approx0{,}665$. Con số 0,667 là $2/(2+1+0)$, quên lấy exp; 0,881 là sigmoid(2), nhầm với lấy mẫu âm.",
      slide=29, chk="abs(exp(2)/(exp(2)+exp(1)+1)-0.665) < 0.001"),
    Q("Từ điển chỉ có hai từ với tần suất unigram $U$ = 0,8 và 0,2. Khi rút mẫu âm theo $P(w)=U(w)^{3/4}/Z$, xác suất rút từ phổ biến xấp xỉ bao nhiêu?",
      "0,74", ["0,80", "0,85", "0,60"],
      "$0{,}8^{0.75}\\approx0{,}846$, $0{,}2^{0.75}\\approx0{,}299$, chia cho tổng được $\\approx0{,}739$. Luỹ thừa 3/4 kéo từ phổ biến xuống dưới 0,8 và đẩy từ hiếm lên, đúng mục đích làm phân phối bớt nhọn.",
      slide=33, chk="abs(0.8**0.75/(0.8**0.75+0.2**0.75)-0.74) < 0.005"),
    Q("Lý do chính để dùng lấy mẫu âm (negative sampling) trong skip-gram là gì?",
      "Mẫu số softmax phải cộng qua cả từ điển, tốn $O(V)$ cho mỗi cặp",
      ["Softmax không lấy đạo hàm được nên không huấn luyện bằng SGD được",
       "Để mô hình học thêm được các từ trái nghĩa với từ trung tâm",
       "Để giảm số chiều vector từ từ $V$ xuống còn $d$ chiều"],
      "Mẫu số $\\sum_{w\\in V}\\exp(u_w^Tv_c)$ rất tốn khi $V$ lớn; lấy mẫu âm thay bằng $K$ bài phân loại nhị phân, chi phí $O(K)$. Softmax vẫn lấy đạo hàm được; mẫu âm là từ ngẫu nhiên, không phải từ trái nghĩa.",
      slide=33),
    Q("Phát biểu nào đúng về CBOW so với skip-gram?",
      "CBOW lấy trung bình vector các từ ngữ cảnh để đoán từ trung tâm",
      ["CBOW dùng từ trung tâm để đoán lần lượt từng từ ngữ cảnh",
       "CBOW giữ thứ tự các từ ngữ cảnh bằng cách nối các vector",
       "CBOW không cần ma trận $W'$ vì đầu ra là vector one-hot"],
      "CBOW đi theo chiều ngữ cảnh → trung tâm, các vector ngữ cảnh được lấy trung bình nên mất thứ tự (\"bag of words\"). Phương án thứ nhất là mô tả của skip-gram.",
      slide=37),
    Q("Corpus gồm ba câu \"I like deep learning.\", \"I like NLP.\", \"I enjoy flying.\", ma trận đồng xuất hiện cửa sổ 1, đối xứng. Tổng các phần tử trên hàng \"like\" bằng bao nhiêu?",
      "4", ["3", "2", "5"],
      "\"like\" đứng cạnh \"I\" 2 lần, cạnh \"deep\" 1 lần, cạnh \"NLP\" 1 lần: $2+1+1=4$. Ra 3 là quên rằng \"I like\" xuất hiện ở hai câu.",
      slide=43, chk="2+1+1 == 4"),
    Q("Trong hàm mất mát GloVe $\\sum f(X_{ij})(w_i^T\\tilde w_j+b_i+\\tilde b_j-\\log X_{ij})^2$, hàm trọng số $f$ có tác dụng gì?",
      "Bỏ qua cặp có $X_{ij}=0$ và chặn trọng số của cặp quá phổ biến",
      ["Chuẩn hoá xác suất về tổng bằng 1 giống mẫu số softmax",
       "Làm cho mọi cặp từ được đóng góp với trọng số bằng nhau",
       "Rút ngẫu nhiên các mẫu âm theo phân phối unigram mũ 3/4"],
      "$f(0)=0$ nên các cặp không đồng xuất hiện (với $\\log 0$ không xác định) bị bỏ; $f$ bão hoà ở 1 nên cặp như \"of the\" không áp đảo. GloVe không có softmax hay lấy mẫu âm.",
      slide=45),
    Q("Với vector word2vec tốt, vector nào gần nhất (cosine) với $v_{king}-v_{man}+v_{woman}$ khi bỏ qua ba từ đã cho?",
      "$v_{queen}$", ["$v_{prince}$", "$v_{kingdom}$", "$v_{man}$"],
      "Hiệu $v_{woman}-v_{man}$ là hướng giới tính, song song với $v_{queen}-v_{king}$ (slide 34), nên cộng vào $v_{king}$ cho ra gần $v_{queen}$. $v_{man}$ thuộc ba từ đã cho nên bị loại.",
      slide=34),
]
