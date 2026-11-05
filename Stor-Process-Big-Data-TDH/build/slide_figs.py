# -*- coding: utf-8 -*-
"""Vẽ các hình kết quả cho slide Nhóm 1 (bản v3) đúng khổ hiển thị: 1160 x 470 px (figsize 11,6 x 4,7 inch, dpi 100),
chữ 16 pt (khoảng 22 px) để mọi chữ trong hình từ 20 px trở lên khi đặt 1:1 trên canvas 1280 x 720.
Số liệu lấy từ mã ở latex/demo (cùng hạt giống với báo cáo) và từ results/experiments_summary.json."""
import json, math, os, pathlib, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = pathlib.Path(__file__).parent.parent
DEMO = ROOT / "bao-cao-latex" / "demo"       # mã và số liệu của báo cáo, cùng kho
OUT = ROOT / "assets" / "images" / "group1"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(DEMO))
os.chdir(DEMO)
import datasets as D
import fast_algos as F

RED, NAVY, GREEN, ORANGE, GRAY = "#ce1628", "#003366", "#1f9d55", "#e08a00", "#7a8499"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17, "axes.labelsize": 17, "axes.titlesize": 17, "xtick.labelsize": 16,
                     "ytick.labelsize": 16, "legend.fontsize": 16, "axes.grid": True, "grid.alpha": .3, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 100, "savefig.dpi": 100, "pdf.fonttype": 42})
vn = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
SUM = json.load(open(DEMO / "results" / "experiments_summary.json", encoding="utf-8"))
NAMES = {"kdd": "KDD99", "cov_elev": "Cov.\nđộ cao", "cov_fire": "Cov.\nđiểm cháy", "elec": "Electricity", "air": "Airlines", "cal": "California"}
KEYS = list(NAMES)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches=None)
    plt.close(fig)
    print("đã vẽ", name)


# ---------- M1: bộ nhớ hai lượt so với bộ đếm chính xác
fig, ax = plt.subplots(figsize=(9.8, 3.6))
m1 = SUM["m1"]; x = np.arange(len(KEYS)); w = .38
ex = [m1[k]["exact"] for k in KEYS]; tp = [m1[k]["two_pass"] for k in KEYS]
ax.bar(x - w / 2, ex, w, color=GRAY, label="bộ đếm chính xác")
bars = ax.bar(x + w / 2, tp, w, color=[NAVY if m1[k]["pass"] else RED for k in KEYS], label="hai lượt (xanh: đạt M1, đỏ: không đạt)")
for xi, k in zip(x, KEYS):
    ax.text(xi + w / 2, m1[k]["two_pass"] * 1.25, f"{m1[k]['ratio_pct']:.1f}%".replace(".", ","), ha="center", fontsize=16, color=NAVY if m1[k]["pass"] else RED, fontweight="bold")
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels([NAMES[k] for k in KEYS]); ax.set_ylabel("số ô nhớ (log)"); ax.set_ylim(10, 2e6)
ax.legend(frameon=False, loc="upper left", fontsize=16)
fig.tight_layout(pad=.5); save(fig, "m1_bars.png")

# ---------- Count-Min một lượt so với bộ đếm chính xác (Bảng 12.2)
fig, ax = plt.subplots(figsize=(9.8, 3.6))
cm = {"kdd": 5968, "cov_elev": 20096, "cov_fire": None, "elec": 92672, "air": 148480, "cal": 117248}
exa = [m1[k]["exact"] for k in KEYS]
ax.bar(x - w / 2, exa, w, color=GRAY, label="bộ đếm chính xác")
ax.bar(x + w / 2, [cm[k] or 0 for k in KEYS], w, color=RED, label="1 lượt reservoir + Count-Min")
ax.text(2 + w / 2, 30, "không đạt", ha="center", rotation=90, va="bottom", color=RED, fontsize=16, fontweight="bold")
for xi, k in zip(x, KEYS):
    if cm[k]:
        ax.text(xi + w / 2, cm[k] * 1.2, f"×{cm[k] / m1[k]['exact']:.1f}".replace(".", ","), ha="center", fontsize=16, color=RED, fontweight="bold")
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels([NAMES[k] for k in KEYS]); ax.set_ylabel("số ô nhớ (log)"); ax.set_ylim(10, 2e7)
ax.legend(frameon=False, loc="upper left", fontsize=16)
fig.tight_layout(pad=.5); save(fig, "countmin_bars.png")

