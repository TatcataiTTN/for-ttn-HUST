document.addEventListener('DOMContentLoaded', function () {
  var m = document.getElementById('info-modal'); if (!m) return;
  document.querySelectorAll('[data-open-info]').forEach(function (b) { b.addEventListener('click', function () { m.hidden = false; }); });
  m.querySelector('.close').addEventListener('click', function () { m.hidden = true; });
  m.addEventListener('click', function (e) { if (e.target === m) m.hidden = true; });
});
