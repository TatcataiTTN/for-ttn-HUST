# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 9: ô bên phải sơ đồ ghi "Source Text" dẫn vào Language Model p(t), nhưng mô hình ngôn ngữ p(t) phải học từ văn bản ngôn ngữ đích.
# LỖI NGUỒN: slide 18: viết J = (1/T) Σ J_t = J_1 + ... + J_7, vế phải thiếu hệ số 1/T (đúng ra J = (J_1 + ... + J_7)/7).
# LỖI NGUỒN: slide 40: nhãn chữ trong hình bị lệch: "<END>" đè lên "he", "pie" rơi xuống dưới "<START>", "entarté" tách khỏi "m'" (câu nguồn đúng là "il a m'entarté", câu đích "he hit me with a pie <END>").
# LỖI NGUỒN: slide 57: hình ma trận gióng hàng bị cắt, chỉ còn nhãn hàng/cột, không thấy các ô màu.
from lec_lib import S, Q

LECTURE = dict(
    id="L08", title="Dịch máy nơ-ron và cơ chế chú ý", en_title="Neural Machine Translation",
    note="HocSau_Chuong08_Ung_dung_hoc_sau_trong_xu_ly_ngon_ngu_tu_nhien.pdf",
    note_pages="Chương 8, mục 8.4 (giới thiệu dịch máy, mô hình dịch máy sâu, độ đo BLEU, giải mã, cơ chế chú ý)",
    intro="""Bài gồm ba phần. Slide 3-12: bài toán dịch máy và lịch sử, từ dịch dựa trên luật tới dịch máy thống kê (SMT). Slide 13-38: dịch máy nơ-ron (NMT) với mô hình seq2seq, cách huấn luyện, giải mã tham lam và tìm kiếm chùm (beam search), độ đo BLEU. Slide 39-57: nút thắt cổ chai của seq2seq và cơ chế chú ý (attention) với bốn công thức ở slide 56.
Học xong cần viết được $P(y\\mid x)$ dạng tích, chạy tay được beam search và chuẩn hoá theo độ dài, tính được trọng số chú ý bằng softmax và giải thích vì sao attention giải quyết nút thắt cổ chai. Đề thi hay hỏi beam search (slide 22-36), BLEU (slide 37) và công thức attention (slide 56).""",
)

