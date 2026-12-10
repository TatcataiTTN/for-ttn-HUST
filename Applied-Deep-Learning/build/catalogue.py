# -*- coding: utf-8 -*-
"""Danh mục 11 bài: số slide của deck gốc, tên PDF trên site, chương lecture note tương ứng."""
LECTURES = [
    # id, số slide, PDF slide trên site, tiêu đề tiếng Việt, tiêu đề gốc, lecture note
    ("L01", 84, "L01_Intro_to_Deep_Learning.pdf", "Giới thiệu về học sâu", "Introduction to Deep Learning", ["HocSau_Chuong01_Gioi_thieu_ve_hoc_sau.pdf"]),
    ("L02", 57, "L02_ConvNet.pdf", "Mạng nơ-ron tích chập", "Convolutional Neural Networks", ["HocSau_Chuong02_Mang_no_ron_nhan_tao.pdf", "HocSau_Chuong03_Mang_tich_chap.pdf"]),
    ("L03", 45, "L03_Training_neural_networks.pdf", "Huấn luyện mạng nơ-ron (phần 1)", "Training Neural Networks (part 1)", ["HocSau_Chuong04_Huan_luyen_mang_no_ron.pdf"]),
    ("L04", 68, "L04_Training_neural_networks_part_2.pdf", "Huấn luyện mạng nơ-ron (phần 2)", "Training Neural Networks (part 2)", ["HocSau_Chuong04_Huan_luyen_mang_no_ron.pdf"]),
    ("L05", 64, "L05_Hardware_and_software_for_DL.pdf", "Phần cứng và phần mềm cho học sâu", "Hardware and Software for Deep Learning", ["HocSau_Chuong05_Phan_cung_va_phan_mem_cho_hoc_sau.pdf"]),
    ("L06", 61, "L06_Object_detection_en.pdf", "Phát hiện đối tượng", "Object Detection", ["HocSau_Chuong06_Ung_dung_hoc_sau_trong_thi_giac_may.pdf"]),
    ("L07", 59, "L07_RNN_en.pdf", "Mạng hồi quy", "Recurrent Neural Networks", ["HocSau_Chuong07_Mang_hoi_quy.pdf"]),
    ("L08", 58, "L08_NMT_en.pdf", "Dịch máy nơ-ron và cơ chế chú ý", "Neural Machine Translation", ["HocSau_Chuong08_Ung_dung_hoc_sau_trong_xu_ly_ngon_ngu_tu_nhien.pdf"]),
    ("L09", 48, "L09_Semantic_segmentation_en.pdf", "Phân đoạn ngữ nghĩa", "Semantic Segmentation", ["HocSau_Chuong06_Ung_dung_hoc_sau_trong_thi_giac_may.pdf"]),
    ("L10", 51, "L10_NLP_word_embeddings_en.pdf", "Xử lý ngôn ngữ tự nhiên và word embedding", "NLP and Word Embeddings", ["HocSau_Chuong08_Ung_dung_hoc_sau_trong_xu_ly_ngon_ngu_tu_nhien.pdf"]),
    ("L11", 63, "L11_Generative_models_en_v2.pdf", "Các mô hình sinh", "Generative Models", ["HocSau_Chuong09_Cac_mo_hinh_sinh.pdf", "HocSau_Chuong10_Cac_xu_huong_moi_trong_hoc_sau.pdf"]),
]
PAGES = {l[0]: l[1] for l in LECTURES}
PAGES["P01"] = 44          # slide bảo vệ đồ án nhóm (project/)
