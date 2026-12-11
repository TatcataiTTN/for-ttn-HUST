# -*- coding: utf-8 -*-
"""Công thức vật lý của site. MỌI số hiện trên trang (ví dụ có lời giải, đáp án quiz) đều gọi các hàm này.
Bản JavaScript độc lập nằm ở _shared/physics.js; build/test_crosscheck.py so hai bản.
Giả định chung: quỹ đạo tròn, Trái Đất hình cầu bán kính R, bỏ qua Trái Đất tự quay, J2 và khúc xạ.
Nguồn công thức: vận tốc/chu kỳ [S33, tr. 92, 154]; Lbf [S36, tr. 5]; mưa [S37, tr. 1-2, 6]; Doppler [S35, tr. 41-42];
bóng tối [S33, tr. 137-139]; 4h/c: hình học (đường lên, xuống, lên, xuống)."""
import math

R = 6378.137            # km (bán kính Trái Đất xích đạo, WGS-84)
MU = 398600.4418        # km^3/s^2
C = 299792.458          # km/s
GEO_H = 35786.0         # km
SOLAR_FLUX = 1.361      # kW/m^2 (giả định của S29)

def v_circ(h):          # km/s
    return math.sqrt(MU / (R + h))
def period_min(h):      # phút
    return 2 * math.pi * math.sqrt((R + h) ** 3 / MU) / 60
def horizon_km(h_m):    # km, đường chân trời từ cột cao h_m mét
    return math.sqrt(2 * R * h_m / 1000)
def max_ground_range(h):  # km, cự ly mặt đất xa nhất còn thấy vệ tinh ở góc ngẩng 0
    return R * math.acos(R / (R + h))
def lam(h, e_deg):      # rad, góc ở tâm của vùng phủ
    e = math.radians(e_deg)
    return math.acos(R * math.cos(e) / (R + h)) - e
def cap_radius(h, e_deg):   # km
    return R * lam(h, e_deg)
def visible_s(h, e_deg):    # giây, lượt qua đỉnh đầu
    return lam(h, e_deg) / math.pi * period_min(h) * 60
def n_min(h, e_deg):        # cận dưới số vệ tinh phủ kín (chỏm không chồng nhau)
    d = 1 - math.cos(lam(h, e_deg))
    return float("inf") if d < 1e-12 else 2 / d     # góc ngẩng 90 độ: vùng phủ bằng 0
def slant_range(h, e_deg):      # km, cự ly xiên tới vệ tinh ở góc ngẩng e
    e = math.radians(e_deg); return math.sqrt((R + h) ** 2 - (R * math.cos(e)) ** 2) - R * math.sin(e)
def rtt_lb_ms(h):           # ms, 4h/c, vệ tinh ngay trên đầu, bỏ xử lý và đoạn mặt đất
    return 4 * h / C * 1000
def oneway_ms(d_km):
    return d_km / C * 1000
def fspl_db(f_ghz, d_km):   # dB, ITU-R P.525 (6): f MHz, d km
    return 32.4 + 20 * math.log10(f_ghz * 1000) + 20 * math.log10(d_km)
def fspl_exact_db(f_ghz, d_km):   # dạng (5) của P.525: 20 log10(4 pi d / lambda)
    return 20 * math.log10(4 * math.pi * d_km * 1000 * f_ghz * 1e9 / (C * 1000))
def doppler_hz(f_hz, h, e_deg):
    return f_hz / (C * 1000) * (v_circ(h) * 1000) * R / (R + h) * math.cos(math.radians(e_deg))
def dark_fraction(h, beta_deg=0.0):
    q = R / (R + h); b = math.radians(beta_deg)
    x = (q * q - math.sin(b) ** 2) / math.cos(b) ** 2
    return 0.0 if x <= 0 else math.asin(math.sqrt(min(1.0, x))) / math.pi
def dark_minutes(h, beta_deg=0.0):
    return dark_fraction(h, beta_deg) * period_min(h)
def beta_crit_deg(h):
    return math.degrees(math.asin(R / (R + h)))
def orbits_per_day(h):
    return 1440 / period_min(h)
def solar_kw(area_m2, eff=0.22, pack=0.9, flux=SOLAR_FLUX):
    return area_m2 * flux * eff * pack
def battery_kwh_per_kw(h, beta_deg=0.0):    # kWh cần cấp trong bóng tối cho mỗi 1 kW tải
    return dark_minutes(h, beta_deg) / 60

