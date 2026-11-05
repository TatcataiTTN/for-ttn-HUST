# -*- coding: utf-8 -*-
"""Thí nghiệm mở rộng trên sáu luồng dữ liệu thật: so sánh các thuật toán chọn ngưỡng, độ bền với thứ tự luồng, trôi khái niệm,
độ chính xác của Count-Min, mở rộng MPC, các mô phỏng Hadoop trên văn bản thật. Sinh 18 hình PDF vào ../figures/demo, bảng vào ../generated,
nhật ký vào results/experiments_log.txt. Chạy: python3 experiments.py (cần mạng lần đầu để tải dữ liệu; ~10 phút)."""
import json, math, os, re, time
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import datasets as D
import fast_algos as F
import split_algos as S

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures", "demo")
GEN = os.path.join(HERE, "..", "generated")
RES = os.path.join(HERE, "results")
for d in (FIG, GEN, RES):
    os.makedirs(d, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 8,
                     "ytick.labelsize": 8, "legend.fontsize": 8, "lines.linewidth": 1.2, "axes.grid": True, "grid.alpha": .3, "figure.dpi": 150,
                     "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
# Hình vẽ đúng khổ in: rộng toàn trang 6,3 inch (16 cm), nửa trang 3,1 inch; chèn bằng width=\linewidth, không co giãn thêm.
from matplotlib.ticker import FuncFormatter
def comma(axis):
    """Dấu phẩy thập phân kiểu Việt Nam cho trục tuyến tính."""
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
RED, NAVY = "#ce1628", "#003366"
COL = {"exact": "#555555", "two_pass": NAVY, "sample_only": "#e08a00", "hist_ew": "#2e8b57", "hist_q": "#8a4fbf", "cm": RED, "mpc": "#00838f"}
NAME = {"exact": "Chính xác 1 lượt", "two_pass": "2 lượt (mẫu + đếm)", "sample_only": "Chỉ dùng mẫu",
        "hist_ew": "Histogram rộng bằng nhau", "hist_q": "Histogram phân vị (kiểu XGBoost)", "cm": "1 lượt (reservoir + Count-Min)", "mpc": "MPC"}
LOG = []
SEEDS = 10


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s); print(s, flush=True)


def save(name):
    plt.savefig(os.path.join(FIG, name + ".pdf")); plt.close()



import re as _re
def vn(raw):
    """Định dạng số kiểu Việt Nam: dấu phẩy thập phân, khoảng trắng mỏng phân nghìn; danh sách ngăn bằng dấu chấm phẩy."""
    s = str(raw)
    if "$" in s:
        return s
    if s.startswith("{'") or s.startswith('{"'):
        s = _re.sub(r"[{}']", "", s)
    if s.startswith("[") and s.endswith("]"):
        return "; ".join(vn(x.strip()) for x in s[1:-1].split(","))
    s = s.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&").replace("#", r"\#")
    def conv(m):
        t = m.group(0); neg = t.startswith("-"); t = t.lstrip("-")
        if _re.fullmatch(r"[1-9]\d{0,2}(,\d{3})+(\.\d+)?", t):
            ip, _, fp = t.partition("."); t = ip.replace(",", r"\,") + ("," + fp if fp.strip("0") else "")
        elif _re.fullmatch(r"\d+\.\d+", t):
            ip, _, fp = t.partition("."); t = ip + ("," + fp if fp.strip("0") else "")
        elif _re.fullmatch(r"\d{5,}", t):
            t = _re.sub(r"(?<=\d)(?=(\d{3})+$)", r"\\,", t)
        return ("-" if neg else "") + t
    return _re.sub(r"-?\d[\d,]*(?:\.\d+)?", conv, s)


