# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 26-28: ghi "3 x 3 transpose convolution, stride 2 pad 1" biến 2x2 thành 4x4; theo công thức chuẩn (PyTorch) (2-1)*2 - 2*1 + 3 = 3, muốn ra 4x4 cần thêm output_padding = 1 (hình vẽ theo cs231n chỉ để minh hoạ).
# LỖI NGUỒN: slide 31: ma trận bên trái ghi hàng đầu "x y x 0 0 0" và hàng hai "0 0 x y x 0"; đúng ra là "x y z 0 0 0" và "0 0 x y z 0" (vế phải ay+bz, bx+cy+dz và ma trận chuyển vị bên phải đều dùng z).
# LỖI NGUỒN: slide 37: ghi "γ = 1 Focal Loss works like Cross Entropy"; đúng ra là γ = 0 (hệ số (1-p)^γ bằng 1), đồ thị ở slide 35 cũng cho đường γ = 0 trùng CE.
# LỖI NGUỒN: slide 39: mục "Dice loss + Focal loss" nhưng công thức ghi CE + FL; đúng ra là DL + FL.
from lec_lib import S, Q

LECTURE = dict(
    id="L09", title="Phân đoạn ngữ nghĩa", en_title="Image Semantic Segmentation",
    note="HocSau_Chuong06_Ung_dung_hoc_sau_trong_thi_giac_may.pdf",
    note_pages="Chương 6, mục 6.6 đến 6.10 (phân đoạn ảnh, upsampling, hàm mục tiêu, các mạng phân đoạn tiêu biểu)",
    intro="""Bài gồm bốn phần: slide 3-16 giới thiệu bài toán phân đoạn ngữ nghĩa và đi từ cửa sổ trượt tới kiến trúc bộ mã hóa - bộ giải mã; slide 17-32 là các lớp tăng độ phân giải (unpooling, max unpooling, tích chập chuyển vị); slide 33-40 là các hàm mục tiêu (BCE, weighted BCE, Focal, Dice, Tversky, kết hợp, boundary); slide 41-47 là FCN, U-Net, U-Net++ và các biến thể xếp chồng. Học xong cần tính được kích thước đầu ra của tích chập chuyển vị, tính Dice/IoU từ TP, FP, FN, giải thích được vì sao Focal và Dice hợp với dữ liệu mất cân bằng, và so sánh kết nối tắt của FCN (cộng) với U-Net (nối kênh). Phần upsampling và hàm mục tiêu hay ra thi nhất.""",
)

