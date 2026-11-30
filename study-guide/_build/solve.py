"""Reference computations for the study guide: re-derive the class answers (buổi 1-5, GPT exercise)
to validate the method, then solve the new practice problems used in quiz.html.
Prints JSON with every intermediate value the quiz solutions show."""
import json, math
import numpy as np

np.set_printoptions(precision=6, suppress=True)
OUT = {}

# ---------------- shared matrices (buổi 4/5, GPT exercise) ----------------
WE = np.array([[0.5, 0.54, 0.26, 0.33], [0.16, 0.37, 0.78, 0.26], [0.75, 0.37, 0.78, 0.46],
               [0.47, 0.88, 0.8, 0.26], [0.48, 0.3, 0.56, 0.79]])
WQ = np.array([[0.76, 0.37, 0.47], [0.61, 0.24, 0.8], [0.4, 0.98, 0.12], [0.7, 0.37, 0.16]])
WK = np.array([[0.45, 0.54, 0.22], [0.43, 0.66, 0.36], [0.86, 0.72, 0.22], [0.64, 0.46, 0.35]])
WV = np.array([[0.5, 0.4, 0.42], [0.33, 0.29, 0.8], [0.04, 0.67, 0.09], [0.8, 0.81, 0.05]])


def softmax(z):
    z = np.asarray(z, float); e = np.exp(z - z.max()); return e / e.sum()


def attn(X, qi, mask=None):
    """Self-attention output for query row qi of X (rows = tokens). Returns dict of intermediates."""
    Q, K, V = X @ WQ, X @ WK, X @ WV
    s = K @ Q[qi]
    n = s / math.sqrt(3)
    if mask is not None:
        n = np.where(mask, n, -np.inf)
    a = softmax(n)
    z = a @ V
    return dict(Q=Q, K=K, V=V, score=s, norm=n, a=a, z=z)


# ---------- check buổi 4 (z of "Tôi") ----------
vocab4 = ["Tôi", "thích", "ghét", "bạn", "vừa"]
E4 = {w: WE[i] for i, w in enumerate(vocab4)}
for sent, expect in [("Tôi thích bạn", [0.660384, 1.013781, 0.761776]),
                     ("Tôi ghét bạn", [0.802231, 1.150033, 0.813874]),
                     ("Tôi vừa thích vừa ghét", [0.838882, 1.163355, 0.584211])]:
    X = np.array([E4[w] for w in sent.split()])
    z = attn(X, 0)["z"]
    assert np.allclose(z, expect, atol=2e-5), (sent, z)
print("buổi 4 reproduced")

# ---------- check buổi 5 (MLM, mask 'like', [MASK] = all-ones one-hot) ----------
vocab5 = ["I", "like", "you", "hate", "and"]
Wy = np.array([[0.39, 0.25, 0.2], [0.29, 0.13, 0.36], [0.59, 0.65, 0.89], [0.34, 0.23, 0.21], [0.44, 0.91, 0.95]])
MASK = WE.sum(axis=0)
X = np.array([WE[0], MASK, WE[2]])
r = attn(X, 1)
p = softmax(Wy @ r["z"])
assert abs(-math.log(p[1]) - 7.129062) < 1e-4, -math.log(p[1])
print("buổi 5 reproduced")

# ---------- check buổi 2 (RNN) ----------
wxh = np.array([[0.287027, 0.84606, 0.572392, 0.486813], [0.902874, 0.871522, 0.691079, 0.18998],
                [0.537524, 0.09224, 0.558159, 0.491528]])
whh = np.array([[0.427043, 0.17, 0.23], [0.33, 0.12, 0.4], [0.8, 0.66, 0.9]])
b = np.full(3, 0.567001)
why = np.array([[0.37168, 0.974829459, 0.830034886], [0.39141, 0.282585823, 0.659835709],
                [0.64985, 0.09821557, 0.334287084], [0.91266, 0.32581642, 0.144630018]])
oh = {c: np.eye(4)[i] for i, c in enumerate("helo")}


def rnn_step(x, h):
    pre = wxh @ x + whh @ h + b
    hn = np.tanh(pre)
    s = why @ hn
    return pre, hn, s, softmax(s)


_, h1, _, y1 = rnn_step(oh["h"], np.zeros(3))
_, h2, _, y2 = rnn_step(oh["e"], h1)
assert abs(-math.log2(y1[1]) - math.log2(y2[2]) - 4.993867) < 1e-4
print("buổi 2 reproduced")