def write_table(name, head, rows, align):
    esc = lambda s: str(s).replace("_", r"\_").replace("%", r"\%").replace("&", r"\&").replace("#", r"\#")
    lines = [r"\begin{tabular}{@{}" + align + r"@{}}", r"\toprule", " & ".join(r"\textbf{" + esc(h) + "}" for h in head) + r" \\", r"\midrule"]
    for r in rows:
        cells = [vn(c) if not str(c).startswith("$") else str(c) for c in r]
        cells[0] = "{" + cells[0] + "}"
        lines.append(" & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    open(os.path.join(GEN, name + ".tex"), "w", encoding="utf-8").write("\n".join(lines) + "\n")


t_all = time.time()
STREAMS = D.load_all()
KEYS = list(STREAMS)
OPT = {k: STREAMS[k].optimum() for k in KEYS}               # (j*, OPT, L không chia)
SHORT = {"kdd": "KDD99", "cov_elev": "Cov: độ cao", "cov_fire": "Cov: điểm cháy", "elec": "Electricity", "air": "Airlines", "cal": "California"}


def lost(st, j):
    """Phần lợi ích của phép chia bị mất: (L(ĵ) - OPT) / (L không chia - OPT). 0 = tối ưu, 1 = không hơn gì không chia."""
    _, opt, ns = OPT[st.key]
    return max(float(st.loss(j)[0]) - opt, 0.0) / max(ns - opt, 1e-12)


# ===================================================================== bảng tổng quan các luồng
rows = []
for k in KEYS:
    st = STREAMS[k]; j, o, n = OPT[k]
    rows.append([st.title, f"{st.m:,}".replace(",", " "), st.D, f"$2^{{{st.N.bit_length() - 1}}}$", st.x_name, f"{o:.5f}", f"{100 * (n - o) / n:.1f}%", st.ordering])
    log(f"[luồng] {k}: m={st.m} D={st.D} N=2^{st.N.bit_length() - 1} OPT={o:.5f} không chia={n:.5f} giảm {100 * (n - o) / n:.1f}% j*={j}")
write_table("exp_streams", ["Luồng", "m", "D", "N", "Thuộc tính x", "OPT", "Giảm lỗi", "Thứ tự"], rows, "lrrrlrrl")

# ===================================================================== H1: tổng quan phân phối x
fig, ax = plt.subplots(2, 3, figsize=(8.6, 4.4))
for a, k in zip(ax.ravel(), KEYS):
    st = STREAMS[k]; j = OPT[k][0]
    xv = st.x.astype(float) + 1
    bins = np.logspace(0, math.log10(xv.max() + 1), 60)
    a.hist(xv, bins=bins, color=NAVY, alpha=.85); a.set_xscale("log"); a.set_yscale("log")
    a.axvline(j + 1, color=RED, lw=1.2); a.set_title(f"{SHORT[k]}: m={st.m:,}, D={st.D}", fontsize=8)
    a.set_xlabel(st.x_name + " + 1 (thang log)", fontsize=7)
fig.suptitle("Phân phối thuộc tính chia x của sáu luồng thật (đường đỏ: ngưỡng tối ưu)", fontsize=9)
fig.tight_layout(); save("e01_streams_overview")

# ===================================================================== H2: đường cong L(j)
fig, ax = plt.subplots(2, 3, figsize=(6.3, 3.3), sharey=True)
for a, k in zip(ax.ravel(), KEYS):
    st = STREAMS[k]; js, L = st.curve(); j, o, n = OPT[k]
    a.plot(np.maximum(js, 0) + 1, L / n, color=NAVY, lw=1)
    a.scatter([j + 1], [o / n], color=RED, zorder=3, s=14); a.set_xscale("log")
    a.set_title(f"{SHORT[k]} (giảm {100 * (n - o) / n:.1f}%)".replace(".", ","), fontsize=9); a.set_xlabel("ngưỡng j + 1 (log)")
for a in ax[:, 0]:
    a.set_ylabel("L(j) / L(không chia)"); comma(a.yaxis)
fig.tight_layout(pad=.4); save("e02_loss_curves")

# ===================================================================== H3: ba hàm lỗi trên ba luồng phân loại
fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.6), sharey=True)
for a, k in zip(ax, ["kdd", "cov_elev", "elec"]):
    st = STREAMS[k]
    n, pos = st.pA, st.pB
    n_r, pos_r = st.tA - n, st.tB - pos
    mis = (np.minimum(pos, n - pos) + np.minimum(pos_r, n_r - pos_r)) / st.m
    gin = (2 * pos * (n - pos) / n + np.where(n_r > 0, 2 * pos_r * (n_r - pos_r) / np.maximum(n_r, 1), 0)) / st.m
    mse = (st._sse(n, pos, pos) + st._sse(n_r, pos_r, pos_r)) / st.m                # nhãn 0/1: q = s
    for v, lab, c in [(mis, "phân loại sai", RED), (gin, "Gini", NAVY), (2 * mse, "2 x MSE", "#e08a00")]:
        a.plot(st.xs + 1, v, label=lab, color=c, lw=1.6 if lab == "Gini" else 1, ls="--" if lab == "2 x MSE" else "-")
        a.scatter([st.xs[int(np.argmin(v))] + 1], [v.min()], color=c, s=14, zorder=3)
    a.set_xscale("log"); a.set_title(SHORT[k], fontsize=9); a.set_xlabel("ngưỡng j + 1 (log)"); comma(a.yaxis)
    log(f"[3 hàm lỗi] {k}: argmin phân loại sai={st.xs[int(np.argmin(mis))]}, Gini={st.xs[int(np.argmin(gin))]}, MSE={st.xs[int(np.argmin(mse))]}; max|Gini-2MSE|={np.abs(gin - 2 * mse).max():.2e}")