SLIDES = [
    S(1, "Bìa: Phân đoạn ngữ nghĩa ảnh", r"""Bài 9 chuyển từ "trong ảnh có gì, ở đâu" sang câu hỏi chi tiết hơn: mỗi điểm ảnh thuộc lớp nào. Đây là phần phân đoạn của Chương 6 trong lecture note.""", v=1),
    S(2, "Mục lục", r"""Bốn phần: bài toán phân đoạn, các lớp tăng độ phân giải (upsampling), hàm mục tiêu, và một số mạng phân đoạn tiêu biểu. Hai phần giữa là phần "kỹ thuật" riêng của phân đoạn, nên đọc kỹ.""", v=1),
    S(3, "Phần 1: Bài toán phân đoạn ảnh", r"""Mở phần đầu: định nghĩa bài toán, ứng dụng và hướng tiếp cận ban đầu.""", v=1),
    S(4, "Các bài toán thị giác máy",
      r"""Hình xếp bốn bài toán theo độ chi tiết của đầu ra. **Phân loại + định vị (classification + localization)**: một đối tượng, một nhãn "CAT" và một hộp. **Phát hiện đối tượng (object detection)**: nhiều hộp, mỗi hộp một nhãn "DOG, DOG, CAT".

**Phân đoạn ngữ nghĩa (semantic segmentation)** ở bên trái: không có khái niệm đối tượng, chỉ có điểm ảnh, mỗi pixel được gán GRASS, CAT, TREE hoặc SKY ("No objects, just pixels"). **Phân đoạn thực thể (instance segmentation)** ở bên phải kết hợp cả hai: tô từng pixel và tách riêng hai con chó thành hai màu khác nhau.

Lỗi hay gặp khi làm trắc nghiệm: nghĩ rằng phân đoạn ngữ nghĩa phân biệt được "chó 1" và "chó 2". Không, việc đó là của phân đoạn thực thể.""",
      v=3, why="Câu phân biệt bốn bài toán, nhất là ngữ nghĩa với thực thể, rất hay xuất hiện trong đề; nó cũng định vị bài này so với bài phát hiện đối tượng."),
    S(5, "Định nghĩa phân đoạn ngữ nghĩa",
      r"""Phân đoạn ngữ nghĩa là **phân loại từng điểm ảnh**: ảnh $H\times W$ cho ra bản đồ nhãn cũng $H\times W$, mỗi ô là chỉ số lớp. Có thể coi đó là $H\cdot W$ bài toán phân loại chạy song song trên cùng một ảnh.

Ý thứ hai trên slide là giới hạn của bài toán: **không phân biệt các đối tượng cùng lớp**. Nhìn ảnh bên phải: hai con bò dính liền nhau và cùng mang nhãn "Cow" một màu nâu; mạng không biết đó là hai con. Muốn đếm được số con bò thì phải dùng phân đoạn thực thể (ví dụ Mask R-CNN).""",
      v=3, why="Định nghĩa gốc của cả bài; mọi thiết kế phía sau (đầu ra cùng kích thước ảnh, hàm mất mát tính trên từng pixel) đều xuất phát từ đây."),
    S(6, "Ứng dụng: ảnh vệ tinh và ảnh hàng không",
      r"""Ảnh hàng không bên trái được gán nhãn từng pixel thành sáu lớp ở chú thích: bề mặt không thấm nước, nhà, thảm thực vật thấp, cây, ô tô, nền. Kết quả dùng cho quy hoạch đô thị, nông nghiệp, theo dõi môi trường. Để ý lớp "Car" rất nhỏ so với các lớp khác: đây là ví dụ điển hình của mất cân bằng lớp sẽ gặp lại ở phần hàm mục tiêu.""", v=2),
    S(7, "Ứng dụng: xe tự hành",
      r"""Ảnh từ bộ dữ liệu Cityscapes: mặt đường tô tím, vỉa hè xanh nhạt, người đi bộ xanh lá, cột biển báo vàng, xe cam. Xe tự hành cần biết pixel nào là đường đi được, không chỉ hộp bao quanh người, nên phân đoạn là đầu vào quan trọng cho khâu ra quyết định.""", v=2),
    S(8, "Ứng dụng: y tế",
      r"""Hàng trên: ảnh X-quang ngực được tô hai phổi và tim. Hàng dưới: ảnh MRI não được tách chất trắng, chất xám, dịch não tủy, rồi chia tiếp thành nhiều vùng giải phẫu. Phân đoạn y tế cho biết vị trí, kích thước khối u hoặc cơ quan; đây là mảnh đất của U-Net ở cuối bài.""", v=2),
    S(9, "Ứng dụng: OCR và phân tích bố cục tài liệu",
      r"""Trước khi nhận dạng ký tự, trang tài liệu được phân đoạn thành các vùng figure, table, section heading, caption, list và paragraph, mỗi loại một màu như chú thích dưới hình. Nhờ vậy bộ OCR biết đọc vùng nào theo thứ tự nào và bỏ qua vùng ảnh.""", v=2),
    S(10, "Cách tiếp cận cửa sổ trượt",
      r"""Cách ngây thơ nhất để tận dụng mạng phân loại sẵn có: **cửa sổ trượt (sliding window)**. Cắt một mảnh (patch) nhỏ quanh mỗi pixel, đưa mảnh đó qua CNN phân loại, nhãn trả về gán cho pixel tâm. Hình cho ba mảnh đỏ, xanh, tím: hai mảnh đầu ra "Cow", mảnh thứ ba ra "Grass". Lặp lại cho mọi pixel là có bản đồ phân đoạn.""", v=2),
    S(11, "Nhược điểm của cửa sổ trượt",
      r"""Dòng chữ đỏ nói thẳng vấn đề: **rất kém hiệu quả**. Ba mảnh trong hình chồng lên nhau gần hết, nhưng mỗi mảnh lại chạy CNN từ đầu, nên các đặc trưng của phần chung bị tính lại nhiều lần.

Ước lượng thô: ảnh $224\times 224$ có hơn 50 nghìn pixel, tức hơn 50 nghìn lượt chạy CNN cho một ảnh. Thêm nữa, kích thước mảnh giới hạn ngữ cảnh mạng nhìn thấy: mảnh nhỏ thì thiếu ngữ cảnh, mảnh lớn thì còn chậm hơn.

Lời giải là tính đặc trưng **một lần cho cả ảnh** rồi chia sẻ giữa các vị trí, đó chính là ý tưởng mạng tích chập hoàn toàn ở các slide sau.""",
      v=3, why="Lý do bỏ cửa sổ trượt (tính lặp trên vùng chồng lấp) là câu hỏi lý thuyết quen thuộc và là động lực của FCN."),
    S(12, "Ý tưởng: dùng toàn tích chập",
      r"""Thay vì cắt mảnh, cho cả ảnh $3\times H\times W$ qua một chồng lớp tích chập giữ nguyên kích thước không gian, được tensor đặc trưng $D\times H\times W$. Lớp tích chập cuối đổi số kênh thành $C$ (số lớp), cho tensor điểm số $C\times H\times W$. Lấy argmax theo chiều kênh tại từng pixel được bản đồ dự đoán $H\times W$. Toàn bộ chỉ cần một lượt truyền thẳng.""", v=2),
    S(13, "Vấn đề: mạng phân loại làm co kích thước",
      r"""Dòng đỏ chỉ ra mâu thuẫn. Mạng phân loại (VGG, ResNet) càng sâu càng **giảm kích thước không gian** bằng pooling hoặc stride, vì chỉ cần một nhãn cho cả ảnh. Phân đoạn thì ngược lại: **đầu ra phải cùng kích thước đầu vào**, $H\times W$.

Nếu lấy nguyên VGG16, sau năm lần pooling ảnh $224\times 224$ chỉ còn $7\times 7$; dự đoán ở độ phân giải đó rồi phóng lên sẽ ra bản đồ rất thô. Ngược lại, nếu bỏ hết pooling thì gặp vấn đề chi phí ở slide sau. Hai slide này đặt ra đúng câu hỏi mà phần upsampling sẽ trả lời.""",
      v=3, why="Mâu thuẫn giữa giảm kích thước để có ngữ nghĩa và giữ kích thước để có chi tiết là lý do tồn tại của kiến trúc encoder-decoder và các lớp upsampling."),
    S(14, "Giữ nguyên độ phân giải: quá tốn kém",
      r"""Phương án "không giảm mẫu chút nào" như hình: mọi lớp tích chập chạy ở độ phân giải gốc $H\times W$. Mũi tên đỏ chỉ ra cái giá: tích chập ở độ phân giải gốc với nhiều kênh $D$ rất tốn phép tính và bộ nhớ, vì chi phí mỗi lớp tỉ lệ với $H\cdot W\cdot D^2$. Ngoài ra, không giảm mẫu thì vùng tiếp nhận tăng rất chậm, mạng khó nhìn được ngữ cảnh rộng.""", v=2),
    S(15, "Kiến trúc giảm mẫu rồi tăng mẫu",
      r"""Lời giải: thiết kế mạng gồm hai nửa. Nửa đầu **giảm mẫu (downsampling)**, gọi là **bộ mã hóa (encoder)**: từ ảnh $3\times H\times W$ xuống $D_1\times H/2\times W/2$, rồi $D_2\times H/4\times W/4$, số kênh tăng dần, độ phân giải giảm, đặc trưng mang nhiều ngữ nghĩa hơn. Nửa sau **tăng mẫu (upsampling)**, gọi là **bộ giải mã (decoder)**: đi ngược lại từ $H/4$ lên $H/2$ rồi về $H\times W$ để cho bản đồ dự đoán.

Cái lợi: phần lớn tính toán diễn ra ở độ phân giải thấp nên rẻ, mà đầu ra vẫn đủ kích thước. Mạng chỉ gồm tích chập, không có lớp kết nối đầy đủ, nên gọi là **mạng tích chập hoàn toàn (FCN)** và nhận được ảnh kích thước bất kỳ.

Trên hình, khối hồng là lớp giảm mẫu, khối xanh dương là lớp tăng mẫu tương ứng.""",
      v=3, why="Kiến trúc encoder-decoder là khung chung của FCN, U-Net và gần như mọi mạng phân đoạn; câu hỏi về vai trò của hai nửa rất hay gặp."),
    S(16, "Giảm mẫu đã biết, tăng mẫu là gì?",
      r"""Hai dòng mới: giảm mẫu thì đã quen từ bài CNN, dùng **pooling** hoặc **tích chập có bước trượt (strided convolution)**. Còn tăng mẫu thì slide để dấu "???": đây là câu hỏi của cả phần tiếp theo.""", v=2),
    S(17, "Phần 2: Các lớp tăng độ phân giải", r"""Mở phần upsampling: đi từ các lớp không có tham số (unpooling) tới lớp học được (tích chập chuyển vị).""", v=1),
    S(18, "Unpooling: Nearest Neighbor và Bed of Nails",
      r"""Hai cách đơn giản nhất để biến bản đồ $2\times 2$ thành $4\times 4$, đều **không có tham số** để học.

- **Nearest Neighbor** (bên trái): mỗi giá trị được sao chép ra cả khối $2\times 2$. Ô 1 thành bốn số 1 ở góc trên trái, ô 4 thành bốn số 4 ở góc dưới phải.
- **Bed of Nails** ("giường đinh", bên phải): mỗi giá trị chỉ đặt vào góc trên trái của khối $2\times 2$, ba ô còn lại điền 0. Ra lưới 1, 0, 2, 0 / 0, 0, 0, 0 / 3, 0, 4, 0 / 0, 0, 0, 0.

Nearest neighbor cho ảnh khối vuông, bed of nails cho ảnh lốm đốm toàn số 0; cả hai thường được nối tiếp bằng một lớp tích chập để làm mịn. Câu hỏi hay gặp: lớp nào có tham số học được? Hai lớp này thì không.""",
      v=3, why="Hai phép unpooling cơ bản hay bị hỏi dưới dạng cho đầu vào nhỏ và yêu cầu viết đầu ra; cũng là mốc so sánh với tích chập chuyển vị."),
    S(19, "Max Unpooling",
      r"""Bed of nails đặt giá trị vào góc cố định, nên vị trí thật của đặc trưng bị mất. **Max unpooling** sửa điều đó: khi max pooling ở bộ mã hóa, mạng **ghi nhớ vị trí** của phần tử lớn nhất trong mỗi khối.

Xem hình trái: khối trên trái chọn 5 (hàng 2, cột 2), khối trên phải chọn 6 (hàng 1, cột 3), khối dưới trái chọn 7, khối dưới phải chọn 8. Sau phần giữa mạng, bộ giải mã nhận đầu vào $2\times 2$ là 1, 2, 3, 4 và đặt từng số **đúng vào vị trí đã nhớ**: số 1 về ô hàng 2 cột 2, số 2 về hàng 1 cột 3, số 3 về hàng 4 cột 1, số 4 về hàng 4 cột 4; các ô khác bằng 0.

Hình dưới nhắc điều kiện: lớp giảm mẫu và lớp tăng mẫu phải **đi theo cặp đối xứng** để vị trí truyền sang được (SegNet dùng đúng cách này). Max unpooling vẫn không có tham số học.""",
      v=3, why="Max unpooling là câu hỏi điền số kinh điển; hiểu nó cũng giúp hiểu vì sao thông tin vị trí từ encoder có ích cho decoder (ý tưởng của skip connection)."),
    S(20, "Nhắc lại: tích chập 3×3, stride 1, pad 1",
      r"""Trước khi sang tăng mẫu học được, slide nhắc lại tích chập thường: bộ lọc $3\times 3$, bước trượt 1, đệm 1, đầu vào $4\times 4$ cho đầu ra $4\times 4$, vì $(4-3+2\cdot 1)/1+1=4$.""", v=1),
    S(21, "Tích chập thường: vị trí đầu tiên",
      r"""Khung đỏ là bộ lọc $3\times 3$ đặt ở góc (lấn ra phần đệm). Tích vô hướng giữa bộ lọc và vùng đầu vào cho **một** số, ghi vào ô hồng ở góc đầu ra.""", v=1),
    S(22, "Tích chập thường: trượt một bước",
      r"""Bộ lọc trượt sang phải 1 pixel (khung xanh), tạo ô xanh kế bên ở đầu ra. Với stride 1, đầu vào dịch 1 thì đầu ra dịch 1, nên kích thước giữ nguyên.""", v=1),
    S(23, "Nhắc lại: tích chập 3×3, stride 2, pad 1",
      r"""Đổi bước trượt thành 2: đầu vào $4\times 4$ chỉ còn cho đầu ra $2\times 2$, vì $\lfloor(4-3+2)/2\rfloor+1=2$. Đây là kiểu giảm mẫu thứ hai ngoài pooling.""", v=1),
    S(24, "Tích chập stride 2: vị trí đầu tiên",
      r"""Như slide 21, bộ lọc ở góc trên trái cho ô hồng của đầu ra $2\times 2$.""", v=1),
    S(25, "Stride là tỉ lệ di chuyển: tích chập có stride như giảm mẫu học được",
      r"""Khung xanh cách khung đỏ **2 pixel** ở đầu vào nhưng ô xanh chỉ cách ô hồng **1 pixel** ở đầu ra. Đó là ý của dòng chữ bên phải: stride là **tỉ lệ giữa quãng di chuyển ở đầu vào và ở đầu ra**. Stride 2 nghĩa là đầu vào đi 2 thì đầu ra đi 1, nên kích thước giảm một nửa.

Khác với max pooling (luật cố định "lấy lớn nhất"), trọng số bộ lọc ở đây được học, nên tích chập có stride được xem là **giảm mẫu học được (learnable downsampling)**.

Giữ cách nhìn "tỉ lệ di chuyển" này: tích chập chuyển vị ở slide 28 chỉ là đảo chiều tỉ lệ đó.""",
      v=3, why="Cách hiểu stride như tỉ lệ di chuyển là chìa khóa để hiểu tích chập chuyển vị; câu hỏi tính kích thước đầu ra dựa trực tiếp vào đây."),
    S(26, "Tích chập chuyển vị: tăng mẫu có tham số",
      r"""Đây là lớp tăng mẫu **có tham số huấn luyện được**: **tích chập chuyển vị (transposed convolution)**. Ví dụ trên slide là bộ lọc $3\times 3$, stride 2, pad 1, biến đầu vào $2\times 2$ thành đầu ra $4\times 4$, tức làm ngược chiều kích thước của slide 23.

Lưu ý con số: theo công thức chuẩn $H_{out}=(H_{in}-1)S-2P+K$ thì $(2-1)\cdot 2-2+3=3$; trong PyTorch muốn ra đúng $4\times 4$ phải thêm `output_padding=1`. Hình của slide (lấy từ cs231n) chỉ minh hoạ ý tưởng, không khớp từng pixel.""", v=2),
    S(27, "Tích chập chuyển vị: đầu vào làm trọng số cho bộ lọc",
      r"""Cách làm ngược với tích chập thường. Lấy ô hồng của đầu vào (một số vô hướng), **nhân nó với toàn bộ bộ lọc** $3\times 3$, rồi ghi khối $3\times 3$ kết quả vào vùng khung đỏ ở đầu ra. Nói cách khác, giá trị đầu vào chính là trọng số nhân vào bản sao của bộ lọc ("Input gives weight for filter").""", v=2),
    S(28, "Tích chập chuyển vị: cộng ở vùng chồng lấp",
      r"""Ô xanh kế bên ở đầu vào cũng nhân với bộ lọc, nhưng khối kết quả (khung xanh) được đặt **dịch 2 pixel** ở đầu ra. Chiều tỉ lệ đã đảo so với slide 25: đầu vào đi 1 thì đầu ra đi 2, nên kích thước tăng gấp đôi.

Vì bộ lọc $3\times 3$ mà bước chỉ 2, hai khối đỏ và xanh **chồng lên nhau một cột**. Ở vùng chồng lấp, các giá trị được **cộng lại** ("Sum where output overlaps").

Công thức kích thước cần nhớ: $H_{out}=(H_{in}-1)\cdot S-2P+K$ (cộng thêm `output_padding` nếu có). Ví dụ phổ biến trong decoder: $K=4,S=2,P=1$ cho $(H-1)\cdot 2-2+4=2H$, tức nhân đôi chính xác. Vì phần chồng lấp được cộng không đều, chọn $K$ không chia hết cho $S$ (như $3$ và $2$) dễ sinh hoa văn ô cờ (checkerboard artifact) trên đầu ra.""",
      v=3, why="Công thức kích thước đầu ra của tích chập chuyển vị và quy tắc cộng ở vùng chồng lấp là dạng bài tính toán hay ra nhất của phần upsampling."),
    S(29, "Các tên gọi khác của tích chập chuyển vị",
      r"""Lớp này có nhiều tên: upconvolution, fractionally strided convolution (tích chập bước trượt phân số, vì nó giống tích chập stride $1/2$), backward strided convolution (vì nó chính là lan truyền ngược của tích chập có stride). Tên **deconvolution** rất phổ biến (FCN dùng chữ "Deconv") nhưng slide khuyên tránh: trong toán học, deconvolution là phép **khôi phục ngược** tích chập, còn lớp này không đảo ngược được tích chập, nó chỉ khôi phục **kích thước**, không khôi phục giá trị.""", v=2),
    S(30, "Ví dụ 1D của tích chập chuyển vị",
      r"""Ví dụ một chiều cho thấy rõ cơ chế. Đầu vào có hai số $a, b$; bộ lọc có ba trọng số $x, y, z$; stride 2.

- Số $a$ nhân với bộ lọc cho bản sao $ax, ay, az$ (khung đỏ) ở ba ô đầu.
- Số $b$ nhân với bộ lọc cho $bx, by, bz$ (khung xanh), đặt dịch xuống 2 ô.
- Ô thứ ba bị hai bản sao chồng nhau nên bằng $az+bx$.

Đầu ra dài 5: $[ax,\ ay,\ az+bx,\ by,\ bz]$, đúng công thức $(2-1)\cdot 2+3=5$ khi không đệm. Nếu thi cho số cụ thể, ví dụ $a=1, b=2$ và bộ lọc $[1,2,3]$, ta có $[1, 2, 3+2, 4, 6]=[1,2,5,4,6]$.""",
      v=3, why="Ví dụ 1D là cách nhanh nhất để tự tính tay một phép tích chập chuyển vị, dạng bài điền số dễ ra trong đề."),
    S(31, "Tích chập dưới dạng nhân ma trận",
      r"""Slide giải thích vì sao gọi là "chuyển vị". Tích chập 1D (kernel 3, stride 2, pad 1) viết được thành phép nhân ma trận $\vec{x} * \vec{a} = X\vec{a}$: mỗi hàng của $X$ là bộ lọc đặt ở một vị trí trượt. Với đầu vào đã đệm $[0,a,b,c,d,0]$, hai hàng cho $ay+bz$ và $bx+cy+dz$.

Trên slide, ma trận bên trái ghi hàng đầu "$x\ y\ x\ 0\ 0\ 0$" và hàng hai "$0\ 0\ x\ y\ x\ 0$"; đúng ra phải là $x\ y\ z$ ở cả hai hàng (vế phải $ay+bz$ và ma trận bên phải cho thấy điều đó).

Tích chập chuyển vị là nhân với **ma trận chuyển vị** $X^T$ (6×2): vector 2 phần tử $[a,b]$ thành vector 6 phần tử $[ax, ay, az+bx, by, bz, 0]$, khớp đúng ví dụ 1D slide trước. Vậy tích chập biến 6 thành 2, chuyển vị của nó biến 2 thành 6: đổi được kích thước, nhưng $X^T$ không phải ma trận nghịch đảo của $X$. Đây cũng là lý do lan truyền ngược của tích chập chính là một phép tích chập chuyển vị.""",
      v=3, why="Góc nhìn ma trận giải thích chính xác tên gọi 'chuyển vị' và vì sao không nên gọi là deconvolution; câu hỏi lý thuyết hay khai thác điểm này."),
    S(32, "Tổng kết ý tưởng phân đoạn ngữ nghĩa",
      r"""Slide gom lại toàn bộ phần 1 và 2 trên một hình.

- **Giảm mẫu** (chữ đỏ, nửa trái): pooling hoặc tích chập có stride, đưa $3\times H\times W$ xuống $D_1\times H/2\times W/2$, $D_2\times H/4\times W/4$, $D_3\times H/4\times W/4$.
- **Tăng mẫu** (chữ xanh, nửa phải): unpooling (nearest neighbor, bed of nails, max unpooling) hoặc tích chập chuyển vị có stride, đưa ngược về $H\times W$.

Đầu ra là tensor điểm số $C\times H\times W$, argmax từng pixel cho bản đồ dự đoán. Bảng so sánh nên nhớ: unpooling không có tham số, tích chập chuyển vị có tham số; max unpooling cần nhớ chỉ số từ lớp pooling tương ứng.""",
      v=3, why="Bức tranh tổng thể encoder-decoder và bảng phân loại các lớp giảm/tăng mẫu là thứ cần nhớ thuộc để làm câu hỏi so sánh."),
    S(33, "Phần 3: Hàm mục tiêu cho phân đoạn", r"""Mở phần hàm mục tiêu (objective function, hàm mất mát): mạng đã cho xác suất từng pixel, giờ cần cách đo sai lệch với mặt nạ thật.""", v=1),
    S(34, "Bản đồ các họ hàm mục tiêu",
      r"""Sơ đồ chia hàm mục tiêu thành bốn họ theo màu. **Dựa trên phân phối** (xanh dương): Cross Entropy và các biến thể WCE, DPCE, TopK, Focal. **Dựa trên vùng** (vàng): Dice, IoU/Jaccard, Tversky, GD, Lovasz. **Dựa trên biên** (xanh lá): Boundary loss, HD loss. **Kết hợp** (đỏ): Combo, DiceFocal, DiceTopK, ELL.

Mũi tên ghi quan hệ: Focal là CE "giảm trọng mẫu dễ", Tversky là Dice "đặt trọng số cho FP và FN" với $\alpha+\beta=1$, IoU liên hệ Dice qua $\text{IoU}=\text{Dice}/(2-\text{Dice})$. Các slide sau đi lần lượt từng họ.""", v=2),
    S(35, "Hàm mục tiêu dựa trên phân phối: BCE",
      r"""Họ này coi phân đoạn là **phân loại độc lập trên từng pixel** rồi lấy trung bình. Với hai lớp (đối tượng/nền), dùng **cross-entropy nhị phân (BCE)**:
$$L_{BCE}(y,\hat{y}) = -\big(y\log\hat{y} + (1-y)\log(1-\hat{y})\big)$$
với $y\in\{0,1\}$ là nhãn thật của pixel, $\hat{y}$ là xác suất dự đoán là đối tượng.

Phần dưới nhắc nguồn gốc lý thuyết thông tin: lượng tin $I=-\log P$, entropy $H$ là kỳ vọng lượng tin, và cross-entropy $H(p,q)=H(p)+D_{KL}(p\Vert q)$. Vì $H(p)$ của nhãn thật là hằng số, cực tiểu CE tương đương cực tiểu KL, tức kéo phân phối dự đoán về phân phối thật. Ví dụ số: pixel đối tượng ($y=1$) dự đoán $\hat{y}=0{,}9$ cho mất mát $-\ln 0{,}9\approx 0{,}105$; dự đoán $0{,}1$ cho $-\ln 0{,}1\approx 2{,}30$.

Đồ thị góc phải là so sánh CE với Focal, sẽ dùng ở slide 37.""",
      v=3, why="BCE là hàm mất mát mặc định cho phân đoạn nhị phân và là gốc của Weighted BCE, Focal; câu tính giá trị BCE cho một pixel rất dễ ra."),
    S(36, "Weighted Binary Cross-Entropy",
      r"""Khi đối tượng chiếm rất ít pixel (khối u nhỏ, ô tô trong ảnh vệ tinh), mạng có thể đoán "nền" ở mọi nơi mà mất mát trung bình vẫn thấp. **BCE có trọng số** thêm hệ số $\beta$ vào số hạng của lớp dương:
$$L_{W\text{-}BCE}(y,\hat{y}) = -\big(\beta\, y\log\hat{y} + (1-y)\log(1-\hat{y})\big)$$

Đọc theo trực giác: $\beta>1$ làm việc **bỏ sót pixel đối tượng** (âm tính giả, false negative) bị phạt nặng hơn, mạng sẽ mạnh dạn tô đối tượng hơn, số FN giảm. $\beta<1$ thì ngược lại, mạng dè dặt hơn, số dương tính giả (false positive) giảm. Ví dụ: với $\beta=5$, một pixel đối tượng đoán $\hat{y}=0{,}1$ chịu mất mát $5\cdot 2{,}30\approx 11{,}5$ thay vì $2{,}30$.

Lỗi hay nhầm: đảo chiều, cho rằng $\beta>1$ giảm FP.""",
      v=3, why="Chiều tác động của β lên FN/FP là câu hỏi bẫy quen thuộc; xử lý mất cân bằng lớp là vấn đề thực tế gặp ở hầu hết bài toán phân đoạn."),
    S(37, "Focal Loss",
      r"""**Focal loss** giải quyết mất cân bằng theo cách khác: thay vì chỉ cân theo lớp, nó **giảm trọng số các mẫu dễ** (pixel đã đoán đúng với xác suất cao, thường là nền) để mạng tập trung vào mẫu khó. Viết gọn theo xác suất của lớp đúng $p_t$: $FL(p_t)=-\alpha_t(1-p_t)^{\gamma}\log p_t$. Công thức trên slide là dạng khai triển cho hai lớp, với $\alpha$ cho lớp dương và $1-\alpha$ cho lớp âm.

Hệ số $(1-p_t)^\gamma$ là điểm mấu chốt. Với $\gamma=2$: pixel dễ có $p_t=0{,}9$ bị nhân $0{,}1^2=0{,}01$, tức giảm 100 lần; pixel khó có $p_t=0{,}5$ chỉ bị nhân $0{,}25$. Đồ thị ở slide 35 cho thấy $\gamma$ càng lớn, đường cong càng sát 0 ở vùng "well-classified".

Slide ghi "γ = 1 Focal Loss works like Cross Entropy"; đúng ra là **$\gamma=0$** thì $(1-p_t)^0=1$ và focal loss trở về CE (đường $\gamma=0$ trùng CE trên đồ thị). $\alpha\in[0,1]$ là siêu tham số cân bằng lớp, giống $\beta$ của slide trước.""",
      v=3, why="Vai trò của γ và α, đặc biệt giá trị γ làm Focal trùng CE, là câu thi rất hay gặp; Focal loss còn dùng lại trong phát hiện đối tượng (RetinaNet)."),
    S(38, "Hàm mục tiêu dựa trên vùng: Dice, IoU, Tversky",
      r"""Họ này đo **mức chồng khớp giữa vùng dự đoán $X$ và vùng thật $Y$** thay vì sai số từng pixel.
$$DC=\frac{2TP}{2TP+FP+FN}=\frac{2|X\cap Y|}{|X|+|Y|},\qquad IoU=\frac{TP}{TP+FP+FN}=\frac{|X\cap Y|}{|X\cup Y|}$$
Ví dụ: TP = 60, FP = 20, FN = 20 cho $DC=120/160=0{,}75$ và $IoU=60/100=0{,}6$. Luôn có $IoU=DC/(2-DC)$, nên Dice luôn lớn hơn hoặc bằng IoU.

**Dice loss** $DL=1-\frac{2p\hat{p}+1}{p+\hat{p}+1}$ dùng xác suất mềm $\hat{p}$ thay cho tập cứng để lấy đạo hàm được; số $+1$ là hệ số làm trơn, tránh chia cho 0 khi ảnh không có đối tượng. Vì TN (pixel nền đoán đúng) không có mặt trong công thức, vùng nền khổng lồ không lấn át được, nên Dice hợp với dữ liệu mất cân bằng.

**Tversky** tổng quát hóa Dice bằng cách cân FP và FN khác nhau qua $\beta$ (và $1-\beta$); $\beta=0{,}5$ cho lại đúng Dice. Tversky loss là $1-TI$.""",
      v=3, why="Tính Dice, IoU từ TP/FP/FN và chuyển đổi giữa chúng là dạng bài tính toán gần như chắc chắn có; Dice loss là lựa chọn chuẩn trong phân đoạn y tế."),
    S(39, "Hàm mục tiêu kết hợp",
      r"""Thực tế hay cộng hai họ để lấy ưu điểm của cả hai: CE/Focal cho gradient ổn định từ từng pixel, Dice tối ưu trực tiếp độ chồng khớp vùng. Dòng đầu là $CE+DL$. Dòng hai đề "Dice loss + Focal loss" nhưng công thức trên slide ghi $CE+FL$; đúng ra phải là $DL(p,\hat{p})+FL(p,\hat{p})$.""", v=2),
    S(40, "Hàm mục tiêu dựa trên biên",
      r"""Boundary loss đo **khoảng cách giữa hai đường biên** $\partial G$ (thật, xanh) và $\partial S$ (dự đoán, đỏ) thay vì so vùng. Hình (a): với mỗi điểm $p$ trên biên thật, lấy điểm tương ứng $y_{\partial S}(p)$ trên biên dự đoán và cộng bình phương khoảng cách. Hình (b) đổi tích phân trên biên thành tích phân trên vùng lệch $\Delta S$ (màu xám) có trọng số là bản đồ khoảng cách $D_G$, nên tính được bằng tích chập thông thường. Họ này giúp viền sắc hơn, thường dùng kèm Dice hoặc CE.""", v=2),
    S(41, "Phần 4: Một số mạng phân đoạn tiêu biểu", r"""Mở phần kiến trúc: FCN, U-Net, U-Net++ và các mạng U-Net xếp chồng.""", v=1),
    S(42, "FCN với hai kết nối tắt",
      r"""Hình là **FCN** (Fully Convolutional Network, Long và cộng sự 2015) dựng trên VGG16: các khối đỏ là Conv + ReLU với số kênh 64, 128, 256, 512, 512, khối xanh là max pooling; hai lớp kết nối đầy đủ 4096 được thay bằng tích chập, rồi một tích chập $1\times 1$ cho 6 kênh (6 lớp) ở độ phân giải thô nhất.

Vấn đề: sau năm lần pooling, dự đoán chỉ còn 1/32 kích thước ảnh. FCN thêm **hai kết nối tắt (skip connection)**: Predict2 lấy từ sau pool4, Predict3 lấy từ sau pool3, mỗi nhánh cũng qua tích chập ra 6 kênh. Dự đoán thô được Deconv (tích chập chuyển vị) phóng to rồi **cộng** (dấu $\oplus$) với Predict2, lại phóng to rồi cộng với Predict3, cuối cùng phóng to về kích thước ảnh và qua Softmax.

Lý do: lớp sâu biết "cái gì" (ngữ nghĩa) nhưng mờ về "ở đâu"; lớp nông độ phân giải cao giữ chi tiết vị trí. Cộng hai nguồn cho kết quả vừa đúng nhãn vừa sắc viền.""",
      v=3, why="FCN là mạng phân đoạn đầu tiên huấn luyện đầu-cuối và là nơi ra đời skip connection cho phân đoạn; chi tiết 'cộng' (khác với 'nối' của U-Net) là câu so sánh hay thi."),
    S(43, "FCN-32s, FCN-16s, FCN-8s",
      r"""Hình giải thích ba phiên bản theo **bước nhảy của lần phóng to cuối**.

- **FCN-32s**: chỉ dùng dự đoán sau pool5 (1/32 ảnh), phóng to 32 lần một phát.
- **FCN-16s**: phóng dự đoán pool5 lên 2 lần, cộng với dự đoán từ pool4 (1/16), rồi phóng to 16 lần.
- **FCN-8s**: lấy kết quả trên phóng lên 2 lần nữa, cộng với dự đoán từ pool3 (1/8), rồi phóng to 8 lần.

Hàng trên cho thấy kích thước lưới thu nhỏ dần qua pool1 tới pool5; hàng dưới là đường đi của các nhánh (nét đứt pool4, chấm pool3). Con số trong tên càng nhỏ thì bước phóng cuối càng ngắn, càng nhiều chi tiết từ lớp nông, kết quả càng mịn. Mạng ở slide 42 chính là FCN-8s.""",
      v=3, why="Ý nghĩa con số 32/16/8 và việc FCN-8s dùng ba tầng đặc trưng là câu hỏi quen thuộc về FCN."),
    S(44, "Kết quả FCN-32s, 16s, 8s",
      r"""So với ground truth (người đi xe đạp), FCN-32s cho vệt hồng và xanh rất tròn, gần như mất hết hình dáng. FCN-16s rồi FCN-8s lần lượt hiện ra đầu, tay, bánh xe rõ hơn. Ngay cả FCN-8s vẫn bỏ sót chi tiết mảnh như khung xe, đây là động lực cho các kiến trúc giải mã kỹ hơn như U-Net.""", v=2),
    S(45, "U-Net",
      r"""**U-Net** (Ronneberger và cộng sự 2015) được thiết kế cho ảnh y sinh, nay là kiến trúc phổ biến nhất trong phân đoạn y tế. Hình chữ U gồm hai nhánh đối xứng.

- **Đường co (contraction path)**, bên trái: mỗi tầng gồm hai tích chập $3\times 3$ + ReLU không đệm rồi max pooling $2\times 2$. Ảnh vào $572\times 572$ một kênh, qua hai tích chập còn $570$ rồi $568$; số kênh tăng 64, 128, 256, 512, tới 1024 ở đáy. Ô xanh góc dưới tóm tắt: tăng "What", giảm "Where".
- **Đường giãn (expansion path)**, bên phải: mỗi tầng dùng up-conv $2\times 2$ (tích chập chuyển vị) nhân đôi kích thước, rồi hai tích chập $3\times 3$.
- **Copy and crop** (mũi tên xám): bản đồ đặc trưng của đường co được cắt cho vừa rồi **nối theo kênh (concatenate)** vào đường giãn cùng tầng. Đây là khác biệt chính với FCN, vốn **cộng** điểm số dự đoán.
- Cuối cùng tích chập $1\times 1$ đưa 64 kênh về 2 lớp, đầu ra $388\times 388$.

Đầu ra nhỏ hơn đầu vào do tích chập không đệm; vì vậy mới cần "crop". Nối kênh giữ nguyên cả đặc trưng chi tiết lẫn ngữ nghĩa, để lớp tích chập sau tự học cách kết hợp.""",
      v=3, why="U-Net là kiến trúc phân đoạn quan trọng nhất của bài; câu 'U-Net khác FCN ở chỗ nối kênh thay vì cộng' và các con số kích thước 572, 388 rất hay xuất hiện."),
    S(46, "U-Net++",
      r"""U-Net++ nhận xét rằng kết nối tắt của U-Net nối thẳng đặc trưng nông của bộ mã hóa với đặc trưng sâu của bộ giải mã, hai thứ cách nhau một **khoảng cách ngữ nghĩa (semantic gap)**. Lời giải: chèn các nút tích chập trung gian $X^{i,j}$ (màu xanh lá ở hình a) trên đường tắt, nối dày đặc với nhau. Hình (b) ghi công thức: ví dụ $x^{0,2}=H[x^{0,0},x^{0,1},U(x^{1,1})]$, tức mỗi nút nhận mọi nút trước cùng hàng cộng nút tầng dưới đã tăng mẫu. Hình (c) cho thấy mạng chứa sẵn các U-Net con độ sâu 1 đến 4, có thể huấn luyện với giám sát sâu rồi cắt tỉa khi suy diễn.""", v=2),
    S(47, "Stacked U-Nets và Coupled U-Nets",
      r"""Một hướng khác là xếp nhiều U-Net nối tiếp để tinh chỉnh dần kết quả. **Stacked U-Nets** (giữa): các U-Net nối tiếp, bên trong dùng khối residual với phép cộng từng phần tử. **Coupled U-Nets (CU-Nets)** (phải): cũng nối tiếp, nhưng thêm các kết nối tắt **giữa các U-Net** với nhau, dùng nối kênh qua khối bottleneck. Hình trái là Dense U-Nets dùng khối dense để so sánh.""", v=2),
    S(48, "Tài liệu tham khảo",
      r"""Phần upsampling lấy từ bài giảng cs231n (Stanford); phần hàm mục tiêu lấy từ bài viết "Losses for segmentation" của lars76, nơi có cả công thức và mã cho từng hàm.""", v=1),
]

