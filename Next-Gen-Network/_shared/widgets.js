/* Công cụ tương tác (không backend). Mỗi widget: <div class="sim" data-widget="orbit|link|array|doppler|eclipse|latency|budget">.
   Kết quả có data-raw (giá trị thô) để kiểm thử tự động so với bản Python. Công thức: _shared/physics.js. */
(function () {
  'use strict';
  var P = window.NGN, NAVY = '#003366', RED = '#ce1628', GREY = '#6b7280', TEAL = '#0f766e';
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function f(x, n) { return isFinite(x) ? P.fmt(x, n) : '∞'; }
  function ctxOf(c, w, h) { var d = window.devicePixelRatio || 1; c.width = w * d; c.height = h * d; c.style.aspectRatio = w + '/' + h; var x = c.getContext('2d'); x.scale(d, d); x.clearRect(0, 0, w, h); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); return x; }
  function slider(label, id, min, max, step, val, unit) {
    return '<label>' + label + ' <input type="range" id="' + id + '" min="' + min + '" max="' + max + '" step="' + step + '" value="' + val + '"><span class="val" id="' + id + '_v"></span> ' + (unit || '') + '</label>';
  }
  function out(items) { return '<div class="out">' + items.map(function (o) { return '<div class="o"><small>' + o[1] + '</small><b id="' + o[0] + '" data-raw="">–</b></div>'; }).join('') + '</div>'; }
  function set(root, id, raw, text) { var e = root.querySelector('#' + id); if (e) { e.dataset.raw = String(raw); e.textContent = text; } }
  function axes(x, W, H, m, xlab, ylab) {
    x.strokeStyle = '#9aa3b2'; x.lineWidth = 1; x.beginPath(); x.moveTo(m.l, m.t); x.lineTo(m.l, H - m.b); x.lineTo(W - m.r, H - m.b); x.stroke();
    x.fillStyle = '#374151'; x.font = '13px sans-serif'; x.textAlign = 'center'; x.fillText(xlab, (m.l + W - m.r) / 2, H - 6);
    x.save(); x.translate(14, (m.t + H - m.b) / 2); x.rotate(-Math.PI / 2); x.fillText(ylab, 0, 0); x.restore();
  }

  var W = {};
  W.horizon = function (r) {
    r.innerHTML = '<div class="simh">Đường chân trời: cột phát và vệ tinh</div><p class="simd">Từ độ cao h, đường nhìn thẳng chạm mặt đất ở khoảng cách d ≈ √(2·R·h) (cột thấp) hoặc d = R·arccos(R/(R+h)) (chính xác hơn khi h lớn). Chưa tính khúc xạ khí quyển và vật cản.</p>' +
      '<div class="row"><label>Chiều cao cột <input type="number" id="hm" value="50" min="1" max="2000"> m</label><label>Độ cao vệ tinh <input type="number" id="hk" value="550" min="100" max="40000"> km</label></div>' +
      out([['d1', 'Chân trời từ cột (km), công thức gần đúng'], ['d2', 'Chân trời từ cột (km), công thức chính xác'], ['d3', 'Cự ly mặt đất xa nhất thấy vệ tinh ở góc ngẩng 0° (km)'], ['ratio', 'Vệ tinh thấy xa hơn cột bao nhiêu lần']]) +
      '<p class="note">Thấy được ở góc ngẩng 0° chưa phải là dùng được: nhà cửa, cây, núi và khí quyển dày chắn mất, nên hệ thống đòi góc ngẩng tối thiểu (mô-đun 02, 03).</p>';
    function upd() {
      var hm = +r.querySelector('#hm').value, hk = +r.querySelector('#hk').value, a = P.horizonKm(hm), b = P.R * Math.acos(P.R / (P.R + hm / 1000)), c = P.maxGroundRange(hk);
      set(r, 'd1', a, f(a, 2)); set(r, 'd2', b, f(b, 2)); set(r, 'd3', c, f(c, 0)); set(r, 'ratio', c / a, f(c / a, 1));
    }
    r.querySelectorAll('input').forEach(function (i) { i.oninput = upd; }); upd();
  };

  W.orbit = function (r) {
    r.innerHTML = '<div class="simh">Quỹ đạo, vùng phủ và thời gian nhìn thấy</div><p class="simd">Kéo độ cao và góc ngẩng tối thiểu; mọi số tính lại ngay bằng công thức ở mục “Công thức cần nhớ”. Quỹ đạo tròn, Trái Đất cầu, bỏ qua Trái Đất tự quay.</p>' +
      '<div class="row">' + slider('Độ cao h', 'h', 200, 2000, 5, 550, 'km') + slider('Góc ngẩng tối thiểu e', 'e', 0, 60, 1, 25, '°') + '</div>' +
      '<div class="row"><span>Đặt nhanh:</span>' + [340, 485, 550, 1150, 35786].map(function (h) { return '<button class="btn" data-h="' + h + '">' + (h === 35786 ? 'Địa tĩnh 35.786' : h) + ' km</button>'; }).join('') + '</div>' +
      out([['v', 'Tốc độ quỹ đạo (km/s)'], ['T', 'Một vòng (phút)'], ['lam', 'Góc ở tâm λ (độ)'], ['cap', 'Bán kính vùng phủ (km)'], ['vis', 'Thời gian nhìn thấy, qua đỉnh đầu (giây)'], ['nmin', 'Cận dưới số vệ tinh phủ kín'], ['opd', 'Số vòng mỗi ngày'], ['rtt', 'Cận dưới RTT = 4h/c (ms)']]) +
      '<canvas></canvas><p class="note">Hình vẽ đúng tỉ lệ độ cao so với bán kính Trái Đất (quỹ đạo vẽ cố định, Trái Đất co lại khi h tăng). Cận dưới số vệ tinh giả sử các chỏm ghép khít nhau, điều không làm được trên mặt cầu, nên số thật lớn hơn.</p>';
    var h = r.querySelector('#h'), e = r.querySelector('#e'), cv = r.querySelector('canvas');
    function upd() {
      var H = +h.value, E = +e.value; r.querySelector('#h_v').textContent = f(H, 0) + ' km'; r.querySelector('#e_v').textContent = E + '°';
      set(r, 'v', P.vCirc(H), f(P.vCirc(H), 3)); set(r, 'T', P.periodMin(H), f(P.periodMin(H), 2));
      var lam = P.lam(H, E); set(r, 'lam', lam * 180 / Math.PI, f(lam * 180 / Math.PI, 2)); set(r, 'cap', P.capRadius(H, E), f(P.capRadius(H, E), 1));
      var t = P.visibleS(H, E); set(r, 'vis', t, f(t, 0) + ' (' + Math.floor(t / 60) + ' phút ' + Math.round(t % 60) + ' s)');
      var n = P.nMin(H, E); set(r, 'nmin', n, isFinite(n) ? f(Math.ceil(n), 0) : '∞'); set(r, 'opd', P.orbitsPerDay(H), f(P.orbitsPerDay(H), 2)); set(r, 'rtt', P.rttLbMs(H), f(P.rttLbMs(H), 2));
      var x = ctxOf(cv, 760, 330), cx = 380, cy = 190, ro = 150, re = ro * P.R / (P.R + H);
      x.strokeStyle = '#c7cde0'; x.setLineDash([5, 4]); x.beginPath(); x.arc(cx, cy, ro, 0, 2 * Math.PI); x.stroke(); x.setLineDash([]);
      x.fillStyle = '#eef2fa'; x.strokeStyle = NAVY; x.lineWidth = 2; x.beginPath(); x.arc(cx, cy, re, 0, 2 * Math.PI); x.fill(); x.stroke();
      x.strokeStyle = TEAL; x.lineWidth = 7; x.beginPath(); x.arc(cx, cy, re, -Math.PI / 2 - lam, -Math.PI / 2 + lam); x.stroke();
      var sx = cx, sy = cy - ro; x.fillStyle = NAVY; x.fillRect(sx - 11, sy - 8, 22, 16); x.fillStyle = '#93c5fd'; x.fillRect(sx - 42, sy - 5, 28, 10); x.fillRect(sx + 14, sy - 5, 28, 10);
      [-1, 1].forEach(function (s) { var ax = cx + re * Math.sin(s * lam), ay = cy - re * Math.cos(s * lam); x.strokeStyle = RED; x.lineWidth = 1.6; x.beginPath(); x.moveTo(sx, sy + 8); x.lineTo(ax, ay); x.stroke(); x.fillStyle = RED; x.beginPath(); x.arc(ax, ay, 4, 0, 7); x.fill(); });
      x.fillStyle = '#1b2433'; x.font = '14px sans-serif'; x.textAlign = 'left'; x.fillText('h = ' + f(H, 0) + ' km, e = ' + E + '°  →  λ = ' + f(lam * 180 / Math.PI, 2) + '°', 16, 24);
      x.fillStyle = TEAL; x.fillText('dải xanh: chỏm được phủ', 16, 46); x.fillStyle = RED; x.fillText('chấm đỏ: người quan sát ở mép vùng phủ', 16, 66);
    }
    h.oninput = e.oninput = upd; r.querySelectorAll('[data-h]').forEach(function (b) { b.onclick = function () { var v = +b.dataset.h; if (v > 2000) { h.max = 36000; h.step = 1; } else { h.max = 2000; h.step = 5; } h.value = v; upd(); }; });
    upd();
  };

  W.link = function (r) {
    r.innerHTML = '<div class="simh">Suy hao đường truyền và suy hao do mưa</div><p class="simd">Hai khoản của “sổ thu chi” đường truyền: suy hao không gian tự do (ITU-R P.525, dạng 6) và suy hao riêng do mưa (ITU-R P.838-3). Đây là mô hình vật lý chung, không phải số đo trên Starlink.</p>' +
      '<div class="row"><label>Tần số <select id="f"><option>2</option><option selected>12</option><option>20</option><option>30</option><option>40</option></select> GHz</label>' +
      slider('Cự ly d', 'd', 300, 3000, 10, 550, 'km') + '<button class="btn" id="geo">So với địa tĩnh 35.786 km</button></div>' +
      out([['fs', 'Suy hao tự do (dB)'], ['fs2', 'Suy hao tự do tới địa tĩnh (dB)'], ['dd', 'Chênh (dB)']]) +
      '<div class="row"><label>Cường độ mưa R <input type="number" id="R" value="50" min="0" max="200"> mm/h</label><label>Phân cực <select id="pol"><option value="H">ngang</option><option value="V">đứng</option><option value="C">tròn</option></select></label>' +
      '<label>Góc ngẩng <input type="number" id="el" value="45" min="5" max="90"> °</label><label>Đoạn đường trong mưa <input type="number" id="L" value="3" min="0" max="30" step="0.5"> km</label></div>' +
      out([['k', 'Hệ số k'], ['a', 'Hệ số α'], ['g', 'Suy hao riêng γ = k·R^α (dB/km)'], ['tot', 'Tổng suy hao do mưa (dB)']]) +
      '<p class="note">Tổng suy hao mưa = γ nhân đoạn đường đi trong mưa; đoạn này phụ thuộc độ cao đỉnh mưa và góc ngẩng, bài này cho bạn nhập tay để thấy tác động. Phân cực tròn dùng góc nghiêng 45° (công thức 4, 5 của P.838-3).</p>';
    var fs = r.querySelector('#f'), d = r.querySelector('#d');
    function upd() {
      var F = +fs.value, D = +d.value; r.querySelector('#d_v').textContent = f(D, 0) + ' km';
      var a = P.fsplDb(F, D), g = P.fsplDb(F, 35786); set(r, 'fs', a, f(a, 1)); set(r, 'fs2', g, f(g, 1)); set(r, 'dd', g - a, f(g - a, 1));
      var rate = +r.querySelector('#R').value, pol = r.querySelector('#pol').value, el = +r.querySelector('#el').value, L = +r.querySelector('#L').value;
      var q = P.rainKAlpha(F, pol, el), gam = q.k * Math.pow(rate, q.a);
      set(r, 'k', q.k, f(q.k, 5)); set(r, 'a', q.a, f(q.a, 4)); set(r, 'g', gam, f(gam, 3)); set(r, 'tot', gam * L, f(gam * L, 2));
    }
    r.querySelectorAll('input,select').forEach(function (n) { n.oninput = upd; n.onchange = upd; }); r.querySelector('#geo').onclick = function () { d.value = 3000; upd(); };
    upd();
  };

  W.array = function (r) {
    r.innerHTML = '<div class="simh">Ăng-ten mảng pha: đổi hướng búp bằng độ lệch pha</div><p class="simd">Kiến thức nền (chưa có nguồn riêng trong bộ tài liệu). Mỗi phần tử phát cùng tín hiệu nhưng lệch pha đều Δφ; sóng cộng cùng pha ở một hướng và triệt nhau ở hướng khác. Đồ thị là biên độ chuẩn hóa của hệ số mảng của dàn tuyến tính đều.</p>' +
      '<div class="row">' + slider('Số phần tử N', 'n', 4, 64, 1, 16, '') + slider('Khoảng cách d/λ', 'dl', 0.4, 1.0, 0.05, 0.5, '') + slider('Lệch pha Δφ', 'dp', -180, 180, 1, 60, '°') + '</div>' +
      out([['st', 'Hướng búp chính (độ)'], ['bw', 'Độ rộng búp chính ≈ (độ)'], ['gl', 'Búp phụ (grating lobe)']]) + '<canvas></canvas>' +
      '<p class="note">Đặt Δφ = 0: búp chính vuông góc với mặt dàn. Tăng Δφ: búp nghiêng; nhưng d/λ lớn hơn 0,5 thì xuất hiện búp phụ cùng cường độ ở hướng khác. Độ rộng búp ≈ 0,886·λ/(N·d·cosθ) rad, công thức gần đúng cho dàn đều.</p>';
    var n = r.querySelector('#n'), dl = r.querySelector('#dl'), dp = r.querySelector('#dp'), cv = r.querySelector('canvas');
    function upd() {
      var N = +n.value, DL = +dl.value, DP = +dp.value; r.querySelector('#n_v').textContent = N; r.querySelector('#dl_v').textContent = f(DL, 2); r.querySelector('#dp_v').textContent = DP + '°';
      var steer = P.steerDeg(DP, DL), bw = 0.886 / (N * DL * Math.cos(steer * Math.PI / 180)) * 180 / Math.PI;
      set(r, 'st', steer, f(steer, 1)); set(r, 'bw', bw, f(bw, 1));
      var gl = []; for (var m = -2; m <= 2; m++) { if (!m) continue; var s = (DP * Math.PI / 180 + 2 * Math.PI * m) / (2 * Math.PI * DL); if (Math.abs(s) <= 1) gl.push(Math.asin(s) * 180 / Math.PI); }
      set(r, 'gl', gl.length, gl.length ? 'có, tại ' + gl.map(function (v) { return f(v, 0) + '°'; }).join(', ') : 'không');
      var x = ctxOf(cv, 760, 360), cx = 380, cy = 330, R0 = 280;
      x.strokeStyle = '#d5dae6'; x.lineWidth = 1; [0.25, 0.5, 0.75, 1].forEach(function (k) { x.beginPath(); x.arc(cx, cy, R0 * k, Math.PI, 2 * Math.PI); x.stroke(); });
      for (var a = -90; a <= 90; a += 30) { x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + R0 * Math.sin(a * Math.PI / 180), cy - R0 * Math.cos(a * Math.PI / 180)); x.stroke(); x.fillStyle = '#566074'; x.font = '12px sans-serif'; x.textAlign = 'center'; x.fillText(a + '°', cx + (R0 + 16) * Math.sin(a * Math.PI / 180), cy - (R0 + 14) * Math.cos(a * Math.PI / 180) + 4); }
      x.beginPath(); for (var t = -90; t <= 90; t += 0.25) { var v = P.arrayFactor(N, DL, DP, t) * R0, px = cx + v * Math.sin(t * Math.PI / 180), py = cy - v * Math.cos(t * Math.PI / 180); if (t === -90) x.moveTo(px, py); else x.lineTo(px, py); }
      x.closePath(); x.fillStyle = 'rgba(206,22,40,.18)'; x.fill(); x.strokeStyle = RED; x.lineWidth = 2; x.stroke();
      x.strokeStyle = NAVY; x.setLineDash([6, 4]); x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + R0 * Math.sin(steer * Math.PI / 180), cy - R0 * Math.cos(steer * Math.PI / 180)); x.stroke(); x.setLineDash([]);
      x.fillStyle = NAVY; x.textAlign = 'left'; x.font = '13px sans-serif'; x.fillText('nét đứt: hướng búp chính theo công thức', 14, 22);
    }
    [n, dl, dp].forEach(function (i) { i.oninput = upd; }); upd();
  };

  W.doppler = function (r) {
    r.innerHTML = '<div class="simh">Doppler trong một lượt vệ tinh bay qua đỉnh đầu</div><p class="simd">Dịch tần theo hình học (đạo hàm khoảng cách tới vệ tinh), không dùng công thức đóng; điểm đánh dấu so khớp công thức đóng của 3GPP. Bỏ qua Trái Đất tự quay và sai lệch đồng hồ.</p>' +
      '<div class="row"><label>Tần số <select id="f"><option value="2">2 GHz</option><option value="12" selected>12 GHz</option><option value="20">20 GHz</option></select></label>' + slider('Độ cao h', 'h', 340, 1200, 10, 550, 'km') + slider('Góc ngẩng tối thiểu e', 'e', 0, 60, 1, 25, '°') + '</div>' +
      out([['dm', 'Doppler tại góc e (kHz)'], ['d0', 'Cận trên hình học tại 0° (kHz)'], ['rel', 'Tỉ lệ so với tần số mang (phần triệu)'], ['sc', 'So với khoảng cách sóng mang con 234,375 kHz (S02)'], ['tp', 'Thời gian trên góc e (s)']]) +
      '<canvas></canvas><p class="note">Khoảng cách sóng mang con 234,375 kHz là của đường xuống Ku do nhóm UT Austin suy ra [S02, tr. 11]; chỉ có nghĩa khi so ở 12 GHz. Dấu dương: vệ tinh lại gần.</p>';
    var fs = r.querySelector('#f'), h = r.querySelector('#h'), e = r.querySelector('#e'), cv = r.querySelector('canvas');
    function upd() {
      var F = +fs.value * 1e9, H = +h.value, E = +e.value; r.querySelector('#h_v').textContent = H + ' km'; r.querySelector('#e_v').textContent = E + '°';
      var dm = P.dopplerHz(F, H, E) / 1e3, d0 = P.dopplerHz(F, H, 0) / 1e3;
      set(r, 'dm', dm, f(dm, 1)); set(r, 'd0', d0, f(d0, 1)); set(r, 'rel', dm * 1e3 / F * 1e6, f(dm * 1e3 / F * 1e6, 1));
      set(r, 'sc', dm / 234.375, +fs.value === 12 ? f(dm / 234.375, 2) + ' lần' : 'chỉ so ở 12 GHz'); set(r, 'tp', P.visibleS(H, E), f(P.visibleS(H, E), 0));
      var pts = P.pass(H, F, 600), x = ctxOf(cv, 760, 470), m = { l: 60, r: 20, t: 20, b: 40 }, w = 760 - m.l - m.r, hh = 190;
      var tmax = pts[pts.length - 1].t, dmax = Math.max.apply(null, pts.map(function (p) { return Math.abs(p.fd); })) * 1.1;
      function X(t) { return m.l + (t / tmax + 1) / 2 * w; }
      [['Góc ngẩng (độ)', function (p) { return p.el; }, 0, 90, 0], ['Doppler (kHz)', function (p) { return p.fd; }, -dmax, dmax, 1]].forEach(function (c, k) {
        var top = m.t + k * (hh + 28), Y = function (v) { return top + hh - (v - c[2]) / (c[3] - c[2]) * hh; };
        x.strokeStyle = '#9aa3b2'; x.beginPath(); x.moveTo(m.l, top); x.lineTo(m.l, top + hh); x.lineTo(m.l + w, top + hh); x.stroke();
        x.fillStyle = '#374151'; x.font = '12px sans-serif'; x.textAlign = 'right'; x.fillText(f(c[3], 0), m.l - 5, top + 10); x.fillText(f(c[2], 0), m.l - 5, top + hh); x.textAlign = 'left'; x.fillText(c[0], m.l + 6, top + 12);
        if (k === 1) { x.strokeStyle = '#d5dae6'; x.beginPath(); x.moveTo(m.l, Y(0)); x.lineTo(m.l + w, Y(0)); x.stroke(); }
        x.strokeStyle = k ? NAVY : TEAL; x.lineWidth = 2.2; x.beginPath(); pts.forEach(function (p, i) { var px = X(p.t), py = Y(c[1](p)); if (i) x.lineTo(px, py); else x.moveTo(px, py); }); x.stroke(); x.lineWidth = 1;
        if (k === 0) { x.strokeStyle = GREY; x.setLineDash([4, 4]); x.beginPath(); x.moveTo(m.l, Y(E)); x.lineTo(m.l + w, Y(E)); x.stroke(); x.setLineDash([]); }
      });
      var tt = -P.visibleS(H, E) / 2; x.fillStyle = RED; [tt, -tt].forEach(function (t) { x.beginPath(); x.arc(X(t), m.t + 2 * hh + 28 - (P.dopplerHz(F, H, E) / 1e3 * (t < 0 ? 1 : -1) + dmax) / (2 * dmax) * hh, 5, 0, 7); x.fill(); });
      x.fillStyle = '#374151'; x.textAlign = 'center'; x.fillText('Thời gian so với lúc qua đỉnh đầu (giây): từ ' + f(-tmax, 0) + ' đến ' + f(tmax, 0), m.l + w / 2, 462);
    }
    [fs, h, e].forEach(function (i) { i.oninput = upd; i.onchange = upd; }); upd();
  };

  W.eclipse = function (r) {
    r.innerHTML = '<div class="simh">Bóng tối, ắc quy và tấm pin</div><p class="simd">Bóng Trái Đất coi là hình trụ; β là góc giữa mặt phẳng quỹ đạo và hướng Mặt Trời. Phần ắc quy và diện tích pin là phép tính dạy học, không phải thông số Starlink.</p>' +
      '<div class="row">' + slider('Độ cao h', 'h', 340, 1200, 5, 485, 'km') + slider('Góc β', 'b', 0, 90, 1, 0, '°') + '</div>' +
      '<div class="row"><label>Độ xả sâu cho phép <input type="number" id="dod" value="20" min="5" max="100"> %</label><label>Diện tích pin <input type="number" id="area" value="104.96" min="1" step="0.01"> m²</label><label>Hiệu suất <input type="number" id="eff" value="22" min="5" max="45"> %</label><label>Hệ số lấp <input type="number" id="pack" value="90" min="50" max="100"> %</label></div>' +
      out([['df', 'Phần vòng trong tối (%)'], ['dm', 'Tối mỗi vòng (phút)'], ['lm', 'Sáng mỗi vòng (phút)'], ['opd', 'Số vòng mỗi ngày'], ['cy', 'Tối đa chu kỳ sạc xả trong 5 năm'], ['kwh', 'Điện ắc quy cấp cho 1 kW tải trong tối (kWh)'], ['cap', 'Dung lượng ắc quy cần cho 1 kW tải (kWh)'], ['pk', 'Công suất pin khi chiếu sáng (kW)'], ['avg', 'Trung bình cả vòng (kW)'], ['bc', 'β tới hạn: lớn hơn thì không còn bóng tối (độ)']]) + '<canvas></canvas>' +
      '<p class="note">Công suất pin = diện tích × 1,361 kW/m² × hiệu suất × hệ số lấp. Với 104,96 m², 22%, 90% ra khoảng 28 kW, con số mà nhóm Google dùng để ước tính cho V2 Mini [S29, tr. 12]; đây không phải số SpaceX công bố.</p>';
    var h = r.querySelector('#h'), b = r.querySelector('#b'), cv = r.querySelector('canvas');
    function upd() {
      var H = +h.value, B = +b.value, dod = +r.querySelector('#dod').value / 100, area = +r.querySelector('#area').value, eff = +r.querySelector('#eff').value / 100, pack = +r.querySelector('#pack').value / 100;
      r.querySelector('#h_v').textContent = H + ' km'; r.querySelector('#b_v').textContent = B + '°';
      var df = P.darkFraction(H, B), dm = P.darkMinutes(H, B), T = P.periodMin(H), kwh = P.batteryKwhPerKw(H, B), pk = P.solarKw(area, eff, pack);
      set(r, 'df', df * 100, f(df * 100, 2)); set(r, 'dm', dm, f(dm, 1)); set(r, 'lm', T - dm, f(T - dm, 1)); set(r, 'opd', P.orbitsPerDay(H), f(P.orbitsPerDay(H), 2));
      set(r, 'cy', df > 0 ? P.orbitsPerDay(H) * 365.25 * 5 : 0, df > 0 ? f(P.orbitsPerDay(H) * 365.25 * 5, 0) : '0 (không có bóng tối)'); set(r, 'kwh', kwh, f(kwh, 3)); set(r, 'cap', kwh / dod, f(kwh / dod, 2));
      set(r, 'pk', pk, f(pk, 2)); set(r, 'avg', pk * (1 - df), f(pk * (1 - df), 2)); set(r, 'bc', P.betaCritDeg(H), f(P.betaCritDeg(H), 1));
      var x = ctxOf(cv, 760, 300), m = { l: 56, r: 20, t: 24, b: 44 }, w = 760 - m.l - m.r, hh = 300 - m.t - m.b;
      axes(x, 760, 300, m, 'Góc β (độ)', 'Phần vòng trong tối (%)');
      var Y = function (v) { return m.t + hh - v / 45 * hh; }, X = function (v) { return m.l + v / 90 * w; };
      x.fillStyle = '#374151'; x.font = '12px sans-serif'; x.textAlign = 'right'; [0, 15, 30, 45].forEach(function (v) { x.fillText(v, m.l - 5, Y(v) + 4); }); x.textAlign = 'center'; [0, 30, 60, 90].forEach(function (v) { x.fillText(v, X(v), 300 - m.b + 16); });
      x.strokeStyle = NAVY; x.lineWidth = 2.4; x.beginPath(); for (var t = 0; t <= 90; t += 0.25) { var px = X(t), py = Y(P.darkFraction(H, t) * 100); if (!t) x.moveTo(px, py); else x.lineTo(px, py); } x.stroke();
      x.fillStyle = RED; x.beginPath(); x.arc(X(B), Y(df * 100), 6, 0, 7); x.fill(); x.fillStyle = '#1b2433'; x.textAlign = 'left'; x.fillText('h = ' + H + ' km; đường cong đổi theo độ cao', m.l + 10, m.t + 14);
    }
    r.querySelectorAll('input').forEach(function (i) { i.oninput = upd; }); upd();
  };

  W.latency = function (r) {
    r.innerHTML = '<div class="simh">Đường vòng lên trời có thể nhanh hơn cáp quang không?</div><p class="simd">Mô hình đồ chơi để thấy cân bằng: ánh sáng trong chân không nhanh hơn trong sợi quang khoảng 47% [S03, tr. 1], nhưng đường qua vệ tinh phải đi lên và xuống. Đây không phải số đo.</p>' +
      '<div class="row"><label>Quãng đường mặt đất d <input type="number" id="d" value="3000" min="100" max="20000" step="100"> km</label>' + slider('Độ cao vệ tinh h', 'h', 340, 1200, 10, 550, 'km') +
      slider('Cáp ngoằn ngoèo gấp', 'sf', 1, 2, 0.05, 1, '×') + slider('Đường laser dài gấp', 'ss', 1, 1.6, 0.05, 1, '×') + '</div>' +
      out([['tf', 'Thời gian một chiều qua sợi quang (ms)'], ['ts', 'Thời gian một chiều qua vệ tinh và laser (ms)'], ['win', 'Bên nào nhanh hơn'], ['dstar', 'Quãng đường hòa vốn d* (km)'], ['geo', 'RTT qua địa tĩnh, cận dưới 4h/c (ms)']]) +
      '<p class="note">Sợi quang: d·sf·1,47/c. Vệ tinh: (d·ss + 2h)/c, bỏ mọi trễ xử lý, xếp hàng, đoạn mặt đất và độ nghiêng của đường lên xuống. Hòa vốn khi d·(1,47·sf − ss) = 2h. Handley mô phỏng rằng mạng laser kiểu này có thể nhanh hơn mọi cáp quang khả dĩ khi xa trên khoảng 3.000 km [S03, tr. 1]; đo thật ở Vancouver 2022 thì trễ cao hơn cáp 10% [S06, tr. 6].</p>';
    function upd() {
      var d = +r.querySelector('#d').value, h = +r.querySelector('#h').value, sf = +r.querySelector('#sf').value, ss = +r.querySelector('#ss').value;
      r.querySelector('#h_v').textContent = h + ' km'; r.querySelector('#sf_v').textContent = f(sf, 2) + '×'; r.querySelector('#ss_v').textContent = f(ss, 2) + '×';
      var tf = d * sf * 1.47 / P.C * 1000, ts = (d * ss + 2 * h) / P.C * 1000, den = 1.47 * sf - ss;
      set(r, 'tf', tf, f(tf, 2)); set(r, 'ts', ts, f(ts, 2)); set(r, 'win', ts < tf ? 'vệ tinh' : 'sợi quang', ts < tf ? 'vệ tinh, nhanh hơn ' + f(tf - ts, 2) + ' ms' : 'sợi quang, nhanh hơn ' + f(ts - tf, 2) + ' ms');
      var ds = den > 0 ? 2 * h / den : Infinity; set(r, 'dstar', ds, isFinite(ds) ? f(ds, 0) : 'không có (sợi quang luôn nhanh hơn)'); set(r, 'geo', P.rttLbMs(35786), f(P.rttLbMs(35786), 1));
    }
    r.querySelectorAll('input').forEach(function (i) { i.oninput = upd; }); upd();
  };

  W.budget = function (r) {
    r.innerHTML = '<div class="simh">Ngân sách đường truyền băng Ku và độ sẵn sàng</div><p class="simd">Từ hình học tính cự ly xiên và suy hao không gian tự do; từ băng thông kênh và tỉ số tín hiệu trên nhiễu (SNR) tính giới hạn Shannon. SNR là giả định: các nguồn đã đọc chưa có EIRP và G/T của Starlink. Ô cuối đổi độ sẵn sàng sang số chữ số 9.</p>' +
      '<div class="row">' + slider('Độ cao h', 'h', 340, 1200, 5, 485, 'km') + slider('Góc ngẩng e', 'e', 25, 90, 1, 40, '°') +
      '<label>Tần số <input type="number" id="f" value="12" min="1" max="100" step="0.5"> GHz</label><label>Băng thông kênh <input type="number" id="b" value="240" min="1" max="2000" step="10"> MHz</label>' +
      slider('SNR (giả định)', 's', 0, 25, 0.1, 10, 'dB') + '<label>Độ sẵn sàng <input type="number" id="a" value="99.9" min="50" max="99.9999" step="0.01"> %</label></div>' +
      out([['d', 'Cự ly xiên (km)'], ['fs', 'Suy hao không gian tự do, P.525 dạng (6) (dB)'], ['fx', 'Suy hao không gian tự do, hằng số chính xác (dB)'], ['c', 'Giới hạn Shannon một kênh (Mbit/s)'], ['n9', 'Số chữ số 9'], ['dt', 'Mất kết nối mỗi năm (phút)']]) +
      '<p class="note">d = √((R+h)² − R²cos²e) − R·sin e. P.525 dạng (6): 32,4 + 20·lg f(MHz) + 20·lg d(km) [S36, tr. 5]; hằng số chính xác 32,448. Shannon: C = B·log₂(1 + SNR). Một kênh Ku của Starlink rộng 240 MHz [S02, tr. 11]; tốc độ thô 16QAM một kênh khoảng 912 Mbit/s (tự tính, module 17). Số chữ số 9 = −lg(1 − A); năm tính 365 ngày.</p>';
    function upd() {
      var h = +r.querySelector('#h').value, e = +r.querySelector('#e').value, fg = +r.querySelector('#f').value, b = +r.querySelector('#b').value, s = +r.querySelector('#s').value, a = +r.querySelector('#a').value;
      r.querySelector('#h_v').textContent = h + ' km'; r.querySelector('#e_v').textContent = e + '°'; r.querySelector('#s_v').textContent = f(s, 1) + ' dB';
      var d = P.slantRange(h, e); set(r, 'd', d, f(d, 1)); set(r, 'fs', P.fsplDb(fg, d), f(P.fsplDb(fg, d), 2)); set(r, 'fx', P.fsplExactDb(fg, d), f(P.fsplExactDb(fg, d), 2));
      set(r, 'c', P.shannonMbps(b, s), f(P.shannonMbps(b, s), 1));
      if (a > 0 && a < 100) { set(r, 'n9', P.nines(a), f(P.nines(a), 2)); set(r, 'dt', P.downtimeMinYear(a), f(P.downtimeMinYear(a), 1)); } else { set(r, 'n9', NaN, '–'); set(r, 'dt', NaN, '–'); }
    }
    r.querySelectorAll('input').forEach(function (i) { i.oninput = upd; }); upd();
  };

  document.addEventListener('DOMContentLoaded', function () { document.querySelectorAll('.sim[data-widget]').forEach(function (r) { var fn = W[r.getAttribute('data-widget')]; if (fn) fn(r); }); });
})();
