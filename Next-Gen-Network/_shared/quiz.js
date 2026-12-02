/* Quiz nhúng: dữ liệu JSON trong thẻ <script type="application/json">. Đáp án đã xáo sẵn khi build (seed cố định). Lưu điểm trong localStorage. */
document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.quiz').forEach(function (qz) {
    var dataEl = qz.querySelector('script[type="application/json"]'); if (!dataEl) return;
    var Q = JSON.parse(dataEl.textContent), root = qz.querySelector('.quiz-root'), key = 'ngn-quiz-' + (qz.getAttribute('data-id') || 'x');
    var score, answered, scoreBox;
    function build() {
      root.innerHTML = ''; answered = 0; score = 0;
      Q.items.forEach(function (q, qi) {
        var box = document.createElement('div'); box.className = 'qitem';
        var h = document.createElement('div'); h.className = 'qh'; h.innerHTML = '<span class="qk">' + q.kind + '</span><b>Câu ' + (qi + 1) + '.</b> ' + q.q; box.appendChild(h);
        var ex = document.createElement('div'); ex.className = 'explain'; ex.innerHTML = q.explain;
        q.opts.forEach(function (opt, oi) {
          var b = document.createElement('button'); b.type = 'button'; b.className = 'opt'; b.innerHTML = opt;
          b.addEventListener('click', function () {
            if (b.dataset.done) return; var all = box.querySelectorAll('.opt'); [].forEach.call(all, function (x) { x.dataset.done = '1'; });
            var ok = oi === q.correct; b.classList.add(ok ? 'correct' : 'wrong'); if (!ok) all[q.correct].classList.add('correct');
            ex.classList.add('show'); answered++; if (ok) score++;
            scoreBox.textContent = 'Điểm: ' + score + '/' + Q.items.length + (answered < Q.items.length ? ' (đang làm)' : ' · hoàn thành');
            try { if (answered === Q.items.length) localStorage.setItem(key, String(score)); } catch (e) {}
          }); box.appendChild(b);
        });
        box.appendChild(ex); root.appendChild(box);
      });
      if (window.renderMathInElement) { try { renderMathInElement(root, { delimiters: window.KATEX_DELIMS, macros: window.KATEX_MACROS || {}, throwOnError: false }); } catch (e) {} }
    }
    scoreBox = document.createElement('div'); scoreBox.className = 'quiz-score'; qz.insertBefore(scoreBox, root);
    var rb = document.createElement('button'); rb.type = 'button'; rb.className = 'quiz-restart'; rb.textContent = '↻ Làm lại';
    rb.addEventListener('click', function () { build(); scoreBox.textContent = 'Điểm: 0/' + Q.items.length; }); qz.appendChild(rb);
    build(); var last = null; try { last = localStorage.getItem(key); } catch (e) {}
    scoreBox.textContent = 'Điểm: 0/' + Q.items.length + (last ? ' (lần hoàn thành gần nhất: ' + last + '/' + Q.items.length + ')' : '');
  });
});
