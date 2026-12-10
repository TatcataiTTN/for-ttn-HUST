# -*- coding: utf-8 -*-
# LỖI NGUỒN: slide 2, 3: "algorighms", đúng là "algorithms".
# LỖI NGUỒN: slide 20, 21: "RSMProp", đúng là "RMSProp".
# LỖI NGUỒN: slide 27: "Quasi-Newton (BGFS)", đúng là BFGS; cập nhật chuẩn của BFGS là hạng 2, slide ghi "rank 1 updates".
# LỖI NGUỒN: slide 36: tiêu đề "Inverse sqrt of total number of epochs" nhưng công thức alpha_0/sqrt(t) dùng epoch hiện tại t, không dùng T.
# LỖI NGUỒN: slide 47: "multiply by dropout probability", trong mã p là xác suất GIỮ nơ-ron (keep probability).
from lec_lib import S, Q

LECTURE = dict(
    id="L04", title="Huấn luyện mạng nơ-ron (phần 2)", en_title="Training Neural Networks (Part 2)",
    note="HocSau_Chuong04_Huan_luyen_mang_no_ron.pdf",
    note_pages="Chương 4, mục 4.5 (chiến lược thay đổi tốc độ học) tới 4.10 (học chuyển giao)",
    intro="""Bài này gồm bảy phần. Slide 3-30: thuật toán tối ưu (ba vấn đề của SGD, momentum, Nesterov, AdaGrad, RMSProp, Adam, phương pháp bậc hai). Slide 31-37: chiến lược thay đổi tốc độ học (step, cosine, tuyến tính, nghịch đảo căn, warmup). Slide 38-49: chống quá khớp (early stopping, hiệu chỉnh L1/L2, dropout). Slide 50-56: làm giàu dữ liệu; slide 57-60: chọn siêu tham số; slide 61-63: kết hợp nhiều mô hình; slide 64-66: học chuyển giao.
Học xong cần viết được công thức cập nhật của momentum, AdaGrad, RMSProp, Adam, tính được tốc độ học theo các lịch giảm, và giải thích vì sao dropout phải nhân hoặc chia cho p. Hay ra thi: so sánh các optimizer, bias correction của Adam, dropout lúc test, bảng chọn chiến lược học chuyển giao.""",
)

