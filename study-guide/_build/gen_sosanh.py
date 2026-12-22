"""Generate the body of sosanh.html (comparison questions). Usage: python3 gen_sosanh.py > src/sosanh_02_body.html"""

parts = []  # (part_id, part_title, [items])
cur = None
def part(pid, title):
    global cur
    cur = []
    parts.append((pid, title, cur))
def item(iid, title, asks, head, rows, chot, lk=""):
    cur.append(dict(id=iid, title=title, asks=asks, head=head, rows=rows, chot=chot, lk=lk))

# ======================================================================
part("p1", "I · Kiến trúc mô hình")
item("s1", "n-gram LM vs LM nơ-ron (RNN)",
 ["So sánh mô hình n-gram và mô hình ngôn ngữ dùng RNN.", "Vì sao RNN khắc phục được hạn chế của n-gram?"],
 ["Tiêu chí", "n-gram (Buổi 1)", "RNN LM (LAB 1)"],
 [["Cách tính", "Đếm tần suất: P(w|n−1 từ trước) = C(…w)/C(…)", "Học tham số W; h<sub>t</sub> tóm tắt toàn bộ quá khứ"],
  ["Ngữ cảnh", "Cố định n−1 từ", "Về lý thuyết không giới hạn (thực tế quên xa)"],
  ["Từ/cụm chưa gặp", "Xác suất 0 ⇒ cần smoothing", "Vẫn cho xác suất nhờ embedding liên tục"],
  ["Bộ nhớ", "Bảng đếm tăng theo V<sup>n</sup>", "Số tham số cố định, không phụ thuộc độ dài"],
  ["Ưu điểm", "Đơn giản, nhanh, dễ giải thích", "Tổng quát hoá: từ giống nghĩa có vector gần nhau"]],
 "n-gram nhớ đúng những gì đã đếm; RNN học cách tóm tắt ngữ cảnh nên tổng quát hoá tốt hơn và không bị xác suất 0.",
 "Buổi 1 · LAB 1.1")
item("s2", "RNN vs LSTM vs GRU",
 ["So sánh RNN, LSTM, GRU.", "Vì sao LSTM giảm được vanishing gradient?", "LAB 1.2 / LAB 2 dùng LSTM / GRU, vì sao không dùng RNN thường?"],
 ["Tiêu chí", "RNN thường", "LSTM", "GRU"],
 [["Trạng thái", "h<sub>t</sub>", "h<sub>t</sub> + cell c<sub>t</sub>", "h<sub>t</sub> (không có c riêng)"],
  ["Cổng", "Không", "3: forget, input, output", "2: update, reset"],
  ["Số tham số (cùng hidden)", "1 bộ W", "≈ 4 bộ W", "≈ 3 bộ W"],
  ["Nhớ xa", "Kém (gradient nhân Whh nhiều lần)", "Tốt: c<sub>t</sub> cập nhật bằng phép cộng, cổng quên ≈ 1 thì gradient đi thẳng", "Tốt gần như LSTM"],
  ["Tốc độ", "Nhanh nhất", "Chậm nhất", "Ở giữa"],
  ["Trong lab", "LAB 1.1 (numpy)", "LAB 1.2 (2 tầng, 256)", "LAB 2 (encoder/decoder)"]],
 "Cổng giúp quyết định giữ/quên thông tin nên LSTM/GRU nhớ xa hơn; GRU gọn hơn LSTM, kết quả thường tương đương.",
 "A2 · LAB 1, LAB 2")
item("s3", "Seq2seq không attention vs có attention",
 ["So sánh seq2seq có và không có attention (Buổi 3, LAB 2).", "Vì sao attention giúp câu dài?"],
 ["Tiêu chí", "Không attention", "Có attention"],
 [["Thông tin cho decoder", "Chỉ h cuối của encoder (1 vector)", "Mọi h<sub>i</sub> của encoder, trộn theo trọng số α"],
  ["Mỗi bước giải mã", "Cùng một ngữ cảnh", "Ngữ cảnh c<sub>t</sub> riêng, tập trung vào từ liên quan"],
  ["Câu dài", "Nút cổ chai: nén mất thông tin", "Tốt hơn nhiều"],
  ["Giải thích", "Không", "Heatmap α cho thấy căn chỉnh nguồn–đích"],
  ["Chi phí", "Thấp", "Thêm O(T<sub>src</sub>) mỗi bước"],
  ["Số liệu Buổi 3", "Tổng loss 2 từ 1.936460", "1.445374 (thấp hơn)"]],
 "Attention bỏ nút cổ chai một vector: mỗi bước decoder tự chọn phần nguồn cần nhìn.",
 "A3 · Buổi 3 · LAB 2")
item("s4", "Additive (Bahdanau) vs dot (Luong) vs scaled dot-product",
 ["Có những cách tính điểm attention nào? So sánh.", "Vì sao Transformer chia √d<sub>k</sub>?"],
 ["Tiêu chí", "Additive (Bahdanau)", "Dot (Luong)", "Scaled dot (Transformer)"],
 [["Điểm", "v<sup>T</sup>tanh(W<sub>q</sub>q + W<sub>k</sub>k)", "q·k", "q·k / √d<sub>k</sub>"],
  ["Tham số", "Có (W<sub>q</sub>, W<sub>k</sub>, v)", "Không", "Không (Q, K đã chiếu qua W<sub>Q</sub>, W<sub>K</sub>)"],
  ["Kích thước q, k", "Có thể khác nhau", "Phải bằng nhau", "Bằng nhau (d<sub>k</sub>)"],
  ["Tốc độ", "Chậm hơn", "Nhanh (nhân ma trận)", "Nhanh, ổn định khi d lớn"],
  ["Gặp ở", "LAB 2", "Buổi 3", "Buổi 4, LAB 3"]],
 "Cùng ý tưởng “đo độ khớp q–k rồi softmax”; dot nhanh, additive linh hoạt, scaled dot thêm √d<sub>k</sub> để softmax không bão hoà.",
 "A3, A4 · LAB 2 · Buổi 3, 4")
