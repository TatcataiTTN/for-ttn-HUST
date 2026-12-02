/* Ngân hàng trắc nghiệm toàn site: lọc theo module và loại câu, phân trang, chấm ngay có giải thích, lưu tiến độ (localStorage). */
(function (g) {
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  g.BankUI = { init: async function (o) {
    var m = document.querySelector(o.mount), items;
    try { var r = await fetch(o.dataUrl); if (!r.ok) throw new Error('HTTP ' + r.status); items = await r.json(); }
    catch (e) { m.innerHTML = '<div class="callout warn">Lỗi tải ngân hàng: ' + esc(e.message) + '</div>'; return; }
    var key = o.storageKey || 'ngn-bank', prog = {}; try { prog = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
    var save = function () { try { localStorage.setItem(key, JSON.stringify(prog)); } catch (e) {} };
    var mods = ['Tất cả'].concat(Array.from(new Set(items.map(function (i) { return i.topic; })))), kinds = ['Tất cả'].concat(Array.from(new Set(items.map(function (i) { return i.kind; }))));
    var PAGE = 10, topic = 'Tất cả', kind = 'Tất cả', wrong = false, page = 0, order = items.map(function (_, i) { return i; }), shuf = false;
    function cur() { var l = order.map(function (i) { return items[i]; }); if (topic !== 'Tất cả') l = l.filter(function (q) { return q.topic === topic; }); if (kind !== 'Tất cả') l = l.filter(function (q) { return q.kind === kind; }); if (wrong) l = l.filter(function (q) { return prog[q.id] && prog[q.id].ok === false; }); return l; }
    function render() {
      var l = cur(), tp = Math.max(1, Math.ceil(l.length / PAGE)); page = Math.min(page, tp - 1); var pg = l.slice(page * PAGE, page * PAGE + PAGE), ok = items.filter(function (q) { return prog[q.id] && prog[q.id].ok; }).length;
      m.innerHTML = '<div class="bk-bar"><select id="bt">' + mods.map(function (t) { return '<option ' + (t === topic ? 'selected' : '') + '>' + esc(t) + '</option>'; }).join('') + '</select><select id="bk">' + kinds.map(function (t) { return '<option ' + (t === kind ? 'selected' : '') + '>' + esc(t) + '</option>'; }).join('') + '</select>' +
        '<label><input type="checkbox" id="bw" ' + (wrong ? 'checked' : '') + '> Chỉ câu đã sai</label><button id="bs">🔀 ' + (shuf ? 'Về thứ tự gốc' : 'Xáo trộn') + '</button><b>Đúng ' + ok + '/' + items.length + '</b><button id="br">↺ Xóa tiến độ</button></div><div id="bl"></div>' +
        '<div class="bk-pager"><button id="bp" ' + (page === 0 ? 'disabled' : '') + '>◀ Trước</button><span>Trang ' + (page + 1) + '/' + tp + ' (' + l.length + ' câu)</span><button id="bn" ' + (page >= tp - 1 ? 'disabled' : '') + '>Sau ▶</button></div>';
      m.querySelector('#bt').onchange = function (e) { topic = e.target.value; page = 0; render(); }; m.querySelector('#bk').onchange = function (e) { kind = e.target.value; page = 0; render(); };
      m.querySelector('#bw').onchange = function (e) { wrong = e.target.checked; page = 0; render(); };
      m.querySelector('#bs').onclick = function () { shuf = !shuf; order = items.map(function (_, i) { return i; }); if (shuf) order.sort(function () { return Math.random() - .5; }); page = 0; render(); };
      m.querySelector('#br').onclick = function () { if (confirm('Xóa toàn bộ tiến độ?')) { prog = {}; save(); render(); } };
      m.querySelector('#bp').onclick = function () { page--; render(); }; m.querySelector('#bn').onclick = function () { page++; render(); };
      var bl = m.querySelector('#bl'); bl.innerHTML = pg.map(function (q, li) { var st = prog[q.id], done = st && typeof st.picked === 'number';
        return '<div class="qitem" data-li="' + li + '"><div class="qh"><span class="qk">' + esc(q.kind) + '</span><span class="chip">' + esc(q.topic) + '</span><br>' + q.q + '</div>' +
          q.opts.map(function (op, oi) { return '<button class="opt ' + (done ? (oi === q.correct ? 'correct' : (oi === st.picked ? 'wrong' : '')) : '') + '" data-oi="' + oi + '" ' + (done ? 'data-done="1"' : '') + '>' + op + '</button>'; }).join('') +
          '<div class="explain ' + (done ? 'show' : '') + '">' + (done ? (st.ok ? '✅ Chính xác. ' : '❌ Chưa đúng. ') + q.explain : '') + '</div>' + (done ? '<button class="bk-retry quiz-restart" style="margin-top:6px">↺ Làm lại câu này</button>' : '') + '</div>'; }).join('');
      pg.forEach(function (q, li) { var it = bl.querySelector('[data-li="' + li + '"]');
        it.querySelectorAll('.opt').forEach(function (b) { b.onclick = function () { if (b.dataset.done) return; var oi = +b.dataset.oi; prog[q.id] = { ok: oi === q.correct, picked: oi }; save(); render(); }; });
        var rt = it.querySelector('.bk-retry'); if (rt) rt.onclick = function () { delete prog[q.id]; save(); render(); }; });
      if (window.renderMathInElement) { try { renderMathInElement(bl, { delimiters: window.KATEX_DELIMS, macros: window.KATEX_MACROS || {}, throwOnError: false }); } catch (e) {} }
    }
    render();
  } };
})(window);