ax[0].set_ylabel("giá trị hàm lỗi"); fig.legend(*ax[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(.5, -.02))
fig.tight_layout(rect=(0, .1, 1, 1), pad=.4); save("e03_three_losses")

# ===================================================================== H4, H5, H6: so sánh các thuật toán
PARAMS = {"two_pass": [10, 20, 50, 100, 200, 500, 1000, 2000], "sample_only": [10, 20, 50, 100, 200, 500, 1000, 2000],
          "hist_ew": [8, 16, 32, 64, 128, 256, 512, 1024], "hist_q": [8, 16, 32, 64, 128, 256, 512, 1024],
          "cm": [16, 32, 64, 128, 256, 512, 1024]}
RUN = {"two_pass": lambda st, p, r: F.two_pass(st, k=p, rng=r), "sample_only": lambda st, p, r: F.sample_only(st, k=p, rng=r),
       "hist_ew": lambda st, p, r: F.hist_equal_width(st, B=p), "hist_q": lambda st, p, r: F.hist_quantile(st, B=p, rng=r),
       "cm": lambda st, p, r: F.one_pass_cm(st, k=p, w=p, rng=r)}
RESULT = {}
for k in KEYS:
    st = STREAMS[k]; RESULT[k] = {}
    for alg, ps in PARAMS.items():
        out = []
        for p in ps:
            ns = 5 if alg == "cm" else SEEDS
            vals, mems, ts = [], [], []
            for s in range(ns):
                j, mem, t = RUN[alg](st, p, np.random.default_rng(1000 * s + p))[:3]
                vals.append(lost(st, j)); mems.append(mem); ts.append(t)
            out.append((p, float(np.mean(mems)), np.array(vals), float(np.median(ts))))
        RESULT[k][alg] = out
    log(f"[so sánh] {k}: xong ({time.time() - t_all:.0f}s)")

fig, ax = plt.subplots(2, 3, figsize=(6.3, 4.1), sharey=True)
for a, k in zip(ax.ravel(), KEYS):
    st = STREAMS[k]
    for alg in PARAMS:
        mem = np.array([r[1] for r in RESULT[k][alg]]); V = np.maximum(np.array([r[2] for r in RESULT[k][alg]]), 1e-5)
        a.plot(mem, np.median(V, axis=1), "o-", ms=3, lw=1.1, color=COL[alg], label=NAME[alg])
        a.fill_between(mem, V.min(axis=1), V.max(axis=1), color=COL[alg], alpha=.12, lw=0)
    a.axvline(3 * st.D, color="gray", ls="--", lw=1); a.set_xscale("log"); a.set_yscale("log"); a.set_ylim(5e-6, 3)
    a.axhline(0.01, color="black", lw=.8, ls=":")
    a.set_title(SHORT[k], fontsize=9); a.set_xlabel("bộ nhớ (số ô, log)")
for a in ax[:, 0]:
    a.set_ylabel("lợi ích bị mất (log)")
h, l = ax[0, 0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=3, frameon=False, fontsize=7.5)
fig.tight_layout(rect=(0, .13, 1, 1), pad=.4); save("e04_frontier")

# bộ nhớ cần để mất không quá 1% lợi ích
algs = list(PARAMS)
need = {k: {} for k in KEYS}
for k in KEYS:
    for alg in algs:
        ok = [r[1] for r in RESULT[k][alg] if np.median(r[2]) <= 0.01]
        need[k][alg] = min(ok) if ok else None
rows = [[SHORT[k], f"{3 * STREAMS[k].D:,}".replace(",", " ")] + [("không đạt" if need[k][a] is None else f"{need[k][a]:,.0f}".replace(",", " ")) for a in algs] for k in KEYS]
SHORTALG = {"two_pass": "2 lượt", "sample_only": "Chỉ mẫu", "hist_ew": "Hist. đều", "hist_q": "Hist. phân vị", "cm": "1 lượt CM"}
write_table("exp_memory_target", ["Luồng", "Chính xác"] + [SHORTALG[a] for a in algs], rows, "lr" + "r" * len(algs))
log("[bộ nhớ để mất <= 1%]", json.dumps({k: need[k] for k in KEYS}, default=str))
fig, ax = plt.subplots(figsize=(8.4, 2.9))
w = 0.13
for i, alg in enumerate(["exact"] + algs):
    vals = []
    for k in KEYS:
        vals.append(3 * STREAMS[k].D if alg == "exact" else (need[k][alg] if need[k][alg] else np.nan))
    x = np.arange(len(KEYS)) + (i - 3) * w
    ax.bar(x, vals, w, color=COL[alg], label=NAME[alg])
    for xi, v in zip(x, vals):
        if np.isnan(v):
            ax.text(xi, 12, "×", ha="center", fontsize=8, color=COL[alg])
ax.set_yscale("log"); ax.set_xticks(np.arange(len(KEYS))); ax.set_xticklabels([SHORT[k] for k in KEYS]); ax.set_ylabel("số ô nhớ (log)")
ax.set_title("Bộ nhớ nhỏ nhất để mất không quá 1% lợi ích của phép chia (× = không đạt trong dải thử)", fontsize=8.5)
ax.legend(frameon=False, fontsize=6, ncol=4, loc="upper center", bbox_to_anchor=(.5, -.14)); save("e05_memory_to_target")

mid = {"two_pass": 200, "sample_only": 200, "hist_ew": 256, "hist_q": 256, "cm": 256}
fig, ax = plt.subplots(figsize=(8.4, 2.9))
rt = {}
for i, alg in enumerate(["exact"] + algs):
    vals = []
    for k in KEYS:
        st = STREAMS[k]
        if alg == "exact":
            t = np.median([F.exact(st)[2] for _ in range(3)])
        else:
            t = [r[3] for r in RESULT[k][alg] if r[0] == mid[alg]][0]
        vals.append(t); rt.setdefault(k, {})[alg] = t
    ax.bar(np.arange(len(KEYS)) + (i - 3) * w, vals, w, color=COL[alg], label=NAME[alg])
ax.set_yscale("log"); ax.set_xticks(np.arange(len(KEYS))); ax.set_xticklabels([SHORT[k] for k in KEYS]); ax.set_ylabel("giây (log)")
ax.set_title("Thời gian trên một máy (numpy; k=200, B=256, w=256). Lấy mẫu dùng truy cập ngẫu nhiên nên chưa tính lượt đọc luồng", fontsize=7.5)
ax.legend(frameon=False, fontsize=6, ncol=4, loc="upper center", bbox_to_anchor=(.5, -.14)); save("e06_runtime")
log("[thời gian giây]", json.dumps({k: {a: round(v, 3) for a, v in d.items()} for k, d in rt.items()}))

# ===================================================================== H7: ứng viên được chọn ở đâu
fig, ax = plt.subplots(2, 1, figsize=(5.0, 3.9))
for a, k in zip(ax, ["kdd", "cov_fire"]):
    st = STREAMS[k]; j = OPT[k][0]; rng = np.random.default_rng(3)
    xv = st.x.astype(float) + 1
    if k == "kdd":
        bins = np.logspace(0, math.log10(xv.max() + 1), 120); a.set_xscale("log")
    else:
        bins = 120
    a.hist(xv, bins=bins, color="#cccccc"); a.set_yscale("log")
    samp = st.x[rng.choice(st.m, 50, replace=False)] + 1
    ew = np.linspace(1, st.N, 51)
    a.plot(samp, np.full(len(samp), 1.6), "|", color=NAVY, ms=14, label="50 ứng viên lấy mẫu (2 lượt)")
    a.plot(ew, np.full(len(ew), 1.0), "|", color="#2e8b57", ms=14, label="50 biên ngăn rộng bằng nhau")
    a.axvline(j + 1, color=RED, lw=1.4, label="ngưỡng tối ưu")
    a.set_title(f"{SHORT[k]}", fontsize=9); a.set_ylabel("số bản ghi (log)")
    if k == "kdd":
        a.legend(frameon=False, loc="upper right", fontsize=7.5)
ax[1].set_xlabel("giá trị thuộc tính x")
fig.tight_layout(pad=.4); save("e07_candidates")

# ===================================================================== H8: reservoir lấy mẫu đều
n_, k_, trials = 100, 10, 20000
cnt = np.zeros(n_)
for t in range(trials):
    r = S.Reservoir(k_, __import__("random").Random(t))
    for v in range(n_):
        r.add(v)
    for v in r.items:
        cnt[v] += 1
freq = cnt / trials
fig, ax = plt.subplots(1, 2, figsize=(8.4, 2.7))
ax[0].bar(np.arange(n_), freq, color=NAVY); ax[0].axhline(k_ / n_, color=RED, lw=1.2, label=f"k/n = {k_ / n_:.2f}")
ax[0].set_ylim(0, .16); ax[0].set_xlabel("vị trí trong luồng (n = 100)"); ax[0].set_ylabel("tần suất được giữ lại"); ax[0].legend(frameon=False)
ax[0].set_title("Reservoir (Algorithm R): xác suất giữ lại mỗi phần tử bằng nhau", fontsize=8)
ks = np.array([10, 30, 100, 300, 1000, 3000]); sd = []
st = STREAMS["cov_elev"]
for k in ks:
    est = [st.x[np.random.default_rng(s).choice(st.m, k, replace=False)].mean() for s in range(200)]
    sd.append(np.std(est))
ax[1].loglog(ks, sd, "o-", color=NAVY, label="độ lệch chuẩn của trung bình mẫu"); ax[1].loglog(ks, st.x.std() / np.sqrt(ks), "--", color=RED, label="$\\sigma/\\sqrt{k}$")
ax[1].set_xlabel("cỡ mẫu k"); ax[1].legend(frameon=False); ax[1].set_title("Sai số ước lượng giảm như $1/\\sqrt{k}$ (Covertype: độ cao)", fontsize=8)
fig.tight_layout(); save("e08_reservoir")
log(f"[reservoir] max|tần suất - k/n| = {np.abs(freq - k_ / n_).max():.4f} (kỳ vọng nhiễu ~ {math.sqrt(.1 * .9 / trials):.4f})")

# ===================================================================== H9: thứ tự luồng
fig, ax = plt.subplots(figsize=(5.0, 2.4))
kk = 200; xs = np.arange(len(KEYS)); pre, res_m, res_hi = [], [], []
for k in KEYS:
    st = STREAMS[k]
    pre.append(lost(st, F._segment_best(st, F._cands(st.x[:kk], st.N), 0, time.time())[0]))
    v = [lost(st, F.two_pass(st, k=kk, rng=np.random.default_rng(s))[0]) for s in range(SEEDS)]
    res_m.append(np.mean(v)); res_hi.append(np.max(v))
ax.bar(xs - .2, np.maximum(pre, 1e-4), .38, color="#e08a00", label=f"{kk} bản ghi đầu luồng")
ax.bar(xs + .2, np.maximum(res_m, 1e-4), .38, color=NAVY, label=f"reservoir {kk} (trung bình {SEEDS} lần)")
ax.set_yscale("log"); ax.set_xticks(xs); ax.set_xticklabels([SHORT[k] for k in KEYS]); ax.set_ylabel("phần lợi ích bị mất (log)")
ax.legend(frameon=False, loc="upper left", fontsize=7.5); ax.tick_params(axis="x", labelsize=7.5); plt.setp(ax.get_xticklabels(), rotation=12)
fig.tight_layout(pad=.4); save("e09_order_robust")
log("[thứ tự] mất lợi ích khi lấy 200 bản ghi đầu:", {k: round(v, 3) for k, v in zip(KEYS, pre)}, "| reservoir:", {k: round(v, 4) for k, v in zip(KEYS, res_m)})

# ===================================================================== H10: trôi khái niệm
fig, ax = plt.subplots(2, 3, figsize=(6.3, 3.4))
drift = {}
for c, k in enumerate(["elec", "cov_elev", "air"]):
    st = STREAMS[k]; W = 20; edges = np.linspace(0, st.m, W + 1).astype(int); jg = OPT[k][0]
    jw, lw = [], []
    for w_ in range(W):
        sub = D.Stream(k, "", "", "", "", st.x[edges[w_]:edges[w_ + 1]], st.y[edges[w_]:edges[w_ + 1]], "", "")
        j, o, n = sub.optimum(); jw.append(j)
        lw.append(max(float(sub.loss(jg)[0]) - o, 0) / max(n - o, 1e-12))
    drift[k] = (jw, lw)
    ax[0, c].plot(range(1, W + 1), jw, "o-", ms=3, color=NAVY, label="tối ưu trong cửa sổ"); ax[0, c].axhline(jg, color=RED, label="tối ưu toàn luồng")
    ax[0, c].set_title(SHORT[k], fontsize=9); ax[1, c].set_xlabel("cửa sổ (1/20 luồng)")
    ax[1, c].bar(range(1, W + 1), lw, color=RED); ax[1, c].set_ylim(0, 1.05)
ax[0, 0].set_ylabel("ngưỡng tối ưu j"); ax[1, 0].set_ylabel("lợi ích bị mất"); comma(ax[1, 0].yaxis)
fig.legend(*ax[0, 0].get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False); fig.tight_layout(rect=(0, .07, 1, 1), pad=.4); save("e10_drift")
log("[trôi khái niệm] lợi ích bị mất trung bình khi dùng ngưỡng toàn luồng trong từng cửa sổ:", {k: round(float(np.mean(v[1])), 3) for k, v in drift.items()})

# ===================================================================== H11: sai số Count-Min trên truy vấn khoảng
fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.5))
CM = {}
for a, k in zip(ax, ["kdd", "cal"]):
    st = STREAMS[k]; rng = np.random.default_rng(5); ws = [16, 32, 64, 128, 256, 512, 1024, 2048]
    meanerr, p99, mx = [], [], []
    lo = rng.integers(0, st.N, 3000); hi = rng.integers(0, st.N, 3000); lo, hi = np.minimum(lo, hi), np.maximum(lo, hi)
    cs = np.concatenate([[0], np.cumsum(np.bincount(st.x, minlength=st.N))]) if st.N <= (1 << 22) else None
    if cs is None:                                           # N lớn: đếm bằng searchsorted trên x đã sắp
        xs_sorted = np.sort(st.x); true = np.searchsorted(xs_sorted, hi, "right") - np.searchsorted(xs_sorted, lo, "left")
    else:
        true = cs[hi + 1] - cs[lo]
    for w_ in ws:
        cm = F.DyadicCM(st.N, w_, 4, np.random.default_rng(w_)); cm.update(st.x, np.ones(st.m))
        e = (cm.range_sum(lo, hi) - true) / st.m
        assert e.min() >= -1e-9                                # Count-Min không bao giờ ước lượng thấp
        meanerr.append(e.mean()); p99.append(np.percentile(e, 99)); mx.append(e.max())
    a.loglog(ws, meanerr, "o-", color=NAVY, label="sai số trung bình"); a.loglog(ws, p99, "s-", color="#e08a00", label="phân vị 99"); a.loglog(ws, mx, "^-", color=RED, label="lớn nhất")
    a.loglog(ws, 1 / np.array(ws), "--", color="gray", label="W/w"); a.loglog(ws, math.log2(st.N) / np.array(ws), ":", color="gray", label="W log N / w")
    CM[k] = (ws, meanerr, p99, mx, math.log2(st.N))
    a.set_title(SHORT[k], fontsize=9); a.set_xlabel("chiều rộng sketch w"); a.set_ylabel("(ước lượng - thật) / W")
    log(f"[Count-Min] {k}: w=128 sai số tb={meanerr[3]:.4f}, p99={p99[3]:.4f}, max={mx[3]:.4f} (W/w={1 / 128:.4f}, W log N/w={math.log2(st.N) / 128:.4f}); không có ước lượng thấp")
