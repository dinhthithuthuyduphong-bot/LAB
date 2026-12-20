"""Sinh lời giải chi tiết Bài 6, 7, 8 theo phong cách file Buoi_x_Giai_Chi_Tiet.docx.
Mọi phép nhân được viết đầy đủ; số do chương trình tính nên không sai số học.
Xuất: HTML fragment (stdout)."""
import math, sys

WQ = [[0.76, 0.37, 0.47], [0.61, 0.24, 0.8], [0.4, 0.98, 0.12], [0.7, 0.37, 0.16]]
WK = [[0.45, 0.54, 0.22], [0.43, 0.66, 0.36], [0.86, 0.72, 0.22], [0.64, 0.46, 0.35]]
WV = [[0.5, 0.4, 0.42], [0.33, 0.29, 0.8], [0.04, 0.67, 0.09], [0.8, 0.81, 0.05]]
WE4 = {"Tôi": [0.5, 0.54, 0.26, 0.33], "thích": [0.16, 0.37, 0.78, 0.26], "ghét": [0.75, 0.37, 0.78, 0.46],
       "bạn": [0.47, 0.88, 0.8, 0.26], "vừa": [0.48, 0.3, 0.56, 0.79]}
TOK = ["Hello", "It's", "me", "you're", "looking", "for"]
WEG = [[0.95, 0.93, 0.87, 0.26], [0.56, 0.32, 0.41, 0.47], [1, 0.12, 0.32, 0.48],
       [0.38, 0.87, 0.47, 0.84], [0.91, 0.89, 0.9, 0.44], [0.52, 0.66, 0.41, 0.69]]
WO = [[0.06, 0.72, 0.73, 0.58, 0.59, 0.15], [0.95, 0, 0.06, 0.18, 0.62, 0.64], [0.96, 0.45, 0.91, 0.62, 0.18, 0.95]]
SOFT = [0.29, 0.33, 0.88]
OUT6 = [[0.4, 0.35, 0.17], [0.13, 0.21, 0.9]]


def g(x):  # số đầu vào: viết gọn như đề (0.5, 0.54)
    return f"{x:g}"


def f4(x):
    return f"{x:.4f}"


def f6(x):
    return f"{x:.6f}"


def vec(v, fmt=f6):
    return "[" + ", ".join(fmt(x) for x in v) + "]"


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mulrow(e, W):  # e (1×4) · W (4×3)
    return [sum(e[i] * W[i][j] for i in range(len(e))) for j in range(len(W[0]))]


def expand(a, b, fa=g, fb=g):
    return " + ".join(f"{fa(x)}×{fb(y)}" for x, y in zip(a, b))


H = []
w = H.append


def mat_table(name, M, rowlabels=None, collabels=None):
    s = f'<table class="m"><caption>{name}</caption>'
    if collabels:
        s += "<tr><th></th>" + "".join(f"<th>{c}</th>" for c in collabels) + "</tr>"
    for i, r in enumerate(M):
        lab = f"<th>{rowlabels[i]}</th>" if rowlabels else ""
        s += "<tr>" + lab + "".join(f"<td>{g(x)}</td>" for x in r) + "</tr>"
    return s + "</table>"


def qkv_block(label, e, names=("Q", "K", "V"), Ws=(WQ, WK, WV), digits=f4):
    out = {}
    for nm, W in zip(names, Ws):
        r = mulrow(e, W)
        out[nm] = r
        w(f'<p class="sub"><b>{nm}_{label}</b> = e_{label} × W{nm}</p><ul class="calc">')
        for j in range(3):
            col = [W[i][j] for i in range(4)]
            w(f"<li>cột {j+1}: {expand(e, col)} = {digits(r[j])}</li>")
        w(f"</ul><p class='res'>{nm}_{label} = {vec(r, digits)}</p>")
    return out


def softmax(z):
    m = [math.exp(x) for x in z]
    s = sum(m)
    return m, s, [x / s for x in m]