# ---------- reservoir so với lấy đầu luồng (log: Experiment e09)
pre = {"kdd": 3.9, "cov_elev": 0.0, "cov_fire": 0.0, "elec": 0.7, "air": 80.7, "cal": 0.3}
res = {"kdd": 0.0, "cov_elev": 0.08, "cov_fire": 0.23, "elec": 0.35, "air": 0.11, "cal": 0.1}
FLOOR = 0.03
fig, ax = plt.subplots(figsize=(10.4, 3.9))
ax.bar(x - w / 2, [max(pre[k], FLOOR) for k in KEYS], w, color=ORANGE, label="200 bản ghi đầu luồng")
ax.bar(x + w / 2, [max(res[k], FLOOR) for k in KEYS], w, color=NAVY, label="reservoir 200 điểm (trung bình 10 lần)")
for xi, k in zip(x, KEYS):
    ax.text(xi - w / 2, max(pre[k], FLOOR) * 1.25, f"{pre[k]:g}%".replace(".", ","), ha="center", fontsize=15, color=ORANGE, fontweight="bold")
    ax.text(xi + w / 2, max(res[k], FLOOR) * 1.25, f"{res[k]:g}%".replace(".", ","), ha="center", fontsize=15, color=NAVY, fontweight="bold")
ax.set_yscale("log"); ax.set_ylim(FLOOR, 1500)
ax.set_yticks([0.1, 1, 10, 100]); ax.set_yticklabels(["0,1", "1", "10", "100"])
ax.set_xticks(x); ax.set_xticklabels([NAMES[k] for k in KEYS]); ax.set_ylabel("lợi ích bị mất (%, log)")
ax.legend(frameon=False, loc="upper left", fontsize=16)
fig.tight_layout(pad=.5); save(fig, "reservoir_bars.png")

# ---------- trôi khái niệm: Electricity, 20 cửa sổ
S = D.load_all()
st = S["elec"]; W = 20; edges = np.linspace(0, st.m, W + 1).astype(int); jg = st.optimum()[0]
jw = []
for i in range(W):
    sub = D.Stream("e", "", "", "", "", st.x[edges[i]:edges[i + 1]], st.y[edges[i]:edges[i + 1]], "", "")
    jw.append(sub.optimum()[0])
fig, ax = plt.subplots(figsize=(10.4, 3.9))
ax.plot(range(1, W + 1), jw, "o-", color=NAVY, lw=2.5, ms=8, label="ngưỡng tối ưu trong từng cửa sổ")
ax.axhline(jg, color=RED, lw=3, label=f"ngưỡng tối ưu toàn luồng ({jg})")
ax.set_xlabel("cửa sổ thời gian (1/20 luồng Electricity)"); ax.set_ylabel("ngưỡng j"); ax.set_xticks(range(1, W + 1, 1))
ax.xaxis.set_tick_params(labelsize=15)
h_, l_ = ax.get_legend_handles_labels(); ax.legend_ = None
fig.legend(h_, l_, loc="lower center", ncol=2, frameon=False, fontsize=16, bbox_to_anchor=(.5, -.01))
fig.tight_layout(pad=.5, rect=(0, .1, 1, 1)); save(fig, "drift_elec.png")

# ---------- MPC: bộ nhớ một máy theo số máy (KDD99)
st = S["kdd"]; mach = [10, 30, 100, 300, 1000, 3000]; mm = []
for M in mach:
    r = [F.mpc(st, M, np.random.default_rng(s)) for s in range(10)]
    mm.append(np.mean([q[1] for q in r]))
fig, ax = plt.subplots(figsize=(10.4, 3.9))
ax.loglog(mach, mm, "o-", color=NAVY, lw=2.8, ms=9, label="bộ nhớ lớn nhất một máy (đo trên KDD99)")
ax.loglog(mach, mm[0] * mach[0] / np.array(mach), "--", color=RED, lw=2.5, label="tỉ lệ nghịch với số máy")
for M, v in zip(mach, mm):
    ax.text(M * 1.08, v * 1.3, f"{v:,.0f}".replace(",", " "), ha="left", fontsize=16, color=NAVY, fontweight="bold")
ax.set_xlabel("số máy"); ax.set_ylabel("số bản ghi và đoạn trên một máy"); ax.legend(frameon=False, loc="lower left", fontsize=16)
ax.set_ylim(80, 4e5)
fig.tight_layout(pad=.5); save(fig, "mpc_scaling.png")

