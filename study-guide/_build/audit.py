"""List every decimal number in the study-guide sources that is not found in the course materials
or in an independent recomputation, so each can be reviewed by hand."""
import re, sys, math, glob, json, io, contextlib, runpy
import numpy as np
S = sys.argv[1]
known_txt = "\n".join(open(f, encoding="utf-8", errors="ignore").read() for f in glob.glob(S + "/mat/txt/**/*.txt", recursive=True)
                      if "train.xlsx" not in f)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path(S + "/tools/solve.py")
comp = buf.getvalue()
# recompute every intermediate array of the class exercises and new problems
vals = []
def add(x):
    for v in np.ravel(np.asarray(x, float)): vals.append(float(v))
attn, softmax = g["attn"], g["softmax"]
WE, WE6, WO, Wy, E4, MASK = g["WE"], g["WE6"], g["WO"], g["Wy"], g["E4"], g["MASK"]
for sent in ["Tôi thích bạn", "Tôi ghét bạn", "Tôi vừa thích vừa ghét"]:
    X = np.array([E4[w] for w in sent.split()])
    for qi in range(len(X)):
        r = attn(X, qi); [add(v) for v in r.values()]; add(np.exp(r["norm"])); add(np.exp(r["norm"]).sum()); add(r["a"][:, None] * r["V"])
X = np.array([WE[0], MASK, WE[2]])
for qi in range(3):
    r = attn(X, qi); [add(v) for v in r.values()]; add(np.exp(r["norm"]))
lg = Wy @ attn(X, 1)["z"]; add(lg); add(np.exp(lg)); add(np.exp(lg).sum()); add(softmax(lg))
p = softmax(lg); add([-math.log(p[i]) for i in range(5)]); add([-math.log10(p[i]) for i in range(5)])
voc = ["Hello", "It's", "me", "you're", "looking", "for"]
for toks, qi in [(["Hello", "MASK"], 1), (["Hello", "It's", "MASK"], 2), (["Hello"] + ["MASK"] * 5, 5), (["Hello", "It's"] + ["MASK"] * 4, 5), (["Hello", "It's", "me"] + ["MASK"] * 3, 5)]:
    X = np.array([WE6[voc.index(t)] if t != "MASK" else np.zeros(4) for t in toks])
    r = attn(X, qi); [add(v) for v in r.values()]; lg = WO.T @ r["z"]; p = softmax(lg)
    add(lg); add(np.exp(lg)); add(np.exp(lg).sum()); add(p); add(-np.log10(p)); add(-np.log(p))
sp = np.array([0.29, 0.33, 0.88]); lg = WO.T @ sp; p = softmax(lg); add(lg); add(np.exp(lg)); add(np.exp(lg).sum()); add(p); add(-np.log10(p)); add(-np.log(p))
add(np.array([WE6[i] for i in range(6)]) @ g["WQ"]); add(np.array([WE6[i] for i in range(6)]) @ g["WK"]); add(np.array([WE6[i] for i in range(6)]) @ g["WV"])
# bai 6
Wout = np.array([[0.4, 0.35, 0.17], [0.13, 0.21, 0.9]])
X = np.array([[1, 1, 1, 1.0]] + [E4[w] for w in "Tôi thích bạn".split()]); r = attn(X, 0)
[add(v) for v in r.values()]; add(np.exp(r["norm"])); add(r["a"][:, None] * r["V"]); lg = Wout @ r["z"]; p = softmax(lg)
add(lg); add(np.exp(lg)); add(np.exp(lg).sum()); add(p); add(-np.log(p)); add(-np.log10(p))
# rnn buoi 2 / ex
rnn_step, oh = g["rnn_step"], g["oh"]
for seq in ["hello", "ell"]:
    for mode in ["tf", "free"]:
        h = np.zeros(3); prev = None
        for t in range(1, 3):
            xin = seq[0] if t == 1 else (seq[t - 1] if mode == "tf" else prev)
            pre, h2, s, y = rnn_step(oh[xin], h); add(pre); add(h2); add(s); add(np.exp(s)); add(np.exp(s).sum()); add(y); add(-np.log2(y))
            add(g["whh"] @ h + g["b"]); add(g["wxh"] @ oh[xin])
            prev = "helo"[int(y.argmax())]; h = h2
# small examples in theory
add(softmax([2, 1, 0])); add(softmax([4, 2, 0])); add(softmax([1, .5, 0])); add([math.exp(2), math.e, math.exp(.707), math.exp(.5335), math.exp(-.4726)])
add(np.array(softmax([2, 1, 0]))[:2] / sum(softmax([2, 1, 0])[:2])); add([math.tanh(.5), math.tanh(.5 + .8 * math.tanh(.5)), math.tanh(3), math.tanh(.854)])
add(softmax([2, 1])); add(softmax([.707, 0])); add(softmax([8, 0])); add([math.exp(-.5), 1 / math.sqrt(2), math.sqrt(3), -math.log(0.560136), -math.log(0.1196)])
known = set()
for v in vals:
    for d in (2, 3, 4, 5, 6):
        known.add(f"{v:.{d}f}"); known.add(f"{abs(v):.{d}f}")
srcs = sorted(glob.glob(S + "/build/src/*.html"))
bad = {}
for f in srcs:
    txt = open(f, encoding="utf-8").read()
    txt = re.sub(r"<script[\s\S]*?</script>", "", txt)
    for m in re.finditer(r"\d+[.,]\d{3,}", txt):
        n = m.group().replace(",", ".")
        cand = {n, n.rstrip("0"), n + "0"}
        if any(c in known or c in known_txt or c in comp for c in cand):
            continue
        bad.setdefault(n, set()).add(f.split("/")[-1])
for n, fs in sorted(bad.items()):
    print(n, sorted(fs))
print("unknown:", len(bad))
