(function () {
  function applyFont(f) { if (f) document.body.style.fontFamily = f + ',-apple-system,"Segoe UI",Roboto,sans-serif'; else document.body.style.fontFamily = ''; }
  document.addEventListener('DOMContentLoaded', function () {
    var sw = document.querySelector('.switcher'); if (!sw) return;
    sw.querySelectorAll('[data-theme-set]').forEach(function (b) { b.addEventListener('click', function () {
      var t = b.getAttribute('data-theme-set'); try { localStorage.setItem('ngn-theme', t); } catch (e) {}
      if (t === 'light') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme', t); sw.removeAttribute('open'); }); });
    sw.querySelectorAll('[data-font-set]').forEach(function (b) { b.addEventListener('click', function () {
      var f = b.getAttribute('data-font-set'); try { localStorage.setItem('ngn-font', f); } catch (e) {} applyFont(f); sw.removeAttribute('open'); }); });
    document.addEventListener('click', function (e) { if (sw.hasAttribute('open') && !sw.contains(e.target)) sw.removeAttribute('open'); });
    try { var f = localStorage.getItem('ngn-font'); if (f) applyFont(f); } catch (e) {}
  });
})();
