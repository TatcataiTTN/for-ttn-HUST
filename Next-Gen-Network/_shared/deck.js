document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.mdeck').forEach(function (deck) {
    var slides = [].slice.call(deck.querySelectorAll('.mdeck-slide')), bar = deck.querySelector('.mdeck-bar');
    var prev = bar.querySelector('.mdeck-prev'), next = bar.querySelector('.mdeck-next'), count = bar.querySelector('.mdeck-count');
    var dotsWrap = bar.querySelector('.mdeck-dots'), fsBtn = bar.querySelector('.mdeck-fs');
    var wrap = deck.querySelector('.mdeck-canvas-wrap'), vp = deck.querySelector('.mdeck-viewport'), i = 0;
    slides.forEach(function (s, idx) { var d = document.createElement('button'); d.type = 'button'; d.title = 'Slide ' + (idx + 1); d.addEventListener('click', function () { go(idx); }); dotsWrap.appendChild(d); });
    var dots = [].slice.call(dotsWrap.children);
    function fit() { requestAnimationFrame(function () { var w = wrap.clientWidth, h = wrap.clientHeight; if (w > 0 && h > 0) vp.style.transform = 'scale(' + Math.min(w / 1280, h / 720) + ')'; }); }
    function render() {
      slides.forEach(function (s, k) { s.classList.toggle('active', k === i); });
      dots.forEach(function (d, k) { d.classList.toggle('on', k === i); });
      count.textContent = (i + 1) + '/' + slides.length; prev.disabled = i === 0; next.disabled = i === slides.length - 1;
      if (window.renderMathInElement) { try { renderMathInElement(slides[i], { delimiters: window.KATEX_DELIMS, macros: window.KATEX_MACROS || {}, throwOnError: false }); } catch (e) {} }
      fit();
    }
    function go(n) { i = Math.max(0, Math.min(slides.length - 1, n)); render(); }
    window.addEventListener('resize', fit); document.addEventListener('fullscreenchange', function () { setTimeout(fit, 60); });
    prev.addEventListener('click', function () { go(i - 1); }); next.addEventListener('click', function () { go(i + 1); });
    deck.tabIndex = 0;
    deck.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'PageDown') go(i + 1); if (e.key === 'ArrowLeft' || e.key === 'PageUp') go(i - 1); });
    if (fsBtn) fsBtn.addEventListener('click', function () { if (!document.fullscreenElement) { (deck.requestFullscreen || function () {}).call(deck); } else { document.exitFullscreen(); } });
    render(); if (window.ResizeObserver) new ResizeObserver(fit).observe(wrap);
    window.addEventListener('load', function () { if (window.renderMathInElement) render(); });
  });
});
