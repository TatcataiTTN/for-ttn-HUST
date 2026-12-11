# Next-Gen-Network: Starlink từ câu hỏi gốc

Hệ thống tự học tĩnh (không backend, chạy hoàn toàn trong trình duyệt) cho **Đề tài 7: giải pháp kỹ thuật của hệ thống Starlink**, học phần Mạng thế hệ sau (HUST, cô Trương Thị Diệu Linh).

Trang chạy thật: **https://tatcataittn.github.io/for-ttn-HUST/Next-Gen-Network/**

Đi từ một câu hỏi: *làm sao đưa Internet tới nơi không có cáp?* Mỗi câu trả lời làm nảy ra câu hỏi tiếp theo; đi hết chuỗi là gặp đủ năm ý của đề.

| Ý của đề | Module |
|---|---|
| 1. Vệ tinh, thông số triển khai, mô hình | 02, 03, 04, 08, 09 |
| 2. Giao tiếp giữa vệ tinh | 07 |
| 3. Vệ tinh với mặt đất, vấn đề khi vệ tinh chuyển động | 04, 05, 06, 15 (giao thức) |
| 4. Thiết bị thu phát mặt đất | 10 |
| 5. Hạn chế, vấn đề tồn tại, chất lượng | 11, 17 (vùng phủ, độ sẵn sàng, ngân sách đường truyền) |
| Bổ sung của nhóm: Starlink tại Việt Nam | 16 |
| Nền, mở rộng | 01, 12, 14 (lịch sử, so sánh chòm sao), 13 (ôn tập, học cuối) |

Trang chủ có thêm bảng **học theo bộ slide bản nộp 43 trang**: mỗi slide được giảng kỹ ở module nào.

Mỗi module gồm: slide HUST 1280x720, giải thích nôm na, công thức, ví dụ có lời giải từng bước, công cụ tương tác (8 công cụ), bài giảng theo câu hỏi gốc, quiz và nguồn. Cộng thêm: ngân hàng câu hỏi, từ điển thuật ngữ, tài liệu tham khảo, 6 notebook kiểm chứng, 7 sơ đồ draw.io.

## Tài liệu do công cụ AI soạn

Đây là tài liệu để học, **không phải bài nộp**. Máy đã kiểm: số và số trang trích dẫn khớp sổ cái nguồn; công thức viết hai lần (Python, JavaScript) khớp nhau; quiz cân bằng vị trí và độ dài đáp án; slide quét bằng Chrome. Máy **không** kiểm được lập luận. Mỗi số ghi rõ là *công bố*, *đo* hay *tự tính*. Hãy tự mở đúng trang nguồn trước khi dùng làm căn cứ.

## Dựng lại

```bash
cd Next-Gen-Network/build
python3 gen_drawio.py        # 7 sơ đồ draw.io -> assets/diagrams (cần lệnh drawio)
python3 gen_charts.py        # 7 đồ thị từ công thức
python3 gen_site.py          # sinh toàn bộ vi/ và data/*.json
python3 gen_notebooks.py     # sinh và chạy 6 notebook
python3 test_crosscheck.py   # so Python với JavaScript (697 phép)
python3 verify_claims.py     # kiểm câu trích mới có đúng trang PDF không (cần thư mục nguồn)
python3 audit_bank.py        # lệch vị trí, lệch độ dài đáp án
python3 audit_numbers.py     # mọi số trên trang phải do code tính hoặc có trong tài liệu nguồn đã kiểm
python3 test_site.py         # Selenium: trang, widget, quiz, liên kết
cd .. && python3 -m http.server 8761   # xem tại http://127.0.0.1:8761/vi/index.html
```

Nội dung: `build/content_a.py` (module 01 đến 04), `content_b.py` (05 đến 08), `content_c.py` (09 đến 13), `content_d.py` (14 đến 17, phần bộ slide bản nộp có mà 13 module đầu chưa dạy); bài giảng theo câu hỏi lấy từ `build/study_md/`. Công thức vật lý: `build/phys.py` và `_shared/physics.js`.

## Nguồn

## Giảng slide cô Linh (lecture walkthrough)