# ---------- check GPT exercise Q1 (Hello + MASK, MASK = zero vector, log10) ----------
WE6 = np.array([[0.95, 0.93, 0.87, 0.26], [0.56, 0.32, 0.41, 0.47], [1, 0.12, 0.32, 0.48],
                [0.38, 0.87, 0.47, 0.84], [0.91, 0.89, 0.9, 0.44], [0.52, 0.66, 0.41, 0.69]])
WO = np.array([[0.06, 0.72, 0.73, 0.58, 0.59, 0.15], [0.95, 0, 0.06, 0.18, 0.62, 0.64],
               [0.96, 0.45, 0.91, 0.62, 0.18, 0.95]])
vocab6 = ["Hello", "It's", "me", "you're", "looking", "for"]
X = np.array([WE6[0], np.zeros(4)])
r = attn(X, 1)
logit = WO.T @ r["z"]
p = softmax(logit)
assert abs(-math.log10(p[1]) - 0.9223) < 2e-4, -math.log10(p[1])
print("GPT exercise Q1 reproduced (log10)")

# ====================== NEW PRACTICE PROBLEMS ======================

# P1: char LM by prefix counting
corpus = ["an"] * 4 + ["anh"] * 3 + ["ang"] * 1 + ["em"] * 2
rand = [35, 72, 91, 55, 93, 40, 66, 15, 88, 75, 30, 50]


def next_dist(prefix):
    m = [w for w in corpus if w.startswith(prefix)]
    cnt = {}
    for w in m:
        c = w[len(prefix)] if len(w) > len(prefix) else "eos"
        cnt[c] = cnt.get(c, 0) + 1
    return len(m), sorted(cnt.items(), key=lambda kv: -kv[1])


steps, words, prefix, k = [], [], "", 0
while len(words) < 3:
    n, dist = next_dist(prefix)
    x = rand[k]; k += 1
    cum, choice = 0, None
    for c, cnum in dist:
        cum += cnum / n * 100
        if x <= cum + 1e-9:
            choice = c; break
    steps.append(dict(prefix=prefix or "(rỗng)", n=n, dist=[(c, f"{cn}/{n}") for c, cn in dist], x=x, choice=choice))
    if choice == "eos":
        words.append(prefix); prefix = ""
    else:
        prefix += choice
OUT["P1"] = dict(steps=steps, words=words, used=k)

# P2: RNN with buổi-2 weights on "ell": x1=e (target l), teacher forcing x2=l (target l)
pre1, h1, s1, y1 = rnn_step(oh["e"], np.zeros(3))
pre2, h2, s2, y2 = rnn_step(oh["l"], h1)
OUT["P2"] = dict(pre1=pre1, h1=h1, s1=s1, y1=y1, pred1="helo"[int(y1.argmax())], L1=-math.log2(y1[2]),
                 pre2=pre2, h2=h2, s2=s2, y2=y2, pred2="helo"[int(y2.argmax())], L2=-math.log2(y2[2]),
                 total=-math.log2(y1[2]) - math.log2(y2[2]))
# non-teacher forcing variant: x2 = argmax of step 1
x2 = oh["helo"[int(y1.argmax())]]
pre2n, h2n, s2n, y2n = rnn_step(x2, h1)
OUT["P2"].update(nt_x2="helo"[int(y1.argmax())], nt_h2=h2n, nt_y2=y2n, nt_L2=-math.log2(y2n[2]),
                 nt_total=-math.log2(y1[2]) - math.log2(y2n[2]))

# P3: dot-product attention in seq2seq (small numbers)
H = np.array([[0.2, 0.5, 0.1], [0.6, 0.1, 0.4], [0.3, 0.8, 0.7]])
s_dec = np.array([0.5, 0.9, 0.2])
sc = H @ s_dec; al = softmax(sc); ctx = al @ H
OUT["P3"] = dict(scores=sc, alpha=al, ctx=ctx, concat=np.concatenate([s_dec, ctx]))

# P4: z of "bạn" in "Tôi thích bạn" (buổi-4 matrices)
X = np.array([E4[w] for w in "Tôi thích bạn".split()])
r = attn(X, 2)
OUT["P4"] = {k: v for k, v in r.items()}
OUT["P4"]["expS"] = np.exp(r["norm"])

# P5: MLM on sentence (2) "I hate you", mask "hate", [MASK] = all-ones, loss = -ln
X = np.array([WE[0], MASK, WE[2]])
r = attn(X, 1)
lg = Wy @ r["z"]; p = softmax(lg)
OUT["P5"] = dict(Xmask=MASK, Q=r["Q"], K=r["K"], V=r["V"], norm=r["norm"], a=r["a"], z=r["z"], logits=lg, p=p,
                 loss_ln=-math.log(p[3]), loss_log10=-math.log10(p[3]), pred=vocab5[int(p.argmax())])