ax[0].legend(frameon=False, fontsize=7); fig.tight_layout(pad=.4); save("e11_countmin_error")

# ===================================================================== H12: MPC mở rộng theo số máy
fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.4))
mach = [10, 30, 100, 300, 1000, 3000]; mpc_rows = []
for k, c in zip(["kdd", "cov_fire", "cal"], [RED, NAVY, "#2e8b57"]):
    st = STREAMS[k]; ls, ms_, mm = [], [], []
    for M_ in mach:
        if M_ > st.m // 4:
            ls.append(np.nan); ms_.append(np.nan); mm.append(np.nan); continue
        r = [F.mpc(st, M_, np.random.default_rng(s)) for s in range(SEEDS)]
        ls.append(np.mean([lost(st, x[0]) for x in r])); ms_.append(np.mean([x[3] for x in r])); mm.append(np.mean([x[1] for x in r]))
        mpc_rows.append([SHORT[k], M_, f"{ls[-1]:.4f}", f"{ms_[-1]:.0f}", f"{mm[-1]:.0f}"])
    ax[0].plot(mach, np.maximum(ls, 1e-5), "o-", color=c, label=SHORT[k]); ax[1].plot(mach, ms_, "o-", color=c); ax[2].plot(mach, mm, "o-", color=c)