`vi/giang-slide/`: mọi bài trên trang môn học của cô Trương Diệu Linh, mỗi bài đủ mọi slide, đúng số và thứ tự của deck gốc:

| Bài | Nội dung | Slide | Bài tập kiểm bằng máy | Câu ôn tập | Câu đào sâu |
|---|---|---|---|---|---|
| L01 | Cơ bản về mạng | 12 | 1 | 8 | 7 |
| L02 | IP và các giao thức chọn đường (OSPF, RIP) | 98 | 15 | 14 | 8 |
| L02b | BGP | 53 | 4 | 13 | 7 |
| L03 | Tầng giao vận, kiểm soát tắc nghẽn TCP | 64 | 8 | 14 | 8 |
| L04 | Mạng thông tin quang (cô ẩn 13 slide khi trình chiếu, có nhãn) | 166 | 22 | 17 | 18 |
| L05 | Mạng SDN | 49 | 3 | 13 | 8 |

Mỗi thẻ: ảnh slide, lời giảng tiếng Anh và tiếng Việt (nút EN / EN+VI / VI), mức ★★★/★★/★ có đếm và nút lọc (Mọi slide / Từ ★★ / Chỉ ★★★), "Giá trị" nối với đề tài Starlink (trích nguồn [Sxx]), bài tập có lời giải ẩn, đáp số kiểm bằng sympy (build dừng nếu sai); bấm ảnh để trình chiếu toàn màn hình (← →, Home/End, Esc, F, vuốt; chỉ chạy qua slide đang lọc). Cuối mỗi bài: câu ôn tập trắc nghiệm (gồm câu liên hệ đề tài) và **câu hỏi đào sâu** nối ý trong slide của cô với từng bộ phận của Starlink (vệ tinh, trạm cổng, thiết bị người dùng, mạng mặt đất và PoP, điều khiển toàn hệ thống). `vi/giang-slide/dao-sau.html` gom mọi câu đào sâu, lọc theo bộ phận và theo bài. Bản in A4 ngang "slide trái, lời giảng phải": `data/lecture-scripts/*.pdf`.

Câu đào sâu (`build/lectures/dao_sau.py`): mỗi câu khai các mã dòng sổ cái làm chứng cứ; khi dựng, mọi mã phải có trong sổ cái của nhóm (`starlink-technical-study/sources/so-cai`, ngoài repo), mọi [Sxx, tr. n] trong đáp án phải khớp nguồn và trang của một dòng đã khai, phép tính kiểm bằng sympy; chỗ là suy luận của nhóm thì ghi rõ. Câu trắc nghiệm được kiểm thiên lệch độ dài (đáp án đúng dài nhất ở 24% số câu, ngang mức ngẫu nhiên 25%).

Slide thuộc về cô Linh (cô đăng công khai ở trang môn học); site đăng ảnh slide kèm ghi công và liên kết về trang của cô.

```bash
python3 render_L04.py            # L04: pptx -> PDF (LibreOffice, bỏ ẩn slide trong bản sao; vá ảnh EMF+) -> ảnh theo số slide gốc -> WebP
python3 render_pdf_lectures.py   # L01, L02, L02b, L03, L05: PDF của cô -> ảnh WebP theo trang
python3 lecture_pages.py         # kiểm (thứ tự, ảnh, slide ẩn, $, chk sympy, câu đào sâu đối chiếu sổ cái) rồi dựng trang
python3 lectures_test.py         # Selenium: mọi bài (số thẻ, mức, câu ôn, câu đào sâu, ảnh, PDF), trang đào sâu (lọc), lightbox, ngôn ngữ, điện thoại 390 px
python3 script_pdf.py            # bản in PDF mọi bài (cần server 8761; nén bằng ghostscript)
```
Nội dung: `build/lectures/L01_co_ban.py`, `L02_ip_dinh_tuyen.py`, `L02b_bgp.py`, `L03_tcp.py`, `L04_mang_quang.py` + `L04_them.py`, `L05_sdn.py`, `dao_sau.py`.

Không lưu PDF có bản quyền trong repo. Danh mục nguồn, liên kết thật và liên kết mở đúng trang ở trang *Tài liệu tham khảo*; số trang là số trang của tệp PDF.
