# Báo cáo cuối kỳ IT4931 – Nhóm 1: Hệ sinh thái Hadoop

Môn: Lưu trữ và xử lý dữ liệu lớn (giảng viên Tạ Duy Hoàng).
Thành viên: Trương Tuấn Nghĩa 20251196M, Nguyễn Vũ Việt Hoàng 20252091M, Nguyễn Thế Hoàng 20251228M.

Nội dung: Chương 2 giáo trình (Hadoop và các thành phần, 10 câu ôn tập) và phần liên hệ ba bài báo của thầy
(arXiv 2403.19867 v1/v4, 2604.20394v2) có mã chạy thật trên dữ liệu thật.

## Cấu trúc thư mục

```
latex/
├── main.tex              Tệp chính của báo cáo (mẫu vn/main.tex: extreport 12pt, mục lục, danh sách hình/bảng)
├── main.pdf              Bản biên dịch (49 trang, tối đa 50)
├── build.sh              Chạy demo + thí nghiệm rồi biên dịch XeLaTeX
├── sections/             Từng chương của báo cáo
│   ├── 01 … 08           Phần I: Chương 2 giáo trình (Hadoop, HDFS, MapReduce/YARN, Hive/Pig, HBase/Sqoop, Kafka/Oozie/ZooKeeper, lộ trình)
│   ├── 11_cau_hoi_on_tap Phần I: 10 câu hỏi ôn tập
│   ├── 09, 10, 10b, 12   Phần II: liên hệ ba bài báo, demo, thí nghiệm mở rộng, kết luận
│   ├── 97_tai_lieu_tham_khao 22 tài liệu, có DOI hoặc URL
│   └── 96_phu_luc_tai_lap    Phụ lục A: kho mã, phiên bản, máy chạy, nguồn và giấy phép dữ liệu
├── demo/                 Mã nguồn Python
│   ├── hadoop_sim.py     Mô phỏng HDFS, MapReduce, YARN, Sqoop, HBase, Kafka, ZooKeeper, Oozie
│   ├── split_algos.py    Thuật toán chọn ngưỡng bằng Python thuần (đối chiếu với vét cạn)
│   ├── fast_algos.py     Bản numpy: chính xác, hai lượt, chỉ mẫu, histogram, Count-Min, MPC
│   ├── datasets.py       Nạp sáu luồng dữ liệu thật và văn bản 20newsgroups
│   ├── run_all.py        Demo gốc, sinh bảng trong generated/
│   ├── experiments.py    Thí nghiệm, kiểm ba mục tiêu M1 đến M3 (kể cả vét cạn độc lập), sinh hình đúng khổ in trong figures/demo/ và bảng trong generated/
│   ├── data/             Dữ liệu nhỏ đi kèm; dữ liệu lớn tự tải về lần đầu
│   └── results/          Nhật ký và tóm tắt kết quả (json, txt)
├── notebooks/
│   └── hadoop_demo.ipynb Notebook chi tiết (Phần A Hadoop, Phần B chọn ngưỡng), 29 ô mã, 20 hình, kết quả đã lưu sẵn
├── figures/              Hình dùng trong báo cáo (demo/ do mã sinh, tikz/ hình vẽ lại bằng TikZ, papers/ cắt từ bài báo)
├── generated/            Bảng LaTeX do mã sinh (không sửa tay)
├── requirements.txt
└── README.md
```

## Chạy lại

```sh
pip install -r requirements.txt
jupyter notebook notebooks/hadoop_demo.ipynb     # xem và chạy từng bước
bash build.sh                                    # sinh lại hình, bảng rồi biên dịch main.pdf
```

Biên dịch cần XeLaTeX với `-shell-escape` và `pygmentize` trong PATH (gói minted).
Lần đầu chạy thí nghiệm cần mạng để tải KDD99, Covertype, Electricity, Airlines, California Housing, 20newsgroups.
Sau khi đẩy lên GitHub: thay macro 
epourl trong main.tex bằng URL kho mã.

Kho mã công khai: https://github.com/TatcataiTTN/for-ttn-HUST/tree/master/Stor-Process-Big-Data-TDH/bao-cao-latex

Thư mục `hadoop_real/` chứa mã và log của lần chạy WordCount thật trên Hadoop 3.3.6 (Docker); dữ liệu đầu vào `input/` không đưa lên kho, sinh lại bằng `export_input.py`.