# ======================================================================
# BÀI 6
# ======================================================================
w('<section class="ex" id="bai6">')
w('<h2>BÀI 6 – BERT: PHÂN LOẠI CẢM XÚC BẰNG VECTOR [CLS]</h2>')
w('<h3>Dữ liệu đề bài</h3>')
w('<p>Câu đầu vào: "Tôi thích bạn". Ma trận WE, WQ, WK, WV giống Buổi 4 (đề chỉ chép WQ, WK, WV; WE là ảnh, lấy đúng WE của Buổi 4).</p>')
w('<div class="mats">' + mat_table("WE (hàng cần dùng)", [WE4["Tôi"], WE4["thích"], WE4["bạn"]], ["Tôi", "thích", "bạn"])
  + mat_table("WQ (4×3)", WQ) + mat_table("WK (4×3)", WK) + mat_table("WV (4×3)", WV)
  + mat_table("Ma trận output (2×3)", OUT6, ["hàng 1", "hàng 2"]) + "</div>")
w('<p><b>Câu hỏi:</b> (1) Padding câu input với một vector CLS = [1, 1, 1, 1]. Tính vector embedding e<sub>CLS</sub> của CLS. '
  '(2) Đưa e<sub>CLS</sub> qua ma trận output để tính sentiment. Câu được gán nhãn <b>positive</b>, hãy tính loss.</p>')
w('<h3>Phần 1: Quy chuẩn</h3>')
w('<p><b>1.1. Tư duy cốt lõi.</b> Đây là cách fine-tune BERT cho phân loại câu: thêm token [CLS] vào đầu câu. Qua self-attention, [CLS] "nhìn" mọi từ trong câu nên vector ngữ cảnh của nó tóm tắt cả câu. '
  'Bài làm y hệt Buổi 4 nhưng với 4 token (CLS, Tôi, thích, bạn) và <b>query là CLS</b>. Sau đó nhân với ma trận output 2×3 ra 2 điểm (positive, negative), softmax, loss = −log p(positive).</p>')
w('<p><b>1.2. Quy ước (ghi rõ khi làm bài).</b></p><ul>'
  '<li>"Vector CLS = [1,1,1,1]" có 4 số, đúng bằng số chiều embedding, nên hiểu là <b>embedding x<sub>CLS</sub> = [1, 1, 1, 1]</b> (không phải one-hot 5 chiều).</li>'
  '<li>Đề không nói hàng nào là positive: chọn <b>hàng 1 = positive, hàng 2 = negative</b> (thứ tự liệt kê thông thường). Cuối bài có ghi kết quả nếu chọn ngược lại.</li>'
  '<li>Chia √d<sub>K</sub> với d<sub>K</sub> = 3. Softmax chỉ trên 4 token của câu đã đệm.</li>'
  '<li>Loss dùng −LN (ghi thêm −LOG₁₀).</li></ul>')
w('<h3>Phần 2: Lời giải</h3>')
w('<h4>Bước 1 – Embedding X (4 token × 4)</h4>')
X6 = {"CLS": [1, 1, 1, 1], "Tôi": WE4["Tôi"], "thích": WE4["thích"], "bạn": WE4["bạn"]}
w('<ul class="calc">' + "".join(f"<li>X_{k} = {vec(v, g)}</li>" for k, v in X6.items()) + "</ul>")
w('<h4>Bước 2 – q, k, v của CLS</h4><p>Vì e = [1, 1, 1, 1] nên e × W chính là <b>tổng từng cột</b> của W.</p>')
cls = qkv_block("CLS", X6["CLS"])
w('<h4>Bước 3 – k, v của Tôi, thích, bạn (giống Buổi 4)</h4>')
kv6 = {}
for t in ["Tôi", "thích", "bạn"]:
    kv6[t] = qkv_block(t, X6[t], names=("K", "V"), Ws=(WK, WV))
