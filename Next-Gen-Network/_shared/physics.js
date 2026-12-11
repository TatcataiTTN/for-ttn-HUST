/* Công thức vật lý chạy trong trình duyệt (và Node để kiểm chéo). Viết độc lập với build/phys.py.
   Giả định: quỹ đạo tròn, Trái Đất cầu, bỏ qua Trái Đất tự quay, J2, khúc xạ. */
(function (root) {
  'use strict';
  var R = 6378.137, MU = 398600.4418, C = 299792.458, D2R = Math.PI / 180;
  var KH = { a: [-5.33980, -0.35351, -0.23789, -0.94158], b: [-0.10008, 1.26970, 0.86036, 0.64552], c: [1.13098, 0.45400, 0.15354, 0.16817], m: -0.18961, cc: 0.71147 };
  var KV = { a: [-3.80595, -3.44965, -0.39902, 0.50167], b: [0.56934, -0.22911, 0.73042, 1.07319], c: [0.81061, 0.51059, 0.11899, 0.27195], m: -0.16398, cc: 0.63297 };
  var AH = { a: [-0.14318, 0.29591, 0.32177, -5.37610, 16.1721], b: [1.82442, 0.77564, 0.63773, -0.96230, -3.29980], c: [-0.55187, 0.19822, 0.13164, 1.47828, 3.43990], m: 0.67849, cc: -1.95537 };
  var AV = { a: [-0.07771, 0.56727, -0.20238, -48.2991, 48.5833], b: [2.33840, 0.95545, 1.14520, 0.791669, 0.791459], c: [-0.76284, 0.54039, 0.26809, 0.116226, 0.116479], m: -0.053739, cc: 0.83433 };
  function fit(p, f, pow10) {
    var lf = Math.log10(f), s = p.m * lf + p.cc;
    for (var j = 0; j < p.a.length; j++) { var z = (lf - p.b[j]) / p.c[j]; s += p.a[j] * Math.exp(-z * z); }
    return pow10 ? Math.pow(10, s) : s;
  }
  var P = {
    R: R, MU: MU, C: C,
    vCirc: function (h) { return Math.sqrt(MU / (R + h)); },
    periodMin: function (h) { return 2 * Math.PI * Math.sqrt(Math.pow(R + h, 3) / MU) / 60; },
    horizonKm: function (hm) { return Math.sqrt(2 * R * hm / 1000); },
    maxGroundRange: function (h) { return R * Math.acos(R / (R + h)); },
    lam: function (h, e) { var r = e * D2R; return Math.acos(R * Math.cos(r) / (R + h)) - r; },
    capRadius: function (h, e) { return R * P.lam(h, e); },
    visibleS: function (h, e) { return P.lam(h, e) / Math.PI * P.periodMin(h) * 60; },
    nMin: function (h, e) { var d = 1 - Math.cos(P.lam(h, e)); return d < 1e-12 ? Infinity : 2 / d; },
    rttLbMs: function (h) { return 4 * h / C * 1000; },
    oneWayMs: function (d) { return d / C * 1000; },
    fsplDb: function (fGHz, d) { return 32.4 + 20 * Math.log10(fGHz * 1000) + 20 * Math.log10(d); },   // dạng (6) của P.525 (hằng số làm tròn 32,4)
    fsplExactDb: function (fGHz, d) { return 20 * Math.log10(4 * Math.PI * d * 1000 * fGHz * 1e9 / (C * 1000)); },   // dạng (5)
    dopplerHz: function (fHz, h, e) { var w = Math.sqrt(MU / Math.pow(R + h, 3)); return fHz * w * R * Math.cos(e * D2R) / C; },   // dạng đóng của 3GPP
    darkFraction: function (h, beta) {
      var q = R / (R + h), b = (beta || 0) * D2R, x = (q * q - Math.pow(Math.sin(b), 2)) / Math.pow(Math.cos(b), 2);
      return x <= 0 ? 0 : Math.asin(Math.min(1, Math.sqrt(x))) / Math.PI;
    },
    darkMinutes: function (h, beta) { return P.darkFraction(h, beta) * P.periodMin(h); },
    betaCritDeg: function (h) { return Math.asin(R / (R + h)) / D2R; },
    orbitsPerDay: function (h) { return 1440 / P.periodMin(h); },
    solarKw: function (area, eff, pack, flux) { return area * (flux == null ? 1.361 : flux) * eff * pack; },
    batteryKwhPerKw: function (h, beta) { return P.darkMinutes(h, beta) / 60; },
    rainKAlpha: function (f, pol, elev, tilt) {
      var kH = fit(KH, f, true), kV = fit(KV, f, true), aH = fit(AH, f, false), aV = fit(AV, f, false);
      if (pol === 'H') return { k: kH, a: aH };
      if (pol === 'V') return { k: kV, a: aV };
      var c2 = Math.pow(Math.cos((elev == null ? 90 : elev) * D2R), 2) * Math.cos(2 * (tilt == null ? 45 : tilt) * D2R);
      var k = (kH + kV + (kH - kV) * c2) / 2;
      return { k: k, a: (kH * aH + kV * aV + (kH * aH - kV * aV) * c2) / (2 * k) };
    },
    rainDbPerKm: function (f, rate, pol, elev) { var q = P.rainKAlpha(f, pol, elev); return q.k * Math.pow(rate, q.a); },
    steerDeg: function (dphi, dl) { var x = dphi * D2R / (2 * Math.PI * dl); return Math.asin(Math.max(-1, Math.min(1, x))) / D2R; },
    arrayFactor: function (n, dl, dphi, th) {
      var psi = 2 * Math.PI * dl * Math.sin(th * D2R) - dphi * D2R;
      if (Math.abs(Math.sin(psi / 2)) < 1e-12) return 1;
      return Math.abs(Math.sin(n * psi / 2) / (n * Math.sin(psi / 2)));
    },
    // lượt bay qua đỉnh đầu: trả về mảng {t, el, fd} theo hình học (không dùng công thức đóng, để đối chiếu)
    pass: function (h, fHz, steps) {
      var rs = R + h, w = Math.sqrt(MU / Math.pow(rs, 3)), th0 = Math.acos(R / rs), out = [];
      for (var i = 0; i <= steps; i++) {
        var th = -th0 + 2 * th0 * i / steps, rho = Math.sqrt(R * R + rs * rs - 2 * R * rs * Math.cos(th));
        var rdot = R * rs * Math.sin(th) * w / rho;
        out.push({ t: th / w, el: Math.asin(Math.max(-1, Math.min(1, (rs * Math.cos(th) - R) / rho))) / D2R, fd: -fHz * rdot / C / 1000 });
      }
      return out;
    },
    // ngân sách đường truyền, độ sẵn sàng, TCP (module 15, 17); viết độc lập với phys.py
    slantRange: function (h, e) { var s = Math.sin(e * D2R); return Math.sqrt(R * R * s * s + 2 * R * h + h * h) - R * s; },
    shannonMbps: function (bMHz, snrDb) { return bMHz * Math.log(1 + Math.pow(10, snrDb / 10)) / Math.LN2; },
    rawRateMbps: function (nsc, bits, nsym, fps) { return nsc * bits * nsym * fps / 1e6; },
    nines: function (aPct) { return -Math.log(1 - aPct / 100) / Math.LN10; },
    downtimeMinYear: function (aPct) { return (100 - aPct) / 100 * 525600; },
    tcpCapBps: function (w, rttMs) { return w * 1000 / rttMs; },
    bdpBytes: function (mbps, rttMs) { return mbps * 125000 * rttMs / 1000; },
    fmt: function (x, nd) {
      nd = nd == null ? 2 : nd;
      return Number(x).toLocaleString('vi-VN', { minimumFractionDigits: nd, maximumFractionDigits: nd });
    }
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = P; else root.NGN = P;
})(typeof window !== 'undefined' ? window : this);
