# -*- coding: utf-8 -*-
"""Bài 4 của cô Trương Diệu Linh: Mạng thông tin quang (166 slide, 5 chương; bản pptx sửa 21/11/2026).
Walkthrough các slide QUAN TRỌNG (người dùng yêu cầu), giữ đúng số slide gốc; 13 slide cô ẩn khi trình chiếu không đưa vào.
Mỗi slide: lời giảng EN + VI, mức 3/2/1, "Giá trị" nối với đề tài Starlink (trích nguồn [Sxx] của site), bài tập có chk sympy."""
from lec_lib import S, E

LECTURE = dict(id="L04", pages=166,
    title=("Optical communication networks", "Mạng thông tin quang"),
    chapter="Lecture 4 of the course · Bài 4 của học phần Mạng thế hệ sau (5 chapters · 5 chương)",
    books="Ramaswami, Sivarajan, Sasaki, Optical Networks: A Practical Perspective · Mukherjee, Optical WDM Networks",
    card=("Fibre, FSO and HAPs, SONET, WDM, switching, RWA, availability and protection, optical access.", "Sợi quang, FSO và HAP, SONET, WDM, chuyển mạch, RWA, tính sẵn sàng và dự phòng, truy nhập quang."),
    intro=(r"""This is Ms Linh's Lecture 4, the optical-network part of the course, in five chapters: (1) optical communication and its components (slides 4–57), (2) network architectures: SONET/SDH, WDM, optical switching (58–110), (3) WDM network design: lightpath topology design and routing and wavelength assignment (111–126), (4) protection and restoration (127–148), (5) optical access networks (149–166). The deck has 166 slides; Ms Linh hides 13 of them when presenting. This page covers **all 166 slides** with her original numbers ("slide 125" here is slide 125 in her deck) and a value level for each, so you can filter down to the important ones.

Plan: the three-star slides are the ones to master. Two groups connect directly to our Starlink topic, because the project list puts Starlink right after "FSO on HAPs": free-space optics (slides 51–57), which is what a laser link between satellites is, and availability and protection (slides 131–147), which is how we judge Starlink in Vietnam. The design chapter (RWA, lightpath topology, slides 112–126) is where her exercises come from.""",
           r"""Đây là bài 4 của cô Linh, phần mạng quang của học phần, gồm năm chương: (1) truyền thông quang và các thành phần (slide 4–57), (2) kiến trúc mạng: SONET/SDH, WDM, chuyển mạch quang (58–110), (3) thiết kế mạng WDM: thiết kế topo lightpath, định tuyến và gán bước sóng (111–126), (4) dự phòng và khôi phục (127–148), (5) mạng truy nhập quang (149–166). Bộ slide có 166 slide; cô ẩn 13 slide khi trình chiếu. Trang này phủ **đủ 166 slide**, giữ đúng số slide của cô ("slide 125" ở đây là slide 125 trong bộ của cô), mỗi slide có mức giá trị để lọc ra phần quan trọng.

Kế hoạch: slide ba sao là phần phải nắm chắc. Hai nhóm nối thẳng với đề tài Starlink, vì danh sách đề tài đặt Starlink ngay sau đề "FSO trên HAP": quang không gian tự do (slide 51–57), đúng là bản chất của liên kết laser giữa vệ tinh, và tính sẵn sàng, dự phòng (slide 131–147), là cách nhóm đánh giá Starlink ở Việt Nam. Chương thiết kế (RWA, topo lightpath, slide 112–126) là nơi cô ra bài tập."""))