item("s5", "RNN vs Transformer",
 ["So sánh RNN và Transformer.", "Vì sao Transformer thay thế RNN?", "Nhược điểm của Transformer?"],
 ["Tiêu chí", "RNN / LSTM", "Transformer"],
 [["Xử lý chuỗi", "Tuần tự từng bước", "Song song mọi vị trí (self-attention)"],
  ["Đường đi giữa 2 từ xa", "O(n) bước", "O(1): nhìn trực tiếp"],
  ["Độ phức tạp mỗi lớp", "O(n·d²)", "O(n²·d)"],
  ["Thứ tự từ", "Có sẵn do đi tuần tự", "Phải thêm positional encoding"],
  ["Huấn luyện", "Chậm, khó trên GPU", "Nhanh trên GPU, mở rộng tốt ⇒ LLM"],
  ["Nhược", "Quên xa, gradient", "Tốn bộ nhớ khi chuỗi dài, giới hạn max_len"]],
 "Transformer song song hoá và nối trực tiếp mọi cặp từ; đổi lại chi phí bậc hai theo độ dài.",
 "A2, A4 · LAB 1 vs LAB 3")
item("s6", "Attention (seq2seq) vs self-attention vs cross-attention",
 ["Phân biệt self-attention và cross-attention.", "Attention ở Buổi 3 khác Buổi 4 thế nào?"],
 ["Tiêu chí", "Attention seq2seq (Buổi 3)", "Self-attention (Buổi 4)", "Cross-attention"],
 [["Q lấy từ", "Trạng thái decoder", "Chính chuỗi đó", "Decoder"],
  ["K, V lấy từ", "Trạng thái encoder", "Chính chuỗi đó", "Output encoder (memory)"],
  ["Mục đích", "Chọn từ nguồn khi dịch", "Mỗi từ hiểu theo ngữ cảnh trong câu", "Decoder đọc câu nguồn"],
  ["Ở đâu", "RNN encoder–decoder", "Mọi lớp Transformer", "Decoder của Transformer, BART"]],
 "Khác nhau ở nguồn của Q và K/V: cùng chuỗi là self, khác chuỗi là cross.",
 "A3, A4 · Buổi 3, 4 · LAB 3, 6")
item("s7", "Encoder-only vs decoder-only vs encoder–decoder",
 ["So sánh BERT, GPT, BART.", "Bài toán X nên dùng loại nào?", "Vì sao BERT không sinh văn bản được?"],
 ["Tiêu chí", "BERT (encoder)", "GPT (decoder)", "BART / T5 (enc–dec)"],
 [["Hướng nhìn", "Hai chiều", "Một chiều (causal mask)", "Encoder 2 chiều + decoder 1 chiều"],
  ["Pretrain", "MLM (+NSP)", "Đoán token tiếp theo", "Khử nhiễu: đọc văn bản hỏng, viết lại bản gốc"],
  ["Mạnh ở", "Hiểu: phân loại, NER, QA trích xuất", "Sinh: chat, viết, code", "Biến đổi chuỗi: dịch, tóm tắt"],
  ["Đầu ra", "Vector cho từng token / [CLS]", "Token kế tiếp", "Chuỗi mới"],
  ["Trong lab", "LAB 4 (PhoBERT)", "LAB 5 (GPT-2 thơ)", "LAB 6 (BARTpho)"]],
 "Hiểu ⇒ encoder; sinh tự do ⇒ decoder; đọc rồi viết lại ⇒ encoder–decoder.",
 "A6–A8 · LAB 4, 5, 6")
item("s8", "BERT vs RoBERTa / PhoBERT",
 ["PhoBERT khác BERT gốc ở đâu?", "Vì sao LAB 4 tìm context_start bằng &lt;/s&gt; + 2?"],
 ["Tiêu chí", "BERT", "RoBERTa / PhoBERT"],
 [["NSP", "Có", "Bỏ (không giúp ích)"],
  ["Masking", "Tĩnh (che 1 lần khi tiền xử lý)", "Động (mỗi epoch che khác)"],
  ["Tokenizer", "WordPiece", "BPE; PhoBERT cần văn bản đã tách từ (tráng_miệng)"],
  ["Định dạng cặp câu", "[CLS] A [SEP] B [SEP] + token_type_ids", "&lt;s&gt; A &lt;/s&gt;&lt;/s&gt; B &lt;/s&gt;"],
  ["Dữ liệu", "Tiếng Anh", "PhoBERT: ~20 GB tiếng Việt"]],
 "PhoBERT là RoBERTa cho tiếng Việt: bỏ NSP, che động, BPE trên văn bản tách từ, dùng &lt;s&gt; &lt;/s&gt;.",
 "A6 · LAB 4")
item("s9", "Single-head vs multi-head attention",
 ["Vì sao dùng nhiều head?", "Multi-head có tốn thêm tham số không?"],
 ["Tiêu chí", "1 head", "h head"],
 [["Kích thước mỗi head", "d", "d/h (LAB 3: 256/8 = 32)"],
  ["Quan hệ học được", "Một kiểu chú ý", "Mỗi head một kiểu (cú pháp, đồng tham chiếu, vị trí…)"],
  ["Tham số / chi phí", "≈ như nhau (chia nhỏ d) + W<sub>O</sub> ghép", "≈ như nhau"],
  ["Kết hợp", "—", "Nối các head rồi nhân W<sub>O</sub>"]],
 "Cùng chi phí nhưng nhìn câu theo nhiều góc cùng lúc.",
 "A4 · LAB 3")

# ======================================================================
part("p2", "II · Huấn luyện, thích nghi và giải mã")
item("s10", "MLM vs CLM vs khử nhiễu (denoising)",
 ["So sánh các mục tiêu tiền huấn luyện.", "Vì sao mục tiêu pretrain quyết định mô hình dùng vào việc gì?"],
 ["Tiêu chí", "MLM (BERT)", "CLM (GPT)", "Denoising (BART)"],
 [["Nhiệm vụ", "Đoán 15% token bị che", "Đoán token tiếp theo", "Khôi phục văn bản bị che/xoá/đảo"],
  ["Ngữ cảnh dùng", "Hai phía", "Bên trái", "Toàn bộ văn bản hỏng"],
  ["Loss tính trên", "Chỉ vị trí bị che", "Mọi vị trí", "Mọi token của bản gốc"],
  ["Hiệu quả dữ liệu", "Thấp hơn (15% vị trí có loss)", "Cao", "Cao"],
  ["Collator HF", "mlm=True", "mlm=False (LAB 5)", "DataCollatorForSeq2Seq (LAB 6)"]],
 "Mục tiêu nào thì khả năng đó: điền chỗ trống ⇒ hiểu; đoán tiếp ⇒ sinh; khôi phục ⇒ viết lại.",
 "A6–A8 · Buổi 5 · LAB 4, 5, 6")