# ---- Mưa: ITU-R P.838-3 (hằng số in ở Bảng 1-4, S37 tr. 2) ----
_KH = dict(a=[-5.33980, -0.35351, -0.23789, -0.94158], b=[-0.10008, 1.26970, 0.86036, 0.64552], c=[1.13098, 0.45400, 0.15354, 0.16817], m=-0.18961, cc=0.71147)
_KV = dict(a=[-3.80595, -3.44965, -0.39902, 0.50167], b=[0.56934, -0.22911, 0.73042, 1.07319], c=[0.81061, 0.51059, 0.11899, 0.27195], m=-0.16398, cc=0.63297)
_AH = dict(a=[-0.14318, 0.29591, 0.32177, -5.37610, 16.1721], b=[1.82442, 0.77564, 0.63773, -0.96230, -3.29980], c=[-0.55187, 0.19822, 0.13164, 1.47828, 3.43990], m=0.67849, cc=-1.95537)
_AV = dict(a=[-0.07771, 0.56727, -0.20238, -48.2991, 48.5833], b=[2.33840, 0.95545, 1.14520, 0.791669, 0.791459], c=[-0.76284, 0.54039, 0.26809, 0.116226, 0.116479], m=-0.053739, cc=0.83433)
def _fit(p, f_ghz, log10_out):
    lf = math.log10(f_ghz)
    s = sum(a * math.exp(-((lf - b) / c) ** 2) for a, b, c in zip(p['a'], p['b'], p['c'])) + p['m'] * lf + p['cc']
    return 10 ** s if log10_out else s
def rain_kalpha(f_ghz, pol='H', elev_deg=90.0, tilt_deg=45.0):
    kH, kV, aH, aV = _fit(_KH, f_ghz, True), _fit(_KV, f_ghz, True), _fit(_AH, f_ghz, False), _fit(_AV, f_ghz, False)
    if pol == 'H': return kH, aH
    if pol == 'V': return kV, aV
    th, ta = math.radians(elev_deg), math.radians(tilt_deg)     # công thức (4), (5)
    k = (kH + kV + (kH - kV) * math.cos(th) ** 2 * math.cos(2 * ta)) / 2
    a = (kH * aH + kV * aV + (kH * aH - kV * aV) * math.cos(th) ** 2 * math.cos(2 * ta)) / (2 * k)
    return k, a
def rain_db_per_km(f_ghz, rate_mmh, pol='H', elev_deg=90.0):
    k, a = rain_kalpha(f_ghz, pol, elev_deg)
    return k * rate_mmh ** a

# ---- Mảng pha (kiến thức nền): hướng búp theo trễ pha giữa các phần tử ----
def steer_deg(dphi_deg, d_over_lambda):
    x = math.radians(dphi_deg) / (2 * math.pi * d_over_lambda)
    return math.degrees(math.asin(max(-1.0, min(1.0, x))))
def array_factor(n, d_over_lambda, dphi_deg, theta_deg):
    th, ph = math.radians(theta_deg), math.radians(dphi_deg)
    psi = 2 * math.pi * d_over_lambda * math.sin(th) - ph
    if abs(math.sin(psi / 2)) < 1e-12: return 1.0
    return abs(math.sin(n * psi / 2) / (n * math.sin(psi / 2)))

# ---- ngân sách đường truyền, độ sẵn sàng, TCP (module 15, 17) ----
def shannon_mbps(b_mhz, snr_db):          # Mbit/s, giới hạn Shannon C = B·log2(1 + SNR)
    return b_mhz * math.log2(1 + 10 ** (snr_db / 10))
def raw_rate_mbps(n_sc, bits, n_sym, frames_per_s):   # Mbit/s, sóng mang × bit/ký hiệu × ký hiệu/khung × khung/giây
    return n_sc * bits * n_sym * frames_per_s / 1e6
def nines(avail_pct):                     # số chữ số 9 = −log10(1 − A)
    return -math.log10(1 - avail_pct / 100)
def downtime_min_year(avail_pct):         # phút mất kết nối mỗi năm, năm 365 ngày (như bảng chữ số 9 của sổ cái E15)
    return (1 - avail_pct / 100) * 365 * 24 * 60
def tcp_cap_bps(window_bytes, rtt_ms):    # byte/s, trần thông lượng TCP = cửa sổ / RTT (RFC 2488, mục 4.2)
    return window_bytes / (rtt_ms / 1000)
def bdp_bytes(rate_mbps, rtt_ms):         # byte, tích trễ × băng thông (RFC 2488, mục 2)
    return rate_mbps * 1e6 / 8 * rtt_ms / 1000

def fmt(x, nd=2):       # định dạng số kiểu Việt: dấu phẩy thập phân, dấu chấm nghìn
    s = f"{x:,.{nd}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s
