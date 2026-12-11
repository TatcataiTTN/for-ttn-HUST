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

`vi/giang-slide/`: 50 slide quan trọng của bài 4 "Mạng thông tin quang" của cô Trương Diệu Linh (deck 166 slide, cô ẩn 13 khi trình chiếu), giữ đúng số slide gốc. Mỗi thẻ: ảnh slide, lời giảng tiếng Anh và tiếng Việt (nút EN / EN+VI / VI), mức ★★★/★★/★, "Giá trị" nối với đề tài Starlink (trích nguồn [Sxx]), 15 bài tập có lời giải ẩn, đáp số kiểm bằng sympy (build dừng nếu sai); bấm ảnh để trình chiếu toàn màn hình (← →, Home/End, Esc, F, vuốt). Bản in A4 ngang "slide trái, lời giảng phải": `data/lecture-scripts/L04-Mang-thong-tin-quang.pdf`. Làm theo chuẩn lecture walkthrough của skill build-complete-self-study-system.

Slide thuộc về cô Linh (cô đăng công khai ở trang môn học); site chỉ đăng 50 trên 166 slide, kèm liên kết về trang của cô.

```bash
python3 render_L04.py            # pptx -> PDF (LibreOffice) -> ảnh theo số slide gốc -> WebP (cần bản pptx trong 02_Tai-lieu-mon-hoc/...)
python3 lecture_pages.py         # kiểm (thứ tự, ảnh, slide ẩn, $, chk sympy) rồi dựng trang
python3 lectures_test.py         # Selenium: ảnh, ngôn ngữ, lời giải, trình chiếu, điện thoại 390 px, PDF
python3 script_pdf.py            # bản in PDF (cần server 8761; nén bằng ghostscript)
```
Nội dung: `build/lectures/L04_mang_quang.py`.

Không lưu PDF có bản quyền trong repo. Danh mục nguồn, liên kết thật và liên kết mở đúng trang ở trang *Tài liệu tham khảo*; số trang là số trang của tệp PDF.