item("s11", "Train từ đầu vs fine-tune mô hình pretrained",
 ["So sánh LAB 3b và LAB 4.2 (cùng bài hỏi đáp tiếng Việt).", "Vì sao cần pre-training?"],
 ["Tiêu chí", "Train từ đầu (LAB 3a, 3b)", "Fine-tune pretrained (LAB 3c, 4.2, 5, 6)"],
 [["Khởi tạo", "Ngẫu nhiên", "Trọng số đã học từ kho văn bản lớn"],
  ["Dữ liệu cần", "Rất nhiều", "Ít (vài nghìn mẫu)"],
  ["lr điển hình", "Lớn (3e-4)", "Nhỏ (2e-5 – 5e-5) để không phá kiến thức cũ"],
  ["Kết quả QA", "LAB 3b: EM 1,25%, F1 11,5%", "LAB 4.2: EM 68,67%, F1 76,22% (1 epoch, 2 000 mẫu)"],
  ["Rủi ro", "Underfit, học chậm", "Overfit, quên kiến thức (catastrophic forgetting)"]],
 "Pre-training mang sẵn hiểu biết ngôn ngữ; fine-tune chỉ cần dạy thêm tác vụ nên ít dữ liệu vẫn tốt.",
 "A8 · LAB 3b vs LAB 4.2")
item("s12", "Full fine-tune vs LoRA vs soft prompt vs hard prompt",
 ["So sánh các cách thích nghi LLM cho tác vụ mới.", "Khi nào chọn LoRA?"],
 ["Tiêu chí", "Full fine-tune", "LoRA", "Soft prompt (prompt tuning)", "Hard prompt / in-context"],
 [["Tham số học", "Toàn bộ", "A, B hạng thấp (≈ 0.1–1%)", "Vài vector đầu vào", "Không"],
  ["Bộ nhớ train", "Rất lớn", "Nhỏ", "Rất nhỏ", "Không train"],
  ["Lưu theo tác vụ", "Cả mô hình", "Adapter vài MB", "Vài KB", "Chuỗi chữ"],
  ["Chất lượng", "Cao nhất", "Gần full", "Kém hơn với mô hình nhỏ", "Phụ thuộc cách viết"],
  ["Gặp ở", "LAB 4.2, 5, 6", "LAB 7 (ý tưởng)", "Bài 7 câu 3", "Bài 7 câu 1–2"]],
 "Càng ít tham số học càng rẻ và linh hoạt nhưng trần chất lượng thấp hơn; LoRA là điểm cân bằng phổ biến.",
 "A7, A9 · Bài 7 · LAB 7")
item("s13", "Hard prompt vs soft prompt",
 ["Phân biệt hard prompt và soft prompt (Bài 7).", "Vì sao soft prompt có thể cho loss thấp hơn?"],
 ["Tiêu chí", "Hard prompt", "Soft prompt"],
 [["Bản chất", "Chuỗi chữ người viết", "Vector liên tục học bằng gradient"],
  ["Nằm trong vocab", "Có", "Không (không cần là từ thật)"],
  ["Tối ưu", "Thử tay", "Backprop, mô hình đóng băng"],
  ["Đọc hiểu", "Đọc được", "Không diễn giải được"],
  ["Bài 7", "loss 0.922333", "loss 0.905476 (thấp hơn)"]],
 "Soft prompt tìm được điểm tối ưu trong không gian liên tục, không bị giới hạn bởi từ có sẵn.",
 "A7 · Bài 7")
item("s14", "LoRA vs phân rã ma trận LAB 7",
 ["LAB 7 có phải là LoRA không? So sánh."],
 ["Tiêu chí", "LAB 7", "LoRA"],
 [["Công thức", "W ≈ A·B, cập nhật A, B", "W = W₀ + (α/r)·B·A"],
  ["W gốc", "Bị thay hẳn", "Giữ nguyên, đóng băng"],
  ["Khởi tạo", "SVD của W", "B = 0 (ΔW = 0 lúc đầu), A ngẫu nhiên"],
  ["Tham số", "r(d + k) = 1 230 thay 4 000", "r(d + k) cho mỗi ma trận được gắn"],
  ["Suy luận", "Dùng A·B", "Gộp W₀ + BA, không thêm độ trễ"]],
 "Chung ý tưởng hạng thấp; LoRA học phần cộng thêm nên không mất kiến thức gốc và tháo lắp được.",
 "A9 · LAB 7")
item("s15", "Teacher forcing vs không teacher forcing",
 ["So sánh teacher forcing và free running (Buổi 2).", "Exposure bias là gì?"],
 ["Tiêu chí", "Teacher forcing", "Không teacher forcing"],
 [["Đầu vào bước sau", "Token đúng (nhãn)", "Token mô hình vừa đoán"],
  ["Huấn luyện", "Nhanh, ổn định, song song được (Transformer)", "Chậm, lỗi dây chuyền"],
  ["Nhược", "Exposure bias: lúc dùng thật không có nhãn", "Khó hội tụ lúc đầu"],
  ["Buổi 2", "Loss 4.993867", "Loss 5.009183"],
  ["Dùng khi", "Train (LAB 2, 3, 5, 6)", "Suy luận / generate"]],
 "Train dùng nhãn cho nhanh; suy luận buộc dùng dự đoán của chính mình, khoảng cách đó gọi là exposure bias.",
 "A2 · Buổi 2 · LAB 2")
item("s16", "Greedy vs beam vs sampling (temperature, top-k, top-p)",
 ["So sánh các chiến lược sinh.", "Vì sao LAB 5 dùng sampling còn LAB 3c dùng beam?", "Temperature tăng/giảm thì sao?"],
 ["Tiêu chí", "Greedy", "Beam (k)", "Sampling"],
 [["Cách chọn", "argmax mỗi bước", "Giữ k chuỗi tốt nhất", "Bốc ngẫu nhiên theo phân phối"],
  ["Kết quả", "Tất định, dễ lặp", "Tất định, xác suất chuỗi cao hơn", "Đa dạng, sáng tạo"],
  ["Hợp với", "Nhanh, demo", "Dịch, tóm tắt (LAB 3c, k = 5)", "Thơ, chat (LAB 5)"],
  ["Núm chỉnh", "—", "num_beams, length_penalty", "T &lt; 1 nhọn hơn, T &gt; 1 phẳng hơn; top-k: giữ k token; top-p: giữ nhóm nhỏ nhất có tổng ≥ p"]],
 "Cần đúng ⇒ beam; cần hay và khác nhau ⇒ sampling với T, top-p, repetition_penalty.",
 "A1 · LAB 3c, LAB 5")