for a, t in zip(ax, ["lợi ích bị mất", "tin nhắn lớn nhất", "bộ nhớ một máy"]):
    a.set_xscale("log"); a.set_yscale("log"); a.set_title(t, fontsize=9); a.set_xlabel("số máy")
ax[0].legend(frameon=False, fontsize=7.5); fig.tight_layout(pad=.4); save("e12_mpc_scaling")
write_table("exp_mpc", ["Luồng", "Số máy", "Lợi ích bị mất", "Tin nhắn lớn nhất", "Bộ nhớ một máy"], mpc_rows, "lrrrr")
log("[MPC] số máy -> (lợi ích bị mất):", {r[0] + str(r[1]): r[2] for r in mpc_rows[:6]})

# ===================================================================== H13: đánh đổi beta
fig, ax = plt.subplots(figsize=(5.8, 3.0)); m_ = STREAMS["cov_elev"].m
betas = np.linspace(.15, .9, 60)
ax.plot(betas, m_ ** betas, color=NAVY, label="bộ nhớ mỗi máy $m^{\\beta}$"); ax.plot(betas, m_ ** (1 - betas), color=RED, label="số máy $m^{1-\\beta}$")
ax.set_yscale("log"); ax.set_xlabel("$\\beta$"); ax.set_ylabel("số bản ghi / số máy (log)")
ax2 = ax.twinx(); ax2.step(betas, np.ceil(1 / betas), color="#2e8b57", where="post", label="số vòng $\\lceil 1/\\beta \\rceil$"); ax2.set_ylabel("số vòng"); ax2.grid(False)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7, loc="center right")
ax.set_title(f"Đánh đổi của tham số $\\beta$ với m = {m_:,} (Covertype)", fontsize=8.5); save("e13_beta_tradeoff")