SLIDES = [
    S(1, "Bìa: Dịch máy nơ-ron", "Bài 8 của môn: dịch máy nơ-ron (Neural Machine Translation, NMT). Đây cũng là nơi cơ chế chú ý (attention) ra đời, nền móng cho Transformer ở các bài sau.", v=1),
    S(2, "Dàn ý bài học", "Ba phần: giới thiệu bài toán dịch máy, mô hình dịch máy nơ-ron seq2seq, và cơ chế chú ý. Phần hai và ba là trọng tâm.", v=1),
    S(3, "Chia phần: Giới thiệu dịch máy", "Mở phần một: bài toán dịch máy là gì và các cách tiếp cận trước khi có học sâu.", v=1),
    S(4, "Ví dụ: Google Dịch", "Ảnh chụp Google Dịch chuyển một đoạn tiếng Anh về y tế sang tiếng Việt. Bản dịch khá trôi chảy; đằng sau nó là đúng loại mô hình nơ-ron ta sắp học.", v=1),
    S(5, "Định nghĩa bài toán dịch máy",
      """Dịch máy (machine translation, MT) nhận một câu $x$ ở ngôn ngữ nguồn (source language) và sinh ra câu $y$ ở ngôn ngữ đích (target language).
Ví dụ trên slide: câu tiếng Pháp của Rousseau "L'homme est né libre..." thành "Man is born free, but everywhere he is in chains". Để ý hai câu không dài bằng nhau và từ không tương ứng một-một, nên đây là bài toán chuỗi sang chuỗi chứ không phải gán nhãn từng từ.""", v=2),
    S(6, "Lịch sử: dịch máy những năm 1950", "Dịch máy bắt đầu từ thập niên 1950, chủ yếu dịch Nga sang Anh vì nhu cầu thời Chiến tranh lạnh (ảnh là bản tin năm 1954). Hệ thống khi đó dựa trên luật, dùng từ điển ánh xạ từ tiếng Nga sang tiếng Anh.", v=1),
    S(7, "Dịch dựa trên luật: tam giác Vauquois",
      """Hình trái là tam giác Vauquois: càng lên cao, việc phân tích câu nguồn càng sâu (từ dịch trực tiếp, chuyển cú pháp, chuyển ngữ nghĩa, tới ngôn ngữ trung gian interlingua ở đỉnh). Hình phải là quy trình ba khâu phân tích, chuyển đổi, tổng hợp; mỗi ô là một mô-đun luật do người viết tay (tách từ, phân tích hình thái, chuyển cấu trúc...).""", v=2),
    S(8, "Nhược điểm của dịch dựa trên luật",
      """Mọi thứ đều làm thủ công: từ điển ánh xạ nguồn sang đích, luật chuyển đổi từ vựng và cấu trúc, luật hình thái từ. Tốn rất nhiều công sức chuyên gia ngôn ngữ mà chất lượng vẫn thấp, vì luật không bao hết được các trường hợp của ngôn ngữ tự nhiên.""", v=2),
    S(9, "Dịch máy thống kê (SMT)",
      """Dịch máy thống kê (statistical machine translation, SMT) học một mô hình xác suất từ dữ liệu. Với câu nguồn $s$, ta tìm câu đích $t$ tốt nhất theo
$$\\hat t = \\arg\\max_t \\, p(s\\mid t)\\, p(t)$$
đúng như ô Decoding Algorithm ở dưới cùng. Đây là quy tắc Bayes: $p(t\\mid s) \\propto p(s\\mid t)\\,p(t)$, bỏ mẫu số $p(s)$ vì nó không phụ thuộc $t$.

Hai thành phần tách rời: mô hình dịch (translation model) $p(s\\mid t)$ học từ kho song ngữ (ô Source/Target Parallel Text), lo việc dịch đúng nghĩa; mô hình ngôn ngữ (language model) $p(t)$ lo câu đích trôi chảy. Lưu ý: ô bên phải ghi "Source Text", nhưng đúng ra $p(t)$ học từ văn bản đơn ngữ của ngôn ngữ đích.""",
      v=3, why="Công thức argmax p(s|t)p(t) và vai trò của hai mô hình thành phần là câu hỏi lý thuyết quen thuộc khi so sánh SMT với NMT."),
    S(10, "Mô hình hoá P(s|t) bằng vector gióng hàng",
      """Để học $p(s\\mid t)$, SMT đưa vào biến ẩn gióng hàng (alignment) $a$: mỗi từ câu nguồn được ghép với một vị trí trong câu đích. Trong hình, câu tiếng Anh 5 từ gióng với câu tiếng Đức 6 từ: I→Ich (vị trí 1), feel→fühle (2), stupid→dumm (4), and→und (5), contagious→ansteckend (6), nên $a=[1,2,4,5,6]$. Từ "mich" ở vị trí 3 không ứng với từ nào.
Mục tiêu là cực đại $P(s,a\\mid t)$; gióng hàng không có sẵn trong dữ liệu nên phải học kèm, việc này làm SMT phức tạp.""", v=2),
    S(11, "Nhược điểm của dịch máy thống kê",
      """Hệ SMT tốt nhất gồm rất nhiều mô-đun nhỏ thiết kế riêng rẽ, mà vẫn kém người dịch. Vẫn cần nhiều công thủ công: trích chọn đặc trưng (feature engineering), tài nguyên ngoài như từ điển, cây cú pháp. Chi phí bảo trì cao, và chuyển sang cặp ngôn ngữ khác gần như phải làm lại từ đầu. Đây chính là những điểm NMT khắc phục.""", v=2),
    S(12, "Tiến bộ của dịch máy theo thời gian", "Hình vẽ tay chất lượng dịch máy theo năm: Georgetown-IBM 1954, báo cáo ALPAC 1966 làm chững lại, METEO 1982, SMT của IBM 1993, dịch theo cụm (phrase-based) 2003, Hiero 2005, rồi NMT khoảng 2016 tạo bước nhảy lớn, dù vẫn còn nhiều vấn đề.", v=1),
    S(13, "Chia phần: Dịch máy nơ-ron", "Mở phần hai. Định nghĩa: NMT mô hình hoá toàn bộ quá trình dịch bằng một mạng nơ-ron lớn duy nhất, thay cho chuỗi mô-đun rời của SMT.", v=1),
    S(14, "Mô hình sequence-to-sequence",
      """Kiến trúc chuỗi-tới-chuỗi (sequence-to-sequence, seq2seq) gồm hai khối. Khối mã hoá (encoder), thường là một RNN, đọc hết câu nguồn và nén nó thành một vector, ở hình là cột số $-0{,}1;\\ 0{,}2;\\ldots;-0{,}8$ ở giữa. Khối giải mã (decoder), một RNN khác, dựa trên vector đó sinh câu đích từng từ.
Hình có dạng đồng hồ cát: mọi thông tin của câu nguồn phải đi qua một vector có kích thước cố định. Nhớ hình này, vì phần ba sẽ chỉ ra đây chính là điểm nghẽn.""",
      v=3, why="Kiến trúc encoder-decoder là khung của mọi mô hình dịch, tóm tắt, và cả Transformer ở bài sau."),
    S(15, "Ứng dụng khác của seq2seq", "Khung seq2seq dùng được cho mọi bài toán biến chuỗi thành chuỗi: tóm tắt văn bản (văn bản dài thành ngắn), hội thoại (câu trước thành câu tiếp), sinh mã (ngôn ngữ tự nhiên thành mã Python).", v=2),
    S(16, "NMT với seq2seq lúc suy diễn",
      """Hình chi tiết seq2seq dịch "les pauvres sont démunis" thành "the poor don't have any money". Encoder RNN (màu đỏ) đọc bốn từ tiếng Pháp; trạng thái ẩn cuối cùng (ô khung xanh) là mã hoá của câu nguồn và được dùng làm trạng thái ẩn khởi tạo cho decoder.
Decoder (màu vàng) bắt đầu từ token `<START>`, mỗi bước lấy argmax của phân phối xác suất để ra một từ, rồi đưa chính từ đó làm đầu vào bước sau (mũi tên chấm hồng). Quá trình dừng khi sinh ra `<END>`. Đây là hành vi lúc kiểm thử (test time); lúc huấn luyện thì khác, xem slide 18.""",
      v=3, why="Phân biệt rõ luồng dữ liệu lúc suy diễn (đầu ra bước trước làm đầu vào bước sau) với lúc huấn luyện là chỗ hay bị hỏi và hay hiểu nhầm."),
    S(17, "Dịch máy như mô hình ngôn ngữ có điều kiện",
      """NMT tính trực tiếp $P(y\\mid x)$ và phân rã theo quy tắc chuỗi:
$$P(y\\mid x)=P(y_1\\mid x)\\,P(y_2\\mid y_1,x)\\cdots P(y_T\\mid y_1,\\ldots,y_{T-1},x).$$
Mỗi thừa số là một bài toán dự đoán từ kế tiếp, giống mô hình ngôn ngữ (language model). Khác biệt là có thêm điều kiện $x$, câu nguồn, nên gọi là mô hình ngôn ngữ có điều kiện (conditional language model). Decoder ở hình dưới chính là mô hình ngôn ngữ đó: mỗi bước output một phân phối trên từ vựng cho $y_t$.
So với SMT ở slide 9: NMT không tách thành $p(s\\mid t)$ và $p(t)$, cũng không cần biến gióng hàng.""",
      v=3, why="Công thức phân rã P(y|x) là nền cho cả hàm mất mát lúc huấn luyện lẫn điểm của beam search."),
    S(18, "Huấn luyện mô hình seq2seq",
      """Khi huấn luyện, ta có cặp câu từ kho song ngữ. Đầu vào của decoder là câu đích thật "<START> the poor ... money", không phải từ mô hình tự đoán; cách này thường gọi là teacher forcing. Ở mỗi bước $t$, mất mát $J_t$ là âm log xác suất mô hình gán cho từ đúng, ví dụ $J_1 = -\\log P(\\text{the})$, $J_7=-\\log P(\\text{<END>})$.
Hàm mất mát toàn câu là trung bình $J=\\frac{1}{T}\\sum_{t=1}^{T} J_t$. Trên slide vế phải ghi $J_1+\\cdots+J_7$ mà thiếu hệ số $1/T$; đúng ra là $(J_1+\\cdots+J_7)/7$, tuy chỉ khác một hằng số nên không đổi nghiệm tối ưu.
Điểm chính ở ô xanh: cả encoder lẫn decoder được tối ưu như một hệ thống duy nhất, gradient lan ngược "end to end" từ mất mát về tận các trọng số encoder.""",
      v=3, why="Hàm mất mát cross-entropy theo từng bước và huấn luyện end-to-end là khác biệt căn bản giữa NMT và SMT, hay ra thi."),
    S(19, "Giải mã tham lam",
      """Cách giải mã đơn giản nhất: ở mỗi bước lấy từ có xác suất lớn nhất (argmax) rồi đi tiếp, gọi là giải mã tham lam (greedy decoding). Hình minh hoạ sinh câu "he hit me with a pie <END>".
Vấn đề: quyết định không thể rút lại. Giả sử bước 3 chọn nhầm "a" thay vì "me", mọi bước sau phải sống với lựa chọn đó vì từ sai đã thành đầu vào. Câu có tích xác suất lớn nhất chưa chắc gồm các từ có xác suất lớn nhất ở từng bước.""",
      v=3, why="Nhược điểm của greedy là động lực trực tiếp của beam search; câu hỏi 'vì sao không dùng greedy' rất hay gặp."),
    S(20, "Chia phần: Beam search khi giải mã", "Mở mục tìm kiếm chùm (beam search), phương pháp giải mã thực tế dùng trong hầu hết hệ dịch máy.", v=1),
    S(21, "Bài toán tìm câu đích tối ưu",
      """Mục tiêu giải mã: tìm câu $y$ độ dài $T$ làm cực đại xác suất hậu nghiệm
$$P(y\\mid x)=\\prod_{t=1}^{T}P(y_t\\mid y_1,\\ldots,y_{t-1},x).$$
Vét cạn nghĩa là liệt kê mọi câu có thể: mỗi vị trí có $V$ lựa chọn (kích thước từ vựng), $T$ vị trí cho $V^T$ câu. Với $V=10\\,000$ và $T=10$ đã là $10^{40}$ câu, không thể tính. Vì thế cần một phương pháp xấp xỉ nằm giữa greedy (chỉ giữ 1) và vét cạn (giữ hết).""",
      v=3, why="Độ phức tạp O(V^T) của vét cạn là câu tính toán dễ ra và là lý do tồn tại của beam search."),
    S(22, "Phương pháp tìm kiếm chùm",
      """Ý tưởng: ở mỗi bước giữ lại $k$ chuỗi bộ phận tốt nhất, gọi là các giả thuyết (hypothesis); $k$ là kích thước chùm (beam size), thường từ 5 đến 10. Điểm của một giả thuyết là log xác suất của nó:
$$\\text{score}(y_1,\\ldots,y_t)=\\sum_{i=1}^{t}\\log P_{LM}(y_i\\mid y_1,\\ldots,y_{i-1},x).$$
Dùng log để biến tích thành tổng, tránh tràn số dưới khi nhân nhiều xác suất nhỏ. Mọi điểm đều âm (log của số nhỏ hơn 1), càng gần 0 càng tốt.
Beam search không đảm bảo tìm ra nghiệm tối ưu, nhưng mỗi bước chỉ xét $k\\cdot V$ ứng viên thay vì bùng nổ $V^T$. Với $k=1$ ta quay về greedy.""",
      v=3, why="Định nghĩa điểm, vai trò của k và tính không tối ưu của beam search là nội dung cốt lõi, gần như chắc chắn có trong đề."),
    S(23, "Ví dụ beam search k=2: bước khởi đầu", "Bắt đầu từ `<START>`, decoder tính phân phối xác suất cho từ đầu tiên. Các slide 24-34 chạy từng bước với $k=2$.", v=1),
    S(24, "Ví dụ beam search: giữ hai từ đầu tốt nhất",
      """Trong cả từ vựng, hai từ đầu có điểm cao nhất là "he" với $\\log P=-0{,}7$ và "I" với $-0{,}9$. Với $k=2$ ta giữ đúng hai giả thuyết này.""", v=2),
    S(25, "Ví dụ beam search: mở rộng mỗi giả thuyết",
      """Từ mỗi giả thuyết, lấy $k=2$ từ tiếp theo tốt nhất và cộng dồn điểm. Ví dụ "he hit" có điểm $-0{,}7+\\log P(\\text{hit}\\mid \\text{he}) = -1{,}7$, suy ra $\\log P(\\text{hit}\\mid\\ldots)=-1{,}0$. Tương tự "he struck" $-2{,}9$, "I was" $-1{,}6$, "I got" $-1{,}8$. Điểm luôn là tổng tích luỹ từ gốc, không phải điểm của riêng từ cuối.""", v=2),
    S(26, "Ví dụ beam search: chọn k trong k² giả thuyết",
      """Bước này có $k^2=4$ giả thuyết mới, chỉ giữ $k=2$ cái điểm cao nhất bất kể nhánh cha: "I was" ($-1{,}6$) và "he hit" ($-1{,}7$), tô xanh. "I got" $-1{,}8$ và "he struck" $-2{,}9$ bị loại.
Để ý: so sánh toàn cục giữa các nhánh, không phải mỗi nhánh giữ một con. Nếu cả hai con tốt nhất cùng thuộc một nhánh thì nhánh kia bị bỏ hẳn, như sẽ thấy ở bước sau.""",
      v=3, why="Bước cắt tỉa k trong k² là thao tác cốt lõi của beam search; bài tập chạy tay beam search kiểm tra đúng bước này."),
    S(27, "Ví dụ beam search: mở rộng bước thứ ba",
      """Mở rộng hai giả thuyết còn lại: "he hit a" $-2{,}8$, "he hit me" $-2{,}5$, "I was hit" $-2{,}9$, "I was struck" $-3{,}8$. Mỗi số là điểm cha cộng log xác suất của từ mới, ví dụ $-1{,}7+(-0{,}8)=-2{,}5$ cho "me".""", v=2),
    S(28, "Ví dụ beam search: cắt tỉa bước thứ ba",
      """Giữ hai điểm cao nhất: "he hit me" ($-2{,}5$) và "he hit a" ($-2{,}8$). Cả hai đều thuộc nhánh "he hit", nên nhánh "I was" dù đang tốt nhất ở bước trước ($-1{,}6$) nay bị loại hoàn toàn. Đây chính là chỗ beam search sửa được sai lầm mà greedy không làm được.""", v=2),
    S(29, "Ví dụ beam search: mở rộng bước thứ tư",
      """Từ "he hit a": "tart" $-4{,}0$, "pie" $-3{,}4$. Từ "he hit me": "with" $-3{,}3$, "on" $-3{,}5$.""", v=2),
    S(30, "Ví dụ beam search: cắt tỉa bước thứ tư",
      """Giữ "he hit me with" ($-3{,}3$) và "he hit a pie" ($-3{,}4$). "on" ($-3{,}5$) và "tart" ($-4{,}0$) bị loại.""", v=2),
    S(31, "Ví dụ beam search: mở rộng bước thứ năm",
      """Từ "he hit a pie": "in" $-4{,}8$, "with" $-4{,}5$. Từ "he hit me with": "a" $-3{,}7$, "one" $-4{,}3$.""", v=2),
    S(32, "Ví dụ beam search: cắt tỉa bước thứ năm",
      """Giữ "he hit me with a" ($-3{,}7$) và "he hit me with one" ($-4{,}3$). Lần này nhánh "he hit a pie" bị loại vì cả hai con của nó ($-4{,}5$, $-4{,}8$) đều kém hơn.""", v=2),
    S(33, "Ví dụ beam search: mở rộng bước thứ sáu",
      """Từ "...with a": "pie" $-4{,}3$, "tart" $-4{,}6$. Từ "...with one": "pie" $-5{,}0$, "tart" $-5{,}3$.""", v=2),
    S(34, "Ví dụ beam search: kết quả cuối",
      """Giả thuyết có điểm cao nhất là "he hit me with a pie" với điểm $-4{,}3$, tô xanh, và đây là câu dịch được chọn (câu nguồn tiếng Pháp ở slide 40 là "il a m'entarté").
Tổng kết ví dụ: mỗi bước chỉ xét $k^2=4$ ứng viên trong cây, nhưng vẫn quay lại được đường đúng sau khi nhánh "I was" tạm dẫn đầu ở bước 2. Trên thực tế mỗi giả thuyết xét cả $V$ từ rồi lấy top-$k$; ví dụ chỉ vẽ top-$k$ của mỗi nhánh cho gọn. Muốn lấy câu kết quả, ta lần ngược con trỏ từ lá về gốc.""",
      v=3, why="Ví dụ số này là mẫu cho dạng bài chạy tay beam search: cộng dồn log xác suất, cắt tỉa toàn cục, lần ngược đường đi."),
    S(35, "Điều kiện dừng của beam search",
      """Greedy dừng khi sinh ra `<END>`. Với beam search, các giả thuyết sinh `<END>` ở những bước khác nhau. Khi một giả thuyết sinh `<END>`, ta coi nó hoàn chỉnh, cất sang một bên và tiếp tục tìm với các giả thuyết còn lại.
Thường dừng khi đạt số bước tối đa $T$ cho trước, hoặc khi đã có ít nhất $n$ giả thuyết hoàn chỉnh.""", v=2),
    S(36, "Chuẩn hoá điểm theo độ dài",
      """Có danh sách giả thuyết hoàn chỉnh rồi, chọn cái nào? Nếu lấy điểm thô thì bị lệch: mỗi từ thêm vào cộng một số âm, nên câu càng dài điểm càng thấp và beam search thiên vị câu ngắn.
Cách sửa là chia cho độ dài:
$$\\frac{1}{t}\\sum_{i=1}^{t}\\log P_{LM}(y_i\\mid y_1,\\ldots,y_{i-1},x).$$
Ví dụ: câu 4 từ điểm $-4{,}0$ và câu 8 từ điểm $-6{,}4$. Điểm thô chọn câu ngắn; sau chuẩn hoá là $-1{,}0$ và $-0{,}8$, nên chọn câu dài vì trung bình mỗi từ tốt hơn. Lưu ý: chuẩn hoá chỉ dùng khi chọn giữa các giả thuyết hoàn chỉnh, còn lúc cắt tỉa trong cây thì các giả thuyết cùng độ dài nên so điểm thô là đủ.""",
      v=3, why="Lý do và công thức chuẩn hoá độ dài là câu hỏi lý thuyết và tính toán hay gặp đi kèm beam search."),
    S(37, "Độ đo BLEU",
      """BLEU (Bilingual Evaluation Understudy) so câu máy dịch với câu tham chiếu do người dịch. Nó đo độ chính xác n-gram (precision) với $n$ từ 1 tới 4: bao nhiêu phần trăm unigram, bigram... trong câu máy dịch xuất hiện trong câu tham chiếu. Bốn độ chính xác lấy trung bình nhân, rồi nhân với hệ số phạt câu ngắn:
$$\\text{BLEU}=\\min\\Big(1,\\frac{\\text{output-length}}{\\text{reference-length}}\\Big)\\Big(\\prod_{i=1}^{4}\\text{precision}_i\\Big)^{1/4}.$$
Vì sao cần phạt: chỉ đo precision thì một câu dịch cực ngắn nhưng đúng từ sẽ được điểm cao. Ví dụ câu dịch 9 từ, tham chiếu 12 từ, cả bốn precision bằng 0,5 thì BLEU $=0{,}75\\times0{,}5=0{,}375$, tức 37,5 điểm, mức "dễ hiểu đến tốt" theo bảng.
Hệ số phạt trên slide là dạng giản lược; bài báo gốc của Papineni và cộng sự (2002) dùng $\\exp(1-r/c)$ khi độ dài câu dịch $c$ nhỏ hơn độ dài tham chiếu $r$. Bảng dưới: 30-40 dễ hiểu đến tốt, 40-50 chất lượng cao, 50-60 rất cao, trên 60 thường tốt hơn người.""",
      v=3, why="BLEU là độ đo chuẩn của dịch máy; thành phần n-gram precision và hệ số phạt câu ngắn hay được hỏi và có thể ra bài tính."),
    S(38, "So sánh NMT và SMT",
      """Ưu điểm của NMT: dịch trôi chảy hơn, dùng ngữ cảnh tốt hơn; chỉ một mạng nên huấn luyện end-to-end, không phải tinh chỉnh từng mô-đun riêng; không cần trích chọn đặc trưng thủ công và cùng một phương pháp dùng lại được cho nhiều cặp ngôn ngữ.
Nhược điểm: khó diễn giải, khó gỡ lỗi vì không biết sai ở đâu trong hàng triệu tham số; khó kiểm soát, ví dụ không dễ ép mô hình theo một luật hay một gợi ý dịch thuật ngữ cụ thể, điều mà SMT làm được bằng cách sửa bảng cụm từ.
Câu thi kiểu "phát biểu nào không phải ưu điểm của NMT" thường lấy đúng hai nhược điểm này làm đáp án.""",
      v=3, why="Bảng ưu nhược NMT so với SMT là dạng câu hỏi lý thuyết trực tiếp, dễ ra trắc nghiệm."),
    S(39, "Chia phần: Cơ chế chú ý", "Mở phần ba: cơ chế chú ý (attention), ý tưởng khắc phục điểm yếu lớn nhất của seq2seq và về sau trở thành thành phần trung tâm của Transformer.", v=1),
    S(40, "Nút thắt cổ chai của seq2seq",
      """Nhìn ô cam trong hình: trạng thái ẩn cuối cùng của encoder là thứ duy nhất decoder nhận được từ câu nguồn. Một vector kích thước cố định phải chứa toàn bộ thông tin của câu "il a m'entarté", dù câu dài 4 từ hay 40 từ. Đó là nút thắt cổ chai thông tin (information bottleneck).
Hệ quả: câu càng dài, thông tin về các từ đầu câu càng bị pha loãng hoặc quên mất, và các phụ thuộc xa khó biểu diễn.
(Nhãn chữ trong hình bị lệch: "<END>" đè lên "he", còn "pie" nằm dưới "<START>"; đúng ra câu đích là "he hit me with a pie <END>" và đầu vào decoder là "<START> he hit me with a pie".)""",
      v=3, why="Nút thắt cổ chai là lý do ra đời của attention; câu hỏi 'attention giải quyết vấn đề gì của seq2seq' gần như chắc chắn xuất hiện."),
    S(41, "Dịch câu dài qua một vector",
      """Ví dụ một đoạn tiếng Anh ba câu dài và bản tiếng Pháp tương ứng. Cụm in đậm "has turned out to be" ứng với "s'est révélé être": thứ tự và số từ đều khác. Bắt encoder nén cả đoạn này vào một vector 6 số như hình đồng hồ cát phía dưới rõ ràng là quá sức.""", v=2),
    S(42, "Chất lượng dịch theo độ dài câu",
      """Đồ thị từ bài báo của Cho và cộng sự (2014) "On the Properties of Neural Machine Translation: Encoder-Decoder Approaches": trục ngang là độ dài câu, trục dọc là điểm BLEU của mô hình encoder-decoder không có attention. BLEU đạt đỉnh khoảng 17 với câu khoảng 10 từ, tụt xuống quanh 5 ở 40 từ và gần 0 khi câu dài 60-70 từ. Ba đường (tính độ dài theo câu nguồn, câu tham chiếu, hay cả hai) cho cùng xu hướng. Đây là bằng chứng thực nghiệm cho nút thắt cổ chai ở slide 40.""", v=2),
    S(43, "Ý tưởng cơ chế chú ý",
      """Cơ chế chú ý (attention) xử lý nút thắt cổ chai như sau: ở mỗi bước giải mã, decoder được nối trực tiếp tới mọi trạng thái ẩn của encoder, và tự quyết định tập trung vào phần nào của câu nguồn, bỏ qua phần không liên quan.
Trực giác giống người dịch: khi viết từ "poor", ta nhìn lại đúng chữ "pauvres" chứ không cố nhớ cả câu. Nhờ vậy câu nguồn không còn phải nén vào một vector duy nhất; mỗi bước giải mã có một vector ngữ cảnh riêng.
Ý tưởng đến từ bài báo của Bahdanau, Cho và Bengio (2014), "Neural machine translation by jointly learning to align and translate", một trong những ý tưởng ảnh hưởng lớn nhất của học sâu cho NLP.""",
      v=3, why="Phát biểu được ý tưởng attention bằng lời là yêu cầu tối thiểu; đây cũng là gốc của self-attention trong Transformer."),
    S(44, "Seq2seq có attention: điểm chú ý đầu tiên",
      """Bước giải mã đầu tiên, decoder có trạng thái ẩn ứng với `<START>` (ô vàng). Lấy tích vô hướng (dot product) của nó với trạng thái ẩn encoder của từ "les" được một số thực: điểm chú ý (attention score). Điểm càng lớn nghĩa là hai vector càng "khớp".""", v=2),
    S(45, "Seq2seq có attention: điểm chú ý thứ hai", "Lặp lại tích vô hướng giữa trạng thái decoder và trạng thái encoder của từ thứ hai \"pauvres\", được điểm chú ý thứ hai.", v=1),
    S(46, "Seq2seq có attention: điểm chú ý thứ ba", "Tiếp tục với từ thứ ba \"sont\". Cùng một vector decoder được so với từng trạng thái encoder.", v=1),
    S(47, "Seq2seq có attention: đủ bốn điểm chú ý", "Đủ bốn điểm chú ý cho bốn từ nguồn, mỗi điểm là một tích vô hướng. Số điểm bằng độ dài câu nguồn $N=4$.", v=1),
    S(48, "Phân phối chú ý qua softmax",
      """Bốn điểm chú ý là số thực tuỳ ý, có thể âm. Áp dụng softmax để biến chúng thành phân phối chú ý (attention distribution): các trọng số không âm, cộng lại bằng 1.
Trong hình, cột ứng với "les" cao vượt trội: ở bước sinh từ đầu tiên, decoder chủ yếu chú ý vào "les", hợp lý vì từ cần sinh là "the".
Ví dụ số: điểm $[2,0,0,0]$ cho trọng số đầu $e^2/(e^2+3)\\approx 0{,}71$, ba trọng số còn lại mỗi cái khoảng $0{,}096$. Softmax làm nổi bật điểm lớn nhất nhưng vẫn giữ một phần nhỏ cho các từ khác (gióng hàng mềm).""",
      v=3, why="Bước softmax trên điểm chú ý là nơi hay ra bài tính trọng số attention."),
    S(49, "Đầu ra attention: tổng có trọng số",
      """Dùng phân phối chú ý làm trọng số để lấy tổng có trọng số các trạng thái ẩn encoder; kết quả là đầu ra attention (attention output), một vector cùng kích thước với trạng thái ẩn (ô xanh ở đỉnh hình).
Vì "les" có trọng số gần 1, đầu ra attention gần như chính là trạng thái ẩn của "les". Nói cách khác, mỗi bước decoder nhận một bản tóm tắt câu nguồn được may đo riêng cho từ nó đang sinh, thay vì một vector chung cho cả câu.""",
      v=3, why="Phân biệt điểm chú ý, phân phối chú ý và đầu ra attention là trọng tâm của công thức ở slide 56."),
    S(50, "Kết hợp đầu ra attention để dự đoán từ",
      """Ghép nối (concatenate) đầu ra attention với trạng thái ẩn của decoder, rồi đi qua lớp đầu ra và softmax như seq2seq thường để tính $\\hat y_1$. Kết quả là từ "the".
Lưu ý hướng mũi tên: attention không thay thế trạng thái decoder mà bổ sung thông tin. Trạng thái decoder biết "đã dịch tới đâu", đầu ra attention cho biết "câu nguồn đang nói gì ở chỗ liên quan".""",
      v=3, why="Bước ghép [a_t; s_t] hoàn tất một vòng attention; quên bước này là lỗi hay gặp khi mô tả kiến trúc."),
    S(51, "Bước giải mã thứ hai: sinh \"poor\"",
      """Bước 2, đầu vào decoder là "the". Lặp lại toàn bộ quy trình với trạng thái decoder mới: phân phối chú ý giờ dồn vào "pauvres", và mô hình sinh "poor". Mỗi bước có một phân phối chú ý khác nhau, tính lại từ đầu.""", v=2),
    S(52, "Bước giải mã thứ ba: sinh \"don't\"",
      """Bước 3, phân phối chú ý chia đều hơn giữa "sont" và "démunis". Hợp lý: "sont démunis" (thiếu thốn) được dịch thành cả cụm "don't have any money", nên một từ đích cần thông tin từ nhiều từ nguồn.""", v=2),
    S(53, "Bước giải mã thứ tư: sinh \"have\"", "Bước 4 sinh \"have\", phân phối chú ý vẫn tập trung vào \"sont\" và \"démunis\".", v=1),
    S(54, "Bước giải mã thứ năm: sinh \"any\"", "Bước 5 sinh \"any\", vẫn chú ý vào cụm \"sont démunis\".", v=1),
    S(55, "Bước giải mã thứ sáu: sinh \"money\"", "Bước 6 sinh \"money\". Bốn từ đích cuối cùng đều dựa vào cùng cụm hai từ nguồn: đây là gióng hàng một-nhiều mà attention tự học được.", v=1),
    S(56, "Công thức cơ chế chú ý",
      """Viết gọn bằng ký hiệu. Encoder có trạng thái ẩn $h_1,\\ldots,h_N\\in\\mathbb{R}^h$ ($N$ là độ dài câu nguồn); ở bước $t$, decoder có trạng thái $s_t\\in\\mathbb{R}^h$.
- Điểm chú ý: $e^t=[s_t^\\top h_1,\\ldots,s_t^\\top h_N]\\in\\mathbb{R}^N$.
- Phân phối chú ý: $\\alpha^t=\\text{softmax}(e^t)\\in\\mathbb{R}^N$, các phần tử không âm, tổng bằng 1.
- Đầu ra attention: $a_t=\\sum_{i=1}^{N}\\alpha_i^t h_i\\in\\mathbb{R}^h$.
- Ghép với trạng thái decoder: $[a_t;s_t]\\in\\mathbb{R}^{2h}$, rồi đi tiếp như seq2seq không attention.

Kiểm tra kích thước giúp nhớ: với câu nguồn 4 từ và $h=256$, ta có $e^t,\\alpha^t\\in\\mathbb{R}^4$, $a_t\\in\\mathbb{R}^{256}$, vector ghép $\\in\\mathbb{R}^{512}$. Lỗi hay gặp là nghĩ $\\alpha^t$ có kích thước $h$; thực ra nó có kích thước bằng số từ nguồn.
Điểm bằng tích vô hướng ở đây là dạng đơn giản nhất (thường gọi là attention nhân, kiểu Luong); bài báo Bahdanau gốc dùng một mạng nơ-ron nhỏ để tính điểm (attention cộng), nhưng ba bước softmax, tổng có trọng số, ghép nối vẫn giữ nguyên.""",
      v=3, why="Bốn công thức này cùng kích thước từng đại lượng là nội dung hay ra thi nhất của phần attention, và là tiền đề trực tiếp của scaled dot-product attention trong Transformer."),
    S(57, "Ưu điểm của cơ chế chú ý",
      """Bốn lợi ích:
- Cải thiện mạnh chất lượng NMT, vì decoder tập trung được vào phần liên quan của câu nguồn.
- Giải quyết nút thắt cổ chai: decoder nhìn thẳng vào mọi trạng thái encoder, không phải đi qua một vector duy nhất.
- Giảm vấn đề triệt tiêu gradient (vanishing gradient): attention tạo đường tắt từ mỗi bước giải mã tới các trạng thái encoder ở xa, gradient không phải đi qua chuỗi dài các bước hồi quy.
- Có phần nào tính diễn giải: nhìn phân phối chú ý biết decoder đang tập trung vào đâu. Ta được gióng hàng "miễn phí" dù chưa từng huấn luyện mô hình gióng hàng nào như SMT ở slide 10; mạng tự học ra.

Hình bên phải vốn là ma trận chú ý giữa "Les pauvres sont démunis" và "The poor don't have any money"; trong bản slide này hình bị cắt, chỉ còn nhãn hàng và cột. Nếu vẽ đủ, ta sẽ thấy ô sáng ở (The, Les), (poor, pauvres) và một khối sáng nối bốn từ cuối với "sont démunis", như các slide 48-55.""",
      v=3, why="Danh sách ưu điểm của attention, nhất là liên hệ với vanishing gradient và gióng hàng mềm, hay ra dưới dạng câu hỏi chọn phát biểu đúng."),
    S(58, "Tài liệu tham khảo", "Bài dựa trên CS224n (Stanford, 2019) về dịch máy, seq2seq và attention, cùng CS231n bài 10. Muốn đi tiếp sang Transformer, nên đọc slide CS224n phần self-attention.", v=1),
]