w('<p class="note">Chỉ cần K và V của các từ (Q của chúng không dùng vì đề chỉ hỏi vector của CLS).</p>')
w('<h4>Bước 4 – Điểm q<sub>CLS</sub> · k và chia √3</h4><ul class="calc">')
order = ["CLS", "Tôi", "thích", "bạn"]
Ks = {"CLS": cls["K"], **{t: kv6[t]["K"] for t in ["Tôi", "thích", "bạn"]}}
Vs = {"CLS": cls["V"], **{t: kv6[t]["V"] for t in ["Tôi", "thích", "bạn"]}}
sc = []
for t in order:
    d = dot(cls["Q"], Ks[t])
    sc.append(d / math.sqrt(3))
    w(f"<li>q_CLS·k_{t} = {expand(cls['Q'], Ks[t], f4, f4)} = {f6(d)}; chia sqrt(3) → {f6(d/math.sqrt(3))}</li>")
w("</ul>")
ex, s, a = softmax(sc)
w('<h4>Bước 5 – Softmax (attention score)</h4><ul class="calc">'
  f"<li>EXP = {vec(ex)}, tổng = {f6(s)}</li><li>α = {vec(a)}</li></ul>")
w('<h4>Bước 6 – e<sub>CLS</sub> = Σ α · v</h4><ul class="calc">')
z = [sum(a[i] * Vs[t][j] for i, t in enumerate(order)) for j in range(3)]
for j in range(3):
    w(f"<li>cột {j+1}: " + " + ".join(f"{f6(a[i])}×{f4(Vs[t][j])}" for i, t in enumerate(order)) + f" = {f6(z[j])}</li>")
w(f"</ul><p class='res'>e_CLS = {vec(z)}</p>")
w('<h4>Bước 7 – Logit = Output × e<sub>CLS</sub>, softmax, loss</h4><ul class="calc">')
lg = [dot(r, z) for r in OUT6]
for nm, r, v in zip(["positive (hàng 1)", "negative (hàng 2)"], OUT6, lg):
    w(f"<li>{nm} = {expand(r, z, g, f6)} = {f6(v)}</li>")
ex2, s2, p2 = softmax(lg)
w(f"<li>EXP = {vec(ex2)}, tổng = {f6(s2)}</li><li>p(positive) = {f6(ex2[0])} / {f6(s2)} = {f6(p2[0])}; p(negative) = {f6(p2[1])}</li></ul>")
w(f"<p class='ans'>Đáp số: e_CLS = {vec(z)}; loss = −LN({f6(p2[0])}) = <b>{f6(-math.log(p2[0]))}</b> "
  f"(−LOG₁₀ = {f6(-math.log10(p2[0]))}). Mô hình đang nghiêng về negative ({f6(p2[1])}) nên huấn luyện sẽ chỉnh lại. "
  f"Nếu chọn hàng 2 = positive: loss = −LN({f6(p2[1])}) = {f6(-math.log(p2[1]))}.</p>")
w('<table class="t"><tr><th>Key</th><th>q·k/√3</th><th>EXP</th><th>α</th><th>α·v</th></tr>')
for i, t in enumerate(order):
    w(f"<tr><td>{t}</td><td>{f6(sc[i])}</td><td>{f6(ex[i])}</td><td>{f6(a[i])}</td><td>{vec([a[i]*x for x in Vs[t]])}</td></tr>")
w(f"<tr><td>Tổng</td><td></td><td>{f6(s)}</td><td>1</td><td>{vec(z)}</td></tr></table>")
w("</section>")