item("s17", "AdamW vs Adafactor vs RMSprop (vs SGD)",
 ["So sánh các optimizer trong LAB 6.", "Vì sao AdamW là mặc định khi fine-tune Transformer?"],
 ["Tiêu chí", "SGD", "RMSprop", "AdamW", "Adafactor"],
 [["Ý tưởng", "W −= lr·g", "Chia cho √(trung bình g²)", "Momentum + chia √v, weight decay tách rời", "Xấp xỉ v bằng hàng × cột, thường không momentum"],
  ["Bộ nhớ thêm", "0", "1 bản", "2 bản", "Rất ít (dưới tuyến tính)"],
  ["Ổn định", "Phụ thuộc lr", "Dao động hơn (không momentum)", "Mượt", "Có thể kém ổn định"],
  ["Hợp với", "LAB 1.1", "RNN", "Fine-tune Transformer", "Mô hình rất lớn, ít RAM"]],
 "AdamW cân bằng tốc độ và ổn định; Adafactor tiết kiệm bộ nhớ; so sánh phải cùng lr, seed, dữ liệu (LAB 6).",
 "A8 · LAB 6")
item("s18", "Fine-tune vs RAG vs prompting",
 ["Muốn chatbot trả lời theo tài liệu của trường: fine-tune hay RAG?", "So sánh RAG và fine-tune."],
 ["Tiêu chí", "Prompting", "RAG", "Fine-tune"],
 [["Tri thức mới", "Chỉ trong prompt", "Truy xuất từ kho tài liệu mỗi lần hỏi", "Nạp vào trọng số"],
  ["Cập nhật", "Sửa prompt", "Thêm/sửa tài liệu, không train", "Phải train lại"],
  ["Trích nguồn", "Không", "Có", "Không"],
  ["Bịa", "Cao", "Giảm (có bằng chứng)", "Vẫn có"],
  ["Hợp với", "Việc chung", "Tri thức thay đổi, cần nguồn", "Đổi phong cách, định dạng, kỹ năng"]],
 "RAG cho tri thức (cái gì), fine-tune cho hành vi (cách nói); thực tế hay kết hợp cả hai.",
 "A11")
item("s19", "Batch lớn vs gradient accumulation",
 ["Gradient accumulation là gì, khác tăng batch size thế nào? (LAB 5)"],
 ["Tiêu chí", "Batch 4 trực tiếp", "Batch 1 × accumulation 4"],
 [["Gradient", "Trung bình 4 mẫu", "Cộng dồn 4 lần ⇒ tương đương"],
  ["Bộ nhớ GPU", "Chứa 4 mẫu một lúc", "Chỉ 1 mẫu"],
  ["Tốc độ", "Nhanh hơn", "Chậm hơn (4 lượt forward/backward cho 1 lần cập nhật)"],
  ["Khác biệt nhỏ", "BatchNorm thấy 4 mẫu", "BatchNorm chỉ thấy 1 (Transformer dùng LayerNorm nên không ảnh hưởng)"]],
 "Đổi thời gian lấy bộ nhớ, kết quả gradient gần như nhau.",
 "A8 · LAB 5")
item("s20", "Dropout vs weight decay vs early stopping",
 ["Các cách chống overfit trong lab? So sánh."],
 ["Tiêu chí", "Dropout", "Weight decay", "Early stopping + load_best"],
 [["Làm gì", "Tắt ngẫu nhiên nơ-ron khi train", "Kéo trọng số về 0 mỗi bước", "Dừng khi chỉ số val không tiến bộ"],
  ["Tác động", "Mô hình không phụ thuộc vài nơ-ron", "Trọng số nhỏ ⇒ hàm mượt", "Không train quá đà"],
  ["Lúc suy luận", "Tắt (model.eval())", "—", "Dùng checkpoint tốt nhất"],
  ["Trong lab", "LAB 1.2 (0.1), LAB 3 (0.1)", "LAB 6 (0.01, trừ bias/LayerNorm)", "LAB 5 (eval_loss), LAB 6 (BLEU, patience 3)"]],
 "Ba lớp phòng thủ khác nhau: làm nhiễu mô hình, phạt trọng số lớn, dừng đúng lúc.",
 "A8 · LAB 1.2, 5, 6")

# ======================================================================
part("p3", "III · Ý nghĩa và công dụng của các thành phần")
item("s21", "Q vs K vs V",
 ["Ý nghĩa của Query, Key, Value.", "Vì sao cần 3 ma trận riêng thay vì dùng thẳng embedding?"],
 ["Thành phần", "Ý nghĩa", "Ví dụ đời thường", "Tính"],
 [["Query", "Từ đang hỏi: tôi cần thông tin gì?", "Câu bạn gõ vào ô tìm kiếm", "q = W<sub>Q</sub>ᵀe"],
  ["Key", "Nhãn của mỗi từ để so khớp", "Tiêu đề từng tài liệu", "k = W<sub>K</sub>ᵀe"],
  ["Value", "Nội dung thật sẽ được lấy", "Nội dung tài liệu", "v = W<sub>V</sub>ᵀe"]],
 "Tách 3 vai để “cách so khớp” và “nội dung mang đi” học độc lập; dùng chung một vector thì mô hình bị trói, q·k luôn lớn nhất với chính nó.",
 "A4 · Buổi 4")
item("s22", "Chia √d<sub>k</sub> vs không chia",
 ["Ý nghĩa của việc chia √d<sub>k</sub>.", "Nếu không chia thì sao?"],
 ["Tiêu chí", "Không chia", "Chia √d<sub>k</sub>"],
 [["Độ lớn q·k", "Phương sai tăng theo d<sub>k</sub>", "Đưa về cỡ ~1"],
  ["Softmax", "Rất nhọn, gần one-hot", "Mềm hơn"],
  ["Gradient", "Gần 0 (bão hoà)", "Học được"],
  ["Bài tính tay", "Buổi 3 (dot product thường)", "Buổi 4, Bài 6 (chia √3)"]],
 "Chia √d<sub>k</sub> giữ softmax không bão hoà nên gradient không tắt; không đổi thứ tự các điểm.",
 "A4 · Buổi 4")