SLIDES = [
    S(1, "Bìa: Huấn luyện mạng nơ-ron (phần 2)",
      r"""Bìa bài 4, phần 2 của chương huấn luyện mạng nơ-ron. Phần trước lo cho mạng bắt đầu học được; phần này lo cho mạng học nhanh hơn và tổng quát hóa tốt hơn trên dữ liệu mới.""", v=1),
    S(2, "Mục lục bài học",
      r"""Bảy phần: thuật toán tối ưu, lịch tốc độ học, chống quá khớp, làm giàu dữ liệu, chọn siêu tham số, kết hợp mô hình, học chuyển giao. Hai phần đầu nói về cách giảm hàm mất mát trên tập huấn luyện; năm phần sau nói về khả năng tổng quát hóa. (Slide ghi "algorighms", đúng là "algorithms".)""", v=1),
    S(3, "Chia phần: thuật toán tối ưu cho mạng nơ-ron",
      r"""Mở phần 1: thuật toán tối ưu (optimizer), tức là quy tắc dùng gradient để cập nhật trọng số.""", v=1),
    S(4, "Giảm gradient ngẫu nhiên (SGD)",
      r"""Đoạn mã là giảm gradient (gradient descent) dạng gốc: tính gradient của hàm mất mát theo trọng số rồi bước một đoạn `step_size` ngược hướng gradient. Hình dưới là mặt đồng mức của loss theo hai trọng số W_1, W_2: vùng đỏ là loss thấp, mũi tên trắng là hướng đi xuống.

Khi gradient chỉ tính trên một mini-batch ngẫu nhiên thay vì toàn bộ dữ liệu, ta có giảm gradient ngẫu nhiên (Stochastic Gradient Descent, SGD). Các slide tiếp theo nêu ba vấn đề của cách cập nhật đơn giản này.""", v=2),
    S(5, "Vấn đề 1 của SGD: hàm có số điều kiện lớn",
      r"""Mặt đồng mức là các elip rất dẹt: theo chiều ngang loss thay đổi chậm, theo chiều dọc thay đổi nhanh. Câu hỏi của slide: gradient descent sẽ đi thế nào từ chấm đỏ tới mặt cười ở tâm?

Dòng chữ dưới gọi tình huống này là hàm có số điều kiện (condition number) lớn: tỉ số giữa giá trị kỳ dị lớn nhất và nhỏ nhất của ma trận Hessian (ma trận đạo hàm riêng bậc hai, mô tả độ cong cục bộ) lớn.""", v=2),
    S(6, "Vấn đề 1 của SGD: chậm theo chiều thoải, dao động theo chiều dốc",
      r"""Câu trả lời hiện màu đỏ: đi rất chậm theo chiều thoải, dao động zíc zắc theo chiều dốc. Gradient luôn vuông góc với đường đồng mức, nên trên elip dẹt nó chỉ gần như thẳng đứng, rất ít thành phần hướng về tâm; đường đỏ trên hình nảy lên xuống nhiều lần mới nhích tới mặt cười.

Tăng tốc độ học để đi nhanh theo chiều ngang thì chiều dọc nảy mạnh hơn, thậm chí phân kỳ; giảm tốc độ học thì chiều ngang lại nhích từng chút. Một tốc độ học chung cho mọi chiều không thể hợp cả hai. Momentum (slide 10) và các phương pháp thích nghi AdaGrad, RMSProp (slide 15-20) ra đời để sửa đúng vấn đề này.""",
      v=3, why="Đây là động lực của gần như mọi optimizer trong bài; câu hỏi 'vì sao SGD dao động' hay xuất hiện ở dạng lý thuyết."),
    S(7, "Vấn đề 2 của SGD: cực tiểu cục bộ và điểm yên ngựa",
      r"""Vấn đề thứ hai: hai đường cong bên phải, một có cực tiểu cục bộ (local minimum), một có đoạn phẳng như điểm yên ngựa (saddle point). Slide sau hiện câu trả lời.""", v=1),
    S(8, "Vấn đề 2 của SGD: gradient bằng 0, thuật toán bị kẹt",
      r"""Ở cả hai chấm đỏ gradient bằng 0, nên quy tắc $x_{t+1}=x_t-\alpha\nabla f(x_t)$ đứng yên: SGD bị kẹt. Với cực tiểu cục bộ, đáy hố nhỏ nhưng loss chưa phải tốt nhất. Với điểm yên ngựa, xung quanh vẫn còn hướng đi xuống, nhưng gradient ở đó và lân cận gần như bằng 0 nên thuật toán bò rất chậm.

Gạch cuối nói điểm yên ngựa hay xuất hiện với hàm nhiều biến. Mạng sâu có hàng triệu tham số; để là cực tiểu thì mọi chiều đều phải cong lên, nên phần lớn điểm có gradient bằng 0 là điểm yên ngựa (cong lên theo chiều này, cong xuống theo chiều khác). Vì vậy trong học sâu, điểm yên ngựa là trở ngại thường gặp hơn cực tiểu cục bộ.""",
      v=3, why="Giải thích vì sao cần 'quán tính' (momentum) và vì sao học sâu lo điểm yên ngựa hơn cực tiểu cục bộ; ý này dùng lại ở slide 63 (snapshot ensemble)."),
    S(9, "Vấn đề 3 của SGD: gradient từ mini-batch có nhiễu",
      r"""Loss đầy đủ $L(W)=\frac1N\sum_{i=1}^N L_i(x_i,y_i,W)$ là trung bình của $N$ loss thành phần, và gradient đầy đủ cũng là trung bình của $N$ gradient. Với $N$ hàng triệu mẫu, tính đủ tổng cho mỗi bước quá đắt, nên SGD chỉ lấy trung bình trên một mini-batch.

Gradient mini-batch là ước lượng không chệch nhưng có nhiễu: đường đi ở hình trên ngoằn ngoèo thay vì đi thẳng xuống, và đường loss theo epoch ở hình dưới dao động mạnh quanh xu hướng giảm. Batch càng nhỏ thì nhiễu càng lớn. Nhiễu không hoàn toàn xấu (có thể giúp thoát vùng phẳng), nhưng làm hội tụ chậm và cần nhiều vòng lặp hơn.""",
      v=3, why="Phân biệt GD với mini-batch SGD và nguồn gốc nhiễu là câu lý thuyết cơ bản; nó cũng giải thích vì sao L-BFGS không hợp mini-batch (slide 28)."),
    S(10, "SGD + momentum",
      r"""Ý tưởng: thay vì đi theo gradient tức thời, ta tích lũy một "vận tốc" $v$ là trung bình chạy của các gradient, rồi đi theo vận tốc đó. Bên trái là SGD thường $x_{t+1}=x_t-\alpha\nabla f(x_t)$; bên phải là SGD+Momentum:
$$v_{t+1}=\rho v_t+\nabla f(x_t),\qquad x_{t+1}=x_t-\alpha v_{t+1}$$
Hệ số $\rho$ là "ma sát": $\rho=0$ thì quay về SGD, $\rho$ gần 1 thì nhớ lâu. Thường dùng 0,9 hoặc 0,99; đầu quá trình hướng đi chưa rõ nên có thể đặt nhỏ hơn, ví dụ 0,5.

Ví dụ số: $\rho=0{,}9$, $v_t=2$, gradient hiện tại bằng 1, $\alpha=0{,}1$ thì $v_{t+1}=2{,}8$ và $x$ giảm $0{,}28$. Theo chiều dốc, gradient đổi dấu liên tục nên khi cộng dồn chúng triệt tiêu, dao động giảm; theo chiều thoải, gradient cùng dấu nên vận tốc lớn dần, đi nhanh hơn. Lecture note lưu ý: momentum càng cao thì nên giảm tốc độ học, vì dễ vượt quá cực tiểu.""",
      v=3, why="Công thức momentum gần như chắc chắn có trong đề, dạng tính một bước cập nhật hoặc giải thích ý nghĩa của rho."),
    S(11, "SGD + momentum: hai cách viết tương đương",
      r"""Hai cách viết momentum hay gặp. Bên phải là cách ở slide trước: $v$ cộng dồn gradient, nhân $\alpha$ khi cập nhật $x$. Bên trái đưa $\alpha$ vào trong vận tốc: $v_{t+1}=\rho v_t-\alpha\nabla f(x_t)$, rồi $x_{t+1}=x_t+v_{t+1}$.

Đặt vận tốc bên trái bằng $-\alpha$ nhân vận tốc bên phải thì hai dạng biến đổi ra nhau, nên với $\alpha$ cố định chúng cho cùng dãy $x$. Khi đọc mã PyTorch hay sách khác thấy dấu cộng, trừ khác nhau thì đừng nghĩ là thuật toán khác.""", v=2),
    S(12, "SGD + momentum: sửa cả ba vấn đề",
      r"""Hình tóm lại momentum xử lý cả ba vấn đề. Ở cực tiểu cục bộ và điểm yên ngựa, viên bi đã có vận tốc từ trước nên vẫn lăn qua dù gradient tại chỗ bằng 0 (mũi tên đỏ). Với hàm điều kiện xấu, đường xanh của SGD+Momentum cong mượt về tâm trong khi đường đỏ của SGD zíc zắc. Với nhiễu mini-batch, việc lấy trung bình chạy cũng làm mượt gradient.""", v=2),
    S(13, "Nesterov momentum",
      r"""Bên trái là momentum thường: tính gradient tại điểm hiện tại (chấm đỏ), cộng với vận tốc, được bước thực tế (mũi tên xanh dương). Bên phải là Nesterov momentum: đằng nào ta cũng sẽ đi theo vận tốc, vậy hãy "nhìn trước" tới điểm $x_t+\rho v_t$ và tính gradient ở đó:
$$v_{t+1}=\rho v_t-\alpha\nabla f(x_t+\rho v_t),\qquad x_{t+1}=x_t+v_{t+1}$$
Khác biệt duy nhất là chỗ tính gradient (ô khung xanh trong công thức). Nếu vận tốc đang đưa ta vượt quá đáy thì gradient tại điểm nhìn trước đã chỉ ngược lại, nên bước thực tế được hãm sớm hơn, ít vọt lố hơn.

Theo lecture note, Nesterov có đảm bảo hội tụ lý thuyết tốt hơn với hàm lồi và trong thực tế thường nhỉnh hơn momentum chuẩn một chút.""",
      v=3, why="Câu hỏi phân biệt momentum và Nesterov (gradient tính ở đâu) rất hay gặp; NAdam ở slide 29 chính là Adam ghép Nesterov."),
    S(14, "Nesterov momentum: so sánh quỹ đạo",
      r"""Ba quỹ đạo trên cùng một mặt loss: SGD (đen) đi chậm; SGD+Momentum (xanh dương) lao nhanh nhưng vòng vọt quá tâm rồi mới quay lại; Nesterov (xanh lá) cũng nhanh nhưng ít vọt lố hơn nhờ bước nhìn trước.""", v=2),
    S(15, "AdaGrad: tốc độ học riêng cho từng tham số",
      r"""AdaGrad (Adaptive Gradient) sửa vấn đề ở slide 6 theo cách khác momentum: mỗi tham số có tốc độ học riêng. Biến `grad_squared` cộng dồn bình phương gradient từ đầu tới giờ, theo từng phần tử (ô đỏ). Bước cập nhật chia gradient cho căn của tổng đó:
$$x \leftarrow x-\frac{\alpha\, g}{\sqrt{\sum g^2}+10^{-7}}$$
Hằng số $10^{-7}$ chỉ để tránh chia cho 0. Vì phép chia theo từng phần tử, chiều nào trong quá khứ có gradient lớn sẽ có mẫu số lớn và tốc độ học hiệu dụng nhỏ; chiều có gradient nhỏ thì ngược lại. Đó là nghĩa của "per-parameter learning rates" hay "adaptive learning rates" (tốc độ học thích nghi).

Lecture note nói thêm AdaGrad hợp với dữ liệu thưa, nơi một số đặc trưng hiếm khi xuất hiện.""",
      v=3, why="Công thức tích lũy bình phương gradient là nền cho RMSProp và Adam; đề hay hỏi AdaGrad khác SGD ở điểm nào."),
    S(16, "AdaGrad: câu hỏi Q1",
      r"""Câu hỏi Q1: với mặt loss elip dẹt như slide 5, AdaGrad sẽ đi thế nào? Ô đỏ nhấn vào mẫu số chứa căn tổng bình phương gradient; đáp án ở slide sau.""", v=1),
    S(17, "AdaGrad: chiều dốc bị hãm, chiều thoải được tăng tốc",
      r"""Đáp án Q1 hiện màu đỏ: chiều dốc bị hãm, chiều thoải được tăng tốc. Chiều dọc có gradient lớn nên tổng bình phương lớn, bước bị chia cho số lớn; chiều ngang gradient nhỏ nên bước được khuếch lên tương đối. Kết quả là bước đi cân bằng hơn giữa các chiều, đúng thứ SGD thiếu.""", v=2),
    S(18, "AdaGrad: câu hỏi Q2",
      r"""Câu hỏi Q2: nếu chạy AdaGrad rất lâu thì cỡ bước thay đổi ra sao? Gợi ý: `grad_squared` chỉ có cộng thêm, không bao giờ giảm.""", v=1),
    S(19, "AdaGrad: cỡ bước giảm dần về 0",
      r"""Đáp án Q2: cỡ bước giảm dần về 0, tốc độ học hiệu dụng giảm đơn điệu. Mẫu số $\sqrt{\sum_{k\le t} g_k^2}$ là tổng các số không âm nên chỉ tăng; sau nhiều bước, dù gradient hiện tại còn lớn, bước cập nhật vẫn rất nhỏ. Ví dụ gradient một chiều luôn bằng 1 thì sau $t$ bước mẫu số là $\sqrt t$, bước thứ 100 chỉ còn bằng 1/10 bước đầu.

Với bài toán lồi, việc giảm dần này lại có lợi để dừng đúng ở cực tiểu. Với mạng sâu, mô hình có thể "tắt máy" trước khi tới vùng tốt. Lecture note gọi đây là nhược điểm chính của AdaGrad: giảm tốc độ học quá mạnh và đơn điệu.""",
      v=3, why="Nhược điểm này là lý do RMSProp ra đời; câu so sánh AdaGrad với RMSProp gần như luôn hỏi đúng ý này."),
    S(20, "RMSProp: AdaGrad có rò rỉ",
      r"""RMSProp sửa đúng một dòng của AdaGrad (khung xanh): thay vì cộng dồn mãi, `grad_squared` là trung bình trượt hàm mũ (exponential moving average) của bình phương gradient:
$$s \leftarrow \beta s+(1-\beta) g^2,\qquad x\leftarrow x-\frac{\alpha g}{\sqrt{s}+10^{-7}}$$
với $\beta$ là `decay_rate`, slide khuyến nghị 0,9, 0,99 hoặc 0,999. Gradient cũ bị "rò" dần (vì thế gọi là Leaky AdaGrad), nên $s$ chỉ phản ánh độ lớn gradient gần đây và không tăng mãi; bước cập nhật không còn nhỏ dần đơn điệu, trong khi vẫn giữ ưu điểm chia theo từng chiều của AdaGrad.

Lecture note nhấn thêm: RMSProp xử lý tốt hàm mục tiêu thay đổi theo thời gian. (Dòng chữ dưới slide viết "RSMProp", đúng tên là RMSProp, Root Mean Square Propagation.)""",
      v=3, why="Công thức trung bình trượt của RMSProp chính là nửa 'moment thứ hai' của Adam; câu hỏi AdaGrad khác RMSProp ở đâu rất hay ra."),
    S(21, "RMSProp: so sánh quỹ đạo",
      r"""Trên cùng mặt loss: SGD (đen) đi chậm, SGD+Momentum (xanh dương) vọt lố rồi vòng lại, RMSProp (đỏ) đi gần như thẳng về vùng đáy vì đã cân lại tỉ lệ giữa các chiều. Momentum làm mượt hướng đi, RMSProp chỉnh cỡ bước từng chiều; Adam ở slide sau ghép cả hai. (Tiêu đề slide viết "RSMProp", đúng là RMSProp.)""", v=2),
    S(22, "Adam (gần đúng): RMSProp cộng momentum",
      r"""Adam (Adaptive Moment Estimation) gộp hai ý: `first_moment` (khung đỏ) là trung bình trượt của gradient, giống momentum; `second_moment` (khung xanh) là trung bình trượt của bình phương gradient, giống RMSProp; bước cập nhật lấy moment một chia cho căn moment hai.

Câu hỏi của slide: với $\beta_1=0{,}9$, $\beta_2=0{,}999$ và hai moment khởi tạo bằng 0, bước đầu tiên ra sao? Sau bước 1, moment một bằng $0{,}1g$, moment hai bằng $0{,}001g^2$, căn của nó khoảng $0{,}032|g|$. Tỉ số ra khoảng 3,16, tức bước đầu dài gấp ba lần $\alpha$, không phải vì mặt loss mà chỉ vì khởi tạo bằng 0 kéo moment hai xuống quá thấp.""",
      v=3, why="Hiểu vì sao bước đầu của Adam bị lệch là chìa khóa để hiểu bias correction, câu hỏi kinh điển về Adam."),
    S(23, "Adam đầy đủ: hiệu chỉnh độ chệch",
      r"""Bản đầy đủ thêm bước hiệu chỉnh độ chệch (bias correction, khung xanh lá):
$$\hat m_t=\frac{m_t}{1-\beta_1^t},\qquad \hat v_t=\frac{v_t}{1-\beta_2^t},\qquad x\leftarrow x-\frac{\alpha\,\hat m_t}{\sqrt{\hat v_t}+10^{-7}}$$
Ở bước $t=1$: $1-\beta_1=0{,}1$ nên $\hat m_1=g$; $1-\beta_2=0{,}001$ nên $\hat v_1=g^2$; bước đầu có độ lớn đúng bằng $\alpha$, hết hiện tượng ở slide trước. Khi $t$ lớn, $\beta^t$ tiến về 0 nên mẫu số về 1 và phần hiệu chỉnh tự tắt. Để ý vòng lặp chạy từ `t = 1`, nếu bắt đầu từ 0 thì mẫu số bằng 0.

Bộ mặc định đáng nhớ: $\beta_1=0{,}9$, $\beta_2=0{,}999$, tốc độ học `1e-3` hoặc `5e-4`, dùng tốt cho nhiều mô hình.""",
      v=3, why="Adam là optimizer mặc định trong thực tế; công thức bias correction và bộ siêu tham số mặc định là câu hỏi rất hay gặp, có cả dạng tính số ở bước đầu."),
    S(24, "Minh họa trực quan quá trình tối ưu",
      r"""Hình của Alec Radford (bản gốc là ảnh động) so sánh SGD, Momentum, NAG (Nesterov), Adagrad, Adadelta, RMSprop. Bên trái là mặt đồng mức với điểm xuất phát (chấm đen) và đích (ngôi sao); bên phải là mặt yên ngựa 3D với điểm xuất phát gần điểm yên ngựa. Ý cần rút ra: các phương pháp thích nghi thoát vùng phẳng nhanh, các phương pháp momentum đi nhanh nhưng dễ vọt lố, còn SGD thuần thì chậm nhất.""", v=2),
    S(25, "Tối ưu bậc một",
      r"""Mọi phương pháp từ đầu bài tới giờ đều là tối ưu bậc một (first-order): chỉ dùng gradient. Tại chấm đỏ ta xấp xỉ loss bằng một đường thẳng tiếp tuyến (đường cam) rồi bước một đoạn theo chiều đi xuống. Đường thẳng thì đi xuống mãi, nên xấp xỉ tuyến tính không cho biết nên bước bao xa; vì vậy cần tốc độ học do người chọn.""", v=2),
    S(26, "Tối ưu bậc hai",
      r"""Tối ưu bậc hai dùng thêm Hessian, ma trận đạo hàm riêng bậc hai. Tại chấm đỏ, ta xấp xỉ loss bằng một parabol (đường xanh) có cùng độ dốc và độ cong, rồi nhảy thẳng tới đáy parabol đó. Độ cong cho biết bước bao xa là vừa, nên về nguyên tắc không cần tốc độ học. Cái giá ghi ở chân slide: tính và nghịch đảo Hessian tường minh rất tốn cả bộ nhớ lẫn thời gian.""", v=2),
    S(27, "Tối ưu bậc hai: phương pháp Newton và chi phí",
      r"""Khai triển Taylor bậc hai quanh $\theta_0$:
$$J(\theta)\approx J(\theta_0)+(\theta-\theta_0)^\top\nabla_\theta J(\theta_0)+\tfrac12(\theta-\theta_0)^\top H(\theta-\theta_0)$$
Đặt đạo hàm theo $\theta$ bằng 0 được bước cập nhật Newton $\theta^*=\theta_0-H^{-1}\nabla_\theta J(\theta_0)$.

Vấn đề là kích thước: với $N$ tham số, $H$ có $O(N^2)$ phần tử và nghịch đảo tốn $O(N^3)$. Mạng có $N$ cỡ chục, trăm triệu; riêng $N=10^7$ thì $H$ đã có $10^{14}$ phần tử, không lưu nổi. Quasi-Newton như BFGS tránh nghịch đảo bằng cách xấp xỉ dần nghịch đảo Hessian qua các cập nhật hạng thấp, mỗi bước $O(N^2)$, nhưng bộ nhớ $O(N^2)$ vẫn quá lớn. (Slide viết "BGFS", đúng là BFGS theo tên Broyden, Fletcher, Goldfarb, Shanno; cập nhật chuẩn của BFGS là hạng 2, slide ghi hạng 1.)""",
      v=3, why="Giải thích vì sao học sâu dùng phương pháp bậc một chứ không dùng Newton là câu lý thuyết hay hỏi; cần nhớ bộ nhớ O(N^2), nghịch đảo O(N^3)."),
    S(28, "L-BFGS (BFGS bộ nhớ hạn chế)",
      r"""L-BFGS không lưu cả ma trận nghịch đảo Hessian, chỉ giữ vài cặp vector gần nhất để tính ngầm hướng cập nhật. Nó chạy rất tốt khi hàm mục tiêu tất định, tính trên toàn bộ batch: cùng $x$ luôn cho cùng $f(x)$. Với mini-batch, nhiễu gradient (vấn đề 3 ở slide 9) làm hỏng ước lượng độ cong và kết quả kém; đưa phương pháp bậc hai sang môi trường ngẫu nhiên quy mô lớn vẫn là hướng nghiên cứu mở.""", v=2),
    S(29, "Các optimizer mới (SOTA)",
      r"""Một số optimizer mới hơn để biết tên: NAdam là Adam ghép Nesterov; RAdam (Rectified Adam) chỉnh phương sai của tốc độ học thích nghi ở các bước đầu; LookAhead giữ một bộ trọng số "chậm" kéo theo bộ trọng số "nhanh"; Ranger là RAdam cộng LookAhead.""", v=1),
    S(30, "Chọn optimizer trong thực tế",
      r"""Lời khuyên thực hành cần nhớ:
- Adam là lựa chọn mặc định tốt, thường chạy ổn ngay cả với tốc độ học cố định.
- SGD+Momentum có thể cho kết quả tốt hơn Adam nhưng phải dò tốc độ học và lịch giảm kỹ hơn; nên thử lịch cosine vì gần như không thêm siêu tham số.
- Nếu đủ tài nguyên cập nhật trên toàn bộ batch thì thử L-BFGS, và nhớ tắt mọi nguồn nhiễu.

Lecture note cũng kết luận như vậy: Adam được khuyên dùng mặc định, nhưng không có optimizer nào thắng ở mọi bài toán; phải thử theo dữ liệu đang xử lý.""",
      v=3, why="Câu hỏi 'chọn optimizer nào và vì sao' là dạng tự luận ngắn hay gặp; slide này là câu trả lời gọn."),
    S(31, "Chia phần: chiến lược thay đổi tốc độ học",
      r"""Mở phần 2: chiến lược thay đổi tốc độ học (learning rate schedule), tức là thay đổi $\alpha$ theo thời gian huấn luyện.""", v=1),
    S(32, "Chọn tốc độ học",
      r"""Mọi optimizer vừa học đều còn một siêu tham số là tốc độ học (learning rate). Hình có bốn đường loss theo epoch: tốc độ học rất cao làm loss vọt lên (vàng); cao thì loss giảm nhanh lúc đầu nhưng chững ở mức cao (xanh lá); thấp thì giảm đều nhưng chậm (xanh dương); tốt thì giảm nhanh và xuống thấp (đỏ).

Trả lời câu "chọn cái nào": không cần chọn một giá trị cố định. Bắt đầu lớn để đi nhanh, rồi giảm dần để tinh chỉnh.""", v=2),
    S(33, "Giảm tốc độ học theo bậc",
      r"""Cách đơn giản nhất là giảm theo bậc (step decay): giữ cố định rồi giảm tại vài mốc. Ví dụ ResNet nhân tốc độ học với 0,1 sau epoch 30, 60 và 90; bắt đầu từ 0,1 thì ở epoch 75 tốc độ học là 0,001. Hình loss huấn luyện cho thấy mỗi lần giảm (mũi tên) loss tụt một bậc rồi lại đi ngang. Nhược điểm: thêm siêu tham số, giảm ở epoch nào và giảm bao nhiêu lần.""", v=2),
    S(34, "Giảm tốc độ học theo cosin",
      r"""Giảm theo cosin (cosine decay):
$$\alpha_t=\tfrac12\alpha_0\left(1+\cos(t\pi/T)\right)$$
với $\alpha_0$ là tốc độ học ban đầu, $t$ là epoch hiện tại, $T$ là tổng số epoch. Kiểm tra hai đầu: $t=0$ cho $\cos 0=1$ nên $\alpha_t=\alpha_0$; $t=T$ cho $\cos\pi=-1$ nên $\alpha_t=0$; giữa chừng $t=T/2$ cho $\alpha_0/2$.

Đồ thị bên phải với $T=100$: phẳng ở đầu, dốc ở giữa, phẳng ở cuối. Chỉ cần $\alpha_0$ và $T$, không phải chọn mốc như step decay, nên slide 30 khuyên thử lịch này.""",
      v=3, why="Lịch cosine được dùng rất rộng; đề có thể cho alpha_0, t, T và yêu cầu tính alpha_t."),
    S(35, "Giảm tốc độ học tuyến tính",
      r"""Giảm tuyến tính: $\alpha_t=\alpha_0(1-t/T)$, đi thẳng từ $\alpha_0$ về 0 tại epoch cuối. Ví dụ $\alpha_0=0{,}1$, $T=100$ thì ở epoch 25 tốc độ học còn 0,075. So với cosine, lịch tuyến tính giảm đều ngay từ đầu, không có đoạn phẳng ở hai đầu.""", v=2),
    S(36, "Giảm theo nghịch đảo căn bậc hai",
      r"""Nghịch đảo căn bậc hai: $\alpha_t=\alpha_0/\sqrt t$. Giảm rất nhanh ở vài epoch đầu rồi có đuôi dài: ở epoch 100 còn $\alpha_0/10$, khớp với đồ thị (từ 1,0 về 0,1). Tiêu đề slide ghi "total number of epochs", nhưng công thức dùng $t$ là epoch hiện tại; $T$ liệt kê bên dưới không có mặt trong công thức này.""", v=2),
    S(37, "Khởi động tuyến tính (linear warmup)",
      r"""Tốc độ học ban đầu lớn có thể làm loss bùng nổ ngay mấy bước đầu, khi trọng số còn ngẫu nhiên. Khởi động tuyến tính (linear warmup): tăng tốc độ học tuyến tính từ 0 lên giá trị đích trong khoảng 5000 vòng lặp đầu, sau đó mới áp lịch giảm. Đồ thị có đúng hình dạng đó: vọt lên gần 0,6 rất nhanh rồi giảm theo dạng nghịch đảo căn.

Quy tắc kinh nghiệm thứ hai: tăng batch size lên $N$ lần thì tăng tốc độ học ban đầu lên $N$ lần. Batch lớn cho gradient ít nhiễu hơn nên chịu được bước lớn hơn; ví dụ batch 256 dùng 0,1 thì batch 1024 dùng 0,4. Warmup thường đi kèm khi dùng batch lớn.""",
      v=3, why="Warmup và quy tắc co giãn tốc độ học theo batch size có mặt trong hầu hết cách huấn luyện mạng lớn hiện nay; dễ ra câu tính tốc độ học khi đổi batch."),
    S(38, "Chia phần: kỹ thuật chống quá khớp",
      r"""Mở phần 3: các kỹ thuật chống quá khớp (overfitting), tức là thu hẹp khoảng cách giữa kết quả trên tập huấn luyện và trên dữ liệu mới.""", v=1),
    S(39, "Không chỉ là lỗi huấn luyện",
      r"""Bên trái: optimizer tốt giúp loss huấn luyện giảm. Bên phải: độ chính xác trên tập huấn luyện (xanh) tăng lên khoảng 0,74, còn trên tập kiểm định (val, cam) chỉ khoảng 0,55; mũi tên đỏ là khoảng cách đó. Điều ta thật sự quan tâm là lỗi trên dữ liệu mới, nên từ đây bài chuyển từ "tối ưu" sang "tổng quát hóa".""", v=2),
    S(40, "Dừng sớm (early stopping)",
      r"""Dừng sớm (early stopping) là kỹ thuật slide khuyên "luôn làm". Theo dõi độ chính xác trên tập kiểm định sau mỗi epoch. Khi loss huấn luyện vẫn giảm (hình trái) và độ chính xác huấn luyện vẫn tăng, nhưng đường Val bắt đầu đi xuống (hình phải), mô hình đang học thuộc dữ liệu huấn luyện; dừng ở đỉnh đường Val, chỗ mũi tên "Stop training here".

Cách làm thực tế hơn: cứ huấn luyện lâu, nhưng mỗi lần đạt kết quả val tốt nhất thì lưu một bản chụp (snapshot) trọng số, cuối cùng dùng bản đó. Lỗi hay gặp: chọn điểm dừng theo tập kiểm thử (test) thay vì tập kiểm định, làm kết quả báo cáo lạc quan hơn thực tế.""",
      v=3, why="Gần như mọi câu hỏi về chống overfitting đều có early stopping; cần nói đúng là dừng theo tập validation, không theo train hay test."),
    S(41, "Hiệu chỉnh: thêm số hạng phạt vào hàm mất mát",
      r"""Hiệu chỉnh (regularization) thêm một số hạng phạt vào hàm mất mát: $L=\frac1N\sum_i L_i+\lambda R(W)$. Ví dụ trên slide là hinge loss của SVM đa lớp cộng thêm $\lambda R(W)$ trong khung đỏ; $\lambda$ là siêu tham số điều chỉnh độ mạnh. Ba dạng phổ biến:
- L2: $R(W)=\sum_k\sum_l W_{k,l}^2$, phạt trọng số lớn, đẩy trọng số nhỏ và trải đều; còn gọi là weight decay vì gradient $2\lambda W$ của nó kéo trọng số về 0 sau mỗi bước.
- L1: $R(W)=\sum_k\sum_l |W_{k,l}|$, có xu hướng đưa nhiều trọng số về đúng 0, cho mô hình thưa.
- Elastic net: kết hợp hai loại, $\sum_k\sum_l \beta W_{k,l}^2+|W_{k,l}|$.

Trực giác: mô hình bị phạt khi dùng trọng số lớn nên khó "uốn" theo nhiễu của dữ liệu huấn luyện.""",
      v=3, why="Công thức L1/L2 và tên gọi weight decay là kiến thức cơ bản trong mọi đề; hay hỏi L1 khác L2 ở tính thưa."),
    S(42, "Hiệu chỉnh bằng dropout",
      r"""Dropout (bỏ ngẫu nhiên nơ-ron): trong mỗi lượt lan truyền xuôi khi huấn luyện, mỗi nơ-ron bị đặt đầu ra bằng 0 với một xác suất nào đó; xác suất này là siêu tham số, thường dùng 0,5. Hình trái là mạng đầy đủ, hình phải là một lượt có dropout: các nút gạch chéo cùng mọi cạnh nối với chúng biến mất trong lượt đó. Lượt sau chọn lại ngẫu nhiên một tập khác. Khi lan truyền ngược, nơ-ron bị bỏ không nhận gradient nên trọng số liên quan không được cập nhật ở lượt đó.

Chú ý: slide nói xác suất bỏ (drop), còn mã ở slide 48-49 dùng `p` là xác suất giữ (keep); lecture note cũng dùng $p$ là xác suất giữ.""",
      v=3, why="Dropout là kỹ thuật regularization được hỏi nhiều nhất; nhầm xác suất giữ với xác suất bỏ là lỗi hay gặp trong câu tính toán."),
    S(43, "Tác dụng của dropout: biểu diễn dư thừa",
      r"""Vì sao dropout chống quá khớp? Vì mạng không thể dựa vào một nơ-ron cụ thể. Ví dụ bên phải: điểm "cat" được tính từ các đặc trưng có tai, có đuôi, có lông, có móng, vẻ tinh nghịch. Khi vài đặc trưng bị bỏ ngẫu nhiên (dấu X), mạng vẫn phải đoán đúng từ những đặc trưng còn lại, nên học được biểu diễn dư thừa và tránh hiện tượng đồng thích nghi (co-adaptation): các đặc trưng chỉ đúng khi đi cùng nhau.""", v=2),
    S(44, "Tác dụng của dropout: một tập hợp mô hình khổng lồ",
      r"""Cách nhìn thứ hai: dropout là huấn luyện một tập hợp (ensemble) rất lớn các mạng con dùng chung tham số; mỗi mặt nạ nhị phân là một mạng con. Lớp kết nối đầy đủ 4096 nơ-ron có $2^{4096}$ mặt nạ, xấp xỉ $10^{1233}$ (vì $4096\log_{10}2\approx 1233$), trong khi cả vũ trụ chỉ có khoảng $10^{82}$ nguyên tử. Phần lớn mạng con không bao giờ được lấy mẫu, nhưng nhờ chia sẻ trọng số nên cả tập vẫn được huấn luyện.""", v=2),
    S(45, "Dropout lúc test: đầu ra ngẫu nhiên",
      r"""Có dropout thì đầu ra $y=f_W(x,z)$ phụ thuộc cả ảnh vào $x$ lẫn mặt nạ ngẫu nhiên $z$: chạy hai lần cùng một ảnh có thể ra hai kết quả. Lúc dự đoán ta muốn khử tính ngẫu nhiên bằng cách lấy kỳ vọng theo $z$: $y=E_z[f(x,z)]=\int p(z)f(x,z)\,dz$. Tích phân trên số mặt nạ khổng lồ (slide trước) không tính được, nên cần một xấp xỉ rẻ.""", v=2),
    S(46, "Dropout lúc test: kỳ vọng của một nơ-ron",
      r"""Xét nơ-ron $a$ với hai đầu vào $x, y$ và trọng số $w_1, w_2$, mỗi đầu vào bị bỏ với xác suất 0,5. Lúc test không bỏ gì: $a=w_1x+w_2y$. Lúc huấn luyện có bốn mặt nạ đồng khả năng, mỗi cái xác suất $1/4$: giữ cả hai, chỉ giữ $x$, bỏ cả hai, chỉ giữ $y$. Cộng lại:
$$E[a]=\tfrac14(w_1x+w_2y)+\tfrac14 w_1x+0+\tfrac14 w_2y=\tfrac12(w_1x+w_2y)$$
Kỳ vọng lúc huấn luyện chỉ bằng một nửa giá trị lúc test. Tổng quát, với xác suất giữ $p$ thì kỳ vọng lúc huấn luyện bằng $p$ lần giá trị đầy đủ. Ở mức một nơ-ron tuyến tính, tích phân khó ở slide trước rút gọn thành một phép nhân với $p$; với cả mạng có phi tuyến thì đây là xấp xỉ, nhưng dùng tốt trong thực tế.""",
      v=3, why="Bài tính kỳ vọng đầu ra của nơ-ron có dropout là dạng bài tập kinh điển; nó giải thích vì sao phải co giãn lúc test hoặc lúc train."),
    S(47, "Dropout lúc test: nhân activation với p",
      r"""Lúc test mọi nơ-ron đều hoạt động, nên phải co giãn để đầu ra lúc test bằng kỳ vọng đầu ra lúc huấn luyện. Cách ở đây: lúc test nhân activation với $p$. Hàm `predict` làm đúng như vậy: `H1` và `H2` sau ReLU đều được nhân với `p`.

Slide ghi "multiply by dropout probability", nhưng trong mã `p` là xác suất giữ nơ-ron, như comment ở slide 48. Với $p=0{,}5$ hai cách hiểu trùng nhau; nếu tỉ lệ bỏ là 0,2 thì phải nhân 0,8, không phải 0,2. Quên bước co giãn thì lúc test các activation lớn hơn hẳn lúc huấn luyện, lớp sau nhận phân phối đầu vào khác và dự đoán sai lệch.""",
      v=3, why="Đây là câu thi hay gặp nhất về dropout: lúc test làm gì và nhân với số nào."),
    S(48, "Tóm tắt dropout bản gốc",
      r"""Dropout bản gốc (vanilla, comment trên cùng ghi là cách không khuyến nghị). Lúc huấn luyện (khung đỏ): tạo mặt nạ `U1` bằng cách so số ngẫu nhiên đều trong [0, 1) với `p`, mỗi phần tử bằng 1 với xác suất `p`, rồi nhân vào `H1` để bỏ nơ-ron; làm tương tự với `H2`. Lúc test (khung xanh): không bỏ gì, nhưng nhân activation với `p`. Nhược điểm: phải nhớ sửa mã dự đoán; slide sau dời phần co giãn sang lúc huấn luyện.""", v=2),
    S(49, "Dropout ngược (inverted dropout)",
      r"""Dropout ngược (inverted dropout) là cách dùng phổ biến, cũng là cách PyTorch và Keras cài đặt. Lúc huấn luyện, mặt nạ được chia luôn cho `p` (khung xanh): nơ-ron được giữ có giá trị phóng lên $1/p$ lần, nên kỳ vọng đầu ra lúc huấn luyện bằng đúng giá trị đầy đủ. Lúc test không phải làm gì, mã dự đoán giữ nguyên ("test time is unchanged").

Ví dụ $p=0{,}5$ thì nơ-ron được giữ nhân 2; $p=0{,}8$ thì nhân 1,25. Lợi ích thực tế: mô hình đã huấn luyện dùng như mạng thường, lúc triển khai không cần biết hệ số dropout, và tính toán lúc suy luận không tốn thêm phép nhân nào.""",
      v=3, why="Đề hay hỏi 'inverted dropout co giãn ở đâu, chia cho số nào'; đây cũng là cách các thư viện hiện đại cài đặt."),
    S(50, "Chia phần: làm giàu dữ liệu",
      r"""Mở phần 4: làm giàu dữ liệu (data augmentation), tạo thêm mẫu huấn luyện bằng các phép biến đổi giữ nguyên nhãn.""", v=1),
    S(51, "Lật ngang ảnh",
      r"""Quy trình chung: lấy ảnh và nhãn từ tập dữ liệu, biến đổi ảnh (ở đây lật ngang), đưa ảnh đã biến đổi vào CNN và tính loss với nhãn cũ "cat". Ảnh lật ngang của con mèo vẫn là con mèo, nên nhãn không đổi và mạng được xem thêm một biến thể miễn phí. Phép biến đổi phải hợp với bài toán: lật ngang chữ viết hay biển báo chỉ hướng có thể đổi nghĩa.""", v=2),
    S(52, "Cắt và co giãn ngẫu nhiên",
      r"""Cắt và co giãn ngẫu nhiên (random crops and scales), theo cách ResNet làm. Khi huấn luyện: chọn ngẫu nhiên $L$ trong khoảng [256, 480], đổi cỡ ảnh để cạnh ngắn bằng $L$, rồi cắt ngẫu nhiên một mảnh 224×224. Mỗi epoch mạng thấy một vùng và một tỉ lệ khác của cùng ảnh.

Khi test: đổi cỡ ảnh theo 5 thang {224, 256, 384, 480, 640}, mỗi thang lấy 10 mảnh 224×224 (4 góc, chính giữa, và bản lật của 5 mảnh đó), rồi lấy trung bình dự đoán. Tổng cộng $5\times 10=50$ lượt suy luận cho một ảnh: chính xác hơn nhưng chậm hơn 50 lần. Các khung đỏ trên ảnh mèo minh họa các vùng cắt.""",
      v=3, why="Cắt ngẫu nhiên lúc train, lấy trung bình nhiều mảnh lúc test là quy trình chuẩn của phân loại ảnh; đề có thể hỏi số mảnh hoặc vì sao lúc test xử lý khác lúc train."),
    S(53, "Làm nhiễu màu (color jitter)",
      r"""Làm nhiễu màu (color jitter): bản đơn giản là thay đổi ngẫu nhiên độ tương phản và độ sáng; ảnh bên phải nhạt và mờ hơn ảnh gốc. Lecture note liệt kê thêm độ bão hòa. Mục đích là để mô hình không phụ thuộc điều kiện chiếu sáng hay máy ảnh.""", v=2),
    S(54, "Các phép biến đổi khác",
      r"""Các phép biến đổi hình học khác: tịnh tiến, xoay, kéo giãn, xô nghiêng (shearing, hình bên minh họa theo trục X, Y và cả hai), méo ống kính. "Go crazy" nghĩa là cứ sáng tạo, miễn biến đổi không làm đổi nhãn.""", v=1),
    S(55, "Mixup",
      r"""Mixup trộn hai ảnh huấn luyện theo pixel với tỉ lệ ngẫu nhiên, ví dụ 40% mèo và 60% chó, và trộn nhãn với cùng tỉ lệ: nhãn mục tiêu là cat 0,4, dog 0,6 thay vì nhãn one-hot. Viết gọn: $\tilde x=\lambda x_i+(1-\lambda)x_j$ và $\tilde y=\lambda y_i+(1-\lambda)y_j$. Ảnh trộn trông lạ với người, nhưng buộc mạng dự đoán mượt giữa các lớp và bớt tự tin thái quá.""", v=2),
    S(56, "Một số thư viện làm giàu dữ liệu",
      r"""Ba thư viện làm giàu dữ liệu ảnh: Albumentations, imgaug và Augmentor (link GitHub trên slide). Albumentations hiện dùng rộng rãi và hỗ trợ biến đổi đồng thời cả hộp bao lẫn mặt nạ phân đoạn, tiện cho bài toán phát hiện và phân đoạn.""", v=1),
    S(57, "Chia phần: chọn siêu tham số",
      r"""Mở phần 5: chọn siêu tham số (hyperparameter).""", v=1),
    S(58, "Các siêu tham số",
      r"""Siêu tham số là những gì đặt trước, không học bằng gradient: kiến trúc mạng; tốc độ học, tham số của lịch tốc độ học, thuật toán tối ưu; các hệ số điều khiển như hệ số L2 weight decay, tỉ lệ dropout. Hình ẩn dụ: người huấn luyện mạng giống DJ vặn rất nhiều núm trên bàn trộn, còn "bản nhạc" nghe được là hàm mất mát.""", v=2),
    S(59, "Tìm kiếm ngẫu nhiên và tìm kiếm lưới",
      r"""Hai chiến lược dò siêu tham số. Tìm kiếm lưới (grid search): định trước danh sách giá trị cho mỗi siêu tham số (a, b, c và x, y, z) rồi thử mọi tổ hợp. Số lần thử là tích số giá trị, tăng theo hàm mũ khi thêm siêu tham số: 3 giá trị cho mỗi siêu tham số, 4 siêu tham số đã là $3^4=81$ lần huấn luyện.

Tìm kiếm ngẫu nhiên (random search): mỗi lần thử bốc ngẫu nhiên giá trị của mọi siêu tham số trong khoảng cho trước. Với cùng 9 lần thử, lưới chỉ thử 3 giá trị khác nhau của mỗi siêu tham số, còn ngẫu nhiên thử 9 giá trị khác nhau. Thực tế khuyên dùng tìm kiếm ngẫu nhiên; với tốc độ học hay hệ số hiệu chỉnh thì nên bốc theo thang log.""",
      v=3, why="So sánh grid search với random search, và lý do random tốt hơn, là câu hỏi lý thuyết rất phổ biến; slide sau cho lý do."),
    S(60, "Vì sao tìm kiếm ngẫu nhiên tốt hơn",
      r"""Hình từ bài báo của Bergstra và Bengio (2012). Giả sử hàm cần tối ưu $f(x,y)=g(x)+h(y)\approx g(x)$: chỉ một siêu tham số quan trọng (trục ngang, đường cong xanh phía trên), cái kia gần như không ảnh hưởng (đường vàng bên trái). Lưới 9 điểm chỉ thử $g$ tại 3 vị trí nên dễ bỏ lỡ đỉnh; bố trí ngẫu nhiên thử $g$ tại 9 vị trí khác nhau nên gần đỉnh hơn. Chú thích nói trong không gian siêu tham số nhiều chiều, đây là quy luật chứ không phải ngoại lệ, vì thường chỉ vài siêu tham số thật sự quan trọng.""", v=2),
    S(61, "Chia phần: kỹ thuật kết hợp nhiều mô hình",
      r"""Mở phần 6: kỹ thuật kết hợp nhiều mô hình (model ensemble).""", v=1),
    S(62, "Kết hợp nhiều mô hình độc lập",
      r"""Cách cơ bản: huấn luyện độc lập nhiều mô hình (khác khởi tạo, khác siêu tham số hoặc khác kiến trúc), lúc test lấy trung bình các phân phối xác suất dự đoán rồi chọn lớp có xác suất lớn nhất (argmax). Ví dụ ba mô hình cho xác suất lớp "mèo" là 0,6; 0,4; 0,8 thì trung bình là 0,6. Các mô hình sai theo những cách khác nhau nên sai số triệt tiêu một phần khi lấy trung bình; slide nói thường được thêm khoảng 2% hiệu năng.

Cái giá: chi phí huấn luyện và suy luận nhân lên theo số mô hình. Lecture note phân biệt kết hợp hiện (mô hình riêng rẽ như ở đây) và kết hợp ẩn (chia sẻ tham số, như dropout).""",
      v=3, why="Ensemble là cách tăng điểm gần như chắc chắn; đề hay hỏi cách gộp dự đoán và mối liên hệ giữa dropout với ensemble."),
    S(63, "Snapshot ensemble",
      r"""Thay vì huấn luyện nhiều mô hình riêng, lấy nhiều bản chụp của cùng một mô hình trong một lần huấn luyện. Hình giữa: với lịch tốc độ học theo chu kỳ, mỗi chu kỳ tốc độ học giảm về gần 0 để mô hình rơi vào một cực tiểu (cờ đỏ), lưu bản chụp, rồi tăng vọt tốc độ học để nhảy sang vùng khác. Hình phải (CIFAR-10): đường đỏ là cosine annealing có khởi động lại từ 0,1, mỗi chu kỳ loss tụt sâu và cho ra một "Model", được 6 model với chi phí của một lần huấn luyện.

Đoạn chữ dưới nhắc ý của Dauphin và cộng sự: khó khăn chính là điểm yên ngựa có gradient nhỏ, và tăng tốc độ học theo chu kỳ giúp vượt qua chúng nhanh hơn tốc độ học cố định.""", v=2),
    S(64, "Chia phần: học chuyển giao",
      r"""Mở phần 7: học chuyển giao (transfer learning), lecture note gọi là kỹ thuật học tái sử dụng.""", v=1),
    S(65, "Học chuyển giao: đóng băng và huấn luyện lại",
      r"""Ý tưởng: huấn luyện mạng trên một tập dữ liệu lớn có sẵn (ImageNet) rồi huấn luyện tiếp với dữ liệu của mình. Ba cột trên slide:
- (1) Mạng kiểu VGG huấn luyện trên ImageNet, lớp cuối FC-1000 cho 1000 lớp.
- (2) Dữ liệu nhỏ, C lớp: thay lớp cuối bằng FC-C, khởi tạo mới và chỉ huấn luyện lớp này; mọi lớp còn lại đóng băng (giữ nguyên trọng số).
- (3) Dữ liệu lớn hơn: huấn luyện thêm vài lớp trên cùng (ở đây FC-C và hai lớp FC-4096), phần dưới vẫn đóng băng; dữ liệu càng nhiều càng có thể mở thêm nhiều lớp.

Khi tinh chỉnh (fine-tune) nên dùng tốc độ học nhỏ, khoảng 1/10 tốc độ học gốc ban đầu, để không phá các đặc trưng đã học tốt. Lỗi hay gặp: dùng tốc độ học lớn cho phần tinh chỉnh, làm mất lợi ích của trọng số tiền huấn luyện.""",
      v=3, why="Học chuyển giao là cách làm mặc định khi ít dữ liệu; câu hỏi 'đóng băng lớp nào, tốc độ học bao nhiêu' rất hay gặp."),
    S(66, "Học chuyển giao: chọn chiến lược theo dữ liệu",
      r"""Bảng quyết định cần nhớ. Hình trái: lớp dưới của CNN học đặc trưng tổng quát (cạnh, màu, kết cấu), lớp càng lên trên càng đặc thù cho tập dữ liệu gốc. Từ đó:
- Rất ít dữ liệu, tập giống tập gốc: dùng bộ phân loại tuyến tính trên đặc trưng lớp trên cùng.
- Rất ít dữ liệu, tập rất khác: khó nhất ("You're in trouble"); thử bộ phân loại tuyến tính trên đặc trưng lấy từ nhiều tầng khác nhau, kể cả tầng thấp vì chúng còn tổng quát.
- Khá nhiều dữ liệu, tập giống: tinh chỉnh vài lớp trên.
- Khá nhiều dữ liệu, tập rất khác: tinh chỉnh nhiều lớp hơn.

Quy tắc phía sau: lượng dữ liệu quyết định được phép huấn luyện bao nhiêu tham số mà không quá khớp; độ khác biệt quyết định lấy đặc trưng từ tầng sâu hay tầng nông.""",
      v=3, why="Bảng 2×2 này là dạng câu hỏi tình huống điển hình: cho lượng dữ liệu và độ giống nhau, hỏi chiến lược."),
    S(67, "Đọc thêm: mẹo và kinh nghiệm",
      r"""Tài liệu đọc thêm: Machine Learning Yearning của Andrew Ng, nhiều lời khuyên thực tế về chia tập dữ liệu, phân tích lỗi và chọn hướng cải thiện mô hình.""", v=1),
    S(68, "Tài liệu tham khảo",
      r"""Tài liệu tham khảo: khóa CS231n của Stanford (phần lớn hình trong bài lấy từ đây), một bài viết về Adam, và ghi chú bài giảng CS231n neural-networks-3 về tối ưu và cập nhật tham số.""", v=1),
]