# ======================================================================
# BÀI 7
# ======================================================================
emb = {t: WEG[i] for i, t in enumerate(TOK)}
w('<section class="ex" id="bai7">')
w('<h2>BÀI 7 – BK-GPT: INSTRUCTION TUNING, HARD PROMPT VÀ SOFT PROMPT</h2>')
w('<h3>Dữ liệu đề bài</h3>')
w('<p>Train BK-GPT dạng instruction-tuning để khi nhận prompt "Hello" thì trả lời "It\'s me you\'re looking for?". Từ điển 6 token theo thứ tự: Hello, It\'s, me, you\'re, looking, for.</p>')
w('<div class="mats">' + mat_table("WE (6×4)", WEG, TOK) + mat_table("WQ (4×3)", WQ) + mat_table("WK (4×3)", WK)
  + mat_table("WV (4×3)", WV) + mat_table("Output matrix W_O (3×6)", WO, None, TOK) + "</div>")
w('<p><b>Câu hỏi:</b> (1) Tính loss của từ đầu tiên được xuất ra ngay sau khi nhận Input. (2) Tính loss của từ thứ hai. '
  '(3) Tính lại loss câu 1 nếu hệ thống xử lý một vector soft prompt thay cho chuỗi hard prompt: [0.29, 0.33, 0.88].</p>')
w('<h3>Phần 1: Quy chuẩn</h3>')
w('<p><b>1.1. Tư duy cốt lõi.</b> GPT sinh từ tiếp theo bằng vị trí "đang chờ sinh". Bài giải mẫu (Siles/7_Exercises_GPT_Explaination, là bài làm của một học viên, không phải đáp án chính thức) '
  'thêm một token MASK sau input làm chỗ sinh từ. Vị trí MASK dùng self-attention nhìn các token trước nó và chính nó, được vector z; '
  'logit = W_Oᵀ · z (6 số, mỗi số cho một token); softmax; loss = −log p(token đúng).</p>')
w('<p><b>1.2. Quy ước (theo bài giải mẫu).</b></p><ul>'
  '<li>MASK = <b>vector 0</b> ⇒ e = q = k = v = 0. Khác Buổi 5 (Thầy dùng toàn 1). Ghi rõ quy ước khi làm bài.</li>'
  '<li>Vì q<sub>MASK</sub> = 0 nên mọi điểm q·k = 0 ⇒ softmax chia đều. Không cần tính Q của các token khác.</li>'
  '<li>Bài giải mẫu ghi "−ln" nhưng số 0.9223 thực ra là <b>−LOG₁₀</b>. Ở đây ghi −LOG₁₀ (kèm −LN).</li>'
  '<li>Logit của token j = Σ<sub>i</sub> z<sub>i</sub> × W_O[i][j] (lấy <b>cột j</b> của W_O).</li></ul>')
w('<h3>Phần 2: Lời giải</h3>')


def logits_of(zv):
    return [sum(zv[i] * WO[i][j] for i in range(3)) for j in range(6)]


def logit_block(zv, target, title):
    lg = logits_of(zv)
    w(f'<h4>{title}</h4><ul class="calc">')
    for j, t in enumerate(TOK):
        col = [WO[i][j] for i in range(3)]
        w(f"<li>logit({t}) = {expand(zv, col, f6, g)} = {f6(lg[j])}</li>")
    ex, s, p = softmax(lg)
    w("</ul>")
    w('<table class="t"><tr><th>Token</th><th>logit</th><th>EXP</th><th>softmax</th><th>đúng?</th></tr>')
    ti = TOK.index(target)
    for j, t in enumerate(TOK):
        w(f"<tr><td>{t}</td><td>{f6(lg[j])}</td><td>{f6(ex[j])}</td><td>{f6(p[j])}</td><td>{'1' if j == ti else '0'}</td></tr>")
    w(f"<tr><td>Tổng</td><td></td><td>{f6(s)}</td><td>1</td><td></td></tr></table>")
    pr = p[ti]
    best = TOK[max(range(6), key=lambda j: p[j])]
    return pr, best, ex[ti], s