# ===================================================================== H14: Gini = 2 MSE
fig, ax14 = plt.subplots(1, 2, figsize=(6.3, 2.8)); ax = ax14[0]; worst = 0
for k, c in zip(["kdd", "cov_elev", "elec", "air", "cov_fire"], [RED, NAVY, "#2e8b57", "#e08a00", "#8a4fbf"]):
    st = STREAMS[k]; n, pos = st.pA, st.pB; n_r, pos_r = st.tA - n, st.tB - pos
    gin = (2 * pos * (n - pos) / n + np.where(n_r > 0, 2 * pos_r * (n_r - pos_r) / np.maximum(n_r, 1), 0)) / st.m
    mse = (st._sse(n, pos, pos) + st._sse(n_r, pos_r, pos_r)) / st.m
    worst = max(worst, float(np.abs(gin - 2 * mse).max())); ax.scatter(2 * mse, gin, s=4, color=c, label=SHORT[k])
lim = [0, .52]; ax.plot(lim, lim, "k--", lw=.8); ax.set_xlabel("2 x $L_{MSE}$ (nhãn 0/1)"); ax.set_ylabel("$L_{Gini}$ theo định nghĩa")
ax.set_title("Gini và 2 × MSE", fontsize=9); ax.legend(frameon=False, fontsize=7.5)
log(f"[Gini = 2 MSE] sai lệch lớn nhất trên mọi ngưỡng của 5 luồng thật = {worst:.2e}")

# ===================================================================== H15: cận dưới Index
ns_ = [2, 4, 8, 16, 32, 64]; gaps = []
for n in ns_:
    z = [1] * n; i = max(1, n // 2); B, T = n, 100 * n * n
    xs_, ys_ = [], []
    for kk_, bit in enumerate(z, start=1):
        xs_ += [2 * kk_] * B; ys_ += [float(bit)] * B
    xs_ += [2 * i - 1] * T + [2 * i + 1] * T; ys_ += [0.0] * T + [1.0] * T
    sub = D.Stream("idx", "", "", "", "", xs_, ys_, "", "")
    lm, lp = float(sub.loss(2 * i - 1)[0]), float(sub.loss(2 * i)[0]); gaps.append(abs(lp - lm))
ax = ax14[1]
ax.loglog(ns_, gaps, "o-", color=NAVY, label="$|L(j^+)-L(j^-)|$ đo được"); ax.loglog(ns_, gaps[0] * ns_[0] / np.array(ns_), "--", color=RED, label="$\\propto 1/n$")
ax.set_xlabel("n (số bit Alice giữ)"); ax.set_ylabel("chênh lỗi hai ngưỡng"); ax.legend(frameon=False, fontsize=7)
ax.set_title("Chênh lỗi giảm như 1/n", fontsize=9); fig.tight_layout(pad=.4); save("e14_15_theory")
log("[Index] n -> chênh lỗi:", {n: f"{g:.2e}" for n, g in zip(ns_, gaps)})

# ===================================================================== H16, H17: Hadoop trên văn bản thật
text = D.load_text()
tok = np.array(re.findall(r"[a-z]+", " ".join(text).lower()))
vocab, ids = np.unique(tok, return_inverse=True)
freq = np.bincount(ids); order = np.argsort(-freq); rank = np.arange(1, len(freq) + 1)
sl = np.polyfit(np.log(rank[:2000]), np.log(freq[order][:2000]), 1)[0]
log(f"[20news] {len(tok):,} từ, {len(vocab):,} từ phân biệt, từ nhiều nhất '{vocab[order[0]]}' ({freq[order[0]]:,} lần = {100 * freq[order[0]] / len(tok):.1f}%), hệ số Zipf ~ {-sl:.2f}")
hash_r = lambda a, R: (a.astype(np.uint64) * np.uint64(2654435761) % np.uint64(1 << 32)) % np.uint64(R)
fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.4))
ax[0].loglog(rank, freq[order], color=NAVY, lw=1); ax[0].loglog(rank[:20000], np.exp(sl * np.log(rank[:20000])) * freq[order][0], "--", color=RED, label=f"Zipf, s = {-sl:.2f}")
ax[0].set_xlabel("hạng của từ"); ax[0].set_ylabel("số lần xuất hiện"); ax[0].legend(frameon=False, fontsize=7.5); ax[0].set_title("Tần suất từ", fontsize=9)
mappers = [4, 8, 16, 32, 64, 128, 256]; pairs_c = []
for M_ in mappers:
    cuts = np.linspace(0, len(ids), M_ + 1).astype(int)
    pairs_c.append(sum(len(np.unique(ids[cuts[i]:cuts[i + 1]])) for i in range(M_)))
ax[1].semilogx(mappers, 100 * np.array(pairs_c) / len(ids), "o-", color=RED, label="có Combiner"); ax[1].axhline(100, color="gray", ls="--", label="không Combiner")
ax[1].set_xlabel("số mapper"); ax[1].set_ylabel("% cặp đi qua mạng"); ax[1].legend(frameon=False, fontsize=7.5); ax[1].set_title("Lưu lượng shuffle", fontsize=9)
log("[WordCount 20news] % cặp qua mạng có Combiner theo số mapper:", {M_: f"{100 * p / len(ids):.1f}" for M_, p in zip(mappers, pairs_c)})
Rs = [4, 8, 16, 32, 64, 128, 256]; imb0, imb1 = [], []
cuts = np.linspace(0, len(ids), 17).astype(int)
uniq16 = np.concatenate([np.unique(ids[cuts[i]:cuts[i + 1]]) for i in range(16)])
for R_ in Rs:
    l0 = np.bincount(hash_r(ids, R_).astype(int), minlength=R_); l1 = np.bincount(hash_r(uniq16, R_).astype(int), minlength=R_)
    imb0.append(l0.max() / l0.mean()); imb1.append(l1.max() / l1.mean())
