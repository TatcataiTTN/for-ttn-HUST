# -*- coding: utf-8 -*-
"""Sáu đồ thị cho slide (1100x470 px, chữ >= 20 px khi hiển thị 1:1), tính từ phys.py. Chạy: python3 gen_charts.py"""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import phys as P
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "diagrams"
NAVY, RED, TEAL, GREY = "#003366", "#ce1628", "#0f766e", "#6b7280"
plt.rcParams.update({"font.size": 15, "axes.titlesize": 16, "axes.labelsize": 15, "xtick.labelsize": 14, "ytick.labelsize": 14, "font.family": "DejaVu Sans",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25, "lines.linewidth": 3})
def vn(x, nd=1): return P.fmt(x, nd)
def save(fig, name): fig.savefig(OUT / f"{name}.png", dpi=100, facecolor="white"); plt.close(fig); print(name)
FS = (11, 4.7)

h = np.linspace(300, 1300, 300)
fig, ax = plt.subplots(1, 2, figsize=FS)
for a, y, t, c in ((ax[0], [P.v_circ(x) for x in h], "Tốc độ (km/s)", NAVY), (ax[1], [P.period_min(x) for x in h], "Một vòng (phút)", TEAL)):
    a.plot(h, y, color=c); a.set_title(t); a.set_xlabel("Độ cao (km)")
    for hh in (340, 550, 1150):
        yy = P.v_circ(hh) if a is ax[0] else P.period_min(hh); a.plot(hh, yy, "o", color=RED, ms=8)
        a.annotate(f"{hh} km: {vn(yy, 2)}", (hh, yy), textcoords="offset points", xytext=(10, 6 if a is ax[0] else -18), fontsize=13)
fig.tight_layout(w_pad=2.5); save(fig, "chart-quydao")

fig, ax = plt.subplots(figsize=FS)
for e, c in ((20, TEAL), (25, NAVY), (30, RED)):
    ax.plot(h, [P.n_min(x, e) for x in h], color=c, label=f"góc ngẩng {e}°")
for hh in (340, 550):
    n = P.n_min(hh, 25); ax.plot(hh, n, "o", color=NAVY, ms=8); ax.annotate(f"{hh} km: {vn(n, 0)}", (hh, n), textcoords="offset points", xytext=(10, 8), fontsize=13)
ax.set_xlabel("Độ cao (km)"); ax.set_ylabel("Cận dưới số vệ tinh"); ax.set_title("Cận dưới số vệ tinh để chỏm phủ ghép khít Trái Đất"); ax.legend(frameon=False)
fig.tight_layout(); save(fig, "chart-nmin")

d = np.logspace(math.log10(300), math.log10(40000), 300)
fig, ax = plt.subplots(figsize=FS); ax.semilogx(d, [P.fspl_db(12, x) for x in d], color=NAVY)
for dd, lab, off in ((550, "550 km", (10, -22)), (35786, "địa tĩnh 35.786 km", (-250, -38))):
    y = P.fspl_db(12, dd); ax.plot(dd, y, "o", color=RED, ms=8); ax.annotate(f"{lab}: {vn(y, 1)} dB", (dd, y), textcoords="offset points", xytext=off, fontsize=13)
ax.set_xlabel("Cự ly (km, thang log)"); ax.set_ylabel("Suy hao tự do (dB)"); ax.set_title("12 GHz, ITU-R P.525 dạng (6)"); fig.tight_layout(); save(fig, "chart-fspl")

r = np.linspace(0, 100, 200); fig, ax = plt.subplots(figsize=FS)
for f_, c, ls in ((12, NAVY, "-"), (20, RED, "--")):
    ax.plot(r, [P.rain_db_per_km(f_, x) for x in r], color=c, ls=ls, label=f"{f_} GHz"); ax.annotate(f"{f_} GHz", (100, P.rain_db_per_km(f_, 100)), textcoords="offset points", xytext=(5, -4), fontsize=13, color=c)
ax.set_xlabel("Cường độ mưa R (mm/h)"); ax.set_ylabel("Suy hao riêng γ (dB/km)"); ax.set_title("ITU-R P.838-3, phân cực ngang, γ = k·R^α"); ax.set_xlim(0, 112); fig.tight_layout(); save(fig, "chart-mua")