# ---------- Combiner và lệch tải (số liệu in trong experiments_log.txt)
mappers = [4, 8, 16, 32, 64, 128, 256]; pct = [5.9, 8.0, 10.5, 13.6, 17.3, 21.4, 25.8]
reducers = [4, 8, 16, 32, 64, 128, 256]; imb0 = [1.09, 1.37, 1.98, 3.42, 5.56, 6.43, 12.24]; imb1 = [1.03, 1.04, 1.05, 1.08, 1.10, 1.15, 1.22]
fig, ax = plt.subplots(1, 2, figsize=(10.8, 3.9))
ax[0].semilogx(mappers, pct, "o-", color=RED, lw=2.8, ms=9, label="có Combiner"); ax[0].axhline(100, color=GRAY, ls="--", lw=2, label="không Combiner")
ax[0].set_xlabel("số mapper"); ax[0].set_ylabel("% cặp đi qua mạng"); ax[0].set_ylim(0, 112); ax[0].legend(frameon=False, loc="center right", fontsize=16)
ax[0].set_xticks(mappers); ax[0].set_xticklabels([str(v) for v in mappers], fontsize=13)
ax[1].semilogx(reducers, imb0, "o-", color=NAVY, lw=2.8, ms=9, label="không Combiner"); ax[1].semilogx(reducers, imb1, "s-", color=RED, lw=2.8, ms=9, label="có Combiner")
ax[1].set_xlabel("số reducer"); ax[1].set_ylabel("tải nặng nhất / trung bình"); ax[1].legend(frameon=False, loc="upper left", fontsize=16)
ax[1].set_xticks(reducers); ax[1].set_xticklabels([str(v) for v in reducers], fontsize=13)
fig.tight_layout(pad=.5); save(fig, "combiner_20news.png")

# ---------- HDFS: block mất theo tỉ lệ DataNode hỏng (công thức tổ hợp, 200 node)
fr = np.array([4, 8, 16, 24, 32, 48, 64, 80]); nn = 200
fig, ax = plt.subplots(figsize=(10.2, 3.7))
for r, c in zip([1, 2, 3], [RED, ORANGE, NAVY]):
    ax.semilogy(fr / nn * 100, [math.comb(f, r) / math.comb(nn, r) * 100 for f in fr], "o-", color=c, lw=2.8, ms=8, label=f"nhân bản r = {r}")
ax.axvline(16, color=GRAY, ls=":", lw=2)
ax.text(17, 0.0007, "r = 3: mất 0,37% block\nkhi 16% node hỏng", fontsize=16, color=NAVY, fontweight="bold")
ax.set_xlabel("% DataNode hỏng cùng lúc (200 node)"); ax.set_ylabel("% block mất hẳn (log)"); ax.legend(frameon=False, loc="lower right", fontsize=16)
fig.tight_layout(pad=.5); save(fig, "hdfs_loss.png")

# ---------- ví dụ 8 điểm của Bảng 10.1
xs = np.arange(1, 9); ys = np.array([6, 8, 7, 7, 2, 3, 2, 1], float)
def L(j):
    a, b = ys[xs <= j], ys[xs > j]
    return (((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()) / 8
fig, ax = plt.subplots(1, 2, figsize=(10.8, 3.9))
ax[0].scatter(xs, ys, s=110, color=NAVY, zorder=3)
ax[0].axvline(4.5, color=RED, lw=3); ax[0].text(4.62, 8.6, "j = 4", color=RED, fontsize=16, fontweight="bold")
ax[0].hlines(ys[:4].mean(), .6, 4.5, color=GREEN, lw=2.5); ax[0].hlines(ys[4:].mean(), 4.5, 8.4, color=GREEN, lw=2.5)
ax[0].text(.7, ys[:4].mean() + .35, "trung bình 7", color=GREEN, fontsize=16, fontweight="bold"); ax[0].text(5.5, ys[4:].mean() + .35, "trung bình 2", color=GREEN, fontsize=16, fontweight="bold")
ax[0].set_xlabel("x"); ax[0].set_ylabel("nhãn y"); ax[0].set_ylim(0, 9.6); ax[0].set_xticks(xs)
js = np.arange(1, 8); Ls = [L(j) for j in js]
ax[1].bar(js, Ls, color=[RED if j == 4 else NAVY for j in js])
for j, v in zip(js, Ls):
    ax[1].text(j, v + .12, f"{v:.2f}".replace(".", ","), ha="center", fontsize=16, fontweight="bold")
ax[1].set_xlabel("ngưỡng j"); ax[1].set_ylabel("hàm lỗi L(j)"); ax[1].set_xticks(js); ax[1].set_ylim(0, max(Ls) * 1.2)
fig.tight_layout(pad=.5); save(fig, "toy8.png")
print("Xong, ví dụ L(j):", [round(v, 3) for v in Ls])