w('<h4>Bước 1 – v của Hello và It\'s (V = e × WV)</h4>')
vH = qkv_block("Hello", emb["Hello"], names=("V",), Ws=(WV,))["V"]
vI = qkv_block("It's", emb["It's"], names=("V",), Ws=(WV,))["V"]
vM = qkv_block("me", emb["me"], names=("V",), Ws=(WV,))["V"]
w('<p class="note">Bài giải mẫu có tính cả q, k của Hello (q = [1.8193, 1.5235, 1.3365]; chép nhầm q₃ thành 1.5235), nhưng vì q<sub>MASK</sub> = 0 nên các số này không ảnh hưởng kết quả.</p>')

w('<h4>Câu 1 – Input "Hello", từ cần sinh: "It\'s"</h4>')
w('<ul class="calc"><li>Chuỗi: Hello, MASK. q_MASK = 0 ⇒ điểm = [q_MASK·k_Hello, q_MASK·k_MASK] = [0, 0].</li>'
  '<li>Softmax([0, 0]) = [0.5, 0.5].</li>')
z1 = [0.5 * vH[j] + 0.5 * 0 for j in range(3)]
w("<li>z = 0.5 × v_Hello + 0.5 × v_MASK(=0):</li>")
for j in range(3):
    w(f"<li>cột {j+1}: 0.5×{f4(vH[j])} + 0.5×0 = {f6(z1[j])}</li>")
w(f"</ul><p class='res'>z = {vec(z1)}</p>")
p, best, e_t, s = logit_block(z1, "It's", "Logit = W_Oᵀ · z, softmax")
L7_1 = -math.log10(p)
w(f"<p class='ans'>p(It's) = {f6(e_t)} / {f6(s)} = {f6(p)}; loss = −LOG₁₀({f6(p)}) = <b>{f6(L7_1)}</b> (−LN = {f6(-math.log(p))}). Mô hình đoán \"{best}\" nên sai.</p>")

w('<h4>Câu 2 – Input "Hello It\'s", từ cần sinh: "me"</h4>')
z2 = [(vH[j] + vI[j]) / 3 for j in range(3)]
w('<ul class="calc"><li>Chuỗi: Hello, It\'s, MASK. q_MASK = 0 ⇒ điểm [0, 0, 0] ⇒ α = [1/3, 1/3, 1/3].</li>'
  "<li>z = (v_Hello + v_It's + 0) / 3:</li>")
for j in range(3):
    w(f"<li>cột {j+1}: ({f4(vH[j])} + {f4(vI[j])} + 0) / 3 = {f6(z2[j])}</li>")
w(f"</ul><p class='res'>z = {vec(z2)}</p>")
p, best, e_t, s = logit_block(z2, "me", "Logit, softmax")
w(f"<p class='ans'>p(me) = {f6(e_t)} / {f6(s)} = {f6(p)}; loss = −LOG₁₀({f6(p)}) = <b>{f6(-math.log10(p))}</b> (−LN = {f6(-math.log(p))}). Khớp đáp số 0.7828 của bài giải mẫu. Mô hình đoán \"{best}\".</p>")

w('<h4>Câu 3 – Soft prompt [0.29, 0.33, 0.88] thay cho hard prompt</h4>')
w('<p>Soft prompt là vector học được, đưa thẳng vào mô hình (không ứng với từ nào). Theo bài giải mẫu, dùng trực tiếp làm z: z = [0.29, 0.33, 0.88].</p>')
p, best, e_t, s = logit_block(SOFT, "It's", "Logit = W_Oᵀ · soft prompt, softmax")
w(f"<p class='ans'>p(It's) = {f6(p)}; loss = −LOG₁₀({f6(p)}) = <b>{f6(-math.log10(p))}</b> (−LN = {f6(-math.log(p))}), thấp hơn {f6(L7_1)} của hard prompt: soft prompt được tối ưu bằng gradient nên có thể tốt hơn chuỗi chữ do người viết.</p>")
w("</section>")