item("s23", "Các cách “bỏ qua”: padding mask, causal mask, attention_mask, labels −100",
 ["Phân biệt công dụng của padding mask và causal mask.", "attention_mask và labels = −100 khác gì nhau?"],
 ["Công cụ", "Bỏ qua cái gì", "Tác động ở đâu", "Lab"],
 [["Padding mask / attention_mask", "Vị trí PAD", "Attention: không ai nhìn vào PAD (−∞ trước softmax)", "LAB 3a, mọi tokenizer HF"],
  ["Causal mask", "Token tương lai", "Attention: vị trí i chỉ nhìn ≤ i", "LAB 3a decoder, GPT LAB 5, Bài 8"],
  ["labels = −100 / ignore_index", "Vị trí không cần chấm", "Loss: không tính CE tại đó", "LAB 1.2, 5, 6"],
  ["MLM chỉ chấm vị trí che", "Token không bị che", "Loss (nhãn −100 chỗ không che)", "LAB 4, Buổi 5"]],
 "Mask tác động lên attention (ai được nhìn ai); −100 tác động lên loss (chỗ nào được chấm). Thường phải dùng cả hai.",
 "A5 · LAB 3a, 5, 6")
item("s24", "Các token đặc biệt",
 ["Ý nghĩa của [CLS], [SEP], [MASK], [PAD], &lt;s&gt;, &lt;/s&gt;, EOS.", "Vì sao LAB 5 thêm &lt;KIEU&gt;&lt;LB&gt;&lt;/LB&gt;?"],
 ["Token", "Công dụng", "Gặp ở"],
 [["[CLS] / &lt;s&gt;", "Đầu câu; vector của nó đại diện cả câu khi phân loại", "BERT, PhoBERT, Bài 6"],
  ["[SEP] / &lt;/s&gt;", "Ngăn cách câu, kết thúc", "QA (LAB 3b, 4.2)"],
  ["[MASK] / &lt;mask&gt;", "Chỗ cần đoán", "Buổi 5, LAB 4.1"],
  ["[PAD]", "Độn cho đủ độ dài batch, bị mask/−100", "Mọi lab"],
  ["EOS", "Báo dừng khi sinh; GPT-2 mượn làm PAD", "LAB 5"],
  ["SOS", "Bắt đầu chuỗi đích cho decoder", "LAB 2"],
  ["&lt;KIEU&gt;&lt;LB&gt; … &lt;/LB&gt;", "Token tự thêm: mồi và điểm dừng của một cặp lục bát", "LAB 5"]],
 "Token đặc biệt là “tín hiệu điều khiển”: đánh dấu vị trí, ranh giới, chỗ đoán, chỗ dừng.",
 "A6, A7 · LAB 4, 5")
item("s25", "Positional encoding sin/cos vs học được vs không có",
 ["Ý nghĩa của positional encoding.", "Sin/cos khác PE học được thế nào?"],
 ["Tiêu chí", "Không có PE", "Sin/cos (LAB 3a)", "Học được (BERT, GPT-2)"],
 [["Biết thứ tự", "Không: “chó cắn người” = “người cắn chó”", "Có", "Có"],
  ["Tham số", "—", "Không", "max_len × d"],
  ["Câu dài hơn lúc train", "—", "Vẫn tính được", "Không (giới hạn max_len)"],
  ["Cách cộng", "—", "e + PE", "e + PE"]],
 "Attention không phân biệt thứ tự nên phải cộng thông tin vị trí; sin/cos cố định, PE học được linh hoạt nhưng giới hạn độ dài.",
 "A4 · LAB 3a")
item("s26", "Residual vs LayerNorm vs FFN trong một block Transformer",
 ["Ý nghĩa từng thành phần trong một lớp Transformer."],
 ["Thành phần", "Công dụng", "Bỏ đi thì sao"],
 [["Self-attention", "Trộn thông tin giữa các vị trí", "Mỗi token tự xử lý riêng, mất ngữ cảnh"],
  ["Residual x + f(x)", "Giữ thông tin gốc, gradient đi thẳng", "Mạng sâu khó train"],
  ["LayerNorm", "Chuẩn hoá từng token ⇒ ổn định số", "Huấn luyện dao động, khó hội tụ"],
  ["FFN (2 lớp)", "Biến đổi phi tuyến từng vị trí, “bộ nhớ” tri thức", "Năng lực biểu diễn giảm mạnh"]],
 "Attention trộn giữa các token, FFN xử lý từng token; residual và LayerNorm giúp xếp chồng nhiều lớp.",
 "A4 · LAB 3")
item("s27", "Logits vs xác suất; softmax vs sigmoid; argmax vs sampling",
 ["Logit là gì, khác xác suất thế nào?", "Khi nào dùng softmax, khi nào sigmoid?"],
 ["Tiêu chí", "Logits", "Softmax", "Sigmoid"],
 [["Miền giá trị", "(−∞, +∞)", "(0, 1), tổng = 1", "(0, 1) từng giá trị độc lập"],
  ["Dùng cho", "Đầu ra thô của lớp cuối", "Chọn 1 trong nhiều lớp (từ kế tiếp)", "Nhiều nhãn độc lập / 2 lớp"],
  ["Sau đó", "softmax/log_softmax", "argmax (greedy) hoặc sampling", "Ngưỡng 0.5"]],
 "Loss CE trong PyTorch nhận logits trực tiếp (tự làm log_softmax) để ổn định số.",
 "A0 · mọi lab")
item("s28", "One-hot vs embedding; ký tự vs từ vs subword",
 ["Vì sao dùng embedding thay one-hot?", "So sánh tokenizer mức ký tự, từ, subword."],
 ["Tiêu chí", "Ký tự (LAB 1)", "Từ", "Subword BPE/WordPiece (LAB 3–6)"],
 [["Kích thước vocab", "Rất nhỏ (27, 71)", "Rất lớn", "Vừa (vài chục nghìn)"],
  ["Từ lạ (OOV)", "Không có", "Nhiều ⇒ [UNK]", "Ghép từ mảnh, gần như không có"],
  ["Độ dài chuỗi", "Dài", "Ngắn", "Vừa"],
  ["Ý nghĩa", "Mỗi đơn vị ít nghĩa", "Nhiều nghĩa", "Cân bằng"]],
 "One-hot thưa, không thể hiện độ giống nhau; embedding dày, học được (vua − nam + nữ ≈ hoàng hậu) và = one-hot × W.",
 "A0 · LAB 1, 5")
item("s29", "Loss vs metric; loss vs perplexity; log₂ vs log₁₀ vs ln",
 ["Vì sao train theo loss nhưng báo cáo BLEU/EM?", "Perplexity liên hệ loss thế nào?"],
 ["Tiêu chí", "Loss (CE)", "Metric (BLEU, EM, F1…)", "Perplexity"],
 [["Mục đích", "Tối ưu bằng gradient", "Đo đúng điều người dùng quan tâm", "Diễn giải loss của LM"],
  ["Khả vi", "Có", "Thường không", "—"],
  ["Công thức", "−log p(đúng)", "So khớp với đáp án", "e<sup>loss ln</sup> = 2<sup>loss bit</sup>"],
  ["Đơn vị log", "ln: nat; log₂: bit; log₁₀", "—", "Phải cùng cơ số"]],
 "Loss để học, metric để đánh giá; ln p = 2.302585·log₁₀ p = 0.693147·log₂ p.",
 "A10 · Buổi 2, 3, 5")