ax[2].semilogx(Rs, imb0, "o-", color=NAVY, label="không Combiner"); ax[2].semilogx(Rs, imb1, "s-", color=RED, label="Combiner"); ax[2].axhline(1, color="gray", ls=":")
ax[2].set_xlabel("số reducer"); ax[2].set_ylabel("nặng nhất / trung bình"); ax[2].legend(frameon=False, fontsize=7.5); ax[2].set_title("Lệch tải reducer", fontsize=9)
log("[lệch tải reducer] không Combiner:", {R_: round(v, 2) for R_, v in zip(Rs, imb0)}, "| có Combiner:", {R_: round(v, 2) for R_, v in zip(Rs, imb1)})
fig.tight_layout(pad=.4); save("e16_wordcount_real")

fig, ax18 = plt.subplots(1, 2, figsize=(6.3, 2.5)); ax = ax18[0]; rng = np.random.default_rng(2); V, nrec, R_, Ksalt = 50000, 1_000_000, 32, 8
ss = [.5, .75, 1.0, 1.25, 1.5, 2.0]; res = {"plain": [], "comb": [], "salt": []}
for s in ss:
    p = 1 / np.arange(1, V + 1) ** s; p /= p.sum()
    keys = rng.choice(V, nrec, p=p)
    l = np.bincount(hash_r(keys, R_).astype(int), minlength=R_); res["plain"].append(l.max() / l.mean())
    cuts = np.linspace(0, nrec, 17).astype(int); u = np.concatenate([np.unique(keys[cuts[i]:cuts[i + 1]]) for i in range(16)])
    l = np.bincount(hash_r(u, R_).astype(int), minlength=R_); res["comb"].append(l.max() / l.mean())
    sk = keys * Ksalt + rng.integers(0, Ksalt, nrec); l = np.bincount(hash_r(sk, R_).astype(int), minlength=R_); res["salt"].append(l.max() / l.mean())
ax.plot(ss, res["plain"], "o-", color=NAVY, label="không xử lý"); ax.plot(ss, res["comb"], "s-", color=RED, label="Combiner (16 mapper)"); ax.plot(ss, res["salt"], "^-", color="#2e8b57", label="salting K = 8")
ax.scatter([-sl], [imb0[3]], marker="*", s=70, color="#e08a00", zorder=4, label="20 Newsgroups (32 reducer)"); ax.axhline(1, color="gray", ls=":")
ax.set_yscale("log"); ax.set_xlabel("hệ số Zipf s của khoá"); ax.set_ylabel("nặng nhất / trung bình"); ax.legend(frameon=False, fontsize=7); comma(ax.xaxis)
ax.set_title("Reducer lệch tải", fontsize=9)
log("[skew Zipf] s ->", {s: (round(a, 2), round(b, 2), round(c, 2)) for s, a, b, c in zip(ss, res["plain"], res["comb"], res["salt"])}, "(không xử lý, Combiner, salting)")

# ===================================================================== H18: HDFS mất block
ax = ax18[1]; nn, nb = 200, 20000; rng = np.random.default_rng(4); fr = [4, 8, 16, 24, 32, 48, 64, 80, 100]
for r, c in zip([1, 2, 3], [RED, "#e08a00", NAVY]):
    plc = np.argsort(rng.random((nb, nn)), axis=1)[:, :r]
    sim = []
    for f in fr:
        v = []
        for _ in range(30):
            dead = np.zeros(nn, bool); dead[rng.choice(nn, f, replace=False)] = True
            v.append(dead[plc].all(axis=1).mean())
        sim.append(np.mean(v))
    ana = [math.comb(f, r) / math.comb(nn, r) for f in fr]
    ax.semilogy(np.array(fr) / nn, ana, "-", color=c, label=f"r = {r}"); ax.semilogy(np.array(fr) / nn, np.where(np.array(sim) > 0, sim, np.nan), "o", ms=3, color=c)
    log(f"[HDFS mất block] r={r}: f=32/200 hỏng -> mô phỏng {sim[4]:.2e}, công thức {ana[4]:.2e}")
ax.set_xlabel("tỉ lệ DataNode hỏng"); ax.set_ylabel("tỉ lệ block mất (log)"); ax.legend(frameon=False, fontsize=7)
ax.set_title("HDFS mất block", fontsize=9); comma(ax.xaxis); fig.tight_layout(pad=.4); save("e17_18_skew_hdfs")


