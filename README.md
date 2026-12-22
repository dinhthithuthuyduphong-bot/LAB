# Mô hình Ngôn ngữ Lớn (Large Language Models)

Repository này lưu trữ toàn bộ tài liệu bài giảng, bài tập trên lớp và các bài thực hành (LAB) của môn học **Mô hình Ngôn ngữ Lớn**.

## 📂 Cấu trúc thư mục (Nhánh `main`)

Nhánh `main` chứa các tài liệu lý thuyết và bài tập thực hành trên lớp:

* **`slides/`**: Bao gồm các slide bài giảng môn Mô hình Ngôn ngữ Lớn.
* **`Exrcises/`**: Bao gồm các bài tập làm trên lớp (từ **Buổi 1 đến Buổi 5** có kèm lời giải chi tiết).

## 🌿 Danh sách bài tập thực hành (Các nhánh LAB)

Các bài tập LAB được tổ chức tách biệt trên từng nhánh (branch) riêng ngoài nhánh `main`:

| STT | Tên nhánh (Branch) | Nội dung chính |
| ----- | ----- | ----- |
| **LAB 1** | `Lab1-Language-Models-with-RNN` | Xây dựng mô hình ngôn ngữ với RNN |
| **LAB 2** | `Lab2-Seq2seq` | Mô hình Sequence-to-Sequence (Seq2Seq) |
| **LAB 3** | `Lab3-Transformer` | Kiến trúc Transformer |
| **LAB 4** | `Lab-4-BERT` | Mô hình BERT |
| **LAB 5** | `LAB5-GPT` | Mô hình GPT |
| **LAB 6** | `LAB6-BARTpho` | Mô hình BARTpho (tiếng Việt) |
| **LAB 7** | `Lab7-MF` | Thực hành LAB 7 (MF) |

## 💻 Hướng dẫn sử dụng

1. **Đọc và hiểu các slide** bài giảng trong thư mục `slides/`.
2. **Làm bài tập** trong thư mục `Exrcises/`.
3. **Làm bài tập LAB ở các nhánh** tương ứng (dùng lệnh `git checkout <ten-nhanh>` để chuyển nhánh).

## 📘 Trang ôn tập (thư mục `study-guide/`)

* **`study-guide/index.html`**: (A) bài giảng lý thuyết 10 chủ đề được dùng trong bài tập và LAB, đi từ trực giác đến công thức kèm ví dụ số nhỏ; (B) hướng dẫn giải chi tiết bài tập trên lớp Buổi 1–5 và bài 6–8 (cách nghĩ, từng bước, cách làm bằng Excel, bảng kết quả, lỗi hay gặp); (C) giảng giải 7 LAB (luồng chạy, code chính, lý thuyết áp dụng, câu hỏi đọc hiểu). Có bộ tính tương tác dùng đúng số liệu của đề.
* **`study-guide/checklist.html`**: checklist học tập chia 10 cụm chủ đề theo thứ tự tiên quyết (Nền tảng toán → LM → RNN → Seq2seq/attention → Transformer → BERT → GPT → BART → LoRA → Đánh giá/RAG). Mỗi cụm gồm lý thuyết → bài tập trên lớp → LAB → tự kiểm tra, có link tới đúng mục; tiến độ lưu trong trình duyệt.
* **`study-guide/tongon.html`**: tổng ôn ngắn gọn: từ khoá và công thức của 12 bài lý thuyết, quy ước và đáp số bài tập trên lớp, từ khoá đọc code 7 LAB, các bẫy hay gặp; có ô lọc nhanh và in ra PDF được.
* **`study-guide/phongthi.html`** và **`study-guide/phongthi.pdf`** (30 trang A4, ~460 KB): tài liệu in mang vào phòng thi. Trang 1 có bảng **"Gặp dạng câu nào → mở đâu"** (dạng câu tự luận → mục cần mở, kèm số trang PDF). (A) lý thuyết tra nhanh 12 chủ đề; (B) hiểu bài 7 LAB: tóm tắt, luồng chạy, code có chú thích, lời giải TODO, câu hỏi "tại sao" kèm đáp mẫu; (C) lời giải Bài 6–8 trình bày theo khuôn lời giải Buổi 1–5; (D) bảng quy ước và đáp số, công thức Excel, khung trả lời tự luận, tra nghĩa ~40 dòng code hay gặp trong các LAB, ứng dụng thực tế của từng kỹ thuật. Trang HTML có nút tải PDF.
* **`study-guide/sosanh.html`** và **`study-guide/sosanh.pdf`** (14 trang A4, ~190 KB): tài liệu in bổ sung, gồm các câu hỏi so sánh. Mở đầu là 8 kiểu câu so sánh người ra đề hay dùng và cách trả lời từng kiểu; sau đó là 43 cặp so sánh chia 6 phần (kiến trúc; huấn luyện và giải mã; ý nghĩa, công dụng của các thành phần; độ đo; giữa các LAB; giữa các bài tính tay). Mỗi cặp có câu đề có thể hỏi, bảng tiêu chí và câu chốt.
* **`study-guide/quiz.html`**: 55 câu trắc nghiệm và 12 bài tự luận, chia theo 10 cụm của checklist (mỗi cụm có nút nộp và điểm riêng); bấm **OK** để xem đáp án và lời giải chi tiết.
* Mở trực tiếp bằng trình duyệt, không cần mạng (công thức đã được dựng sẵn thành MathML).
* Muốn sửa nội dung: sửa các file trong `study-guide/_build/src/`, rồi chạy `npm install` và `npm run build` trong `study-guide/_build/`. File `solve.py` tính lại toàn bộ đáp số của phần tự luận. `gen_ex678.py` sinh phần lời giải Bài 6–8 của trang phòng thi; `gen_sosanh.py` sinh nội dung trang so sánh (`python3 gen_sosanh.py > src/sosanh_02_body.html`); `make_pdf.js` xuất lại `phongthi.pdf` (Playwright); `fill_pages.py` điền số trang PDF vào bảng "Gặp dạng câu nào → mở đâu" (chạy make_pdf → fill_pages → make_pdf).
