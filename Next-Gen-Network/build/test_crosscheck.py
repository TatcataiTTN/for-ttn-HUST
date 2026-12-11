# -*- coding: utf-8 -*-
"""So khớp hai bản công thức độc lập (Python vs JavaScript/Node) trên lưới đầu vào. Dung sai tương đối 1e-9.
Chạy: /opt/anaconda3/bin/python build/test_crosscheck.py   (cần node)"""
import json, math, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); import phys as P
H = [340, 485, 550, 1150, 35786]; E = [0, 20, 25, 30, 45, 80]
cases = []
for h in H:
    cases += [("vCirc", [h], P.v_circ(h)), ("periodMin", [h], P.period_min(h)), ("maxGroundRange", [h], P.max_ground_range(h)), ("rttLbMs", [h], P.rtt_lb_ms(h)),
              ("orbitsPerDay", [h], P.orbits_per_day(h)), ("betaCritDeg", [h], P.beta_crit_deg(h))]
    for e in E:
        if h < 1000 or e >= 20:
            cases += [("lam", [h, e], P.lam(h, e)), ("capRadius", [h, e], P.cap_radius(h, e)), ("visibleS", [h, e], P.visible_s(h, e)), ("nMin", [h, e], P.n_min(h, e)),
                      ("dopplerHz", [12e9, h, e], P.doppler_hz(12e9, h, e)), ("dopplerHz", [20e9, h, e], P.doppler_hz(20e9, h, e))]
    for b in (0, 20, 45, 60, 68, 70, 89):
        cases += [("darkFraction", [h, b], P.dark_fraction(h, b)), ("darkMinutes", [h, b], P.dark_minutes(h, b)), ("batteryKwhPerKw", [h, b], P.battery_kwh_per_kw(h, b))]
    for f in (2, 12, 20, 30):
        cases += [("fsplDb", [f, h], P.fspl_db(f, h))]
for hm in (10, 50, 300): cases.append(("horizonKm", [hm], P.horizon_km(hm)))
for f in (1, 2, 4, 7, 12, 20, 30, 50, 100):
    for pol in ("H", "V", "C"):
        k, a = P.rain_kalpha(f, pol, 40.0, 45.0)
        cases.append(("rainKAlpha:k", [f, pol, 40.0, 45.0], k)); cases.append(("rainKAlpha:a", [f, pol, 40.0, 45.0], a))
        for r in (5, 25, 50, 100): cases.append(("rainDbPerKm", [f, r, pol, 40.0], P.rain_db_per_km(f, r, pol, 40.0)))
for dphi in (-120, -30, 0, 45, 90, 150):
    for dl in (0.5, 0.6, 0.75):
        cases.append(("steerDeg", [dphi, dl], P.steer_deg(dphi, dl)))
        for th in (-60, -20, 0, 17.5, 40, 80): cases.append(("arrayFactor", [16, dl, dphi, th], P.array_factor(16, dl, dphi, th)))
cases += [("solarKw", [104.96, 0.22, 0.9], P.solar_kw(104.96, 0.22, 0.9))]
for f in (2, 12, 30):
    for h in H: cases.append(("fsplExactDb", [f, h], P.fspl_exact_db(f, h)))   # dạng (5) chính xác, tính độc lập ở hai bản
for h in (340, 485, 550, 630, 1200):
    for e in (10, 25, 40, 60, 90): cases.append(("slantRange", [h, e], P.slant_range(h, e)))
for b in (60, 240, 480):
    for s in (0, 5, 10, 18.7, 25): cases.append(("shannonMbps", [b, s], P.shannon_mbps(b, s)))
cases.append(("rawRateMbps", [1020, 4, 298, 750], P.raw_rate_mbps(1020, 4, 298, 750)))
for a in (90, 96.37, 99, 99.72, 99.9, 99.99, 99.999):
    cases += [("nines", [a], P.nines(a)), ("downtimeMinYear", [a], P.downtime_min_year(a))]
for w in (65535, 1048576):
    for r in (20, 50, 560): cases.append(("tcpCapBps", [w, r], P.tcp_cap_bps(w, r)))
for mb in (100, 178, 400):
    for r in (50, 560): cases.append(("bdpBytes", [mb, r], P.bdp_bytes(mb, r)))
js = HERE.parent / "_shared" / "physics.js"
prog = """const P=require(%s);const cs=JSON.parse(require('fs').readFileSync(0,'utf8'));
const out=cs.map(([n,a])=>{ if(n.startsWith('rainKAlpha:')){const q=P.rainKAlpha(a[0],a[1],a[2],a[3]);return n.endsWith(':k')?q.k:q.a}
 return P[n](...a)});console.log(JSON.stringify(out));""" % json.dumps(str(js))
r = subprocess.run(["node", "-e", prog], input=json.dumps([[n, a] for n, a, _ in cases]), capture_output=True, text=True)
assert r.returncode == 0, r.stderr
got = json.loads(r.stdout); bad = 0; worst = 0.0
for (n, a, want), g in zip(cases, got):
    rel = abs(g - want) / max(abs(want), 1e-12) if abs(want) > 1e-9 else abs(g - want)
    worst = max(worst, rel)
    if rel > 1e-9: bad += 1; print("LỆCH", n, a, "py", want, "js", g)
# pass(): đỉnh Doppler theo hình học phải khớp công thức đóng ở góc ngẩng 25 độ
pas = json.loads(subprocess.run(["node", "-e", "const P=require(%s);console.log(JSON.stringify(P.pass(550,12e9,4000)))" % json.dumps(str(js))], capture_output=True, text=True).stdout)
k = min(range(len(pas)), key=lambda i: abs(pas[i]["el"] - 25) if pas[i]["fd"] > 0 else 9e9)
geo, closed = pas[k]["fd"] * 1000, P.doppler_hz(12e9, 550, pas[k]["el"])
print(f"pass() hình học tại góc {pas[k]['el']:.2f} độ: {geo:.1f} Hz; công thức đóng: {closed:.1f} Hz; lệch {abs(geo-closed)/closed:.2e}")
assert abs(geo - closed) / closed < 1e-3
print(f"{len(cases)} phép so khớp Python-JS, lệch tương đối lớn nhất {worst:.2e}, {bad} phép lệch quá 1e-9")
sys.exit(1 if bad else 0)
