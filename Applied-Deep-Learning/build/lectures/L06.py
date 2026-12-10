# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 39: "Push all regions (about 2000) over CNN extractor network at the same time" dễ hiểu nhầm; Fast R-CNN đưa CẢ ẢNH qua CNN một lần, khoảng 2000 vùng chỉ được chiếu lên bản đồ đặc trưng.
# LỖI NGUỒN: slide 49: "box offset: 4 real numbers in the range [0, 1]" chưa chính xác; trong YOLOv2 chỉ độ dời tâm sigma(t_x), sigma(t_y) nằm trong [0, 1], còn t_w, t_h là số mũ co giãn theo anchor (không bị chặn).
# LỖI NGUỒN: slide 50: sơ đồ YOLO v2 giữ ảnh 448x448 và lưới 7x7 để so với v1; bài báo gốc YOLOv2 dùng ảnh 416x416 cho lưới 13x13 (đơn giản hoá, không hẳn sai).
# LỖI NGUỒN: slide 53: sơ đồ vẽ phép cộng (+) kiểu FPN khi gộp nhánh tăng độ phân giải; YOLOv3 gốc nối (concat) như slide 54 vẽ.
# LỖI NGUỒN: slide 57: hàm mục tiêu ghi L(x,c,,l,g), thừa một dấu phẩy; đúng là L(x,c,l,g).
# LỖI NGUỒN: slide 58, 59: "CornetNet" đúng là CornerNet; slide 59: "RedefineDet" đúng là RefineDet (slide 58 ghi đúng).
from lec_lib import S, Q

LECTURE = dict(
    id="L06", title="Phát hiện đối tượng", en_title="Object Detection",
    note="HocSau_Chuong06_Ung_dung_hoc_sau_trong_thi_giac_may.pdf",
    note_pages="Chương 6, mục 6.1 đến 6.5 (thị giác máy, phát hiện đối tượng, mạng hai giai đoạn và một giai đoạn)",
    intro="""Bài gồm bốn phần: slide 3-23 giới thiệu thị giác máy tính và ứng dụng; slide 24-30 đặt bài toán phát hiện đối tượng (object detection) cạnh phân loại, định vị và phân đoạn; slide 31-40 đi qua các mạng hai giai đoạn từ cửa sổ trượt, Selective Search tới R-CNN, Fast R-CNN, Faster R-CNN; slide 41-61 là các mạng một giai đoạn YOLO v1/v2/v3, SSD và so sánh tốc độ với độ chính xác.
Học xong cần giải thích được vì sao mỗi thế hệ R-CNN nhanh hơn thế hệ trước, tính được kích thước tensor đầu ra của YOLO và SSD, tính IoU và chạy tay non-maximum suppression. Phần hay ra thi: kích thước đầu ra YOLO (7×7×30, 125, 75), anchor box, NMS, hàm mất mát YOLO, khác biệt một giai đoạn và hai giai đoạn.""",
)

