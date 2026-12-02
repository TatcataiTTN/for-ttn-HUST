document.addEventListener('DOMContentLoaded', function () {
  var box = document.getElementById('gl'); if (!box) return;
  fetch('../../data/glossary.json').then(function (r) { return r.json(); }).then(function (G) {
    var q = document.getElementById('gq'), list = document.getElementById('gl-list'), cnt = document.getElementById('gl-count');
    function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); }
    function render() {
      var k = norm(q.value.trim()), items = G.filter(function (g) { return !k || norm(g.vi + ' ' + g.en + ' ' + g.def).indexOf(k) >= 0; });
      cnt.textContent = items.length + '/' + G.length + ' thuật ngữ';
      list.innerHTML = items.map(function (g) { return '<div class="gl-item"><h3>' + g.vi + ' <span class="en">' + g.en + '</span></h3><div>' + g.def + '</div><div class="note" style="font-size:.82rem;margin-top:4px">Học ở <a href="../modules/' + g.mod + '/index.html">module ' + g.mod.slice(0, 2) + '</a></div></div>'; }).join('') || '<p>Không có thuật ngữ khớp.</p>';
    }
    q.addEventListener('input', render); render();
  });
});