item("s30", "Train vs validation vs test",
 ["Ý nghĩa của từng tập dữ liệu.", "Vì sao chọn checkpoint theo tập validation?"],
 ["Tập", "Công dụng", "Lab"],
 [["Train", "Cập nhật trọng số", "Mọi lab"],
  ["Validation", "Chọn siêu tham số, early stopping, load_best", "LAB 5 (82 cặp), LAB 3b"],
  ["Test", "Đánh giá cuối, chỉ dùng 1 lần", "LAB 3b, 4.2, 6"]],
 "Chọn mô hình bằng test là gian lận (rò rỉ): con số báo cáo sẽ lạc quan.",
 "A10 · LAB 3b, 5, 6")
item("s31", "Warmup vs scheduler vs clip gradient",
 ["Công dụng của warmup, lịch lr và clip gradient."],
 ["Kỹ thuật", "Công dụng", "Lab"],
 [["Warmup", "Tăng lr từ 0 trong vài trăm bước đầu, tránh bước quá lớn khi gradient còn nhiễu", "LAB 5 (100 bước), LAB 4.2 (10%)"],
  ["Lịch giảm lr (linear/cosine)", "Giảm lr về cuối để hội tụ mịn", "LAB 5 cosine, LAB 6 linear"],
  ["Clip gradient", "Giới hạn độ lớn gradient, chống bùng nổ", "LAB 1.1 (giá trị ±5), LAB 3b, 4.2 (norm 1.0)"]],
 "Warmup và scheduler điều khiển lr theo thời gian; clip giới hạn từng bước cập nhật.",
 "A8 · LAB 1, 4, 5, 6")
item("s32", "Biểu diễn câu: [CLS] vs mean pooling vs token cuối",
 ["Lấy vector đại diện cho câu bằng cách nào? So sánh (Bài 6, Bài 8)."],
 ["Cách", "Dùng khi", "Ghi chú"],
 [["Vector [CLS]", "BERT phân loại câu (Bài 6)", "CLS nhìn mọi từ qua self-attention"],
  ["Trung bình các token", "Embedding câu cho tìm kiếm / RAG", "Ổn định, không cần token đặc biệt"],
  ["Token cuối", "GPT (Bài 8)", "Causal mask: chỉ token cuối đã nhìn thấy cả câu"]],
 "Chọn vị trí nào đã “nhìn” được toàn câu: hai chiều thì CLS hoặc trung bình, một chiều thì token cuối.",
 "A6, A7 · Bài 6, 8")
item("s33", "h (RNN) vs c (LSTM) vs vector ngữ cảnh (attention)",
 ["Phân biệt hidden state, cell state và context vector."],
 ["Khái niệm", "Ý nghĩa", "Gặp ở"],
 [["Hidden state h<sub>t</sub>", "Tóm tắt quá khứ tới bước t, dùng để dự đoán", "RNN, LSTM, GRU"],
  ["Cell state c<sub>t</sub>", "“Băng chuyền” trí nhớ dài hạn, sửa bằng cổng", "LSTM"],
  ["Context vector c<sub>t</sub>", "Tổng có trọng số các h<sub>i</sub> encoder tại bước giải mã t", "Seq2seq attention (Buổi 3, LAB 2)"]],
 "h là trí nhớ làm việc, c (LSTM) là trí nhớ dài hạn, context vector là thứ decoder “đọc lại” từ nguồn.",
 "A2, A3")

# ======================================================================
part("p4", "IV · Độ đo")
item("s34", "Perplexity vs BLEU vs chrF vs ROUGE vs EM/F1",
 ["So sánh các độ đo trong môn học.", "Vì sao LAB 6 dùng thêm chrF?"],
 ["Độ đo", "Đo gì", "Tốt khi", "Dùng cho", "Lab"],
 [["Perplexity", "Mức “bối rối” của LM", "Thấp", "Mô hình ngôn ngữ", "LAB 5"],
  ["BLEU", "Precision n-gram 1–4 từ × phạt ngắn (BP)", "Cao", "Dịch máy", "LAB 2, 3, 6"],
  ["chrF", "F-score n-gram ký tự", "Cao", "Dịch, câu ngắn, tiếng ít tài nguyên", "LAB 6"],
  ["ROUGE", "Recall n-gram", "Cao", "Tóm tắt", "—"],
  ["EM / F1", "Khớp nguyên văn / trùng token", "Cao", "Hỏi đáp trích xuất", "LAB 3b, 4.2"]],
 "Chọn độ đo theo đầu ra: phân phối ⇒ PPL; câu dịch ⇒ BLEU/chrF; tóm tắt ⇒ ROUGE; span ⇒ EM/F1.",
 "A10")
item("s35", "EM vs F1; corpus BLEU vs sentence BLEU; precision vs recall",
 ["Vì sao EM luôn ≤ F1?", "corpus_bleu khác trung bình BLEU từng câu?", "Ngưỡng kiểm tra chính tả cao/thấp ảnh hưởng gì?"],
 ["Cặp", "Khác nhau", "Ví dụ trong lab"],
 [["EM vs F1", "EM: đúng nguyên văn mới tính 1; F1: cho điểm phần trùng", "LAB 4.2: EM 68,67 &lt; F1 76,22"],
  ["Corpus vs sentence BLEU", "Corpus gộp đếm cả tập rồi tính; sentence tính từng câu rồi lấy trung bình (câu ngắn dễ ra 0)", "LAB 6 corpus_bleu; LAB 2 từng câu"],
  ["Precision vs recall", "Precision: báo lỗi có đúng không; recall: có bắt đủ lỗi không", "LAB 4.1: ngưỡng cao ⇒ recall ↑ precision ↓ (báo nhầm “mì”)"]],
 "Mỗi cặp đánh đổi giữa nghiêm khắc và khoan dung; báo cáo cả hai để thấy đủ.",
 "A10 · LAB 4, 6")