# ======================================================================
# BÀI 8
# ======================================================================
w('<section class="ex" id="bai8">')
w('<h2>BÀI 8 – BK-GPT v2: CAUSAL MASK VÀ "LAST TOKEN"</h2>')
w('<h3>Dữ liệu đề bài</h3>')
w('<p>Cùng ma trận với Bài 7 (WE 6×4, WQ, WK, WV 4×3, W_O 3×6). Cặp input – output: Hello – It\'s me you\'re looking for.</p>')
w('<p><b>Câu hỏi:</b> (1) Vòng đầu, che toàn bộ output: <i>Hello – MASK MASK MASK MASK MASK</i>. Tính attention vector của <b>token cuối</b>, dùng nó sinh từ đầu tiên và tính loss. '
  '(2) Tính loss của từ thứ hai và thứ ba (sau khi đã sinh từ đầu), vẫn dùng token cuối như câu 1, <b>áp causal mask</b>. '
  '(3) Tính lại câu 1 nếu dùng soft prompt [0.29, 0.33, 0.88]. (4) Làm lại câu 1 và câu 3 nếu cặp input–output là &lt;Hello. It\'s&gt; – &lt;me you\'re looking for&gt;.</p>')
w('<h3>Phần 1: Quy chuẩn</h3>')
w('<p><b>Bài này chưa có lời giải trên lớp.</b> Giả thiết (ghi vào bài làm):</p><ul>'
  '<li>MASK = vector 0 (giống bài giải mẫu Bài 7) ⇒ q = k = v = 0.</li>'
  '<li>Mỗi lần sinh xong một từ thì thay MASK đầu tiên bằng từ đó; độ dài chuỗi luôn là 6.</li>'
  '<li>Loss −LOG₁₀ (kèm −LN).</li></ul>')
w('<p><b>Tư duy cốt lõi.</b> Causal mask: vị trí i chỉ nhìn các vị trí j ≤ i. Token cuối (vị trí 6) được nhìn <b>cả 6 vị trí</b>, nên mask không loại cột nào ở hàng này. '
  'Token cuối là MASK ⇒ q = 0 ⇒ mọi điểm = 0 ⇒ trọng số chia đều <b>1/6</b>. MASK có v = 0 nên chỉ token thật đóng góp: <b>z = (tổng v của token thật) / 6</b>. '
  'Causal mask thật sự "làm việc" ở các hàng phía trước (chỉ nhìn bên trái), nhưng đề chỉ cần hàng của token cuối.</p>')
w('<h3>Phần 2: Lời giải</h3>')
w(f"<p>Dùng lại v từ Bài 7: v_Hello = {vec(vH, f4)}, v_It's = {vec(vI, f4)}, v_me = {vec(vM, f4)}.</p>")
rows8 = []


def causal_case(title, tokens, target):
    real = [t for t in tokens if t != "MASK"]
    vs = {"Hello": vH, "It's": vI, "me": vM}
    zv = [sum(vs[t][j] for t in real) / 6 for j in range(3)]
    w(f"<h4>{title}</h4><ul class='calc'><li>Chuỗi: {' '.join(tokens)}. Hàng token cuối: điểm = [0, 0, 0, 0, 0, 0] ⇒ α = [1/6 × 6].</li>")
    for j in range(3):
        w(f"<li>cột {j+1}: (" + " + ".join(f4(vs[t][j]) for t in real) + f") / 6 = {f6(zv[j])}</li>")
    w(f"</ul><p class='res'>z = {vec(zv)}</p>")
    p, best, e_t, s = logit_block(zv, target, "Logit, softmax")
    w(f"<p class='ans'>p({target}) = {f6(p)}; loss = −LOG₁₀ = <b>{f6(-math.log10(p))}</b> (−LN = {f6(-math.log(p))}). Mô hình đoán \"{best}\".</p>")
    return zv, p