H0 = 550; w = math.sqrt(P.MU / (P.R + H0) ** 3); th0 = math.acos(P.R / (P.R + H0)); t = np.linspace(-th0 / w, th0 / w, 800); th = w * t; rs = P.R + H0
rho = np.sqrt(P.R ** 2 + rs ** 2 - 2 * P.R * rs * np.cos(th)); rdot = P.R * rs * np.sin(th) * w / rho
el = np.degrees(np.arcsin(np.clip((rs * np.cos(th) - P.R) / rho, -1, 1))); fd = -12e9 * rdot / P.C / 1e3
fig, ax = plt.subplots(2, 1, figsize=(11, 4.9), sharex=True)
ax[0].plot(t, el, color=TEAL); ax[0].set_ylabel("Góc ngẩng (độ)"); ax[0].axhline(25, color=GREY, ls=":", lw=2); ax[0].text(t[0] + 12, 29, "25°", color=GREY)
ax[1].plot(t, fd, color=NAVY); ax[1].set_ylabel("Doppler (kHz)"); ax[1].set_xlabel("Giây so với lúc qua đỉnh đầu"); ax[1].axhline(0, color=GREY, lw=1)
i25 = int(np.argmax(el >= 25))
for i in (i25, len(t) - 1 - i25):
    ax[0].plot(t[i], el[i], "o", color=RED, ms=8); ax[1].plot(t[i], fd[i], "o", color=RED, ms=8)
ax[1].annotate(f"+{vn(abs(fd[i25]), 0)} kHz ở 25°", (t[i25], fd[i25]), textcoords="offset points", xytext=(18, -34), fontsize=13); ax[1].annotate(f"−{vn(abs(fd[i25]), 0)} kHz ở 25°", (t[-1 - i25], fd[-1 - i25]), textcoords="offset points", xytext=(-190, 22), fontsize=13)
ax[0].set_title("Một lượt qua đỉnh đầu: 550 km, 12 GHz, bỏ qua Trái Đất tự quay"); fig.tight_layout(); save(fig, "chart-doppler")

b = np.linspace(0, 90, 400); fig, ax = plt.subplots(figsize=FS)
for hh, c, ls in ((340, TEAL, "-"), (485, NAVY, "-"), (1150, RED, "--")):
    ax.plot(b, [P.dark_fraction(hh, x) * 100 for x in b], color=c, ls=ls, label=f"{hh} km")
ax.plot(0, P.dark_fraction(485) * 100, "o", color=NAVY, ms=8); ax.annotate(f"β = 0, 485 km: {vn(P.dark_fraction(485) * 100, 1)}% mỗi vòng", (0, P.dark_fraction(485) * 100), textcoords="offset points", xytext=(12, 10), fontsize=13)
ax.set_xlabel("Góc β (độ)"); ax.set_ylabel("Phần vòng trong tối (%)"); ax.set_title("Phần thời gian trong bóng Trái Đất, bóng trụ (công thức NASA)"); ax.legend(frameon=False, title="Độ cao"); ax.set_ylim(0, 45)
fig.tight_layout(); save(fig, "chart-beta")

fig = plt.figure(figsize=(11, 4.7)); ax = fig.add_subplot(111, projection="polar"); ax.set_theta_zero_location("N"); ax.set_theta_direction(-1); ax.set_thetamin(-90); ax.set_thetamax(90)
th = np.linspace(-90, 90, 721)
for dp, c, ls in ((0, GREY, ":"), (60, RED, "-")):
    ax.plot(np.radians(th), [P.array_factor(16, 0.5, dp, t) for t in th], color=c, ls=ls, label=f"Δφ = {dp}°" + (f" → búp ở {vn(P.steer_deg(dp, 0.5), 1)}°" if dp else " → búp vuông góc"))
ax.set_rticks([0.5, 1.0]); ax.set_title("N = 16 phần tử, d = 0,5λ: biên độ chuẩn hóa của hệ số mảng", pad=18); ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.18), frameon=False, ncol=2); fig.tight_layout(); save(fig, "chart-array")