QUESTIONS = [
    Q("SGD+Momentum dạng $v_{t+1}=\\rho v_t+\\nabla f(x_t)$, $x_{t+1}=x_t-\\alpha v_{t+1}$. Cho $\\rho=0{,}9$, $v_t=2$, $\\nabla f(x_t)=1$, $\\alpha=0{,}1$, $x_t=5$. Giá trị $x_{t+1}$ là bao nhiêu?",
      "4,72", ["4,90", "4,80", "4,62"],
      "$v_{t+1}=0{,}9\\cdot 2+1=2{,}8$, nên $x_{t+1}=5-0{,}1\\cdot 2{,}8=4{,}72$. Đáp án 4,90 là SGD thường (bỏ vận tốc); 4,80 là quên cộng gradient hiện tại vào vận tốc.",
      slide=10, chk="abs(5 - 0.1*(0.9*2 + 1) - 4.72) < 1e-9"),
    Q("Adam với $\\beta_1=0{,}9$, moment một khởi tạo bằng 0, gradient ở bước $t=1$ là $g=2$. Giá trị moment một trước và sau hiệu chỉnh độ chệch lần lượt là?",
      "0,2 và 2", ["2 và 2", "0,2 và 0,2", "1,8 và 2"],
      "$m_1=0{,}9\\cdot 0+0{,}1\\cdot 2=0{,}2$; hiệu chỉnh chia cho $1-0{,}9^1=0{,}1$ được 2, đúng bằng gradient. Không hiệu chỉnh thì moment bị kéo về 0 ở các bước đầu.",
      slide=23, chk="abs((1-0.9)*2 - 0.2) < 1e-9 and abs((1-0.9)*2/(1-0.9**1) - 2) < 1e-9"),
    Q("Lịch cosine $\\alpha_t=\\frac12\\alpha_0(1+\\cos(t\\pi/T))$ với $\\alpha_0=0{,}1$, $T=100$. Tốc độ học ở epoch $t=25$ xấp xỉ bằng?",
      "0,0854", ["0,0750", "0,0500", "0,0146"],
      "$\\frac12\\cdot 0{,}1\\cdot(1+\\cos(\\pi/4))=0{,}05\\cdot 1{,}7071\\approx 0{,}0854$. 0,0750 là lịch tuyến tính; 0,0146 là nhầm dấu thành $1-\\cos$.",
      slide=34, chk="abs(0.5*0.1*(1+cos(25*pi/100)) - 0.0854) < 1e-4"),
    Q("Huấn luyện ResNet với tốc độ học ban đầu 0,1, nhân với 0,1 sau epoch 30, 60 và 90. Tốc độ học ở epoch 75 là?",
      "0,001", ["0,01", "0,0001", "0,1"],
      "Tới epoch 75 đã qua hai mốc (30 và 60) nên $0{,}1\\cdot 0{,}1^2=0{,}001$. 0,0001 là tính cả mốc 90 chưa tới.",
      slide=33, chk="abs(0.1*0.1**2 - 0.001) < 1e-12"),
    Q("Dùng inverted dropout với xác suất giữ nơ-ron $p=0{,}8$. Một nơ-ron được giữ có activation 2,0 trước khi áp mặt nạ. Giá trị sau khi áp mặt nạ lúc huấn luyện là?",
      "2,5", ["1,6", "2,0", "10,0"],
      "Inverted dropout chia cho $p$ lúc huấn luyện: $2{,}0/0{,}8=2{,}5$, để lúc test không phải co giãn. 1,6 là nhân với $p$ (cách co giãn lúc test của dropout bản gốc); 10,0 là chia cho tỉ lệ bỏ 0,2.",
      slide=49, chk="abs(2.0/0.8 - 2.5) < 1e-9"),
    Q("Vì sao khi chạy rất lâu, AdaGrad thường dừng học trước khi tới vùng tốt, còn RMSProp thì không?",
      "Tổng bình phương gradient của AdaGrad chỉ tăng nên bước nhỏ dần về 0; RMSProp dùng trung bình trượt nên mẫu số không tăng mãi",
      ["AdaGrad không có hằng số epsilon nên bị chia cho 0 khi gradient nhỏ dần; RMSProp thì có thêm epsilon ở mẫu số",
       "AdaGrad dùng chung một tốc độ học cho mọi tham số; RMSProp chia tốc độ học riêng cho từng tham số theo từng chiều",
       "AdaGrad cộng dồn gradient thay vì bình phương gradient nên mẫu số âm; RMSProp bình phương nên mẫu số luôn dương"],
      "Mẫu số của AdaGrad là căn tổng bình phương gradient từ đầu, chỉ tăng nên tốc độ học giảm đơn điệu. RMSProp thay tổng bằng trung bình trượt hàm mũ. Cả hai đều có epsilon và đều thích nghi theo từng tham số.",
      slide=20),
    Q("Với vanilla dropout (không phải inverted), $p$ là xác suất giữ nơ-ron. Lúc test cần làm gì?",
      "Giữ mọi nơ-ron và nhân activation với $p$ để khớp kỳ vọng lúc huấn luyện",
      ["Tiếp tục bỏ ngẫu nhiên nơ-ron như lúc huấn luyện rồi lấy một lần dự đoán",
       "Giữ mọi nơ-ron và chia activation cho $p$ để khớp kỳ vọng lúc huấn luyện",
       "Giữ mọi nơ-ron và nhân activation với $1-p$ là xác suất bỏ nơ-ron"],
      "Lúc huấn luyện kỳ vọng activation bằng $p$ lần giá trị đầy đủ, nên lúc test nhân với $p$. Chia cho $p$ là việc của inverted dropout lúc huấn luyện; nhân $1-p$ là nhầm xác suất giữ với xác suất bỏ.",
      slide=47),
    Q("Theo bảng học chuyển giao, tập dữ liệu mới rất ít mẫu và rất giống ImageNet thì nên làm gì?",
      "Dùng bộ phân loại tuyến tính trên đặc trưng của lớp trên cùng",
      ["Tinh chỉnh toàn bộ mạng với tốc độ học bằng tốc độ học gốc",
       "Huấn luyện lại mạng từ đầu với khởi tạo ngẫu nhiên mới",
       "Dùng bộ phân loại tuyến tính trên đặc trưng của nhiều tầng"],
      "Ít dữ liệu thì chỉ nên học ít tham số; tập giống tập gốc thì đặc trưng lớp trên vẫn dùng tốt. Dùng đặc trưng nhiều tầng là lời khuyên cho trường hợp ít dữ liệu nhưng tập rất khác.",
      slide=66),
    Q("Với 9 lần thử và chỉ một trong hai siêu tham số thật sự quan trọng, vì sao tìm kiếm ngẫu nhiên thường tốt hơn tìm kiếm lưới 3×3?",
      "Ngẫu nhiên thử 9 giá trị khác nhau của siêu tham số quan trọng, lưới chỉ thử 3",
      ["Ngẫu nhiên luôn tìm được đúng điểm tối ưu toàn cục sau 9 lần thử",
       "Lưới bỏ qua hẳn siêu tham số quan trọng và chỉ thay đổi cái còn lại",
       "Ngẫu nhiên cần ít lần huấn luyện hơn lưới cho cùng một mức chính xác"],
      "Trên lưới 3×3, mỗi giá trị của siêu tham số quan trọng lặp lại 3 lần, nên chỉ có 3 giá trị khác nhau được thử; bố trí ngẫu nhiên cho 9 giá trị khác nhau (Bergstra và Bengio, 2012). Không phương pháp nào đảm bảo tối ưu toàn cục.",
      slide=60),
    Q("Vì sao phương pháp Newton gần như không dùng để huấn luyện mạng nơ-ron sâu?",
      "Hessian có $O(N^2)$ phần tử và nghịch đảo tốn $O(N^3)$ với $N$ hàng triệu tham số",
      ["Phương pháp Newton chỉ dùng gradient bậc một nên hội tụ chậm hơn hẳn Adam",
       "Hessian của hàm mất mát mạng nơ-ron luôn bằng 0 nên bước Newton không xác định",
       "Phương pháp Newton bắt buộc tốc độ học rất nhỏ nên tốn quá nhiều vòng lặp"],
      "Bước Newton $\\theta^*=\\theta_0-H^{-1}\\nabla J$ cần lưu và nghịch đảo Hessian, không khả thi với hàng chục triệu tham số. Newton dùng thông tin bậc hai và về nguyên tắc không cần tốc độ học.",
      slide=27),
]