QUESTIONS = [
    Q("Điểm khác nhau cốt lõi giữa phân đoạn ngữ nghĩa và phân đoạn thực thể là gì?",
      "Phân đoạn thực thể tách riêng từng đối tượng cùng lớp, ngữ nghĩa thì không",
      ["Phân đoạn ngữ nghĩa chỉ trả về hộp giới hạn, không gán nhãn cho pixel",
       "Phân đoạn thực thể chỉ gán một nhãn chung cho toàn bộ bức ảnh đầu vào",
       "Phân đoạn ngữ nghĩa tách riêng từng con chó, thực thể thì gộp chung lại"],
      "Cả hai đều gán nhãn từng pixel; phân đoạn ngữ nghĩa cho hai con bò cùng nhãn 'cow', còn phân đoạn thực thể tách 'bò 1', 'bò 2'. Phương án cuối đảo ngược hai bài toán.",
      slide=5),
    Q("Tích chập chuyển vị với bộ lọc 4×4, stride 2, padding 1 nhận bản đồ đặc trưng 16×16. Kích thước không gian đầu ra là bao nhiêu?",
      "32×32", ["30×30", "34×34", "8×8"],
      "Dùng $H_{out}=(H_{in}-1)S-2P+K=(16-1)\\cdot 2-2+4=32$. Đáp án 8×8 là nhầm sang tích chập thường (giảm mẫu), 30 và 34 là quên hoặc cộng thừa số hạng.",
      slide=28, chk="(16-1)*2 - 2*1 + 4 == 32"),
    Q("Trong ví dụ 1D, đầu vào [a, b] = [1, 2], bộ lọc [x, y, z] = [1, 2, 3], tích chập chuyển vị stride 2, không đệm. Phần tử thứ ba của đầu ra bằng bao nhiêu?",
      "5", ["3", "2", "6"],
      "Đầu ra là $[ax, ay, az+bx, by, bz]$; phần tử thứ ba là vùng chồng lấp $az+bx=3+2=5$. Đáp án 3 hoặc 2 là quên cộng phần chồng lấp.",
      slide=30, chk="1*3 + 2*1 == 5"),
    Q("Một mặt nạ dự đoán có TP = 60, FP = 20, FN = 20 pixel. Hệ số Dice bằng bao nhiêu?",
      "0,75", ["0,60", "0,86", "0,50"],
      "$DC=2TP/(2TP+FP+FN)=120/160=0{,}75$. 0,60 là IoU $=60/100$, nhầm hai độ đo; 0,86 và 0,50 là sai mẫu số.",
      slide=38, chk="abs(2*60/(2*60+20+20) - 0.75) < 1e-9"),
    Q("Một mô hình đạt Dice = 0,8 trên tập kiểm tra. IoU tương ứng xấp xỉ bao nhiêu?",
      "0,667", ["0,800", "0,889", "0,640"],
      "$IoU=DC/(2-DC)=0{,}8/1{,}2\\approx 0{,}667$; IoU luôn không lớn hơn Dice. 0,889 là áp ngược công thức $2\\,IoU/(1+IoU)$, 0,640 là bình phương Dice.",
      slide=38, chk="abs(0.8/(2-0.8) - 0.667) < 1e-3"),
    Q("Với Focal loss, γ = 2, một pixel nền được dự đoán đúng với xác suất p_t = 0,9. Mất mát của pixel này bị nhân với hệ số bao nhiêu so với cross-entropy?",
      "0,01", ["0,1", "0,81", "0,19"],
      "Hệ số là $(1-p_t)^\\gamma=0{,}1^2=0{,}01$, tức giảm 100 lần. 0,1 là quên lũy thừa, 0,81 là $p_t^2$, 0,19 là $1-p_t^2$.",
      slide=37, chk="abs((1-0.9)**2 - 0.01) < 1e-12"),
    Q("Giá trị nào của γ làm Focal loss (với α cố định) trở về đúng cross-entropy có trọng số?",
      "γ = 0", ["γ = 1", "γ = 2", "γ = 0,5"],
      "Khi γ = 0, $(1-p_t)^0=1$ nên FL bằng CE. Slide 37 ghi γ = 1 là lỗi; với γ = 1 mất mát vẫn bị nhân $(1-p_t)$.",
      slide=37),
    Q("Trong Weighted BCE, muốn giảm số pixel đối tượng bị bỏ sót (false negative) thì chọn β thế nào?",
      "β > 1 để phạt nặng hơn lỗi bỏ sót pixel lớp dương",
      ["β < 1 để mạng dè dặt hơn khi tô pixel đối tượng", "β = 1 vì hệ số β không ảnh hưởng tới số lượng FN",
       "β = 0 để bỏ hẳn số hạng của lớp dương khỏi hàm"],
      "β nhân vào số hạng $y\\log\\hat{y}$ của pixel dương; β > 1 làm bỏ sót đối tượng tốn kém hơn nên FN giảm. β < 1 làm giảm FP, β = 0 khiến mạng không học lớp dương.",
      slide=36),
    Q("Điểm khác biệt chính giữa kết nối tắt của U-Net và của FCN là gì?",
      "U-Net nối (concatenate) bản đồ đặc trưng, FCN cộng các dự đoán",
      ["U-Net cộng bản đồ đặc trưng, FCN nối các dự đoán theo kênh",
       "U-Net không có kết nối tắt, chỉ dùng tích chập chuyển vị",
       "FCN nối đặc trưng nhờ max unpooling, U-Net thì dùng pooling"],
      "FCN cộng điểm số dự đoán từ pool3, pool4 với dự đoán phóng to; U-Net copy-and-crop rồi nối theo kênh để lớp tích chập sau tự học cách kết hợp.",
      slide=45),
    Q("Trong U-Net gốc, ảnh vào 572×572 đi qua hai tích chập 3×3 không đệm, stride 1. Kích thước bản đồ đặc trưng sau hai lớp này là bao nhiêu?",
      "568×568", ["572×572", "570×570", "284×284"],
      "Mỗi tích chập 3×3 không đệm bớt 2 pixel: 572 → 570 → 568. 572 là tưởng có đệm, 570 là chỉ tính một lớp, 284 là nhầm với sau max pooling.",
      slide=45, chk="(572-3+1)-3+1 == 568"),
]