# ======================================================================
part("p5", "V · So sánh giữa các LAB")
item("s36", "LAB 1.1 (numpy) vs LAB 1.2 (PyTorch)",
 ["So sánh hai cách cài đặt mô hình ngôn ngữ ký tự trong LAB 1."],
 ["Tiêu chí", "LAB 1.1", "LAB 1.2"],
 [["Dữ liệu", "Tên khủng long, vocab 27", "Họ người Đức, vocab 71, pad trái 30"],
  ["Mô hình", "RNN 1 tầng, n_a 50, tự viết", "Embedding 200 → LSTM 2 tầng 256 → Linear"],
  ["Gradient", "Tự viết BPTT + clip ±5", "autograd (loss.backward())"],
  ["Optimizer", "SGD lr 0.01, 1 tên mỗi bước", "Adam 1e-4, batch 256, 300 epoch"],
  ["PAD", "Không cần", "ignore_index = 0"]],
 "1.1 để hiểu bên trong; 1.2 là cách làm thực tế: framework lo gradient, batch, GPU.",
 "LAB 1")
item("s37", "LAB 2 (GRU + attention) vs LAB 3a (Transformer) cho dịch máy",
 ["So sánh hai mô hình dịch máy trong LAB 2 và LAB 3a."],
 ["Tiêu chí", "LAB 2", "LAB 3a"],
 [["Kiến trúc", "Encoder/decoder GRU + additive attention", "nn.Transformer 3 + 3 lớp, 8 head, emb 256"],
  ["Cặp ngôn ngữ", "Anh–Catalan (TODO: Đức–Anh)", "Anh → Đức (tokenizer opus-mt-en-de)"],
  ["Tokenizer", "Mức từ, tự xây", "Subword pretrained"],
  ["Xử lý", "Tuần tự", "Song song, cần mask + PE"],
  ["Loss", "NLLLoss sau log_softmax", "CrossEntropyLoss(ignore_index=pad)"]],
 "Cùng bài toán, cùng teacher forcing; Transformer thay vòng lặp bằng attention nên song song và nhìn xa tốt hơn.",
 "LAB 2, LAB 3")
item("s38", "LAB 3a/3b (tự train) vs LAB 3c (MarianMT)",
 ["Vì sao LAB 3c dịch tốt hơn hẳn LAB 3a?"],
 ["Tiêu chí", "3a / 3b", "3c"],
 [["Khởi tạo", "Ngẫu nhiên", "Helsinki-NLP/opus-mt-en-vi đã train"],
  ["Việc cần làm", "Viết mô hình, mask, vòng train", "Tokenize, DataLoader, from_pretrained, generate"],
  ["Giải mã", "3a: argmax khi đánh giá; 3b: chọn span start/end", "Beam search 5"],
  ["Chất lượng", "Thấp (3b: EM 1,25%)", "Dùng được ngay"]],
 "Khác biệt chính là pre-training, không phải kiến trúc (MarianMT cũng là Transformer enc–dec).",
 "LAB 3")
item("s39", "LAB 4.1 (kiểm tra chính tả) vs LAB 4.2 (hỏi đáp)",
 ["So sánh cách dùng PhoBERT ở LAB 4.1 và 4.2."],
 ["Tiêu chí", "4.1", "4.2"],
 [["Đầu", "Giữ nguyên đầu MLM", "Thay bằng đầu QA (start/end), khởi tạo mới"],
  ["Huấn luyện", "Không (zero-shot)", "Fine-tune toàn bộ"],
  ["Cách dùng", "Che từng từ, đọc xác suất từ gốc", "Ghép câu hỏi + ngữ cảnh, dự đoán span"],
  ["Đánh giá", "Precision/recall theo ngưỡng", "EM 68,67, F1 76,22"]],
 "4.1 tận dụng đúng mục tiêu pretrain (MLM); 4.2 chuyển giao sang tác vụ mới bằng fine-tune.",
 "LAB 4")
item("s40", "LAB 5 (GPT-2) vs LAB 6 (BARTpho): quy trình fine-tune",
 ["So sánh quy trình fine-tune ở LAB 5 và LAB 6."],
 ["Tiêu chí", "LAB 5", "LAB 6"],
 [["Mô hình", "AutoModelForCausalLM", "AutoModelForSeq2SeqLM"],
  ["Dữ liệu", "Một chuỗi: &lt;KIEU&gt;&lt;LB&gt; cặp thơ &lt;/LB&gt;", "Cặp (tay → viet)"],
  ["Nhãn", "labels = input_ids (collator mlm=False)", "labels = câu đích (text_target), PAD → −100"],
  ["Trainer", "Trainer", "Seq2SeqTrainer, predict_with_generate"],
  ["Chọn checkpoint", "eval_loss (PPL)", "sacreBLEU, early stopping 3"],
  ["Siêu tham số", "lr 5e-5, batch 1 × 4, cosine", "lr 2e-5, batch 16, 5 epoch, wd 0.01"],
  ["Sinh", "Sampling T 0.9, top-p 0.95", "generate khi đánh giá"]],
 "Decoder-only gộp nguồn và đích thành một chuỗi; encoder–decoder tách nguồn (input) và đích (labels).",
 "LAB 5, LAB 6")
item("s41", "LAB 3b vs LAB 4.2: cùng bài hỏi đáp tiếng Việt",
 ["Cùng QA tiếng Việt, vì sao kết quả chênh lệch lớn?"],
 ["Tiêu chí", "LAB 3b", "LAB 4.2"],
 [["Mô hình", "Encoder 6 lớp tự train", "PhoBERT-base pretrained"],
  ["Tokenizer", "Regex tự viết, vocab 19 285", "BPE của PhoBERT"],
  ["Văn bản dài", "Sliding window, doc_stride 96", "truncation only_second, max 256"],
  ["Kết quả", "EM 1,25%, F1 11,5%", "EM 68,67%, F1 76,22%"]],
 "Cùng đầu ra start/end; chênh lệch đến từ tri thức ngôn ngữ có sẵn của PhoBERT.",
 "LAB 3, LAB 4")

# ======================================================================
part("p6", "VI · So sánh các bài tính tay")
item("s42", "Buổi 2 vs Buổi 3 vs Buổi 4",
 ["So sánh cách tính ở RNN, seq2seq attention và self-attention."],
 ["Tiêu chí", "Buổi 2 (RNN)", "Buổi 3 (seq2seq)", "Buổi 4 (self-attention)"],
 [["Đầu vào", "One-hot ký tự", "One-hot, encoder + decoder RNN", "Embedding từ WE"],
  ["Công thức chính", "h = tanh(Wxh·x + Whh·h + b)", "α = softmax(h<sub>dec</sub>·h<sub>enc</sub>)", "α = softmax(q·k/√3), z = Σα·v"],
  ["Tham số attention", "Không", "Không (dot)", "W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub>"],
  ["Hỏi", "Loss cộng dồn (log₂)", "Loss 2 từ đầu (log₁₀)", "Vector z của “Tôi”"],
  ["Đáp số", "4.993867 / 5.009183", "1.936460 / 1.445374", "z₁ = 0.660384 …"]],
 "Đi từ nhớ tuần tự (RNN) → nhìn lại nguồn (attention) → mọi từ nhìn nhau (self-attention).",
 "Buổi 2–4 (docx đã in)")