# ===================================================================== KIỂM TRA MỤC TIÊU M1, M2, M3 (Chương 1 và 13)
# M1: hai lượt mất <= 1% lợi ích (trung vị 10 lần chạy) với bộ nhớ <= 5% bộ đếm chính xác.
m1_rows, m1 = [], {}
for k in KEYS:
    st = STREAMS[k]; ex = 3 * st.D
    ok = [(r[1], r[2]) for r in RESULT[k]["two_pass"] if np.median(r[2]) <= 0.01]
    mem, v = min(ok, key=lambda t: t[0])
    okmax = [r[1] for r in RESULT[k]["two_pass"] if r[2].max() <= 0.01]
    mem_max = min(okmax) if okmax else None
    ratio = 100 * mem / ex; ok1 = ratio <= 5.0
    m1[k] = {"exact": ex, "two_pass": mem, "ratio_pct": ratio, "median_lost": float(np.median(v)), "max_lost": float(v.max()), "pass": bool(ok1), "times_smaller": ex / mem, "mem_all10": mem_max, "ratio_all10_pct": (100 * mem_max / ex if mem_max else None)}
    m1_rows.append([SHORT[k], f"{ex:,}".replace(",", " "), f"{mem:,.0f}".replace(",", " "), f"{ratio:.1f}".replace(".", ",") + "%",
                    f"{ex / mem:.0f}", ("không đạt" if mem_max is None else f"{mem_max:,.0f}".replace(",", " ")), ("---" if mem_max is None else f"{100 * mem_max / ex:.1f}".replace(".", ",") + "%"), "đạt" if ok1 else "không đạt"])
    log(f"[M1] {k}: chính xác {ex} ô, hai lượt {mem:.0f} ô = {ratio:.1f}% ({ex / mem:.1f} lần nhỏ hơn); lợi ích mất trung vị {100 * np.median(v):.2f}%, lớn nhất {100 * v.max():.2f}% -> {'đạt' if ok1 else 'không đạt'}; nếu cả 10 lần chạy đều phải mất <= 1%: {('%.0f ô = %.1f%%' % (mem_max, 100 * mem_max / ex)) if mem_max else 'không đạt'}")
write_table("exp_m1", ["Luồng", "Chính xác", "2 lượt (tr.vị)", "Tỉ lệ", "Nhỏ hơn", "2 lượt (cả 10 lần)", "Tỉ lệ", "M1"], m1_rows, "lrrrrrrl")

# M2: bộ đếm chính xác cho cùng ngưỡng với vét cạn (tính trực tiếp trung bình và độ lệch của từng nhóm, không dùng tổng tiền tố).
m2 = {}
for k in KEYS:
    st = STREAMS[k]; j_ex = F.exact(st)[0]; best = (1e18, None)
    for v_ in st.xs[:-1]:
        msk = st.x <= v_
        yl, yr = st.y[msk], st.y[~msk]
        Lv = (((yl - yl.mean()) ** 2).sum() + ((yr - yr.mean()) ** 2).sum()) / st.m
        if Lv < best[0] - 1e-15:
            best = (Lv, int(v_))
    same_loss = abs(best[0] - OPT[k][1]) < 1e-9
    m2[k] = {"brute_j": best[1], "exact_j": j_ex, "same_j": best[1] == j_ex, "same_loss": bool(same_loss), "L": best[0]}
    log(f"[M2] {k}: vét cạn j={best[1]}, bộ đếm chính xác j={j_ex}, cùng ngưỡng={best[1] == j_ex}, cùng giá trị lỗi={same_loss}")

# M3: sai số truy vấn khoảng của Count-Min dưới W log2 N / w ở mọi chiều rộng đã thử (chỉ có ý nghĩa khi cận < 1).
m3 = {}
for k, (ws_, me_, p_, mx_, lg_) in CM.items():
    rows_ = [(w_, float(x), lg_ / w_) for w_, x in zip(ws_, mx_)]
    m3[k] = {"all_below_bound": bool(all(x <= b for _, x, b in rows_)), "rows": rows_}
    log(f"[M3] {k}: sai số lớn nhất so với cận W log N / w:", [(w_, round(x, 4), round(b, 4)) for w_, x, b in rows_], "->", "đạt ở mọi w" if m3[k]["all_below_bound"] else "có w vượt cận")

# Histogram phân vị trên KDD99: vì sao tốn 10 523 ô (3 giá trị chiếm 80% bản ghi nên các biên phân vị trùng nhau)
st = STREAMS["kdd"]; vals_, cnt_ = np.unique(st.x, return_counts=True); top = np.argsort(-cnt_)[:3]
log("[KDD99 giá trị phổ biến nhất]", [(int(vals_[i]), round(100 * cnt_[i] / st.m, 1)) for i in top], "tổng %", round(100 * cnt_[top].sum() / st.m, 1))
hq = {}
for B_ in [64, 128, 256, 512, 1024]:
    nb_, lv_ = [], []
    for s_ in range(SEEDS):
        r_ = np.random.default_rng(1000 * s_ + B_); k_ = min(20 * B_, st.m)
        smp = np.sort(st.x[r_.choice(st.m, size=k_, replace=False)])
        q_ = smp[np.minimum(((np.arange(1, B_) / B_) * k_).astype(int), k_ - 1)]
        nb_.append(len(np.unique(q_))); lv_.append(lost(st, F.hist_quantile(st, B_, np.random.default_rng(1000 * s_ + B_))[0]))
    hq[B_] = (int(np.median(nb_)), float(np.median(lv_)), 3 * int(np.median(nb_)) + k_)
    log(f"[hist phân vị KDD99] B={B_}: biên khác nhau (trung vị) {hq[B_][0]}, lợi ích mất trung vị {100 * hq[B_][1]:.2f}%, bộ nhớ ~{hq[B_][2]}")

json.dump({"m1": m1, "m2": m2, "m3": {k: {"all_below_bound": v["all_below_bound"]} for k, v in m3.items()}, "hist_q_kdd": {str(b): v for b, v in hq.items()}, "need": {k: {a: v for a, v in d.items()} for k, d in need.items()}, "runtime": rt, "drift_lost": {k: float(np.mean(v[1])) for k, v in drift.items()}},
          open(os.path.join(RES, "experiments_summary.json"), "w"), ensure_ascii=False, indent=1, default=str)
open(os.path.join(RES, "experiments_log.txt"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
log(f"Xong: {len(os.listdir(FIG))} tệp hình trong figures/demo, {time.time() - t_all:.0f} giây.")