SLIDES = [
# ======================================================= Chương 1
S(2, ("Contents", "Nội dung"),
  r"""Five chapters: introduction to optical communication, optical network architectures, optical network design, protection and restoration, optical access networks. The slide also gives the address where Ms Linh posts her slides (users.soict.hust.edu.vn/linhtd/courses/AdvancedNet/).""",
  r"""Năm chương: giới thiệu truyền thông quang, các kiến trúc mạng quang, thiết kế mạng quang, dự phòng và khôi phục, mạng truy nhập quang. Slide cũng ghi địa chỉ cô đăng slide (users.soict.hust.edu.vn/linhtd/courses/AdvancedNet/).""", v=1),

S(7, ("What optical communication is", "Truyền thông quang là gì"),
  r"""Optical communication carries data on light. Two ways to guide it: inside a **fiber** (left picture), or through **free space** (right picture: a satellite sending a laser beam to a ground receiver). The rest of the course is mostly about fibre, but keep the second branch in mind: it comes back at slides 51–57 and it is the branch Starlink uses between satellites.""",
  r"""Truyền thông quang mang dữ liệu bằng ánh sáng. Có hai cách dẫn ánh sáng: trong **sợi quang** (hình trái), hoặc qua **không gian tự do** (hình phải: vệ tinh chiếu chùm laser xuống máy thu mặt đất). Phần lớn môn học nói về sợi quang, nhưng hãy nhớ nhánh thứ hai: nó trở lại ở slide 51–57 và là nhánh Starlink dùng giữa các vệ tinh.""", v=2,
  why=(r"""Starlink satellites carry lasers for links between satellites [S16]; Handley notes that light in vacuum travels about 47% faster than in fibre [S03, tr. 1].""",
       r"""Vệ tinh Starlink mang laser cho liên kết giữa vệ tinh [S16]; Handley chỉ ra ánh sáng trong chân không đi nhanh hơn trong sợi quang khoảng 47% [S03, tr. 1].""")),

S(8, ("Advantages of optical fibre", "Ưu điểm của cáp quang"),
  r"""High rate (tens of Gbps per wavelength), cheap raw material, immunity to electromagnetic interference and, above all, **low loss**. In the 1960s fibre lost about 1000 dB/km because of impurities; Charles Kao measured that pure silica loses only about 4 dB/km (Nobel Prize). Today the loss can be as low as about 0.14 dB/km at 1550 nm, so amplifier or repeater spacing is long.""",
  r"""Tốc độ cao (hàng chục Gbps mỗi bước sóng), nguyên liệu rẻ, không bị nhiễu điện từ và quan trọng nhất là **suy hao thấp**. Những năm 1960 sợi quang suy hao khoảng 1000 dB/km vì tạp chất; Charles Kao đo được silica tinh khiết chỉ suy hao khoảng 4 dB/km (giải Nobel). Ngày nay suy hao có thể thấp tới khoảng 0,14 dB/km ở 1550 nm, nên khoảng cách giữa các trạm khuếch đại, lặp rất dài.""", v=2,
  ex=[E(r"""A fibre span is 100 km long with a loss of 0.1419 dB/km (slide 8). What is the total loss, and what fraction of the launched power reaches the end?""",
        r"""Một đoạn sợi quang dài 100 km, suy hao 0,1419 dB/km (slide 8). Tổng suy hao là bao nhiêu, và bao nhiêu phần công suất phát đến được đầu kia?""",
        r"""$14.19$ dB; about $3.81\%$""",
        r"""Loss in dB adds along the fibre: $100\times0.1419=14.19$ dB. Convert to a power ratio: $P_\text{out}/P_\text{in}=10^{-14.19/10}=10^{-1.419}\approx0.0381$, i.e. about 3.81%. For comparison, a 1960s fibre at 1000 dB/km would lose 100 dB in only 100 m.""",
        r"""Suy hao tính bằng dB cộng dồn theo chiều dài: $100\times0{,}1419=14{,}19$ dB. Đổi ra tỉ số công suất: $P_\text{ra}/P_\text{vào}=10^{-14{,}19/10}=10^{-1{,}419}\approx0{,}0381$, tức khoảng 3,81%. So sánh: sợi quang những năm 1960 với 1000 dB/km đã mất 100 dB chỉ sau 100 m.""",
        chk=["close(100*0.1419, 14.19)", "close(10**(-1.419), 0.0381, 1e-4)"])]),

S(13, ("Submarine cables landing in Vietnam", "Cáp quang biển cập bờ Việt Nam"),
  r"""Vietnam's international traffic rides on submarine fibre: SMW-3, AAG, APG, AAE-1 (slides 14–21 give each route; SMW-3 lands in Da Nang, AAG in Vung Tau). These systems use DWDM; AAG alone is quoted at 29.5 Tbps.""",
  r"""Lưu lượng quốc tế của Việt Nam đi trên cáp quang biển: SMW-3, AAG, APG, AAE-1 (slide 14–21 nói từng tuyến; SMW-3 cập bờ Đà Nẵng, AAG cập bờ Vũng Tàu). Các tuyến này dùng DWDM; riêng AAG được nêu tổng dung lượng 29,5 Tbps.""", v=2,
  why=(r"""Context for the Vietnam part of our talk: Starlink gateways in Vietnam are in Ho Chi Minh City, Phu Tho and Da Nang [S53], and from a gateway the traffic continues over terrestrial networks to a point of presence [S05, tr. 2]. Our sources say nothing about cable outages, so do not claim "Starlink replaces submarine cables".""",
       r"""Bối cảnh cho phần Việt Nam của bài nhóm: trạm cổng Starlink ở TP. Hồ Chí Minh, Phú Thọ và Đà Nẵng [S53]; từ trạm cổng, lưu lượng đi tiếp qua mạng mặt đất tới điểm hiện diện [S05, tr. 2]. Nguồn của nhóm không nói gì về sự cố cáp biển, nên đừng nói "Starlink thay cáp biển".""")),

S(24, ("Structure of an optical transmission system", "Cấu trúc hệ thống truyền thông quang"),
  r"""Follow the chain from left to right: an electrical **signal** drives a **source** (laser or LED) through a **modulator** (E/O), the light travels in the **fibre**, an **optical amplifier** (OA) restores the power lost on the way, and a **photodetector** (O/E) turns light back into an electrical signal. Every optical link in the course, and the laser terminal on a satellite, has these same blocks; only the medium changes.""",
  r"""Đi theo chuỗi từ trái sang phải: **tín hiệu** điện điều khiển **nguồn sáng** (laser hoặc LED) qua **bộ điều chế** (E/O), ánh sáng đi trong **sợi quang**, **bộ khuếch đại quang** (OA) bù công suất mất trên đường, và **bộ thu quang** (O/E) đổi ánh sáng lại thành tín hiệu điện. Mọi liên kết quang trong môn học, kể cả đầu cuối laser trên vệ tinh, đều có các khối này; chỉ môi trường truyền là khác.""", v=3,
  why=(r"""This block diagram is the vocabulary for every later slide (amplifier, regenerator, OEO conversion). When asked about Starlink's lasers, describe them with these blocks and say that the medium is vacuum, not fibre.""",
       r"""Sơ đồ khối này là bộ từ vựng cho mọi slide sau (khuếch đại, tái sinh, chuyển đổi OEO). Khi được hỏi về laser của Starlink, hãy mô tả bằng các khối này và nói môi trường là chân không chứ không phải sợi quang.""")),

S(26, ("Optical fibre: total internal reflection", "Cáp sợi quang: phản xạ toàn phần"),
  r"""Light stays in the fibre because the **core** has a higher refractive index than the **cladding**: rays hitting the boundary at a shallow angle are totally reflected. Multimode fibre lets many ray angles (modes) through; single-mode fibre only one. A refractive index $n$ also means light is slower inside the glass: its speed is $c/n$.""",
  r"""Ánh sáng ở lại trong sợi vì **lõi** có chiết suất cao hơn **vỏ**: tia tới mặt phân cách với góc đủ nghiêng bị phản xạ toàn phần. Sợi đa mode cho nhiều góc tia (mode) đi qua; sợi đơn mode chỉ cho một. Chiết suất $n$ cũng có nghĩa ánh sáng chậm hơn trong thủy tinh: vận tốc là $c/n$.""", v=2,
  ex=[E(r"""Light in silica fibre travels at about $c/1.47$ (Handley: light in vacuum is about 47% faster than in fibre [S03, tr. 1]). Compare the one-way propagation time over 3000 km in fibre and in vacuum.""",
        r"""Ánh sáng trong sợi silica đi với vận tốc khoảng $c/1{,}47$ (Handley: ánh sáng trong chân không nhanh hơn trong sợi quang khoảng 47% [S03, tr. 1]). So sánh thời gian truyền một chiều trên 3000 km trong sợi quang và trong chân không.""",
        r"""fibre $\approx14.71$ ms, vacuum $\approx10.01$ ms, difference $\approx4.70$ ms""",
        r"""Fibre: $t=1.47\times3000/299792.458\ \text{km/s}=14.71$ ms. Vacuum: $3000/299792.458=10.01$ ms. Difference 4.70 ms. This is why a laser path between satellites can beat a fibre route over long distances, as long as the detour up to orbit and down is small compared with the distance.""",
        r"""Sợi quang: $t=1{,}47\times3000/299792{,}458\ \text{km/s}=14{,}71$ ms. Chân không: $3000/299792{,}458=10{,}01$ ms. Chênh 4,70 ms. Vì thế đường laser giữa vệ tinh có thể nhanh hơn tuyến cáp quang ở khoảng cách xa, miễn quãng đường vòng lên quỹ đạo và xuống nhỏ so với khoảng cách.""",
        chk=["close(1.47*3000/299792.458*1000, 14.7099, 1e-3)", "close(3000/299792.458*1000, 10.0069, 1e-3)", "close(0.47*3000/299792.458*1000, 4.7032, 1e-3)"])]),

S(29, ("Single-mode versus multimode", "Single-mode và multi-mode"),
  r"""Multimode (older): wide core, cheap source, but different modes arrive at different times (modal dispersion), so the signal must be regenerated about every 10 km and rates stay at tens to hundreds of Mbps. Single-mode (current): narrow core, expensive laser source, no modal dispersion, regeneration about every 40 km, rates of hundreds of Mbps to tens of Gbps.""",
  r"""Đa mode (cũ): lõi lớn, nguồn rẻ, nhưng các mode đến lệch thời gian nhau (tán sắc mode), nên phải tái sinh tín hiệu khoảng 10 km một lần và tốc độ chỉ hàng chục tới hàng trăm Mbps. Đơn mode (mới): lõi nhỏ, nguồn laser đắt, không tán sắc mode, tái sinh khoảng 40 km một lần, tốc độ vài trăm Mbps đến hàng chục Gbps.""", v=2,
  ex=[E(r"""Using the regeneration distances on slide 29, how many intermediate regenerators does a 400 km link need with multimode fibre and with single-mode fibre?""",
        r"""Dùng khoảng cách tái sinh ở slide 29, một tuyến 400 km cần bao nhiêu bộ tái sinh ở giữa nếu dùng sợi đa mode và sợi đơn mode?""",
        r"""multimode 39, single-mode 9""",
        r"""Regenerators sit at every 10 km (or 40 km) except at the two ends: $400/10-1=39$ and $400/40-1=9$. Fewer active boxes means fewer failure points and less power: one reason single-mode fibre won.""",
        r"""Bộ tái sinh đặt mỗi 10 km (hoặc 40 km), trừ hai đầu: $400/10-1=39$ và $400/40-1=9$. Ít thiết bị chủ động hơn thì ít điểm hỏng và ít tốn điện hơn: một lý do sợi đơn mode thắng.""",
        chk=["same(Rational(400, 10) - 1, 39)", "same(Rational(400, 40) - 1, 9)"])]),

S(30, ("Wavelengths used in fibre", "Bước sóng sử dụng trong cáp quang"),
  r"""Scattering and absorption make loss depend on wavelength. Silica has its lowest-loss windows around **1300 nm and 1550 nm**; that is why systems work there (WDM in the 1550 nm band). Exotic glasses such as ZBLAN could go lower but are expensive.""",
  r"""Tán xạ và hấp thụ làm suy hao phụ thuộc bước sóng. Silica có các cửa sổ suy hao thấp nhất quanh **1300 nm và 1550 nm**; vì vậy các hệ thống làm việc ở đó (WDM ở dải 1550 nm). Thủy tinh đặc biệt như ZBLAN có thể suy hao thấp hơn nhưng đắt.""", v=2,
  why=(r"""Slide 51 says free-space optics also commonly uses 1550 nm: the same components (lasers, amplifiers) serve both fibre and free space.""",
       r"""Slide 51 nói quang không gian tự do cũng thường dùng 1550 nm: cùng một loại linh kiện (laser, khuếch đại) dùng được cho cả sợi quang và không gian tự do.""")),

S(34, ("Structure of a laser source", "Cấu tạo nguồn laser"),
  r"""A laser has a **gain medium** (semiconductor, erbium-doped fibre, gas, liquid), **pumping energy** that excites it, an **optical cavity** of two mirrors that bounces light back and forth so it is amplified coherently, and an **output coupler** that lets part of it out into the fibre.""",
  r"""Laser gồm **môi trường khuếch đại** (bán dẫn, sợi pha tạp erbium, khí, lỏng), **năng lượng bơm** kích thích môi trường đó, **buồng cộng hưởng quang** gồm hai gương phản xạ ánh sáng qua lại để khuếch đại đồng pha, và **bộ ghép đầu ra** cho một phần ánh sáng thoát ra vào sợi quang.""", v=2),

S(35, ("Laser types", "Các loại nguồn laser"),
  r"""MLM (multiple-longitudinal-mode) lasers emit a wide spectrum, about 10 nm; SLM (single-longitudinal-mode) lasers emit a narrow one; **tunable** lasers can change their wavelength, which WDM systems need. The narrower the spectrum, the more channels fit in the band and the less dispersion hurts.""",
  r"""Laser MLM (nhiều mode dọc) phát phổ rộng, khoảng 10 nm; laser SLM (một mode dọc) phát phổ hẹp; laser **điều chỉnh được** đổi được bước sóng, thứ mà hệ thống WDM cần. Phổ càng hẹp thì càng xếp được nhiều kênh trong dải và tán sắc càng ít gây hại.""", v=2),

S(41, ("Encoding data onto light: OOK", "Mã hóa dữ liệu vào tín hiệu quang: OOK"),
  r"""The most common scheme is **on-off keying**: light on during the bit time means 1, light off means 0. It is done by switching the laser itself, or with an external modulator above about 2 Gbps. Two pulse shapes: **NRZ**, the pulse fills the whole bit time; **RZ**, the pulse fills only part of it.""",
  r"""Cách phổ biến nhất là **khóa bật tắt (OOK)**: có ánh sáng trong thời gian bit là 1, không có là 0. Thực hiện bằng cách bật tắt chính laser, hoặc bằng bộ điều chế ngoài khi tốc độ trên khoảng 2 Gbps. Hai dạng xung: **NRZ**, xung chiếm cả thời gian bit; **RZ**, xung chỉ chiếm một phần.""", v=3,
  why=(r"""A good contrast question: fibre links mostly use intensity (OOK) modulation, while Starlink's Ku-band radio downlink uses OFDM with 4QAM and 16QAM over 240 MHz channels, as reverse-engineered by UT Austin [S02, tr. 1, 8, 11].""",
       r"""Câu hỏi so sánh hay: liên kết sợi quang chủ yếu điều chế cường độ (OOK), còn đường xuống vô tuyến băng Ku của Starlink dùng OFDM với 4QAM và 16QAM trên các kênh 240 MHz, theo nhóm UT Austin suy ra [S02, tr. 1, 8, 11]."""),
  ex=[E(r"""An OOK link runs at 10 Gbps. What is the bit duration? With RZ pulses that fill half of the bit time, how long is each pulse?""",
        r"""Một liên kết OOK chạy ở 10 Gbps. Thời gian một bit là bao nhiêu? Với xung RZ chiếm nửa thời gian bit, mỗi xung dài bao lâu?""",
        r"""$T_b=100$ ps; RZ pulse $50$ ps""",
        r"""$T_b=1/R=1/(10\times10^9)=10^{-10}$ s $=100$ ps. Half of it: 50 ps. RZ needs shorter pulses, hence more bandwidth, but it is easier to recover the clock.""",
        r"""$T_b=1/R=1/(10\times10^9)=10^{-10}$ s $=100$ ps. Một nửa: 50 ps. RZ cần xung ngắn hơn, tức băng thông lớn hơn, nhưng dễ khôi phục đồng hồ hơn.""",
        chk=["same(Rational(1, 10*10**9), Rational(1, 10**10))", "same(Rational(1, 10**10)/2*10**12, 50)"])]),

S(42, ("On-off keying in pictures", "Mã On-Off Keying (OOK)"),
  r"""Top: OOK seen as optical intensity, NRZ and RZ versions of the bits 1 0 1 1 0. Bottom: the same thing seen as the optical field, which is equivalent to switching a modulator on and off (ASK).""",
  r"""Trên: OOK nhìn theo cường độ sáng, dạng NRZ và RZ của chuỗi bit 1 0 1 1 0. Dưới: cũng chính nó nhìn theo trường quang, tương đương với việc bật tắt bộ điều chế (ASK).""", v=1),

S(45, ("Multiplexing techniques", "Công nghệ dồn kênh"),
  r"""**TDM** interleaves bits of slow streams into one fast stream (10–40 Gbps, SONET/SDH); **OTDM** does it in the optical domain (250 Gbps, laboratory). **WDM** sends many wavelengths on one fibre: CWDM up to 16 widely spaced wavelengths; **DWDM** in the C band (1530–1565 nm), for example 80 wavelengths at 50 GHz spacing or 160 at 25 GHz; ultra-dense WDM goes to 12.5 GHz.""",
  r"""**TDM** xen bit của các luồng chậm vào một luồng nhanh (10–40 Gbps, SONET/SDH); **OTDM** làm điều đó trong miền quang (250 Gbps, phòng thí nghiệm). **WDM** truyền nhiều bước sóng trên một sợi: CWDM tới 16 bước sóng cách xa nhau; **DWDM** trong băng C (1530–1565 nm), ví dụ 80 bước sóng cách 50 GHz hoặc 160 bước sóng cách 25 GHz; WDM siêu dày tới 12,5 GHz.""", v=3,
  why=(r"""The same idea of dividing a band into channels appears in Starlink's radio link: the Ku downlink is split into 8 channels of 240 MHz [S02, tr. 1, 11].""",
       r"""Ý tưởng chia một dải thành các kênh cũng có ở đường vô tuyến của Starlink: đường xuống Ku chia thành 8 kênh 240 MHz [S02, tr. 1, 11]."""),
  ex=[E(r"""The C band spans 1530–1565 nm. (i) Find its width in frequency. (ii) How many 50 GHz channels fit, and how does that compare with the 80 wavelengths on slide 45? (iii) What is the capacity of 80 wavelengths at 10 Gbps each?""",
        r"""Băng C trải từ 1530 đến 1565 nm. (i) Tính độ rộng theo tần số. (ii) Vừa bao nhiêu kênh 50 GHz, so với 80 bước sóng ở slide 45 thế nào? (iii) 80 bước sóng, mỗi bước sóng 10 Gbps, cho dung lượng bao nhiêu?""",
        (r"""(i) $\approx4.38$ THz; (ii) 87 channels (the slide's 80 leaves guard space); (iii) 800 Gbps""", r"""(i) $\approx4{,}38$ THz; (ii) 87 kênh (80 của slide chừa khoảng bảo vệ); (iii) 800 Gbps"""),
        r"""(i) $f=c/\lambda$: $f_1=2.998\times10^8/1530\times10^{-9}=195.9$ THz, $f_2=2.998\times10^8/1565\times10^{-9}=191.6$ THz, width $\approx4.38$ THz.

(ii) $4382/50=87.6$, so 87 whole channels. Practical systems use about 80 and keep margins at the band edges.

(iii) $80\times10=800$ Gbps on one fibre; 160 wavelengths at 25 GHz give 1.6 Tbps.""",
        r"""(i) $f=c/\lambda$: $f_1=2{,}998\times10^8/1530\times10^{-9}=195{,}9$ THz, $f_2=2{,}998\times10^8/1565\times10^{-9}=191{,}6$ THz, độ rộng $\approx4{,}38$ THz.

(ii) $4382/50=87{,}6$, vậy 87 kênh trọn vẹn. Hệ thống thực dùng khoảng 80 và chừa khoảng trống ở mép băng.

(iii) $80\times10=800$ Gbps trên một sợi; 160 bước sóng cách 25 GHz cho 1,6 Tbps.""",
        chk=["rel(C_LIGHT/1530e-9 - C_LIGHT/1565e-9, 4.382e12, 1e-3)", "same(floor((C_LIGHT/1530e-9 - C_LIGHT/1565e-9)/50e9), 87)", "same(80*10, 800)"])]),

S(48, ("Optical amplifiers versus regenerators", "Khuếch đại quang và bộ tái sinh"),
  r"""Over long distances the signal must be boosted. A **regenerator** converts to electrical, cleans up and retransmits (OEO): it removes noise but works per wavelength and per bit rate. An **amplifier** boosts the light directly by pumping energy into a gain medium, like a laser without the cavity: one amplifier serves all WDM wavelengths at once, but it also amplifies noise and saturates.""",
  r"""Trên đường dài phải nâng tín hiệu. **Bộ tái sinh** đổi sang điện, làm sạch rồi phát lại (OEO): loại được nhiễu nhưng làm theo từng bước sóng, từng tốc độ bit. **Bộ khuếch đại** nâng trực tiếp ánh sáng bằng cách bơm năng lượng vào môi trường khuếch đại, giống laser nhưng không có buồng cộng hưởng: một bộ khuếch đại phục vụ mọi bước sóng WDM cùng lúc, nhưng cũng khuếch đại cả nhiễu và bị bão hòa.""", v=2),

S(51, ("Free-space optics", "Quang không gian tự do (FSO)"),
  r"""Free-space optics sends the light beam through air or space instead of a fibre. The two terminals must **see each other (line of sight)**. The usual wavelength is **1550 nm**, the same as in fibre systems.""",
  r"""Quang không gian tự do truyền chùm sáng qua không khí hay không gian thay cho sợi quang. Hai đầu cuối phải **nhìn thấy nhau (đường nhìn thẳng)**. Bước sóng thường dùng là **1550 nm**, giống hệ thống sợi quang.""", v=3,
  why=(r"""This is the bridge between Ms Linh's course and our topic: a laser link between two Starlink satellites is FSO in vacuum. SpaceX states each satellite has 3 lasers with up to 200 Gbit/s [S16]; Handley's simulation assumed 5 links per satellite [S03, tr. 1, 3]. Line of sight is easy in orbit, because there are no buildings or trees.""",
       r"""Đây là cầu nối giữa môn của cô và đề tài: liên kết laser giữa hai vệ tinh Starlink là FSO trong chân không. SpaceX nêu mỗi vệ tinh có 3 laser, tối đa 200 Gbit/s [S16]; mô phỏng của Handley giả định 5 liên kết mỗi vệ tinh [S03, tr. 1, 3]. Đường nhìn thẳng ở quỹ đạo dễ có, vì không có nhà cửa, cây cối.""")),

S(52, ("FSO at different distances", "FSO ở các khoảng cách khác nhau"),
  r"""Terrestrial FSO is commercial: about 2 km, 40 W including laser and thermal management, 1–2 Gbps, under 10 kg. FSO with **high-altitude platforms (HAPs)** at 20 km, where wind is weak, can cover an area tens of kilometres across; research projects by European groups, Google, Facebook and Thales. The picture also shows a LEO satellite network above the HAP layer.""",
  r"""FSO mặt đất đã thương mại: khoảng 2 km, 40 W tính cả laser và tản nhiệt, 1–2 Gbps, nặng dưới 10 kg. FSO với **thiết bị bay tầng cao (HAP)** ở 20 km, nơi ít gió, phủ được vùng đường kính hàng chục km; có dự án của các nhóm châu Âu, Google, Facebook, Thales. Hình còn vẽ mạng vệ tinh LEO phía trên lớp HAP.""", v=3,
  why=(r"""HAPs and LEO satellites are both non-terrestrial networks in 3GPP's sense [S35, tr. 10]. A good comparison: a HAP at 20 km has a tiny delay but a small footprint; a satellite at about 485 km covers far more ground but needs a whole constellation (module 14).""",
       r"""HAP và vệ tinh LEO đều là mạng phi mặt đất theo cách gọi của 3GPP [S35, tr. 10]. So sánh hay: HAP ở 20 km trễ rất nhỏ nhưng vùng phủ nhỏ; vệ tinh ở khoảng 485 km phủ rộng hơn nhiều nhưng cần cả một chòm sao (module 14).""")),

S(54, ("Terrestrial FSO at HUST", "FSO mặt đất tại HUST"),
  r"""A campus FSO link was trialled at HUST with a SonaBeam device: 1.25 Gbps, rated for 1000 m, deployed over 200 m. Ms Linh reports good quality, with almost no packet loss even in heavy rain.""",
  r"""Một liên kết FSO trong khuôn viên đã được thử tại HUST bằng thiết bị SonaBeam: 1,25 Gbps, cự ly tối đa 1000 m, triển khai 200 m. Cô ghi nhận chất lượng tốt, hầu như không rớt gói kể cả khi mưa to.""", v=2),

S(55, ("Advantages of FSO", "Ưu điểm của kết nối FSO"),
  r"""Fast deployment (no cable, only two terminals) and hard to eavesdrop: anything placed between the terminals cuts the line of sight and is noticed; a receiver placed behind the real one can be blocked by a wall.""",
  r"""Triển khai nhanh (không đi cáp, chỉ lắp hai trạm) và khó nghe trộm: vật gì đặt giữa hai trạm sẽ cắt đường nhìn thẳng và bị phát hiện; thiết bị nghe lén đặt sau máy thu chính có thể chặn bằng một bức tường.""", v=2),

S(56, ("What degrades an FSO link", "Yếu tố ảnh hưởng chất lượng kết nối FSO"),
  r"""Line of sight can be cut by trees and buildings; the atmosphere absorbs and scatters the beam; turbulence makes it flicker. Rain had little effect in Ms Linh's tests, but **fog and snow** are flagged by manufacturers, and **dense cloud can cut the link**.""",
  r"""Đường nhìn thẳng có thể bị cây, nhà cắt; khí quyển hấp thụ và tán xạ chùm sáng; nhiễu loạn không khí làm tín hiệu chập chờn. Mưa ít ảnh hưởng trong thí nghiệm của cô, nhưng **sương mù, tuyết** được nhà sản xuất cảnh báo, và **mây đặc có thể làm đứt liên kết**.""", v=3,
  why=(r"""Likely question: "Why does Starlink use lasers between satellites but radio to the ground?" Lasers between satellites cross no atmosphere [S03, tr. 1]; the ground link must cross clouds and fog, which this slide says can cut FSO. Inference by our group: that is a reason for Ku, Ka and E radio to the ground [S12, tr. 3, 4]; SpaceX does not state it.""",
       r"""Câu hỏi dễ gặp: "Vì sao Starlink dùng laser giữa vệ tinh nhưng dùng vô tuyến xuống mặt đất?" Laser giữa vệ tinh không đi qua khí quyển [S03, tr. 1]; đường xuống mặt đất phải xuyên mây, sương mù, thứ mà slide này nói có thể làm đứt FSO. Suy luận của nhóm: đó là một lý do dùng vô tuyến Ku, Ka, E xuống mặt đất [S12, tr. 3, 4]; SpaceX không nói thẳng điều này.""")),

S(57, ("FSO above the ground: HAPs", "FSO ngoài mặt đất: HAP"),
  r"""To avoid ground obstacles, FSO terminals can ride on HAPs: unmanned craft in the stratosphere at about 20 km, above clouds, fog and rain, with footprints of tens to hundreds of kilometres. The path is ground, one or more HAPs, ground. Uses: temporary networks after disasters, suburban and remote coverage, and a place in 6G network models.""",
  r"""Để tránh vật cản mặt đất, đầu cuối FSO có thể đặt trên HAP: thiết bị bay không người lái ở tầng bình lưu, khoảng 20 km, cao hơn mây, sương và mưa, vùng phủ hàng chục đến hàng trăm km. Đường truyền là mặt đất, một hoặc nhiều HAP, mặt đất. Ứng dụng: mạng tạm sau thảm họa, phủ vùng ngoại ô và vùng hẻo lánh, và là một phần trong mô hình mạng 6G.""", v=3,
  why=(r"""Project topic 6 (FSO on HAPs) sits right before Starlink in the topic list. Same mission (internet for remote areas), different altitude: compare footprint and delay in the two exercises.""",
       r"""Đề tài 6 (FSO trên HAP) đứng ngay trước Starlink trong danh sách đề. Cùng mục tiêu (Internet cho vùng xa), khác độ cao: so vùng phủ và trễ trong hai bài tập."""),
  ex=[E(r"""Use the coverage formula of module 14, $r=R\lambda$ with $\lambda=\arccos\big(R\cos e/(R+h)\big)-e$ and $R=6378.137$ km. Find the footprint radius at a minimum elevation of $30^\circ$ for a HAP at 20 km and for a Starlink satellite at 485 km.""",
        r"""Dùng công thức vùng phủ của module 14, $r=R\lambda$ với $\lambda=\arccos\big(R\cos e/(R+h)\big)-e$ và $R=6378{,}137$ km. Tính bán kính vùng phủ ở góc ngẩng tối thiểu $30^\circ$ cho HAP ở 20 km và cho vệ tinh Starlink ở 485 km.""",
        (r"""HAP $\approx34.4$ km; Starlink $\approx713$ km""", r"""HAP $\approx34{,}4$ km; Starlink $\approx713$ km"""),
        r"""HAP: $R\cos30^\circ/(R+20)=0.86332$, $\arccos=30.3088^\circ$, $\lambda=0.3088^\circ=0.005389$ rad, $r=6378.137\times0.005389\approx34.4$ km (for small $h$ this is close to the flat-Earth value $h/\tan e=34.6$ km).

Starlink: $R\cos30^\circ/(R+485)=0.80483$, $\arccos=36.4066^\circ$, $\lambda=6.4066^\circ=0.11182$ rad, $r\approx713$ km.

A satellite covers a radius about 21 times larger; the price is a longer path (next exercise) and a moving footprint.""",
        r"""HAP: $R\cos30^\circ/(R+20)=0{,}86332$, $\arccos=30{,}3088^\circ$, $\lambda=0{,}3088^\circ=0{,}005389$ rad, $r=6378{,}137\times0{,}005389\approx34{,}4$ km (với $h$ nhỏ, gần bằng giá trị coi mặt đất phẳng $h/\tan e=34{,}6$ km).

Starlink: $R\cos30^\circ/(R+485)=0{,}80483$, $\arccos=36{,}4066^\circ$, $\lambda=6{,}4066^\circ=0{,}11182$ rad, $r\approx713$ km.

Vệ tinh phủ bán kính lớn gấp khoảng 21 lần; cái giá là đường đi dài hơn (bài sau) và vùng phủ di chuyển.""",
        chk=["rel(6378.137*(acos(6378.137*cos(pi/6)/(6378.137+20)) - pi/6), 34.37, 1e-3)", "rel(6378.137*(acos(6378.137*cos(pi/6)/(6378.137+485)) - pi/6), 713.18, 1e-4)", "rel(20/tan(pi/6), 34.64, 1e-3)"]),
      E(r"""Lower bound of the round-trip time ground, platform, ground and back (four legs of length $h$, platform overhead): compare a HAP at 20 km with a Starlink satellite at 485 km.""",
        r"""Cận dưới của thời gian khứ hồi mặt đất, thiết bị bay, mặt đất rồi chiều về (bốn đoạn dài $h$, thiết bị bay ngay trên đầu): so sánh HAP ở 20 km với vệ tinh Starlink ở 485 km.""",
        r"""HAP $\approx0.267$ ms; Starlink $\approx6.47$ ms""",
        r"""$\text{RTT}_{\min}=4h/c$. HAP: $4\times20/299792.458=0.267$ ms. Starlink: $4\times485/299792.458=6.47$ ms (the same 6.47 ms as on our slide 6). Both are tiny next to geostationary orbit (about 477.5 ms).""",
        r"""$\text{RTT}_{\min}=4h/c$. HAP: $4\times20/299792{,}458=0{,}267$ ms. Starlink: $4\times485/299792{,}458=6{,}47$ ms (đúng con số 6,47 ms ở slide 6 của nhóm). Cả hai đều rất nhỏ so với quỹ đạo địa tĩnh (khoảng 477,5 ms).""",
        chk=["close(4*20/299792.458*1000, 0.26685, 1e-4)", "close(4*485/299792.458*1000, 6.4711, 1e-3)"])]),

# ======================================================= Chương 2
S(62, ("Circuit switching and packet switching", "Nhớ lại về chuyển mạch kênh, gói"),
  r"""**Circuit switching**: a fixed path from source to destination is reserved, bandwidth is guaranteed, the sum of connections on a link cannot exceed its capacity, and it is wasteful for bursty traffic. **Packet switching**: data is cut into packets switched by destination address and multiplexed on the same link, so the sum of connections can exceed the link capacity (statistical multiplexing).""",
  r"""**Chuyển mạch kênh**: dành sẵn một đường cố định từ nguồn đến đích, băng thông được bảo đảm, tổng băng thông các kết nối trên một link không vượt dung lượng link, kém hiệu quả với lưu lượng không ổn định. **Chuyển mạch gói**: dữ liệu chia thành gói, chuyển theo địa chỉ đích và dồn kênh trên cùng một link, nên tổng các kết nối có thể vượt dung lượng link (dồn kênh thống kê).""", v=3,
  why=(r"""Optical networks are mostly circuit-switched (lightpaths), while Starlink delivers an IP packet service: IPv4 through carrier-grade NAT at the gateway [S05, tr. 3]. Statistical multiplexing is also why 600,000 terminals in Vietnam can share about 21.8 Tbit/s (module 17).""",
       r"""Mạng quang chủ yếu chuyển mạch kênh (lightpath), còn Starlink cung cấp dịch vụ gói IP: IPv4 qua CGNAT ở trạm cổng [S05, tr. 3]. Dồn kênh thống kê cũng là lý do 600.000 thiết bị ở Việt Nam có thể chia nhau khoảng 21,8 Tbit/s (module 17).""")),

S(63, ("Switching technologies in optical networks", "Công nghệ chuyển mạch dữ liệu dùng trong mạng quang"),
  r"""Optical networks normally use circuit switching with routes fixed in advance: SONET/SDH is the first generation, WDM the second. Optical packet switching and optical burst switching are still at laboratory level.""",
  r"""Mạng quang thường dùng chuyển mạch kênh với đường đi xác định trước: SONET/SDH là thế hệ thứ nhất, WDM là thế hệ thứ hai. Chuyển mạch gói quang và chuyển mạch burst quang vẫn ở mức phòng thí nghiệm.""", v=2),

S(65, ("The SONET/SDH standard", "Chuẩn SONET/SDH"),
  r"""SONET (North America, Telcordia) and SDH (Europe, Japan, Vietnam; ETSI) are the first-generation optical standards: TDM over fibre, circuit switching, a clock synchronised across the network, one time slot per channel, fixed frame formats, and protection designed for particular topologies, with recovery after a failure in **under 60 ms**.""",
  r"""SONET (Bắc Mỹ, Telcordia) và SDH (châu Âu, Nhật, Việt Nam; ETSI) là chuẩn mạng quang thế hệ một: TDM trên sợi quang, chuyển mạch kênh, đồng hồ đồng bộ toàn mạng, mỗi kênh một khe thời gian, khuôn dạng frame cố định, và cơ chế dự phòng thiết kế cho từng topo, khôi phục sau lỗi **dưới 60 ms**.""", v=2),

S(67, ("SONET frames and rates", "Khung SONET và tốc độ"),
  r"""The basic frame STS-1 is 810 bytes, sent every 125 µs (8000 frames per second), so the STS-1 rate is $8000\times810\times8=51.84$ Mbps. Higher levels multiplex STS-1s: STS-3 = 155.52 Mbps, STS-48 = 2488.32 Mbps, STS-192 = 9953.28 Mbps (table 6.2). Slower streams travel in virtual tributaries (VT1.5 carries a 1.544 Mbps DS1).""",
  r"""Frame cơ bản STS-1 dài 810 byte, phát mỗi 125 µs (8000 frame mỗi giây), nên tốc độ STS-1 là $8000\times810\times8=51{,}84$ Mbps. Các mức cao hơn ghép nhiều STS-1: STS-3 = 155,52 Mbps, STS-48 = 2488,32 Mbps, STS-192 = 9953,28 Mbps (bảng 6.2). Luồng chậm hơn đi trong các nhánh ảo (VT1.5 chở luồng DS1 1,544 Mbps).""", v=3,
  why=(r"""The 125 µs frame comes from voice sampling (8000 samples per second), a good "first principles" question.""",
       r"""Frame 125 µs xuất phát từ tần số lấy mẫu thoại (8000 mẫu mỗi giây), một câu hỏi "từ nguyên lý gốc" hay."""),
  ex=[E(r"""Derive the STS-1 rate from the frame size and frame period, then the STS-48 (OC-48) rate.""",
        r"""Tính tốc độ STS-1 từ kích thước frame và chu kỳ frame, rồi suy ra tốc độ STS-48 (OC-48).""",
        r"""STS-1 $=51.84$ Mbps; STS-48 $=2488.32$ Mbps""",
        r"""$810\ \text{bytes}\times8\ \text{bit/byte}/125\ \mu\text{s}=6480/125\times10^{-6}=51.84\times10^6$ bit/s. STS-48 multiplexes 48 of them: $48\times51.84=2488.32$ Mbps, about 2.5 Gbps, matching table 6.2.""",
        r"""$810\ \text{byte}\times8\ \text{bit/byte}/125\ \mu\text{s}=6480/125\times10^{-6}=51{,}84\times10^6$ bit/s. STS-48 ghép 48 luồng như vậy: $48\times51{,}84=2488{,}32$ Mbps, khoảng 2,5 Gbps, khớp bảng 6.2.""",
        chk=["same(Rational(810*8)/Rational(125, 10**6), 51840000)", "same(48*Rational(5184, 100), Rational(248832, 100))"])]),

S(73, ("SONET ring: UPSR", "Mạng SONET hình vòng: UPSR"),
  r"""Unidirectional path-switched ring: traffic between two nodes is sent both ways around the ring at the same time, on two fibres in opposite directions; the receiver selects the better copy. When a fibre is cut it simply switches to the other copy: fast, but each connection uses capacity on the whole ring.""",
  r"""Vòng chuyển mạch đường một hướng: lưu lượng giữa hai nút được gửi đồng thời theo cả hai chiều vòng, trên hai sợi ngược chiều; nút nhận chọn bản tốt hơn. Khi đứt một sợi, nút nhận chỉ việc chuyển sang bản kia: nhanh, nhưng mỗi kết nối chiếm dung lượng trên cả vòng.""", v=2),

S(74, ("SONET ring: BLSR", "Mạng SONET hình vòng: BLSR"),
  r"""Bidirectional line-switched ring: traffic between two nodes takes the short half of the ring in both directions; on each fibre half the capacity carries working traffic and half is kept for protection. Several connections between nearby nodes can reuse capacity, so BLSR carries more traffic than UPSR when sources and destinations are close (slide 145).""",
  r"""Vòng chuyển mạch đường dây hai hướng: lưu lượng giữa hai nút đi nửa vòng ngắn theo cả hai chiều; trên mỗi sợi một nửa băng thông chở lưu lượng chính, một nửa để dự phòng. Nhiều kết nối giữa các nút gần nhau dùng lại được dung lượng, nên BLSR tải được nhiều hơn UPSR khi nguồn và đích gần nhau (slide 145).""", v=2),

S(77, ("Second-generation optical networks", "Mạng cáp quang thế hệ 2"),
  r"""In the second generation, routing, switching and intelligent network functions happen **in the optical domain**. A signal usually stays on one wavelength from end to end, which is the wavelength continuity condition; such an end-to-end connection on one wavelength is a **lightpath**. These are wavelength-routed (all-optical, WDM) networks.""",
  r"""Ở thế hệ hai, định tuyến, chuyển mạch và các chức năng mạng thông minh làm **trong miền tín hiệu quang**. Tín hiệu thường ở một bước sóng từ đầu đến cuối, đó là điều kiện liên tục bước sóng; kết nối đầu cuối trên một bước sóng như vậy gọi là **lightpath**. Đây là mạng định tuyến theo bước sóng (toàn quang, WDM).""", v=2),

S(78, ("WDM networks", "Mạng WDM"),
  r"""A wavelength-routed network: the wavelength is the smallest unit of bandwidth; switching is by wavelength, all-optical (O/O/O); many wavelengths share each link. The **wavelength continuity constraint** forces a lightpath to keep the same wavelength on every link; **wavelength conversion** at some nodes relaxes it.""",
  r"""Mạng định tuyến theo bước sóng: bước sóng là đơn vị băng thông nhỏ nhất; chuyển mạch theo bước sóng, thuần quang (O/O/O); nhiều bước sóng dùng chung mỗi link. **Ràng buộc liên tục bước sóng** buộc một lightpath giữ cùng bước sóng trên mọi link; **chuyển đổi bước sóng** ở một số nút nới lỏng ràng buộc này.""", v=3,
  why=(r"""Wavelength continuity is the reason RWA (slides 122–125) is hard: a free wavelength on each link is not enough, it must be the **same** free wavelength on the whole path.""",
       r"""Liên tục bước sóng là lý do RWA (slide 122–125) khó: mỗi link còn một bước sóng rảnh là chưa đủ, phải là **cùng một** bước sóng rảnh trên cả đường.""")),

S(84, ("OADM", "OADM (Optical/Wavelength Add and Drop)"),
  r"""An optical add-drop multiplexer separates the wavelengths (DEMUX), uses a 2×2 switch per wavelength to drop it locally or add a new signal on it, then multiplexes the wavelengths back (MUX). Wavelengths not dropped pass through optically, with no OEO conversion.""",
  r"""Bộ ghép kênh xen rẽ quang tách các bước sóng (DEMUX), dùng một chuyển mạch 2×2 cho mỗi bước sóng để rẽ nó xuống tại chỗ hoặc thêm tín hiệu mới lên, rồi ghép các bước sóng lại (MUX). Bước sóng không rẽ thì đi thẳng trong miền quang, không chuyển đổi OEO.""", v=2),

S(87, ("Optical cross-connect", "OXC (Optical Cross-connect)"),
  r"""An OXC switches each wavelength on each input to any output separately; it is configurable, active, and usually built from space switches (MEMS mirrors or interferometers). OXCs are what make a mesh of lightpaths reconfigurable.""",
  r"""OXC chuyển riêng từng bước sóng ở từng đầu vào sang đầu ra bất kỳ; cấu hình được, là thiết bị chủ động, thường dựng từ chuyển mạch không gian (gương MEMS hoặc giao thoa kế). OXC là thứ làm cho một lưới lightpath cấu hình lại được.""", v=2),

S(99, ("Wavelength converters", "Thiết bị chuyển đổi bước sóng"),
  r"""A converter moves data from one input wavelength to another output wavelength, removing the continuity constraint and using wavelengths better. Optoelectronic converters (convert to electrical and retransmit; 1R, 2R or 3R regeneration) are the ones used today; all-optical converters (optical gating, interferometric, wave mixing) are not yet mature.""",
  r"""Bộ chuyển đổi đưa dữ liệu từ một bước sóng đầu vào sang bước sóng đầu ra khác, gỡ bỏ ràng buộc liên tục và tận dụng bước sóng tốt hơn. Loại quang điện (đổi sang điện rồi phát lại; tái sinh 1R, 2R hoặc 3R) là loại dùng hiện nay; loại thuần quang (cổng quang, giao thoa, trộn sóng) chưa phát triển.""", v=2),

# ======================================================= Chương 3
S(112, ("Designing a WDM network", "Thiết kế mạng WDM"),
  r"""A WDM network carries traffic for client networks such as IP. It works by circuit switching: each flow is a lightpath fixed before transmission, with no conversion to electrical along the way. Design problems: physical design (cable routes, node sites; not in this course), logical design, the **lightpath topology design (LTD)**, and **routing and wavelength assignment (RWA)** for the chosen lightpaths.""",
  r"""Mạng WDM vận chuyển dữ liệu cho các mạng khác như IP. Nó hoạt động theo chuyển mạch kênh: mỗi luồng là một lightpath xác định trước khi truyền, không đổi sang điện dọc đường. Các bài toán thiết kế: thiết kế vật lý (đường cáp, vị trí nút; không xét trong môn), thiết kế logic là **thiết kế topo lightpath (LTD)**, và **định tuyến, gán bước sóng (RWA)** cho các lightpath đã chọn.""", v=2),

S(115, ("Lightpath topology design", "Thiết kế topo lightpath"),
  r"""Given the access nodes (IP routers that feed the WDM network), the fibre topology and the traffic matrix between routers, find the lightpaths to set up. A lightpath is a one-wavelength connection between two points; it may cross several links through OADMs while staying optical.""",
  r"""Cho trước các nút truy nhập (router IP đưa dữ liệu vào mạng WDM), topo cáp quang và ma trận lưu lượng giữa các router, tìm các lightpath cần thiết lập. Lightpath là kết nối bằng một bước sóng giữa hai điểm; có thể đi qua nhiều link nhờ OADM mà vẫn ở dạng quang.""", v=3,
  why=(r"""The same structure appears in a laser mesh between satellites, as an analogy (our inference): each satellite has only 3 lasers [S16], like a router with few ports, so deciding which neighbours to link is a degree-limited topology design; and the topology changes within seconds, so routes must be recomputed [S03, tr. 3].""",
       r"""Cùng cấu trúc xuất hiện ở lưới laser giữa vệ tinh, như một phép so sánh (suy luận của nhóm): mỗi vệ tinh chỉ có 3 laser [S16], giống router có ít cổng, nên chọn nối với vệ tinh nào là bài toán thiết kế topo có giới hạn bậc; và tô pô đổi trong vài giây nên phải tính lại đường [S03, tr. 3].""")),

S(117, ("Lightpath topology design: the A–B–C example", "Thiết kế topo lightpath: ví dụ A–B–C"),
  r"""Three nodes A–B–C in a line, each attached to a router; each router port is 10 Gbps = one wavelength; demands A–B, B–C and A–C are 50 Gbps each. Case (b): everything from A is dropped at B, and traffic to C is re-routed by router B. Case (c): traffic A–C is not dropped at B but continues optically.""",
  r"""Ba nút A–B–C nối thẳng hàng, mỗi nút gắn một router; mỗi cổng router là 10 Gbps = một bước sóng; nhu cầu A–B, B–C và A–C mỗi cặp 50 Gbps. Trường hợp (b): mọi luồng từ A đều xuống router B, lưu lượng đi C do router B định tuyến tiếp. Trường hợp (c): luồng A–C không xuống B mà đi thẳng trong miền quang.""", v=3),

S(118, ("Lightpath topology design: counting ports", "Thiết kế topo lightpath: đếm cổng router"),
  r"""Case (b): 10 wavelengths router A to B and 10 router B to C; A and C need 10 ports, B needs 20; five OEO conversions bring A–C traffic into router B. Case (c): 5 wavelengths A–B, 5 B–C and 5 going straight A–C; an OADM at B drops only B's traffic; every router needs 10 ports and there is no OEO conversion. The trade-off is the price of an OADM against router ports.""",
  r"""Trường hợp (b): 10 bước sóng router A tới B và 10 từ B tới C; A và C cần 10 cổng, B cần 20; năm chuyển đổi OEO đưa luồng A–C vào router B. Trường hợp (c): 5 bước sóng A–B, 5 B–C và 5 đi thẳng A–C; OADM ở B chỉ rẽ lưu lượng của B; router nào cũng 10 cổng, không có chuyển đổi OEO. Đổi lại là giá OADM so với giá cổng router.""", v=3,
  ex=[E(r"""For the A–B–C example (ports of 10 Gbps, 50 Gbps for each of A–B, B–C, A–C), count the total number of router ports in case (b) and in case (c), and the number of wavelengths on link A–B in each case.""",
        r"""Với ví dụ A–B–C (cổng 10 Gbps, mỗi cặp A–B, B–C, A–C 50 Gbps), đếm tổng số cổng router ở trường hợp (b) và (c), và số bước sóng trên link A–B ở mỗi trường hợp.""",
        r"""(b) 40 ports, 10 wavelengths on A–B; (c) 30 ports, 10 wavelengths on A–B""",
        r"""(b) Link A–B carries A–B and A–C traffic, $50+50=100$ Gbps $=10$ wavelengths, all terminated at router B. Ports: A 10, B $10+10=20$, C 10, total 40.

(c) Link A–B still carries 10 wavelengths (5 for A–B, 5 passing through to C), but only 5 are dropped at B. Ports: A $5+5=10$, B $5+5=10$, C $5+5=10$, total 30. The 5 A–C wavelengths bypass router B, saving 10 ports and 5 OEO conversions.""",
        r"""(b) Link A–B chở lưu lượng A–B và A–C, $50+50=100$ Gbps $=10$ bước sóng, tất cả kết thúc ở router B. Cổng: A 10, B $10+10=20$, C 10, tổng 40.

(c) Link A–B vẫn chở 10 bước sóng (5 cho A–B, 5 đi thẳng tới C), nhưng chỉ 5 bước sóng rẽ xuống B. Cổng: A $5+5=10$, B $5+5=10$, C $5+5=10$, tổng 30. Năm bước sóng A–C đi vòng qua router B, tiết kiệm 10 cổng và 5 chuyển đổi OEO.""",
        chk=["same(Rational(50+50, 10), 10)", "same(10 + 20 + 10, 40)", "same(3*(5+5), 30)"])]),

S(122, ("Routing and wavelength assignment", "RWA (Routing and Wavelength Assignment)"),
  r"""For each lightpath, choose a path on the physical topology (routing) and a wavelength (assignment). Usual goal: use the fewest wavelengths. Constraints: two lightpaths cannot use the same wavelength on the same link, and without converters a lightpath keeps one wavelength on all its links. Whether to place converters, and how many, is a design choice; they are usually limited.""",
  r"""Với mỗi lightpath, chọn đường đi trên topo vật lý (định tuyến) và một bước sóng (gán bước sóng). Mục tiêu thường gặp: dùng ít bước sóng nhất. Ràng buộc: hai lightpath không được dùng cùng một bước sóng trên một link, và nếu không có bộ chuyển đổi thì một lightpath giữ một bước sóng trên mọi link. Có đặt bộ chuyển đổi hay không, bao nhiêu, là lựa chọn thiết kế; thường bị hạn chế.""", v=3),

S(123, ("Solving RWA in two steps", "Giải RWA theo hai bước"),
  r"""Solving routing and assignment together is NP-complete, so they are usually split. Routing: fixed path, alternate path, adaptive, multicommodity flow, randomised. Wavelength assignment: graph colouring, First Fit, Random Fit, Least Used, Most Used, Min Product, Least Loaded, Max Sum. **First Fit** numbers the wavelengths and always takes the lowest-numbered one that is free on the whole path.""",
  r"""Giải đồng thời định tuyến và gán bước sóng là bài toán NP-đầy đủ, nên thường tách làm hai. Định tuyến: đường cố định, đường thay thế, thích nghi, luồng đa hàng hóa, ngẫu nhiên. Gán bước sóng: tô màu đồ thị, First Fit, Random Fit, Least Used, Most Used, Min Product, Least Loaded, Max Sum. **First Fit** đánh số các bước sóng và luôn lấy bước sóng có số nhỏ nhất còn rảnh trên cả đường.""", v=3,
  ex=[E(r"""A line network A–B–C–D needs lightpaths A–C, B–D, A–D and C–D (one wavelength each, no converters). What is the load of each link, and how many wavelengths are needed?""",
        r"""Mạng thẳng hàng A–B–C–D cần các lightpath A–C, B–D, A–D và C–D (mỗi lightpath một bước sóng, không có bộ chuyển đổi). Tải của từng link là bao nhiêu, và cần bao nhiêu bước sóng?""",
        r"""loads A–B 2, B–C 3, C–D 3; 3 wavelengths""",
        r"""A–B is used by A–C and A–D: load 2. B–C by A–C, B–D, A–D: load 3. C–D by B–D, A–D, C–D: load 3. At least $\max=3$ wavelengths are needed. On a line (an interval graph), First Fit in order of starting node reaches this bound: A–C gets $\lambda_1$, A–D $\lambda_2$, B–D $\lambda_3$, C–D reuses $\lambda_1$ (free on C–D). On a mesh with cycles the bound is not always reachable, which is why RWA is hard.""",
        r"""A–B được dùng bởi A–C và A–D: tải 2. B–C bởi A–C, B–D, A–D: tải 3. C–D bởi B–D, A–D, C–D: tải 3. Cần ít nhất $\max=3$ bước sóng. Trên đường thẳng (đồ thị khoảng), First Fit theo thứ tự nút đầu đạt đúng cận này: A–C lấy $\lambda_1$, A–D $\lambda_2$, B–D $\lambda_3$, C–D dùng lại $\lambda_1$ (rảnh trên C–D). Trên mạng lưới có chu trình thì không phải lúc nào cũng đạt cận, đó là lý do RWA khó.""",
        chk=["same(Max(2, 3, 3), 3)"])]),

S(124, ("Exercise: the network and the demands", "Bài tập: topo và yêu cầu"),
  r"""Ms Linh's exercise on a US backbone (WA, CA1, CA2, UT, CO, TX, ...): demands WA–CO 10 Gbps, WA–CA1 20, WA–CA2 30, WA–TX 40, CA1–GA 10; each link has W = 4 wavelengths of 10 Gbps. Method: LTD to decide the lightpaths, fixed shortest-path routing, First Fit assignment.""",
  r"""Bài tập của cô trên mạng trục Mỹ (WA, CA1, CA2, UT, CO, TX, ...): nhu cầu WA–CO 10 Gbps, WA–CA1 20, WA–CA2 30, WA–TX 40, CA1–GA 10; mỗi link có W = 4 bước sóng, mỗi bước sóng 10 Gbps. Cách làm: LTD để quyết định lightpath, định tuyến cố định theo đường ngắn nhất, gán bước sóng First Fit.""", v=3),

S(125, ("Exercise: the solution", "Bài tập (tiếp): lời giải"),
  r"""Lightpaths: WA–CO 1, WA–CA1 2, WA–CA2 3, WA–TX 4, CA1–GA 1. Routes: WA–CA1–UT–CO, WA–CA1, WA–CA2, WA–CA2–TX, CA1–CA2–TX–GA. First Fit: WA–CO gets 1; WA–CA1 gets 2, 3; WA–CA2 gets 1, 2, 3; WA–TX finds only wavelength 4 free on WA–CA2, so **one lightpath is set up and three are blocked**; CA1–GA gets 1. Note how the order of processing decides who gets blocked.""",
  r"""Lightpath: WA–CO 1, WA–CA1 2, WA–CA2 3, WA–TX 4, CA1–GA 1. Đường đi: WA–CA1–UT–CO, WA–CA1, WA–CA2, WA–CA2–TX, CA1–CA2–TX–GA. First Fit: WA–CO lấy 1; WA–CA1 lấy 2, 3; WA–CA2 lấy 1, 2, 3; WA–TX chỉ còn bước sóng 4 rảnh trên WA–CA2, nên **thiết lập được một lightpath, ba lightpath bị chặn**; CA1–GA lấy 1. Để ý thứ tự xử lý quyết định ai bị chặn.""", v=3,
  ex=[E(r"""In Ms Linh's solution (slide 125), what fraction of the requested lightpaths, and of the requested traffic, is blocked?""",
        r"""Trong lời giải của cô (slide 125), bao nhiêu phần số lightpath yêu cầu, và bao nhiêu phần lưu lượng yêu cầu, bị chặn?""",
        r"""$3/11\approx27.3\%$ of lightpaths; $30/110\approx27.3\%$ of traffic""",
        r"""Requested lightpaths: $1+2+3+4+1=11$, i.e. $110$ Gbps. Blocked: 3 WA–TX lightpaths $=30$ Gbps. Fraction $3/11\approx0.273$. Fixed routing forces all WA–TX lightpaths through the saturated link WA–CA2; alternate-path routing (for example via CA1) could serve some of them.""",
        r"""Số lightpath yêu cầu: $1+2+3+4+1=11$, tức $110$ Gbps. Bị chặn: 3 lightpath WA–TX $=30$ Gbps. Tỉ lệ $3/11\approx0{,}273$. Định tuyến cố định buộc mọi lightpath WA–TX đi qua link WA–CA2 đã đầy; định tuyến đường thay thế (ví dụ qua CA1) có thể phục vụ thêm một số.""",
        chk=["same(1+2+3+4+1, 11)", "close(Rational(3, 11), 0.2727, 1e-4)", "same(Rational(30, 110), Rational(3, 11))"])]),

S(126, ("Dynamic routing in optical networks", "Định tuyến động cho mạng cáp quang"),
  r"""A loaded network receives a new request from $s$ to $d$ with bandwidth $w$; route it without changing existing connections. Possible criteria: use the fewest resources, or keep the most room for future requests. Dynamic routing cannot allocate resources as well globally as static routing, which sees all demands at once.""",
  r"""Mạng đang có tải nhận thêm một yêu cầu từ $s$ tới $d$ với băng thông $w$; định tuyến cho nó mà không thay đổi các kết nối đang có. Tiêu chí có thể là tiết kiệm tài nguyên nhất, hoặc chừa nhiều khả năng nhất cho các yêu cầu sau. Định tuyến động không phân bổ tài nguyên toàn cục tối ưu bằng định tuyến tĩnh, vốn thấy mọi nhu cầu cùng lúc.""", v=2,
  why=(r"""Starlink's routing problem is dynamic in a stronger sense: not only the requests but the topology itself changes as satellites move [S03, tr. 3]; measurements suggest a reassignment rhythm of about 15 seconds [S04, tr. 7].""",
       r"""Bài toán định tuyến của Starlink "động" theo nghĩa mạnh hơn: không chỉ yêu cầu mà chính tô pô cũng đổi khi vệ tinh di chuyển [S03, tr. 3]; các phép đo gợi ý nhịp gán lại khoảng 15 giây [S04, tr. 7].""")),

# ======================================================= Chương 4
S(129, ("Failures and their causes", "Khái niệm cơ bản về sự cố"),
  r"""Network outages come from cable cuts (natural disasters such as earthquakes and tsunamis; human causes such as construction and theft) and from equipment failures (powered equipment fails more easily but is easier to replace). What matters: the downtime (mean time to repair), the failure frequency (mean time between failures) and **survivability**, the ability to keep the service when failures happen. The map shows the cables around East Asia.""",
  r"""Gián đoạn mạng do đứt cáp (thiên tai như động đất, sóng thần; con người như xây dựng, trộm) và hỏng thiết bị (thiết bị dùng điện dễ hỏng hơn nhưng dễ thay hơn). Điều cần quan tâm: thời gian gián đoạn (thời gian sửa trung bình), tần suất sự cố (thời gian trung bình giữa hai lần hỏng) và **khả năng sống sót**, tức duy trì dịch vụ khi có lỗi. Bản đồ vẽ các tuyến cáp quanh Đông Á.""", v=2),

S(131, ("Availability", "Tính sẵn sàng"),
  r"""Availability is the fraction of time the network works: $A=\dfrac{\text{Reliability}}{\text{Reliability}+\text{Recovery}}$, that is mean time between failures over (that plus mean time to repair). The table counts "nines": 99% (2 nines) about 5000 min/yr down, 99.9% (3 nines) about 500, 99.99% (4 nines) about 50, 99.999% (5 nines) about 5, 99.9999% about 0.5 minutes per year. The minutes are rounded: exactly, 99.9% is 525.6 min/yr.""",
  r"""Tính sẵn sàng là tỉ lệ thời gian mạng hoạt động: $A=\dfrac{\text{Reliability}}{\text{Reliability}+\text{Recovery}}$, tức thời gian trung bình giữa hai lần hỏng chia cho (thời gian đó cộng thời gian sửa trung bình). Bảng đếm "số chữ số 9": 99% (2 số 9) gián đoạn khoảng 5000 phút/năm, 99,9% (3 số 9) khoảng 500, 99,99% (4 số 9) khoảng 50, 99,999% (5 số 9) khoảng 5, 99,9999% khoảng 0,5 phút mỗi năm. Số phút đã làm tròn: chính xác thì 99,9% là 525,6 phút/năm.""", v=3,
  why=(r"""Our slide 35 (module 17) uses exactly this measure for Starlink in Vietnam: with a 6 dB rain margin our model gives about 3 nines at all four sites; with only the sky above 65° visible, about 1 nine [S73, tr. 7; S21].""",
       r"""Slide 35 của nhóm (module 17) dùng đúng thước đo này cho Starlink ở Việt Nam: dự trữ mưa 6 dB thì mô hình của nhóm cho khoảng 3 chữ số 9 ở cả bốn điểm; chỉ thấy trời từ 65° trở lên thì còn khoảng 1 chữ số 9 [S73, tr. 7; S21]."""),
  ex=[E(r"""(i) How many minutes per year is a 99.99% link down, exactly (365-day year)? Compare with the table. (ii) A link fails on average every 2000 hours and takes 2 hours to repair. What is its availability, and how many nines is that?""",
        r"""(i) Một liên kết 99,99% gián đoạn chính xác bao nhiêu phút mỗi năm (năm 365 ngày)? So với bảng. (ii) Một liên kết trung bình 2000 giờ hỏng một lần và mất 2 giờ để sửa. Tính sẵn sàng là bao nhiêu, tương ứng mấy chữ số 9?""",
        r"""(i) $52.56$ min/yr (table: 50); (ii) $A\approx99.90\%$, about 3 nines""",
        r"""(i) $(1-0.9999)\times365\times24\times60=0.0001\times525600=52.56$ min; the table rounds to 50.

(ii) $A=2000/(2000+2)=0.999001$, i.e. 99.90%. Number of nines $=-\log_{10}(1-A)=-\log_{10}(2/2002)\approx3.00$.""",
        r"""(i) $(1-0{,}9999)\times365\times24\times60=0{,}0001\times525600=52{,}56$ phút; bảng làm tròn thành 50.

(ii) $A=2000/(2000+2)=0{,}999001$, tức 99,90%. Số chữ số 9 $=-\log_{10}(1-A)=-\log_{10}(2/2002)\approx3{,}00$.""",
        chk=["close(Rational(1, 10000)*525600, 52.56)", "close(Rational(2000, 2002), 0.999001, 1e-6)", "close(-log(Rational(2, 2002), 10), 3.0004, 1e-3)"])]),

S(133, ("Improving availability: restoration and protection", "Giải pháp tăng cường tính sẵn sàng"),
  r"""Availability is always below 100%; five nines means under about 5 minutes of outage a year. Two ways to survive failures. **Restoration**: add bandwidth or equipment only after the failure, which saves resources but is slow (outages possibly of days). **Protection**: reserve backup resources in advance and switch traffic onto them when a failure happens, which is fast (tens to hundreds of milliseconds).""",
  r"""Tính sẵn sàng luôn dưới 100%; năm số 9 nghĩa là gián đoạn dưới khoảng 5 phút mỗi năm. Có hai cách chống lỗi. **Khôi phục**: chỉ bổ sung băng thông, thiết bị khi sự cố đã xảy ra, tiết kiệm tài nguyên nhưng chậm (gián đoạn có thể nhiều ngày). **Dự phòng**: chuẩn bị sẵn tài nguyên thay thế và chuyển luồng sang đó khi có sự cố, nhanh (hàng chục đến hàng trăm ms).""", v=3,
  why=(r"""Analogy for Starlink (our inference): over Vietnam at least 8 satellites are in view at 35° at every moment of our 4-hour sample [S21], and there are 4 gateways [S52], so losing one satellite is covered by another, like shared protection; heavy obstruction, not satellite failure, is what breaks the link in our model.""",
       r"""So sánh với Starlink (suy luận của nhóm): trên Việt Nam, ở mọi thời điểm của mẫu 4 giờ luôn thấy ít nhất 8 vệ tinh ở góc 35° [S21], và có 4 trạm cổng [S52], nên mất một vệ tinh thì có vệ tinh khác thay, giống dự phòng chia sẻ; trong mô hình của nhóm, thứ làm đứt liên kết là che khuất nặng chứ không phải hỏng vệ tinh."""),
  ex=[E(r"""Two independent paths each have availability 99.9%. What is the availability (i) with 1+1 protection, when the service survives as long as one path works, and (ii) when the service needs both paths in series?""",
        r"""Hai đường độc lập, mỗi đường có tính sẵn sàng 99,9%. Tính sẵn sàng là bao nhiêu (i) với dự phòng 1+1, dịch vụ còn khi một trong hai đường còn, và (ii) khi dịch vụ cần cả hai đường nối tiếp?""",
        r"""(i) $99.9999\%$ (6 nines); (ii) $99.8001\%$""",
        r"""(i) Down only if both are down: $1-(0.001)^2=1-10^{-6}=0.999999$, six nines, from three nines per path.

(ii) Up only if both are up: $0.999^2=0.998001$, worse than either path.

The independence assumption is the weak point: two paths in the same cable duct fail together, which is exactly the constraint on slide 147.""",
        r"""(i) Chỉ gián đoạn khi cả hai cùng hỏng: $1-(0{,}001)^2=1-10^{-6}=0{,}999999$, sáu số 9, từ ba số 9 mỗi đường.

(ii) Chỉ hoạt động khi cả hai cùng tốt: $0{,}999^2=0{,}998001$, kém hơn từng đường.

Giả định độc lập là điểm yếu: hai đường chung một ống cáp sẽ hỏng cùng nhau, đúng là ràng buộc ở slide 147.""",
        chk=["same(1 - Rational(1, 1000)**2, Rational(999999, 1000000))", "same(Rational(999, 1000)**2, Rational(998001, 1000000))"])]),

S(139, ("Dedicated versus shared protection", "Dự phòng dành riêng và chia sẻ"),
  r"""**Dedicated** protection: a backup resource protects only one working path. **Shared** protection: one backup resource can serve in several backup paths, protecting several working paths, provided they do not fail together. Shared protection saves capacity but recovers more slowly, because the backup path is assembled only when the failure occurs.""",
  r"""Dự phòng **dành riêng**: một tài nguyên dự phòng chỉ bảo vệ một đường chính. Dự phòng **chia sẻ**: một tài nguyên dự phòng có thể nằm trong nhiều đường dự phòng, bảo vệ nhiều đường chính, với điều kiện chúng không hỏng cùng lúc. Dự phòng chia sẻ tiết kiệm dung lượng nhưng khôi phục chậm hơn, vì đường dự phòng chỉ được lập khi sự cố xảy ra.""", v=3),

S(140, ("Dedicated versus shared: bandwidth on a common link", "Dành riêng và chia sẻ: băng thông trên link chung"),
  r"""The figure: two working paths with demands $d_1$ and $d_2$ whose backup paths both cross link v3–v4. With dedicated protection the common link must reserve $d_1+d_2$; with shared protection, if one failure cannot hit both working paths, it reserves only $\max(d_1,d_2)$.""",
  r"""Hình vẽ: hai đường chính với nhu cầu $d_1$ và $d_2$, đường dự phòng của cả hai cùng đi qua link v3–v4. Với dự phòng dành riêng, link chung phải giữ $d_1+d_2$; với dự phòng chia sẻ, nếu một lỗi không thể đánh vào cả hai đường chính, chỉ cần giữ $\max(d_1,d_2)$.""", v=2,
  ex=[E(r"""Working paths of 10 Gbps and 20 Gbps have backup paths sharing link v3–v4, and the two working paths are disjoint. How much capacity must v3–v4 reserve with dedicated and with shared protection?""",
        r"""Hai đường chính 10 Gbps và 20 Gbps có đường dự phòng cùng đi qua link v3–v4, và hai đường chính không chung phần tử nào. Link v3–v4 phải giữ bao nhiêu dung lượng với dự phòng dành riêng và với dự phòng chia sẻ?""",
        r"""dedicated 30 Gbps; shared 20 Gbps""",
        r"""Dedicated: each backup has its own capacity, $10+20=30$ Gbps. Shared: a single failure activates at most one backup, so $\max(10,20)=20$ Gbps suffices, saving one third.""",
        r"""Dành riêng: mỗi đường dự phòng có dung lượng riêng, $10+20=30$ Gbps. Chia sẻ: một lỗi đơn chỉ kích hoạt nhiều nhất một đường dự phòng, nên $\max(10,20)=20$ Gbps là đủ, tiết kiệm một phần ba.""",
        chk=["same(10 + 20, 30)", "same(Max(10, 20), 20)"])]),

S(146, ("p-cycles", "P-cycle"),
  r"""Mesh networks have no rings, but rings recover fast. A p-cycle is a ring pre-configured inside the mesh: it protects the links on the cycle (one backup route each) and also the "straddling" links whose two ends lie on the cycle (two backup routes each), combining ring speed with mesh efficiency.""",
  r"""Mạng lưới không có topo vòng, nhưng vòng thì khôi phục nhanh. P-cycle là một vòng cấu hình sẵn bên trong mạng lưới: nó bảo vệ các link nằm trên vòng (mỗi link một đường dự phòng) và cả các link "cắt ngang" có hai đầu nằm trên vòng (mỗi link hai đường dự phòng), kết hợp tốc độ của vòng với hiệu quả của mạng lưới.""", v=2),

S(147, ("Routing with protection", "Bài toán định tuyến có dự phòng"),
  r"""Find a working path and a backup path for each connection. Constraints: one single failure must not hit both (no shared cable, no shared equipment), recovery must be fast enough, and the backup path must not be so long that it hurts the delay. Criterion: least total resources. Like ordinary routing, it has static and dynamic versions.""",
  r"""Tìm đường chính và đường dự phòng cho mỗi kết nối. Ràng buộc: một lỗi đơn không được ảnh hưởng đồng thời cả hai (không chung cáp, không chung thiết bị), tốc độ khôi phục chấp nhận được, và đường dự phòng không quá dài làm ảnh hưởng độ trễ. Tiêu chí: tiết kiệm tài nguyên tổng cộng. Giống định tuyến thường, có dạng tĩnh và dạng động.""", v=3,
  why=(r"""The "backup path not too long" constraint has a Starlink echo: a detour over laser links can add delay [S22, tr. 2], so rerouting around a problem is not free.""",
       r"""Ràng buộc "đường dự phòng không quá dài" có tiếng vọng ở Starlink: đường vòng qua liên kết laser có thể làm tăng độ trễ [S22, tr. 2], nên đi vòng tránh sự cố không phải miễn phí.""")),

# ======================================================= Chương 5
S(155, ("Optical access: FTTx", "Mạng truy nhập quang: FTTx"),
  r"""In the access network fibre carries data through the distribution network to an ONU, and the wish is to bring fibre as close to the subscriber as possible. FTTCab: fibre ends at a cabinet, the last kilometre is copper. FTTC/FTTB: an ONU serves 8–64 subscribers, copper for under 100 m. FTTH: the ONU is in the home.""",
  r"""Ở mạng truy nhập, cáp quang chở dữ liệu qua mạng phân phối tới ONU, và mong muốn là đưa cáp quang càng gần thuê bao càng tốt. FTTCab: cáp quang kết thúc ở tủ cáp, km cuối là cáp đồng. FTTC/FTTB: một ONU phục vụ 8 đến 64 thuê bao, cáp đồng dưới 100 m. FTTH: ONU ở ngay trong nhà.""", v=2,
  why=(r"""Starlink is an access technology for places fibre has not reached. Where fibre exists, fixed broadband wins on speed: Ookla's fixed-network tiles in Vietnam show a median of 247.6 Mbit/s [S62], while independent Starlink measurements elsewhere are 178 Mbit/s in Belgium [S10, tr. 5].""",
       r"""Starlink là một công nghệ truy nhập cho nơi cáp quang chưa tới. Nơi đã có cáp quang thì mạng cố định nhanh hơn: ô cố định của Ookla ở Việt Nam có trung vị 247,6 Mbit/s [S62], trong khi phép đo độc lập Starlink ở nơi khác là 178 Mbit/s ở Bỉ [S10, tr. 5].""")),

S(157, ("AON versus PON", "Công nghệ AON và PON"),
  r"""The remote node splits data towards the destinations. **AON** (active): the remote node is powered, analyses and routes each packet by destination; cable runs up to 100 km. **PON** (passive): the remote node is an unpowered splitter that repeats the signal on every output; upstream signals are multiplexed by TDM (TDM-PON) or WDM (WDM-PON); cable runs are limited to 20 km.""",
  r"""Nút từ xa chia dữ liệu về các đích. **AON** (chủ động): nút từ xa tiêu thụ điện, phân tích và định tuyến riêng từng gói theo địa chỉ đích; cáp chạy được đến 100 km. **PON** (thụ động): nút từ xa là bộ chia không dùng điện, lặp tín hiệu trên mọi cổng ra; chiều lên dồn kênh bằng TDM (TDM-PON) hoặc WDM (WDM-PON); cáp giới hạn 20 km.""", v=2,
  ex=[E(r"""An ideal passive splitter divides the power equally among its outputs. What is its loss for a 1:32 split and for a 1:64 split?""",
        r"""Bộ chia thụ động lý tưởng chia đều công suất cho các đầu ra. Suy hao của nó với tỉ lệ chia 1:32 và 1:64 là bao nhiêu?""",
        r"""1:32 $\approx15.05$ dB; 1:64 $\approx18.06$ dB""",
        r"""Each output gets $1/N$ of the power: loss $=10\log_{10}N$. $N=32$: $15.05$ dB; $N=64$: $18.06$ dB. Each doubling of the split costs about 3 dB, one reason PON reach is limited (about 20 km on slide 157); real splitters add excess loss on top.""",
        r"""Mỗi đầu ra nhận $1/N$ công suất: suy hao $=10\log_{10}N$. $N=32$: $15{,}05$ dB; $N=64$: $18{,}06$ dB. Mỗi lần tăng gấp đôi số nhánh tốn thêm khoảng 3 dB, một lý do tầm với của PON bị giới hạn (khoảng 20 km ở slide 157); bộ chia thật còn suy hao phụ.""",
        chk=["close(10*log(32, 10), 15.0515, 1e-3)", "close(10*log(64, 10), 18.0618, 1e-3)"])]),

S(162, ("Types of PON", "Phân loại PON"),
  r"""Two families. Time-division PON: EPON and GPON broadcast downstream and share upstream by TDM. Wavelength-division PON: WDM-PON broadcasts downstream and gives each user a wavelength upstream; WRPON uses wavelengths in both directions.""",
  r"""Hai nhóm. PON chia theo thời gian: EPON và GPON phát quảng bá chiều xuống, chia chiều lên bằng TDM. PON chia theo bước sóng: WDM-PON phát quảng bá chiều xuống, mỗi người dùng một bước sóng chiều lên; WRPON dùng bước sóng ở cả hai chiều.""", v=1),
]

# ---- quét đủ deck: gộp 116 slide còn lại (kể cả 13 slide cô ẩn) và 10 câu ôn tập ----
from .L04_them import EXTRA, QUIZ
SLIDES = sorted(SLIDES + EXTRA, key=lambda s: s["n"])
HIDDEN = {61, 75, 76, 104, 105, 106, 107, 134, 151, 158, 159, 160, 161}   # cô ẩn khi trình chiếu