item("s43", "Buổi 5 vs Bài 6 vs Bài 7 vs Bài 8",
 ["So sánh MLM, phân loại bằng [CLS] và GPT trong các bài tính tay."],
 ["Tiêu chí", "Buổi 5 (MLM)", "Bài 6 (BERT CLS)", "Bài 7 (GPT)", "Bài 8 (causal)"],
 [["Query", "Vị trí [MASK]", "[CLS]", "MASK chờ sinh (vector 0)", "Token cuối"],
  ["Nhìn", "Cả câu", "Cả câu", "Các token trước + MASK", "Chỉ bên trái (độ dài 6)"],
  ["Lớp ra", "Wy·z → vocab", "Output 2×3 → pos/neg", "W<sub>O</sub>ᵀz → 6 token", "W<sub>O</sub>ᵀz → 6 token"],
  ["Log", "ln", "ln", "log₁₀", "log₁₀"],
  ["Đáp số", "7.129062", "0.821289", "0.922333; 0.782808; 0.905476", "0.823919; 0.777924; 0.828053"]],
 "Cùng khung self-attention → logit → softmax → −log p; khác ở vị trí làm query và phạm vi được nhìn.",
 "Buổi 5 · Bài 6–8")

# ======================================================================
import html
def pg(i): return f'<span class="pg" data-id="{i}"></span>'
out = []
out.append('<h1>Câu hỏi so sánh · Mô hình ngôn ngữ lớn (CO5317)</h1>')
out.append('<p class="note">In kèm tài liệu phòng thi. Mỗi mục có: <b>đề có thể hỏi</b> (cách người ra đề diễn đạt), <b>bảng tiêu chí</b>, <b>câu chốt</b> và chỗ liên hệ (mục A, LAB, Buổi trong tài liệu phòng thi).</p>')
out.append('<h2 id="dang">Đóng vai người ra đề: các kiểu câu so sánh</h2>')
out.append('''<table class="t"><tr><th>Kiểu đề</th><th>Ví dụ</th><th>Cách trả lời</th></tr>
<tr><td>1. So sánh A và B</td><td>So sánh BERT và GPT.</td><td>1 câu định nghĩa mỗi bên → bảng 4–6 tiêu chí → điểm giống → câu chốt “chọn A khi…, B khi…”.</td></tr>
<tr><td>2. A khác B ở đâu, khi nào dùng cái nào</td><td>Khi nào dùng beam search thay sampling?</td><td>Nêu khác biệt cốt lõi (1–2 tiêu chí) → tình huống cụ thể cho mỗi bên → ví dụ LAB.</td></tr>
<tr><td>3. Ý nghĩa / vai trò của X; nếu bỏ X</td><td>Ý nghĩa của chia √d<sub>k</sub>? Bỏ positional encoding thì sao?</td><td>X làm gì → có X và không có X khác nhau thế nào (so sánh 2 trạng thái) → lý thuyết.</td></tr>
<tr><td>4. Công dụng của X và Y khác nhau thế nào</td><td>attention_mask và labels −100 khác gì nhau?</td><td>Nói rõ mỗi cái tác động ở đâu (attention / loss / dữ liệu) và bỏ qua cái gì.</td></tr>
<tr><td>5. Giải thích chênh lệch kết quả</td><td>Vì sao LAB 3b chỉ EM 1,25% còn LAB 4.2 được 68,67%?</td><td>Lập bảng điểm khác nhau giữa 2 thí nghiệm → chỉ ra yếu tố quyết định → kết luận.</td></tr>
<tr><td>6. Ưu, nhược của A so với B</td><td>Ưu nhược của LoRA so với full fine-tune.</td><td>Hai cột ưu/nhược; mỗi ý gắn tiêu chí đo được (tham số, bộ nhớ, chất lượng, tốc độ).</td></tr>
<tr><td>7. Tình huống: chọn A hay B</td><td>Chatbot tra quy chế trường: RAG hay fine-tune?</td><td>Phân tích yêu cầu (dữ liệu, cập nhật, chi phí, độ tin cậy) → chọn → nêu hạn chế của lựa chọn.</td></tr>
<tr><td>8. Đúng / sai, giải thích</td><td>“Transformer luôn tốt hơn RNN.”</td><td>Sai/đúng một phần → điều kiện đúng → phản ví dụ (chuỗi rất dài, ít dữ liệu, thiết bị yếu).</td></tr>
</table>''')
out.append('<p class="note"><b>Tiêu chí gợi ý.</b> Mô hình: kiến trúc, hướng nhìn, mục tiêu pretrain, đầu ra, chi phí, ứng dụng. Phương pháp huấn luyện: tham số được cập nhật, bộ nhớ, dữ liệu cần, tốc độ, rủi ro. Thành phần: tác động ở đâu, bỏ đi thì sao. Độ đo: đo gì, đơn vị, cao hay thấp là tốt, điểm yếu.</p>')
# index
out.append('<div class="toc box"><b>Mục lục</b>')
for pid, title, items in parts:
    out.append(f'<br><b><a href="#{pid}">{title}</a></b><br>' + ' · '.join(f'<a href="#{it["id"]}">{it["title"]}</a>{pg(it["id"])}' for it in items))
out.append('</div>')
for k, (pid, title, items) in enumerate(parts):
    out.append(f'<h2 id="{pid}" class="pb">{title}</h2>' if k else f'<h2 id="{pid}">{title}</h2>')
    for it in items:
        out.append('<div class="it">')
        out.append(f'<h3 id="{it["id"]}">{it["title"]}</h3>')
        out.append('<p class="lk"><b>Đề có thể hỏi:</b> ' + ' · '.join(f'<i>{a}</i>' for a in it["asks"]) + '</p>')
        rows = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in it["rows"])
        out.append('<table class="t cmp"><tr>' + ''.join(f'<th>{h}</th>' for h in it["head"]) + '</tr>' + rows + '</table>')
        out.append(f'<p class="kl"><b>Chốt:</b> {it["chot"]}</p>')
        if it["lk"]:
            out.append(f'<p class="lk">Liên hệ: {it["lk"]}</p>')
        out.append('</div>')
print('\n'.join(out))