# note: masked sentence is identical to sentence (1) with 'like' masked -> same z; only the label changes

# P6: BERT sentiment with [CLS] = [1,1,1,1] prepended to "Tôi thích bạn"; Wout rows = (positive, negative)
Wout = np.array([[0.4, 0.35, 0.17], [0.13, 0.21, 0.9]])
X = np.array([[1, 1, 1, 1.0]] + [E4[w] for w in "Tôi thích bạn".split()])
r = attn(X, 0)
lg = Wout @ r["z"]; p = softmax(lg)
OUT["P6"] = dict(Q=r["Q"], K=r["K"], V=r["V"], score=r["score"], norm=r["norm"], a=r["a"], z=r["z"], logits=lg, p=p,
                 loss_ln=-math.log(p[0]), loss_log10=-math.log10(p[0]))

# P7: BK-GPT exercise 2 Q1: "Hello MASK×5", causal mask, last token, MASK = zero vector
X = np.array([WE6[0]] + [np.zeros(4)] * 5)
mask = np.ones(6, bool)  # last token sees every position j <= 5
r = attn(X, 5, mask)
lg = WO.T @ r["z"]; p = softmax(lg)
OUT["P7"] = dict(V0=r["V"][0], a=r["a"], z=r["z"], logits=lg, p=p, loss_log10=-math.log10(p[1]), loss_ln=-math.log(p[1]))
# Q3 soft prompt [0.29,0.33,0.88] used directly as attention vector (as in the class solution)
sp = np.array([0.29, 0.33, 0.88]); lg = WO.T @ sp; p = softmax(lg)
OUT["P7"].update(sp_logits=lg, sp_p=p, sp_loss_log10=-math.log10(p[1]), sp_loss_ln=-math.log(p[1]))

# P8: LoRA numbers
d, k, rr = 4096, 4096, 8
OUT["P8"] = dict(full=d * k, lora=rr * (d + k), ratio=rr * (d + k) / (d * k),
                 mf=dict(full=400 * 10, lora=400 * 3 + 3 * 10))
W0 = np.array([[1, 0, 2], [0, 1, 1]], float)  # 2x3 (d_out x d_in)
Bm = np.array([[0.5], [-1.0]])  # 2x1
Am = np.array([[2.0, 0.0, 1.0]])  # 1x3
x = np.array([1.0, 2.0, -1.0])
alpha, rank = 2.0, 1
dW = Bm @ Am
h0 = W0 @ x; h = (W0 + alpha / rank * dW) @ x
OUT["P8"].update(dW=dW, h0=h0, h=h)

# P9: causal + padding mask: tokens [We, love, NLP, PAD], query = love (i=1), d_k=2, add -10000
q = np.array([0.6, -0.2])
Kp = np.array([[0.3, 0.8], [0.5, -0.4], [0.9, 0.1], [0.2, 0.2]])
Vp = np.array([[1.0, 0.0], [0.0, 1.0], [0.5, 0.5], [0.3, 0.3]])
raw = Kp @ q / math.sqrt(2)
keep = np.array([1, 1, 0, 0])
fin = raw + (-10000) * (1 - keep)
a = softmax(fin)
OUT["P9"] = dict(dot=Kp @ q, raw=raw, final=fin, a=a, z=a @ Vp)

# P10: cross-entropy / perplexity of a 4-token prediction
probs = [0.5, 0.25, 0.125, 0.8]
ln = [-math.log(p) for p in probs]; l2 = [-math.log2(p) for p in probs]; l10 = [-math.log10(p) for p in probs]
OUT["P10"] = dict(ln=ln, sum_ln=sum(ln), avg_ln=sum(ln) / 4, ppl=math.exp(sum(ln) / 4),
                  l2=l2, sum_l2=sum(l2), l10=l10, sum_l10=sum(l10), ppl2=2 ** (sum(l2) / 4))


def conv(o):
    if isinstance(o, np.ndarray):
        return [conv(v) for v in o.tolist()] if o.ndim else float(o)
    if isinstance(o, dict):
        return {k: conv(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [conv(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return round(float(o), 6)
    if isinstance(o, (np.integer,)):
        return int(o)
    return o


print(json.dumps(conv(OUT), ensure_ascii=False, indent=1))
