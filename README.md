# for-ttn-HUST

Static, browser-only study material (no backend). Hosted on GitHub Pages.

## Applied-Deep-Learning — IT4653 Học sâu và ứng dụng

Live: **https://tatcataittn.github.io/for-ttn-HUST/Applied-Deep-Learning/**

Self-study site for IT4653 (HUST): every slide of the 11 original lecture decks with a Vietnamese teaching script and a value level (★★★ core / ★★ important / ★ context), a few multiple-choice questions per lecture (practice with explanations, or a timed mock exam), and a step-by-step explanation of the group project (AE → VAE → DCGAN on MNIST) with a walkthrough of its 44 defence slides.

```bash
cd Applied-Deep-Learning && python3 build/render.py        # slide images (needs the course PDFs next to the repo)
python3 build/check_lecture.py L03                          # check one lecture script
python3 build/build_site.py                                 # build every page; stops if a computed answer is wrong
```

## Integrate-Process-Big-Data-VTT — IT5427 self-study system

Live: **https://tatcataittn.github.io/for-ttn-HUST/Integrate-Process-Big-Data-VTT/**

Self-study site for "IT5427 — Tích hợp và xử lý dữ liệu lớn" (HUST, giảng viên Vũ Tuyết Trinh).
5 modules (1 optional foundations module + 4 lecture modules matching the course's own slide decks:
Data Integration overview, Schema Alignment GAV/LAV/GLAV, Mediation Query & Big Data challenges,
Record Linkage & Entity Resolution), each with an interactive slide-deck, written exercises with
worked solutions, Q&A flashcards, and a self-grading multiple-choice quiz. A references page lists
the course's 4 official textbooks plus 19 verified academic papers backing the slide content.

```bash
cd Integrate-Process-Big-Data-VTT/build && python3 gen_site.py   # regenerate vi/
cd Integrate-Process-Big-Data-VTT && python3 -m http.server 8743   # serve locally
```

## Communication-tech-for-IoT — 200-question practice bank

Live: **https://tatcataittn.github.io/for-ttn-HUST/Communication-tech-for-IoT/**

An interactive, self-grading multiple-choice quiz (200 questions across 7 topics, from
foundational concepts to physical-layer optics, receiver design, weather statistics,
coverage geometry, network scheduling, and advanced extensions) for the course
"Các công nghệ truyền thông cho IoT" (HUST, 20251196M). Content is adapted from the
verified physics/algorithms of a satellite free-space-optical link project (see
`build/gen_questions.py` for full provenance), generalised for the IoT communications
course without referencing specific source-code file/folder names.

- Pick an answer, get instant correct/incorrect grading plus a one-line **theory
  framework** explaining what the formula/algorithm actually means.
- Progress is saved in the browser (`localStorage`) — no server, no account.
- **Review wrong answers** and **framework search/reference** pages for spaced review.

### Regenerating the question bank (never hand-type answers)

Questions are authored with the correct option listed first, then shuffled
deterministically (seed = question id) and re-lettered A-D, so there is no separate
hand-typed answer key:

```bash
python3 Communication-tech-for-IoT/build/gen_questions.py   # -> data/questions.json
```

### Testing

```bash
cd Communication-tech-for-IoT && python3 -m http.server 8933   # serve locally
```

## Next-Gen-Network — Starlink từ câu hỏi gốc

Live: **https://tatcataittn.github.io/for-ttn-HUST/Next-Gen-Network/**

Hệ thống tự học cho học phần "Mạng thế hệ sau" (HUST, cô Trương Thị Diệu Linh), Đề tài 7: giải pháp kỹ thuật của hệ thống Starlink.
13 module đi từ câu hỏi "làm sao đưa Internet tới nơi không có cáp?" tới đủ năm ý của đề (vệ tinh và thông số, liên kết giữa vệ tinh,
vệ tinh với mặt đất, thiết bị mặt đất, chất lượng và hạn chế). Mỗi module có slide theo mẫu HUST, ví dụ có lời giải từng bước,
công cụ tương tác, quiz và nguồn; kèm ngân hàng 104 câu, từ điển thuật ngữ, tài liệu tham khảo, 6 notebook kiểm chứng và 7 sơ đồ draw.io.
Tài liệu do công cụ AI soạn để học, không phải bài nộp; xem `Next-Gen-Network/README.md`.

```bash
cd Next-Gen-Network/build && python3 gen_site.py            # sinh lại vi/
cd Next-Gen-Network && python3 -m http.server 8761          # xem cục bộ
```