SLIDES = [
    S(1, "Bìa: Phát hiện đối tượng", "Bài 6 của môn: phát hiện đối tượng (object detection), tức là tìm xem trong ảnh có những vật gì và mỗi vật nằm ở đâu.", v=1),
    S(2, "Dàn ý bài học",
      """Bài đi theo bốn phần: tổng quan thị giác máy tính, giới thiệu bài toán phát hiện đối tượng, nhóm mạng có đề xuất vùng (R-CNN, Fast R-CNN, Faster R-CNN) và nhóm mạng không đề xuất vùng (YOLO, SSD). Hai phần cuối là trọng tâm thi.""", v=1),
    S(3, "Chia phần: Tổng quan thị giác máy tính", "Phần mở đầu nói thị giác máy tính là gì, nó giao với những ngành nào và được ứng dụng ở đâu.", v=1),
    S(4, "Thị giác máy tính là gì",
      """Sơ đồ đặt hai hệ thống song song: con người dùng mắt để thu ảnh và bộ não để diễn giải; máy dùng camera để thu và máy tính để diễn giải. Đầu ra mong muốn giống nhau: các khái niệm như "vườn, mùa xuân, cây cầu, mặt nước".
Thị giác máy tính (computer vision) là ngành xây dựng thuật toán để rút thông tin có nghĩa từ ảnh số và dùng thông tin đó cho các ứng dụng khác. Phần khó nằm ở khâu "diễn giải", không phải khâu thu ảnh.""", v=2),
    S(5, "Quan hệ giữa thị giác máy tính và các ngành khác",
      """Thị giác máy tính nằm giữa xử lý ảnh, thị giác máy (machine vision) và giao với học máy, toán (thống kê, hình học, tối ưu), vật lý (quang học), xử lý tín hiệu, robot và sinh học thần kinh. Lecture note liệt kê đúng các nguồn này: toán cho nền tảng thuật toán, vật lý cho cách ánh sáng tạo ảnh, sinh học cho cảm hứng từ thị giác người.""", v=1),
    S(6, "Mắt người rất nhạy",
      """Thí nghiệm kiểu Potter, Biederman (thập niên 1970): ảnh chỉ hiện khoảng 100 ms, người xem chưa từng thấy ảnh, vẫn trả lời ngay có người trong ảnh hay không. Con người phát hiện đối tượng gần như không tốn sức; đó là mức chuẩn mà máy muốn đạt.""", v=1),
    S(7, "Cái giá của tốc độ: ảo giác khuôn mặt",
      """Tốc độ của thị giác người đi kèm những điểm yếu. Ảnh này là một ảo giác khuôn mặt quen thuộc trong các bài giảng thị giác: hai người dường như khác nhau, nhưng phần mặt bên trong của người phía sau được ghép từ người phía trước, chỉ tóc và khuôn đầu khác. Não ta dựa nhiều vào ngữ cảnh nên "nhận ra" hai người khác nhau.""", v=1),
    S(8, "Ảo giác màu ô A và ô B",
      """Đây là ảo giác bàn cờ có bóng đổ của Edward H. Adelson. Ô A trông tối, ô B trông sáng, nhưng hai ô có đúng cùng mức xám; các dải xám đặc trên slide nối hai ô để ta thấy điều đó. Não tự "bù" bóng của khối trụ, còn máy chỉ thấy giá trị điểm ảnh.""", v=1),
    S(9, "Mục tiêu của thị giác máy tính",
      """Bên trái là cái ta thấy: một đầu tàu lao qua tường nhà ga Montparnasse năm 1895. Bên phải là cái máy thấy: một ma trận số, mỗi ô là cường độ một điểm ảnh.
Mục tiêu của thị giác máy tính là bắc cầu từ ma trận số đó sang ngữ nghĩa (semantics), ví dụ "một đoàn tàu bị trật khỏi ga". Mọi mạng trong bài này, từ R-CNN tới YOLO, đều là một cách xây cây cầu ấy cho bài toán "vật gì, ở đâu".""", v=2),
    S(10, "Vì sao nên học thị giác máy tính",
      """Ảnh và video có ở khắp nơi: album cá nhân, phim, tin tức, thể thao, camera giám sát an ninh, ảnh y tế, ảnh viễn thám, ảnh thiên văn, cùng các dịch vụ tìm kiếm ảnh như Google Images, Flickr, YouTube. Lượng dữ liệu này quá lớn để con người tự xem và gán nhãn.""", v=1),
    S(11, "Thị giác máy như một công cụ đo đạc",
      """Máy có thể đo: stereo thời gian thực trên xe tự hành sao Hoả, structure from motion (dựng cấu trúc 3D từ chuỗi ảnh chuyển động, Pollefeys và cộng sự), và dựng mô hình 3D nhà thờ Đức Bà từ ảnh trên Internet (Goesele và cộng sự).""", v=1),
    S(12, "Thị giác máy là nguồn thông tin ngữ nghĩa",
      """Một tấm ảnh công viên giải trí chứa rất nhiều tầng nghĩa: vật thể (cây, ô dù, đu quay), hoạt động (người xếp hàng, người ngồi trên trò chơi), cảnh, địa điểm (Cedar Point, hồ Erie), chữ viết, khuôn mặt, cảm xúc. Phát hiện đối tượng lo phần "vật thể và vị trí" trong danh sách này.""", v=1),
    S(13, "Dựng mô hình 3D thành phố", "Bing Maps, Google Street View dựng mô hình 3D thành phố từ ảnh chụp; đây là ứng dụng đo đạc và tái tạo 3D của thị giác máy.", v=1),
    S(14, "Phát hiện khuôn mặt trên máy ảnh",
      """Nhiều máy ảnh số (Canon, Sony, Fuji) tự phát hiện khuôn mặt (face detection) và vẽ khung quanh từng mặt để lấy nét. Đây là một ví dụ phát hiện đối tượng sớm và phổ biến nhất trong đời sống.""", v=1),
    S(15, "Nhận dạng khuôn mặt: Apple iPhoto",
      """Nhận dạng khuôn mặt (face recognition) đi xa hơn phát hiện: không chỉ biết "có một khuôn mặt ở đây" mà còn biết đó là ai, để gom ảnh theo người.""", v=1),
    S(16, "Phát hiện nụ cười", "Máy ảnh Sony Cyber-shot T70 có chế độ Smile Shutter: phát hiện khuôn mặt rồi tự bấm máy khi khuôn mặt đó cười.", v=1),
    S(17, "Sinh trắc học: mống mắt",
      """Cô gái Afghanistan trên bìa National Geographic được xác định lại danh tính sau nhiều năm nhờ so mẫu mống mắt (iris). Mống mắt là đặc điểm sinh trắc học (biometrics) gần như duy nhất cho mỗi người.""", v=1),
    S(18, "Sinh trắc học: vân tay và khuôn mặt", "Máy quét vân tay trên laptop, chuột và Face ID trên iPhone X là các hệ thống sinh trắc học dùng thị giác máy hằng ngày.", v=1),
    S(19, "Nhận dạng ký tự quang học (OCR)",
      """Bên trái là LeNet-5 của AT&T nhận dạng chữ số viết tay; bên phải là đọc biển số xe tự động. OCR thường gồm hai bước: phát hiện vùng chữ rồi nhận dạng từng ký tự.""", v=1),
    S(20, "Tương tác người máy và trò chơi", "Microsoft Kinect, Sony EyeToy cho người chơi điều khiển bằng cử động cơ thể; công nghệ hỗ trợ (assistive technologies) giúp người khiếm thị đọc tài liệu.", v=1),
    S(21, "Thực tại tăng cường", "Thực tại tăng cường (augmented reality) chèn vật thể ảo vào khung hình thật, như Pokémon Go hay xem bản vẽ nhà dưới dạng 3D trên máy tính bảng.", v=1),
    S(22, "Thực tại ảo", "Thực tại ảo (virtual reality) tạo môi trường hoàn toàn ảo; kính VR cần theo dõi chuyển động đầu và tay người dùng bằng thị giác máy.", v=1),
    S(23, "Ứng dụng trong robot và thám hiểm không gian",
      """Xe tự hành Spirit trên sao Hoả dùng thị giác để ghép ảnh panorama, dựng mô hình 3D bề mặt, phát hiện vật cản và theo dõi vị trí của chính nó.""", v=1),
    S(24, "Chia phần: Giới thiệu bài toán phát hiện đối tượng", "Phần hai đặt bài toán phát hiện đối tượng vào chuỗi các bài toán thị giác cơ bản và xem ứng dụng của nó.", v=1),
    S(25, "Các bài toán thị giác máy tính",
      """Bốn bài toán trên slide xếp theo đầu ra:
- Phân đoạn ngữ nghĩa (semantic segmentation): gán nhãn cho từng điểm ảnh (cỏ, mèo, cây, trời), không có khái niệm "một con mèo".
- Phân loại và định vị (classification + localization): một nhãn CAT và đúng một hộp giới hạn (bounding box).
- Phát hiện đối tượng (object detection): nhiều vật, nhiều lớp; đầu ra là danh sách hộp, mỗi hộp kèm nhãn: DOG, DOG, CAT.
- Phân đoạn thực thể (instance segmentation): như phát hiện nhưng mỗi vật có mặt nạ điểm ảnh riêng, hai con chó là hai vùng khác màu.
Điểm khó của phát hiện so với định vị: số vật trong ảnh không biết trước, nên số đầu ra thay đổi theo từng ảnh.""",
      v=3, why="Câu phân biệt bốn bài toán theo đầu ra (nhãn, một hộp, nhiều hộp, mặt nạ từng pixel) rất hay ra thi, và nối thẳng sang bài phân đoạn L09."),
    S(26, "Ứng dụng: giao thông thông minh",
      """Hệ thống giám sát giao thông phát hiện từng xe máy, ô tô, xe buýt, đếm số lượng theo lớp và ước lượng vận tốc mỗi xe (các con số km/h trên khung). Phát hiện là bước đầu; đếm và theo vết xây trên kết quả phát hiện.""", v=1),
    S(27, "Ứng dụng: phát hiện người", "Mỗi người được khoanh hộp kèm điểm tin cậy (person 0,99, person 0,55...); mô hình này chạy được trên Raspberry Pi ở khoảng 5 khung hình mỗi giây.", v=1),
    S(28, "Ứng dụng: phát hiện khuôn mặt", "Ảnh đám đông với hàng trăm khuôn mặt, nhiều mặt rất nhỏ; đây là kiểu ảnh làm khó các mạng chỉ dự đoán trên một bản đồ đặc trưng thô.", v=1),
    S(29, "Ứng dụng: phát hiện văn bản", "Phát hiện các dòng chữ trên hoá đơn, chứng từ (khung xanh) là bước đầu để trích xuất thông tin bằng OCR.", v=1),
    S(30, "Ứng dụng: robot hái dâu tây", "Trong nông nghiệp thông minh, robot phát hiện quả dâu chín rồi định vị để cánh tay robot hái.", v=1),
    S(31, "Chia phần: Mạng đề xuất vùng (bộ phát hiện hai giai đoạn)", "Phần ba: các mạng đề xuất vùng, còn gọi là bộ phát hiện hai giai đoạn (two-stage object detector), đi từ cửa sổ trượt tới Faster R-CNN.", v=1),
    S(32, "Cách tiếp cận cửa sổ trượt",
      """Mục tiêu đặt ra: ảnh có một con nai và một con mèo, cần trả về hai hộp kèm nhãn deer, cat. Cách ngây thơ nhất để làm việc này là cửa sổ trượt (sliding window), các slide sau sẽ diễn giải từng bước. Để ý các hộp vàng trên slide chỉ là minh hoạ, hộp của con nai chưa ôm trọn con vật.""", v=2),
    S(33, "Cửa sổ trượt: quét và phân loại từng vị trí",
      """Ý tưởng: đặt một cửa sổ (khung xanh) ở góc trên trái, cắt vùng ảnh đó, đưa qua một CNN phân loại với các lớp nai, mèo cộng thêm lớp nền (background). Sau đó dịch cửa sổ sang phải, xuống dưới, lặp lại ở mọi vị trí.
Lớp nền là bắt buộc vì phần lớn cửa sổ không chứa vật nào. Vấn đề nằm ở số lượng: vật có thể ở mọi vị trí, mọi kích thước, mọi tỉ lệ khung, nên phải thử rất nhiều cửa sổ, mỗi cửa sổ một lần chạy CNN. Với ảnh vài trăm điểm ảnh mỗi chiều, số cửa sổ dễ lên hàng chục nghìn tới hàng triệu, quá chậm để dùng thực tế.""",
      v=3, why="Là điểm xuất phát để hiểu vì sao cần đề xuất vùng (R-CNN) hay dự đoán dày đặc một lần (YOLO, SSD); câu hỏi \"nhược điểm của sliding window\" hay gặp."),
    S(34, "Cửa sổ trượt (2): dịch sang vị trí kế tiếp", "Cửa sổ đã dịch sang phải một bước; vùng mới vẫn chỉ là cây và cỏ nên CNN sẽ trả lời \"nền\". Mỗi bước dịch là thêm một lần chạy CNN.", v=1),
    S(35, "Cửa sổ trượt (3): tiếp tục quét", "Cửa sổ dịch thêm một bước nữa; slide ghi các nhãn bằng tiếng Việt (nai, mèo, nền) để nhấn mạnh bài toán vẫn là phân loại K lớp cộng một lớp nền tại từng vị trí.", v=1),
    S(36, "Cách tiếp cận đề xuất vùng",
      """Thay vì thử mọi vị trí, ta dùng một bước rẻ để đề xuất một số vùng (khung xanh) có khả năng cao chứa vật, rồi chỉ chạy bộ phân loại đắt tiền trên các vùng đó. Phương pháp vì thế có hai giai đoạn:
- Giai đoạn 1: đề xuất vùng (region proposal), cho ra vài trăm tới vài nghìn hộp ứng viên.
- Giai đoạn 2: với mỗi vùng, phân loại vật bên trong và hiệu chỉnh toạ độ hộp (bounding box regression) cho khít hơn.
Trong ảnh, các hộp đề xuất chồng chéo nhau quanh con nai và con mèo, và có cả hộp rơi vào bãi cỏ; giai đoạn 2 sẽ loại các hộp nền và chỉnh các hộp còn lại.""",
      v=3, why="Định nghĩa \"hai giai đoạn\" là trục phân loại các bộ phát hiện trong cả bài; R-CNN, Fast R-CNN, Faster R-CNN đều theo khung này."),
    S(37, "Selective Search",
      """Selective Search (van de Sande và cộng sự, ICCV 2011) là thuật toán đề xuất vùng không cần học. Đầu tiên phân đoạn quá mức (over-segmentation) ảnh thành rất nhiều mảnh nhỏ theo màu và cường độ (hàng ảnh trên, cột trái). Rồi lặp: thêm hộp bao của mọi mảnh vào danh sách đề xuất, gộp hai mảnh kề nhau giống nhau nhất, quay lại bước đầu. Các mảnh lớn dần (từ trái sang phải), nên hộp đề xuất có đủ mọi cỡ.
Ưu điểm là nhanh so với cửa sổ trượt và độ phủ (recall) rất cao: hầu như vật nào cũng nằm trong ít nhất một hộp đề xuất.""", v=2),
    S(38, "R-CNN: vùng đề xuất với đặc trưng CNN",
      """R-CNN (Region-based ConvNet) theo đúng bốn bước ở hình dưới:
- (1) Nhận ảnh vào.
- (2) Dùng Selective Search lấy khoảng 2000 vùng đề xuất (~2k).
- (3) Bóp méo (warp) từng vùng về một kích thước cố định rồi chạy CNN riêng cho từng vùng để lấy vector đặc trưng.
- (4) Phân loại bằng SVM cho từng lớp ("person? yes", "aeroplane? no"), kèm một bộ hồi quy hộp (Bbox reg) để chỉnh toạ độ.
Hình bên phải trên cho thấy mỗi vùng có một ConvNet riêng, nghĩa là CNN chạy khoảng 2000 lần cho một ảnh. Đó là lý do R-CNN rất chậm; thêm nữa việc huấn luyện tách rời ba phần (CNN, SVM, hồi quy hộp) nên không huấn luyện đầu cuối (end-to-end) được.""",
      v=3, why="R-CNN là mốc gốc của họ hai giai đoạn; thi hay hỏi ba nhược điểm (chạy CNN ~2000 lần, warp vùng, huấn luyện nhiều bước) để so với Fast và Faster R-CNN."),
    S(39, "Fast R-CNN: chạy CNN một lần, cắt trên bản đồ đặc trưng",
      """Fast R-CNN sửa đúng chỗ chậm nhất của R-CNN. Cả ảnh đi qua mạng tích chập sâu (Deep ConvNet) **một lần** để ra bản đồ đặc trưng (conv feature map). Khoảng 2000 vùng từ Selective Search được chiếu (RoI projection) lên bản đồ đó, và lớp RoI pooling cắt mỗi vùng thành một lưới cố định để ra vector đặc trưng cùng độ dài, bất kể vùng to hay nhỏ.
Vector đó qua vài lớp FC rồi tách hai nhánh: softmax để phân loại (K lớp cộng nền) và bbox regressor để chỉnh hộp. Cả hai nhánh học chung một hàm mất mát nên phần sau đề xuất vùng huấn luyện được đầu cuối.
Chú ý câu đầu trên slide, "đẩy tất cả vùng qua CNN cùng lúc", dễ hiểu nhầm: thực ra cái đi qua CNN là cả ảnh, các vùng chỉ được cắt trên đầu ra của CNN (đúng như ý thứ hai của slide).""",
      v=3, why="Ý \"chia sẻ tính toán tích chập + RoI pooling\" là câu trả lời chuẩn cho câu hỏi vì sao Fast R-CNN nhanh hơn R-CNN."),
    S(40, "Faster R-CNN: mạng đề xuất vùng RPN",
      """Sau Fast R-CNN, khâu chậm còn lại là Selective Search chạy trên CPU, nằm ngoài mạng. Faster R-CNN thay nó bằng mạng đề xuất vùng (Region Proposal Network, RPN) chạy ngay trên bản đồ đặc trưng (feature maps) của các lớp tích chập.
Đọc hình từ dưới lên: ảnh qua conv layers ra feature maps; RPN trượt một cửa sổ nhỏ trên feature maps, tại mỗi vị trí xét k hộp tham chiếu có cỡ và tỉ lệ khác nhau, gọi là anchor box (bài báo gốc dùng k = 9: 3 cỡ × 3 tỉ lệ), dự đoán điểm "có vật hay không" và độ dời cho từng anchor. Các proposals này cùng feature maps đi vào RoI pooling và bộ phân loại như Fast R-CNN.
Vì RPN và phần phát hiện dùng chung các lớp tích chập, toàn bộ là một mạng huấn luyện đầu cuối; đây là bộ phát hiện hai giai đoạn điển hình.""",
      v=3, why="RPN và anchor box là hai khái niệm dùng lại ngay ở YOLOv2, SSD; câu \"Faster R-CNN thay Selective Search bằng gì\" gần như chắc chắn có trong đề."),
    S(41, "Chia phần: Mạng không đề xuất vùng (bộ phát hiện một giai đoạn)", "Phần bốn: các mạng không có bước đề xuất vùng riêng, gọi là bộ phát hiện một giai đoạn (one-stage object detector), tiêu biểu là YOLO và SSD.", v=1),
    S(42, "Bộ phát hiện một giai đoạn",
      """Thay vì đề xuất vùng rồi mới phân loại, mạng một giai đoạn đặt sẵn một lưới hộp dày đặc trên ảnh, các hộp cách nhau một bước (stride) đều. Một CNN duy nhất, chạy một lần, dự đoán cho **mọi** hộp cùng lúc: lớp của vật và độ hiệu chỉnh toạ độ nếu hộp có vật.
Đổi lại: nhanh và đơn giản hơn hai giai đoạn, nhưng độ chính xác thường thấp hơn. Lý do chính là có quá nhiều hộp nền so với hộp có vật, và không có bước lọc vùng tốt ở giữa (lecture note mục 6.5 gọi đây là mất cân bằng nền và vật, RetinaNet giải bằng Focal Loss).""",
      v=3, why="So sánh một giai đoạn và hai giai đoạn (tốc độ, độ chính xác, cơ chế) là câu lý thuyết kinh điển của chương."),
    S(43, "YOLO: lưới S×S, hộp và bản đồ xác suất lớp",
      """YOLO (You Only Look Once, Redmon và cộng sự, CVPR 2016) chia ảnh thành lưới $S\\times S$. Ô nào chứa tâm của vật thì ô đó chịu trách nhiệm phát hiện vật ấy. Mỗi ô dự đoán:
- $B$ hộp, mỗi hộp có $(x, y, w, h)$ và một điểm tự tin (confidence) $= \\Pr(\\text{object})\\times \\text{IoU}^{truth}_{pred}$: vừa đo có vật hay không, vừa đo hộp khít tới đâu (hình trên giữa, nét đậm là hộp tự tin cao).
- $C$ xác suất lớp có điều kiện $\\Pr(\\text{Class}_i\\mid\\text{Object})$, một bộ cho cả ô (bản đồ màu ở giữa dưới).
Khi suy luận, nhân hai thứ lại theo công thức cuối slide:
$$\\Pr(\\text{Class}_i\\mid\\text{Object})\\cdot\\Pr(\\text{Object})\\cdot\\text{IoU}^{truth}_{pred}=\\Pr(\\text{Class}_i)\\cdot\\text{IoU}^{truth}_{pred}$$
để có điểm theo lớp cho từng hộp, rồi lọc ngưỡng và NMS ra kết quả cuối (hình phải).
IoU (Intersection over Union, tỉ lệ giao trên hợp) của hai hộp là diện tích phần giao chia diện tích phần hợp, nằm trong $[0,1]$.""",
      v=3, why="Công thức confidence và cách ghép với xác suất lớp là lõi của YOLO; IoU dùng lại ở NMS, k-means anchor và đánh giá mAP."),
    S(44, "YOLO: tensor đầu ra 7×7×30",
      """Hình trái: lưới $7\\times 7$; ô có tâm người đi xe đạp (vàng) dự đoán hai hộp xanh. Hình phải là tensor đầu ra trong bài báo gốc với $S=7$, $B=2$, $C=20$ (20 lớp của PASCAL VOC). Mỗi ô có 30 số:
- số 1 đến 5: hộp #1 gồm confidence, $x, y$, width, height;
- số 6 đến 10: hộp #2, cùng năm đại lượng;
- số 11 đến 30: 20 xác suất lớp $P(\\text{Cat}\\mid\\text{Object}),\\dots$
Công thức chung $S\\times S\\times(B\\cdot 5+C)=7\\times7\\times(2\\cdot5+20)=7\\times7\\times30$. Lỗi hay gặp: nhân $C$ với $B$. Ở YOLOv1 xác suất lớp chỉ có một bộ cho mỗi ô, nên mỗi ô chỉ nhận ra được một lớp và tối đa $7\\times7\\times2=98$ hộp cho cả ảnh.""",
      v=3, why="Tính kích thước đầu ra $S\\times S\\times(5B+C)$ là dạng bài tính toán chắc chắn gặp, và là mốc để so với YOLOv2 (125) và YOLOv3 (75)."),
    S(45, "Kiến trúc mạng YOLOv1",
      """Ảnh vào $448\\times448\\times3$. Lớp đầu tích chập $7\\times7$, 64 bộ lọc, stride 2, rồi maxpool $2\\times2$ stride 2; các khối sau xen kẽ tích chập $1\\times1$ (giảm kênh) và $3\\times3$, kích thước không gian giảm dần $112\\to56\\to28\\to14\\to7$. Cuối phần tích chập là $7\\times7\\times1024$, qua một lớp kết nối đầy đủ 4096 rồi một lớp ra $7\\times7\\times30$. Bài báo gốc có 24 lớp tích chập và 2 lớp FC; vì có FC nên kích thước ảnh vào phải cố định.""", v=2),
    S(46, "Hàm mất mát của YOLO",
      """Hàm mất mát (loss function) của YOLO là tổng bình phương sai số gồm năm phần, các hộp chú thích vàng trên slide gọi tên từng phần:
- Toạ độ tâm $(x, y)$, chỉ tính khi hộp $j$ ở ô $i$ chịu trách nhiệm cho một vật ($\\mathbb{1}^{obj}_{ij}=1$), nhân $\\lambda_{coord}$.
- Kích thước $(w, h)$ dưới dạng căn bậc hai $(\\sqrt{w_i}-\\sqrt{\\hat w_i})^2$, cũng nhân $\\lambda_{coord}$.
- Confidence khi có vật, kéo $C_i$ về đúng mục tiêu.
- Confidence khi không có vật ($\\mathbb{1}^{noobj}_{ij}$), nhân $\\lambda_{noobj}$.
- Xác suất lớp, chỉ tính ở ô có vật ($\\mathbb{1}^{obj}_{i}$).
Trong bài báo gốc $\\lambda_{coord}=5$, $\\lambda_{noobj}=0{,}5$: tăng trọng số định vị và giảm trọng số của hàng loạt hộp nền, để chúng không lấn át vài hộp có vật. Căn bậc hai làm cùng một sai số tuyệt đối bị phạt nặng hơn ở hộp nhỏ so với hộp lớn, vì lệch 5 điểm ảnh với hộp 20 điểm ảnh nghiêm trọng hơn nhiều so với hộp 300 điểm ảnh.""",
      v=3, why="Câu hỏi \"vì sao dùng căn bậc hai của w, h\" và \"vai trò của $\\lambda_{noobj}$\" là câu lý thuyết hay ra; cấu trúc loss này lặp lại ở SSD (định vị + phân loại)."),
    S(47, "Non-maximum suppression",
      """Một vật thường được nhiều ô, nhiều hộp cùng phát hiện (hình giữa chằng chịt hộp). Triệt tiêu phi cực đại (non-maximum suppression, NMS) giữ lại hộp tốt nhất cho mỗi vật:
- Sắp các dự đoán theo điểm tự tin giảm dần.
- Lấy hộp điểm cao nhất còn lại, giữ nó; bỏ mọi hộp cùng lớp có IoU với nó lớn hơn 0,5.
- Lặp lại tới khi xét hết.
"Previous predictions" trên slide nên hiểu là các hộp đã được giữ lại; hộp đã bị bỏ không dùng để loại hộp khác. Kết quả là hình phải: mỗi vật dog, bicycle, car còn một hộp. Ngưỡng IoU cao quá thì còn sót hộp trùng, thấp quá thì hai vật đứng sát nhau có thể bị gộp thành một.""",
      v=3, why="NMS là bước hậu xử lý của hầu hết mọi bộ phát hiện (YOLO, SSD, Faster R-CNN); đề thi hay cho vài hộp kèm điểm và IoU rồi hỏi hộp nào còn lại."),
    S(48, "YOLO v2: ý tưởng anchor box",
      """Hình trái: YOLOv1 đoán hộp tự do, các hộp đoán cho người và xe có hình dạng gần giống nhau (đều cao, hẹp). Nhưng hộp thật ngoài đời không tuỳ ý: người đứng thường cao và hẹp, ô tô thường rộng và thấp.
Ý tưởng của YOLOv2: đặt sẵn 5 anchor box với các hình dạng điển hình (hình phải, có hộp đứng và hộp nằm), mạng chỉ dự đoán độ dời (offset) so với từng anchor. Nếu ràng buộc độ dời, mỗi dự đoán chuyên về một hình dạng và các dự đoán vẫn đa dạng. Trong bài báo, ràng buộc đó là $b_x=\\sigma(t_x)+c_x$, $b_y=\\sigma(t_y)+c_y$ (tâm không ra khỏi ô), $b_w=p_w e^{t_w}$, $b_h=p_h e^{t_h}$ (co giãn quanh kích thước anchor $p_w, p_h$).""",
      v=3, why="Anchor box là khái niệm trung tâm của YOLOv2/v3, SSD và RPN; hiểu \"dự đoán độ dời so với anchor\" giúp làm được các câu tính số kênh đầu ra."),
    S(49, "YOLO v2: đầu ra 125 số mỗi ô",
      """Mỗi ô có 5 anchor box (hình phải). Với mỗi anchor, mạng cho:
- 4 số độ dời của hộp;
- 1 điểm có vật (objectness score);
- 20 xác suất lớp (class scores).
Tổng mỗi ô: $5\\times(4+1+20)=125$ số. Khác YOLOv1 ở chỗ xác suất lớp giờ tính **theo từng anchor**, không dùng chung cho cả ô, nên một ô có thể nhận ra nhiều vật khác lớp.
Slide ghi "4 số thực trong khoảng $[0,1]$", chưa hẳn chính xác: chỉ hai độ dời tâm qua sigmoid mới nằm trong $[0,1]$, còn $t_w, t_h$ là số mũ co giãn so với anchor, có thể âm hoặc dương.""",
      v=3, why="Công thức $A\\times(4+1+C)$ cho số kênh đầu ra mỗi ô là dạng tính toán hay ra thi, áp dụng lại cho YOLOv3 và SSD."),
    S(50, "YOLO v1 và v2: thay lớp FC bằng tích chập",
      """Hai sơ đồ đặt cạnh nhau. YOLOv1: CNN ra $7\\times7\\times1024$, qua 2 lớp FC (4096) rồi hồi quy tuyến tính ra $7\\times7\\times30$. YOLOv2: bỏ FC, thay bằng 2 lớp tích chập $3\\times3$ 1024 kênh rồi 1 tích chập $1\\times1$ 125 kênh, ra $7\\times7\\times125$. Mạng hoàn toàn tích chập (fully convolutional) giữ được vị trí không gian và nhận được ảnh nhiều kích thước.
Slide giữ ảnh $448\\times448$ và lưới $7\\times7$ để dễ so với v1; bài báo YOLOv2 dùng ảnh $416\\times416$ và lưới $13\\times13$, tức $13\\times13\\times125$.""", v=2),
    S(51, "YOLO v2: chọn kích thước anchor bằng k-means",
      """Thay vì tự chọn tay, YOLOv2 phân cụm k-means trên tập hộp đã gán nhãn của dữ liệu huấn luyện; tâm mỗi cụm là một anchor. Khoảng cách dùng trong bài báo là $d = 1-\\text{IoU}(\\text{box},\\text{centroid})$, không dùng khoảng cách Euclid, vì với Euclid hộp to sinh sai số lớn hơn hộp nhỏ chỉ do kích thước.
Đồ thị trái: IoU trung bình giữa hộp thật và anchor gần nhất tăng khi số cụm tăng, trên cả VOC 2007 và COCO, nhưng tăng chậm dần. Đường đứt ở $k=5$ là điểm cân bằng giữa độ khớp và độ phức tạp mô hình; vì thế YOLOv2 dùng 5 anchor. Hình phải là các anchor tìm được cho hai bộ dữ liệu, phần lớn là hộp cao và hẹp.""",
      v=3, why="Vì sao chọn 5 anchor và vì sao k-means dùng $1-\\text{IoU}$ là câu hỏi tư duy hay gặp; cách làm này dùng lại ở YOLOv3 (9 anchor)."),
    S(52, "Nhược điểm của YOLO v1 và v2",
      """Cả hai phiên bản chỉ dự đoán trên bản đồ đặc trưng cuối (vòng đỏ), vốn đã bị giảm mẫu rất mạnh ($448\\to7$, mỗi ô ứng với $64\\times64$ điểm ảnh). Một vật nhỏ chỉ chiếm vài điểm ảnh gần như mất hết chi tiết ở độ phân giải đó, và nhiều vật nhỏ sát nhau rơi vào cùng một ô. Hệ quả: YOLO v1, v2 phát hiện vật nhỏ kém (nhớ ảnh đám đông khuôn mặt ở slide 28).
YOLOv2 có thêm một lớp passthrough lấy đặc trưng $26\\times26$ để đỡ phần nào, nhưng vẫn chỉ dự đoán trên một lưới. Giải pháp triệt để là dự đoán ở nhiều tỉ lệ, đúng là việc YOLOv3 và SSD làm.""",
      v=3, why="Nhược điểm vật nhỏ là động lực của phát hiện đa tỉ lệ; câu \"vì sao YOLOv3 tốt hơn với vật nhỏ\" ra thi thường xuyên."),
    S(53, "YOLO v3: phát hiện ở ba tỉ lệ",
      """YOLOv3 lấy đặc trưng ở nhiều tầng $C_4, C_5, C_6$. Nhánh sâu nhất $C_6$ được tăng độ phân giải (upsample) rồi ghép với $C_5$ (đã qua tích chập $1\\times1$) thành $T_5$; tiếp tục upsample và ghép với $C_4$ thành $T_4$. Ba bản đồ $C_6, T_5, T_4$ có ba độ phân giải khác nhau, mỗi bản đồ qua đầu dự đoán gồm 2 tích chập $3\\times3$ 1024 kênh và 1 tích chập $1\\times1$ 75 kênh.
Con số 75 đến từ 3 anchor mỗi tỉ lệ: $3\\times(4+1+20)=75$, đúng dải thuộc tính ở góc trái dưới ($t_x,t_y,t_w,t_h$, $p_o$, $p_1\\dots p_c$, lặp $B$ lần). Bản đồ thô cho vật lớn, bản đồ mịn có thêm ngữ nghĩa từ tầng sâu cho vật nhỏ.
Sơ đồ vẽ phép cộng (+) kiểu FPN; YOLOv3 gốc thực ra nối (concat) theo kênh, như slide sau vẽ.""",
      v=3, why="Phát hiện đa tỉ lệ với 3 anchor mỗi tỉ lệ và cách tính số kênh $3\\times(5+C)$ là nội dung lõi của YOLOv3, hay ra cả câu tính toán lẫn câu lý thuyết."),
    S(54, "YOLO v3: Darknet-53 và ba lưới 19, 38, 76",
      """Với ảnh $608\\times608$, mạng xương sống Darknet-53 (nhiều tích chập và kết nối tắt residual) cho đặc trưng ở ba mức $76\\times76$, $38\\times38$, $19\\times19$, tương ứng stride 8, 16, 32. Lưới $19\\times19$ dự đoán trước; đặc trưng của nó được upsample ×2 và concat với nhánh $38\\times38$, rồi lặp lại với nhánh $76\\times76$. Ba Yolo Detection Block cho ba lưới đầu ra; lưới $76\\times76$ mịn nhất nên bắt được vật nhỏ nhất.""", v=2),
    S(55, "SSD: nhiều bản đồ đặc trưng, hộp mặc định nhiều cỡ",
      """SSD (Single Shot MultiBox Detector) giống YOLO ở chỗ dự đoán một lần trên lưới, nhưng lưới dày hơn và có nhiều lưới ở nhiều độ phân giải, mỗi vị trí có vài hộp mặc định (default box) với cỡ và tỉ lệ khác nhau.
Hình (a) có hai hộp thật: mèo (xanh, nhỏ) và chó (đỏ, lớn). Trên bản đồ $8\\times8$ (b), ô mịn, hai hộp mặc định nét xanh khớp con mèo. Trên bản đồ $4\\times4$ (c), ô thô, hộp đỏ khớp con chó. Mỗi hộp mặc định dự đoán độ dời $\\Delta(cx, cy, w, h)$ và điểm cho $p$ lớp $(c_1,\\dots,c_p)$.
SSD còn dùng tăng cường dữ liệu (data augmentation) và khai thác mẫu âm khó (hard negative mining): chỉ giữ các hộp nền có loss cao nhất, tỉ lệ âm:dương khoảng 3:1 theo bài báo, để hàng nghìn hộp nền dễ không lấn át.""",
      v=3, why="Ví dụ mèo trên lưới 8×8, chó trên lưới 4×4 là cách giải thích chuẩn cho \"bản đồ mịn bắt vật nhỏ, bản đồ thô bắt vật lớn\"; hard negative mining cũng hay được hỏi."),
    S(56, "SSD: kiến trúc VGG-16 và 8732 hộp",
      """Mạng xương sống VGG-16 (tới conv5_3), FC6, FC7 đổi thành tích chập, rồi thêm các lớp tích chập phụ (extra feature layers) giảm dần kích thước. SSD300 dự đoán trên sáu bản đồ: Conv4_3 $38\\times38$, Conv7 $19\\times19$, Conv8_2 $10\\times10$, Conv9_2 $5\\times5$, Conv10_2 $3\\times3$, Conv11_2 $1\\times1$. Bộ phân loại là tích chập $3\\times3$ với $k\\times(\\text{Classes}+4)$ kênh, $k=4$ hoặc $6$ hộp mặc định mỗi vị trí.
Tổng số hộp: $38^2\\cdot4+19^2\\cdot6+10^2\\cdot6+5^2\\cdot6+3^2\\cdot4+1^2\\cdot4 = 5776+2166+600+150+36+4=8732$, nhiều hơn hẳn 98 hộp của YOLOv1. Sau đó NMS lọc ra kết quả; slide ghi 74,3 mAP ở 59 FPS (Liu và cộng sự, ECCV 2016).""",
      v=3, why="Phép đếm 8732 hộp ghép đúng cách tính số đầu ra theo bản đồ đặc trưng và số hộp mỗi vị trí; dạng bài tính này dễ ra thi."),
    S(57, "SSD: đầu dự đoán và hàm mục tiêu",
      """Xét một bản đồ đặc trưng $5\\times5\\times256$. Hai tích chập $3\\times3$ chạy song song: một nhánh cho $5\\times5\\times21$ (21 lớp: 20 lớp VOC cộng nền), qua softmax ra $p(\\text{class})$; một nhánh cho $5\\times5\\times4$ độ dời $(x, y, w, h)$. Hình vẽ cho một hộp mặc định mỗi vị trí; có $k$ hộp thì số kênh nhân $k$.
Hàm mục tiêu:
$$L(x,c,l,g)=\\frac{1}{N}\\big(L_{conf}(x,c)+\\alpha L_{loc}(x,l,g)\\big)$$
với $N$ là số hộp mặc định khớp được với hộp thật, $L_{conf}$ là cross-entropy softmax trên lớp, $L_{loc}$ là smooth L1 giữa hộp dự đoán $l$ và hộp thật $g$, $\\alpha$ cân bằng hai phần (bài báo dùng $\\alpha=1$). Slide ghi $L(x,c,,l,g)$ thừa một dấu phẩy.""",
      v=3, why="Cấu trúc loss \"phân loại + $\\alpha$ × định vị\" chung cho hầu hết bộ phát hiện; hiểu số kênh $k(C+1+4)$ giúp làm câu tính kích thước đầu ra."),
    S(58, "Lịch sử các bộ phát hiện đối tượng",
      """Bảng lịch sử từ R-CNN (2013) qua OverFeat, SPP-Net, Fast R-CNN, Faster R-CNN, YOLO v1, SSD, R-FCN, YOLO v2, FPN, RetinaNet, Mask R-CNN, YOLO v3, RefineDet tới M2Det (AAAI 2019); các tên tô đỏ là mốc quan trọng. Tên "CornetNet" trong bảng đúng ra là CornerNet.""", v=1),
    S(59, "Một giai đoạn và hai giai đoạn",
      """Slide xếp lại các mạng thành hai nhóm:
- Một giai đoạn (one-stage), lấy mẫu dày đặc vị trí, tỉ lệ, hình dạng hộp: YOLO, YOLO-v2, YOLO-v3, SSD, DSSD, RetinaNet, CornerNet, CenterNet, RefineDet, EfficientDet... Ưu thế: nhanh và đơn giản.
- Hai giai đoạn (two-stage), dựa trên cơ chế đề xuất vùng: R-CNN, Fast R-CNN, Faster R-CNN, FPN, Mask R-CNN. Ưu thế: chính xác hơn.
Ranh giới này không cứng: RetinaNet (Focal Loss) là mạng một giai đoạn đầu tiên đạt độ chính xác ngang các mạng hai giai đoạn, và EfficientDet (vương miện) đứng đầu nhóm ở thời điểm làm slide. Trên slide "CornetNet" là CornerNet, "RedefineDet" là RefineDet.""",
      v=3, why="Xếp đúng một mạng vào nhóm một giai đoạn hay hai giai đoạn, kèm đánh đổi tốc độ và độ chính xác, là câu trắc nghiệm rất hay gặp."),
    S(60, "Đánh đổi tốc độ và độ chính xác",
      """Biểu đồ so sánh hàng trăm cấu hình Faster R-CNN, R-FCN, SSD với nhiều mạng trích đặc trưng (Inception, MobileNet, ResNet 101, VGG): trục ngang là thời gian chạy trên GPU, trục dọc là mAP. Faster R-CNN với ResNet độ phân giải cao đạt mAP cao nhất nhưng chậm; SSD với MobileNet nhanh nhất nhưng mAP thấp. Các ngôi sao hồng là YOLOv2, nằm sát vạch đỏ "real-time".""", v=2),
    S(61, "YOLOv3 so với các mạng khác trên COCO",
      """Trục ngang là thời gian suy luận (ms), trục dọc là AP trên COCO. YOLOv3-320 đạt 28,2 trong 22 ms, ngang SSD321 (28,0, 61 ms) nhưng nhanh gần ba lần; YOLOv3-608 đạt 33,0 trong 51 ms. RetinaNet-101-800 chính xác nhất (37,8) nhưng mất 198 ms. Bảng này tóm tắt lại thông điệp cả bài: chọn mô hình là chọn điểm trên đường đánh đổi tốc độ và độ chính xác.""", v=2),
]