QUESTIONS = [
    Q("Beam search với k = 2 có bốn giả thuyết mới với điểm: \"he hit\" −1,7; \"he struck\" −2,9; \"I was\" −1,6; \"I got\" −1,8. Những giả thuyết nào được giữ lại?",
      "\"I was\" và \"he hit\"", ["\"he hit\" và \"I got\"", "\"I was\" và \"I got\"", "\"he struck\" và \"I got\""],
      "Cắt tỉa toàn cục: chọn 2 điểm cao nhất (gần 0 nhất) trong cả 4 là −1,6 và −1,7. Không phải mỗi nhánh giữ một con, và điểm càng âm càng kém.",
      slide=26, chk="max(-1.7, -2.9, -1.6, -1.8) == -1.6 and max(-1.7, -2.9, -1.8) == -1.7"),
    Q("Từ vựng có V = 10 000 từ, cần sinh câu đích dài T = 5 bằng vét cạn. Số câu ứng viên phải xét là bao nhiêu?",
      "$10^{20}$", ["$5\\times 10^{4}$", "$10^{5}$", "$5^{10000}$"],
      "Mỗi vị trí có V lựa chọn, T vị trí nên có $V^T=(10^4)^5=10^{20}$ câu. $V\\cdot T$ là nhầm thành cộng dồn tuyến tính, còn $T^V$ đảo cơ số và số mũ.",
      slide=21, chk="10000**5 == 10**20"),
    Q("Hai giả thuyết hoàn chỉnh: A dài 4 từ, tổng log xác suất −4,0; B dài 8 từ, tổng −6,4. Dùng chuẩn hoá theo độ dài như slide 36, chọn câu nào?",
      "B, điểm chuẩn hoá −0,8 so với −1,0", ["A, vì tổng log xác suất −4,0 cao hơn", "A, điểm chuẩn hoá −1,0 so với −1,6", "B, vì câu dài hơn luôn được ưu tiên"],
      "Chia cho độ dài: A được −4,0/4 = −1,0, B được −6,4/8 = −0,8, B cao hơn. Chọn theo điểm thô chính là lỗi thiên vị câu ngắn mà chuẩn hoá muốn sửa.",
      slide=36, chk="-6.4/8 > -4.0/4 and abs(-6.4/8 + 0.8) < 1e-9"),
    Q("Câu nguồn 4 từ, điểm chú ý ở một bước giải mã là $e^t = [2, 0, 0, 0]$. Trọng số chú ý dành cho từ thứ nhất xấp xỉ bao nhiêu?",
      "0,71", ["0,50", "1,00", "0,25"],
      "$\\alpha_1 = e^2/(e^2+3\\cdot e^0) = 7{,}389/10{,}389 \\approx 0{,}71$. Softmax không cho trọng số 1 tuyệt đối (đó là argmax), cũng không chia đều 0,25.",
      slide=48, chk="abs(exp(2)/(exp(2)+3) - 0.71) < 0.005"),
    Q("Theo công thức BLEU trên slide, câu dịch dài 9 từ, câu tham chiếu dài 12 từ, cả bốn độ chính xác n-gram đều bằng 0,5. BLEU bằng bao nhiêu?",
      "0,375", ["0,5", "0,667", "0,0047"],
      "Hệ số phạt $\\min(1, 9/12)=0{,}75$, trung bình nhân $(0{,}5^4)^{1/4}=0{,}5$, nên BLEU $=0{,}375$. Quên hệ số phạt ra 0,5; nhân bốn precision mà quên căn bậc 4 thì ra khoảng 0,0047.",
      slide=37, chk="abs(min(1, 9/12) * (0.5**4)**0.25 - 0.375) < 1e-9"),
    Q("Trong dịch máy thống kê với $\\arg\\max_t p(s\\mid t)\\,p(t)$, thành phần nào phải học từ kho văn bản song ngữ?",
      "Mô hình dịch $p(s\\mid t)$", ["Mô hình ngôn ngữ $p(t)$", "Thuật toán giải mã argmax", "Xác suất câu nguồn $p(s)$"],
      "Mô hình dịch cần cặp câu nguồn-đích (kèm gióng hàng) nên học từ kho song ngữ; mô hình ngôn ngữ $p(t)$ chỉ cần văn bản đơn ngữ ngôn ngữ đích. $p(s)$ bị bỏ vì không phụ thuộc $t$.",
      slide=9),
    Q("Khi huấn luyện seq2seq như slide 18, đầu vào của decoder ở mỗi bước là gì?",
      "Từ đúng của câu đích trong kho dữ liệu", ["Từ mà decoder vừa dự đoán ở bước trước", "Trạng thái ẩn cuối của encoder lặp lại", "Từ có xác suất lớn nhất theo beam search"],
      "Lúc huấn luyện ta đưa từ đúng vào (teacher forcing) và cộng các mất mát âm log xác suất. Đưa từ tự dự đoán vào là hành vi lúc suy diễn ở slide 16.",
      slide=18),
    Q("Nhược điểm chính của giải mã tham lam (greedy decoding) là gì?",
      "Chọn sai ở một bước thì không quay lại sửa được", ["Phải xét toàn bộ $V^T$ câu nên quá chậm", "Không thể sinh ra token kết thúc <END>", "Luôn thiên vị câu dài hơn câu ngắn"],
      "Greedy chốt argmax từng bước và từ đã chọn thành đầu vào bước sau, nên lỗi lan tiếp. $V^T$ là chi phí của vét cạn; thiên vị câu ngắn (không phải dài) là vấn đề của điểm thô trong beam search.",
      slide=19),
    Q("Cơ chế chú ý giải quyết nút thắt cổ chai của seq2seq bằng cách nào?",
      "Mỗi bước giải mã truy cập trực tiếp mọi trạng thái ẩn encoder", ["Tăng kích thước vector mã hoá cuối của encoder", "Đảo ngược thứ tự từ của câu nguồn khi mã hoá", "Thay RNN của decoder bằng mạng truyền thẳng"],
      "Attention tính một tổng có trọng số các $h_i$ riêng cho từng bước, nên câu nguồn không còn phải nén vào một vector duy nhất. Tăng kích thước vector chỉ nới nút thắt chứ không bỏ được nó.",
      slide=43),
    Q("Với câu nguồn N = 4 từ và trạng thái ẩn kích thước h = 256, vector ghép $[a_t; s_t]$ ở slide 56 có bao nhiêu chiều?",
      "512", ["256", "260", "8"],
      "$a_t$ là tổng có trọng số các $h_i$ nên cùng kích thước $h=256$; ghép với $s_t\\in\\mathbb{R}^{256}$ được $2h=512$. $\\alpha^t$ mới có kích thước $N=4$, nhầm hai thứ này dễ ra 260.",
      slide=56, chk="2*256 == 512"),
]