z, p = causal_case("Câu 1 – Hello MASK×5, từ cần sinh: \"It's\"", ["Hello"] + ["MASK"] * 5, "It's")
rows8.append(("1", "Hello MASK×5", z, "It's", p))
z, p = causal_case("Câu 2 – từ thứ hai: Hello It's MASK×4, cần sinh \"me\"", ["Hello", "It's"] + ["MASK"] * 4, "me")
rows8.append(("2 · từ 2", "Hello It's MASK×4", z, "me", p))
z, p = causal_case("Câu 2 – từ thứ ba: Hello It's me MASK×3, cần sinh \"you're\"", ["Hello", "It's", "me"] + ["MASK"] * 3, "you're")
rows8.append(("2 · từ 3", "Hello It's me MASK×3", z, "you're", p))
w('<h4>Câu 3 – Soft prompt [0.29, 0.33, 0.88], cần sinh "It\'s"</h4><p>Giống Bài 7 câu 3 (dùng thẳng soft prompt làm z).</p>')
p, best, e_t, s = logit_block(SOFT, "It's", "Logit, softmax")
w(f"<p class='ans'>loss = −LOG₁₀({f6(p)}) = <b>{f6(-math.log10(p))}</b>.</p>")
rows8.append(("3", "soft prompt", SOFT, "It's", p))
w('<h4>Câu 4 – Cặp mới &lt;Hello. It\'s&gt; – &lt;me you\'re looking for&gt;</h4>')
w("<p><b>Làm lại câu 1:</b> input có 2 token, output 4 từ ⇒ chuỗi Hello It's MASK×4, từ cần sinh đầu tiên là \"me\". Đây đúng là phép tính \"từ thứ hai\" ở câu 2 ⇒ cùng z và cùng loss.</p>")
z = rows8[1][2]
p_me = rows8[1][4]
w(f"<p class='ans'>loss = <b>{f6(-math.log10(p_me))}</b>.</p>")
rows8.append(("4 · câu 1", "Hello It's MASK×4", z, "me", p_me))
w("<p><b>Làm lại câu 3:</b> soft prompt thay cho cả input, nhưng từ cần sinh giờ là \"me\" (đọc p(me) ở cùng bảng softmax của soft prompt).</p>")
lg = logits_of(SOFT)
ex, s, pp = softmax(lg)
pme = pp[TOK.index("me")]
w(f"<p class='ans'>p(me) = {f6(ex[2])} / {f6(s)} = {f6(pme)}; loss = −LOG₁₀ = <b>{f6(-math.log10(pme))}</b> (−LN = {f6(-math.log(pme))}).</p>")
rows8.append(("4 · câu 3", "soft prompt", SOFT, "me", pme))
w('<h4>Bảng tổng hợp Bài 8</h4><table class="t"><tr><th>Câu</th><th>Chuỗi đầu vào</th><th>z</th><th>Từ cần đoán</th><th>p</th><th>Loss −LOG₁₀</th><th>Loss −LN</th></tr>')
for c, inp, zz, t, pr in rows8:
    w(f"<tr><td>{c}</td><td>{inp}</td><td>{vec(zz)}</td><td>{t}</td><td>{f6(pr)}</td><td>{f6(-math.log10(pr))}</td><td>{f6(-math.log(pr))}</td></tr>")
w("</table>")
w(f"<p class='note'><b>Nhận xét để viết vào bài:</b> so với Bài 7 (z = v/2, loss {f6(L7_1)}), thêm 4 MASK làm z nhỏ đi 3 lần, các logit gần nhau hơn, phân bố phẳng hơn nên loss lại thấp hơn. "
  "Không phải mô hình \"hiểu\" tốt hơn: phân bố gần đều thì không từ nào bị phạt nặng. Ở mọi bước mô hình vẫn đoán \"Hello\" (chưa train).</p>")
w("</section>")

sys.stdout.write("\n".join(H))