QUESTIONS = [
    Q("YOLOv1 dùng lưới $S=7$, mỗi ô dự đoán $B=2$ hộp, có $C=20$ lớp. Tensor đầu ra có kích thước bao nhiêu?",
      "7×7×30", ["7×7×50", "7×7×25", "7×7×24"],
      "Mỗi ô có $B\\cdot5+C = 2\\cdot5+20 = 30$ số. 7×7×50 là nhầm nhân xác suất lớp với số hộp ($2\\cdot(5+20)$); 7×7×25 chỉ tính một hộp; 7×7×24 quên confidence.",
      slide=44, chk="2*5+20 == 30"),
    Q("YOLOv2 trên PASCAL VOC (20 lớp) dùng 5 anchor box mỗi ô. Mỗi ô của đầu ra có bao nhiêu số?",
      "125", ["105", "45", "120"],
      "Mỗi anchor có 4 độ dời, 1 objectness và 20 xác suất lớp: $5\\times(4+1+20)=125$. 105 là quên objectness ở cả 5 anchor, 45 là dùng chung 20 lớp cho cả ô, 120 là quên điểm objectness.",
      slide=49, chk="5*(4+1+20) == 125"),
    Q("YOLOv3 huấn luyện trên COCO (80 lớp), mỗi tỉ lệ có 3 anchor. Tích chập 1×1 cuối ở mỗi tỉ lệ có bao nhiêu kênh?",
      "255", ["75", "249", "243"],
      "$3\\times(4+1+80)=255$. 75 là con số trên slide cho 20 lớp VOC; 249 là quên một số toạ độ mỗi anchor; 243 là quên objectness.",
      slide=53, chk="3*(4+1+80) == 255"),
    Q("Hộp A có góc (0, 0) và (4, 4), hộp B có góc (2, 2) và (6, 6). IoU của hai hộp xấp xỉ bao nhiêu?",
      "0,14", ["0,25", "0,50", "0,125"],
      "Phần giao là hình vuông 2×2, diện tích 4; phần hợp là $16+16-4=28$; IoU $=4/28\\approx0{,}14$. 0,25 là chia cho diện tích một hộp ($4/16$); 0,125 là quên trừ phần giao khỏi hợp ($4/32$); 0,50 là lấy tỉ lệ cạnh $2/4$.",
      slide=43, chk="abs(4/(16+16-4) - 0.14) < 0.005"),
    Q("SSD300 dự đoán trên các bản đồ 38×38, 19×19, 10×10, 5×5, 3×3, 1×1 với lần lượt 4, 6, 6, 6, 4, 4 hộp mặc định mỗi vị trí. Tổng số hộp là bao nhiêu?",
      "8732", ["8742", "11640", "1940"],
      "$38^2\\cdot4+19^2\\cdot6+10^2\\cdot6+5^2\\cdot6+3^2\\cdot4+1^2\\cdot4=8732$. 11640 là cho mọi bản đồ 6 hộp; 1940 là chỉ đếm số vị trí, quên nhân số hộp.",
      slide=56, chk="38**2*4+19**2*6+10**2*6+5**2*6+3**2*4+1**2*4 == 8732"),
    Q("Ba hộp cùng lớp có điểm 0,9; 0,8; 0,7. IoU(0,9; 0,8) = 0,6; IoU(0,9; 0,7) = 0,3; IoU(0,8; 0,7) = 0,7. Chạy NMS ngưỡng 0,5 (so với các hộp đã giữ), những hộp nào còn lại?",
      "Hộp 0,9 và hộp 0,7", ["Chỉ còn hộp 0,9", "Hộp 0,9 và hộp 0,8", "Cả ba hộp đều còn"],
      "Giữ 0,9; bỏ 0,8 vì IoU 0,6 > 0,5 với hộp đã giữ; hộp 0,7 chỉ so với hộp đã giữ là 0,9 (IoU 0,3) nên được giữ. Hộp 0,8 đã bị bỏ nên không được dùng để loại 0,7.",
      slide=47),
    Q("Điểm khác biệt chính giúp Fast R-CNN nhanh hơn nhiều so với R-CNN là gì?",
      "Chạy CNN một lần cho cả ảnh rồi cắt vùng bằng RoI pooling",
      ["Thay Selective Search bằng mạng đề xuất vùng RPN", "Bỏ hẳn bước đề xuất vùng, dự đoán trên lưới S×S", "Dùng SVM thay cho softmax ở bước phân loại vùng"],
      "R-CNN chạy CNN khoảng 2000 lần trên các vùng đã warp; Fast R-CNN chia sẻ tính toán tích chập cho mọi vùng. RPN là cải tiến của Faster R-CNN, lưới S×S là của YOLO, và chính R-CNN mới dùng SVM.",
      slide=39),
    Q("Faster R-CNN thay thành phần nào của Fast R-CNN để thành một mạng huấn luyện đầu cuối?",
      "Selective Search, thay bằng mạng đề xuất vùng RPN",
      ["Lớp RoI pooling, thay bằng tích chập 1×1", "Bộ hồi quy hộp, thay bằng anchor k-means", "Mạng xương sống VGG, thay bằng Darknet-53"],
      "Khâu chậm còn lại của Fast R-CNN là Selective Search chạy ngoài mạng; RPN dùng chung feature map và đề xuất vùng bằng anchor. Các phương án khác lẫn chi tiết của YOLOv2/v3.",
      slide=40),
    Q("Trong hàm mất mát YOLO, vì sao lấy căn bậc hai của $w$ và $h$?",
      "Để cùng sai số tuyệt đối bị phạt nặng hơn ở hộp nhỏ",
      ["Để giảm trọng số các ô không chứa vật nào", "Để đưa toạ độ hộp về khoảng từ 0 đến 1", "Để tăng trọng số của hộp lớn trong tổng loss"],
      "Lệch 5 điểm ảnh với hộp nhỏ nghiêm trọng hơn với hộp lớn; căn bậc hai làm hiệu số lớn hơn khi $w$ nhỏ. Giảm trọng số ô không có vật là việc của $\\lambda_{noobj}$; chuẩn hoá về [0, 1] là việc khác.",
      slide=46),
    Q("Phát biểu nào đúng về bộ phát hiện một giai đoạn so với hai giai đoạn?",
      "Thường nhanh và đơn giản hơn, nhưng độ chính xác thường thấp hơn",
      ["Thường chậm hơn nhưng luôn chính xác hơn với vật nhỏ", "Bắt buộc dùng Selective Search để sinh hộp ứng viên", "Faster R-CNN và Mask R-CNN là hai ví dụ tiêu biểu"],
      "Một giai đoạn (YOLO, SSD, RetinaNet) dự đoán dày đặc trong một lần chạy nên nhanh; hai giai đoạn có bước đề xuất vùng nên chính xác hơn. Selective Search và Faster R-CNN, Mask R-CNN thuộc nhóm hai giai đoạn.",
      slide=59),
]
