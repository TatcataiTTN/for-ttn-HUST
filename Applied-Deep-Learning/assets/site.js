/* Chung cho mọi trang: sáng/tối, KaTeX, câu hỏi trắc nghiệm (luyện tập và thi thử). Tiến độ lưu trong localStorage của trình duyệt. */
(function(){
'use strict';
var root = document.documentElement, KEY = 'adl:';
function get(k, d){ try{ var v = localStorage.getItem(KEY + k); return v === null ? d : JSON.parse(v); }catch(e){ return d; } }
function put(k, v){ try{ localStorage.setItem(KEY + k, JSON.stringify(v)); }catch(e){} }
window.ADL = {get: get, put: put};

/* ---- sáng/tối ---- */
root.setAttribute('data-theme', get('theme', 'light'));
function math(el){
  if(window.renderMathInElement) renderMathInElement(el || document.body, {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}], throwOnError: false});
}
window.ADL.math = math;
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }

/* ---- một câu hỏi ---- */
function qbox(q, mode, onAnswer){
  var d = document.createElement('div'); d.className = 'qbox'; d.id = 'q-' + q.id;
  var src = q.lec.charAt(0) === 'P' ? 'Đồ án' : q.lec;
  var link = q.slide ? ' · <a href="' + (window.ADL_BASE || '') + (q.lec.charAt(0) === 'P' ? 'project/slides.html' : 'lectures/' + q.lec + '.html') + '#s' + q.slide + '">xem slide ' + q.slide + '</a>' : '';
  d.innerHTML = '<div class="qh">' + esc(src) + ' · câu ' + q.id.split('-')[1] + link + '</div><div class="qt">' + q.q + '</div>' +
    q.opts.map(function(o, i){ return '<button type="button" class="opt" data-i="' + i + '"><span class="k">' + 'ABCD'[i] + '.</span>' + o + '</button>'; }).join('') +
    '<div class="qexp"><span class="res"></span> ' + q.e + '</div>';
  var btns = d.querySelectorAll('.opt');
  function show(i){
    [].forEach.call(btns, function(b, k){ b.disabled = true; if(k === q.ans) b.classList.add('ok'); if(k === i && i !== q.ans) b.classList.add('no'); });
    var r = d.querySelector('.res'); r.className = 'res ' + (i === q.ans ? 'ok' : 'no'); r.textContent = i === q.ans ? 'Đúng.' : 'Sai, đáp án ' + 'ABCD'[q.ans] + '.';
    d.classList.add('done');
  }
  [].forEach.call(btns, function(b){
    b.addEventListener('click', function(){
      var i = +b.getAttribute('data-i');
      if(mode === 'exam'){ [].forEach.call(btns, function(x){ x.classList.remove('ok'); x.style.outline = ''; }); b.classList.add('ok'); onAnswer(q, i); return; }
      var a = get('ans', {}); a[q.id] = i; put('ans', a); show(i); onAnswer && onAnswer(q, i);
    });
  });
  d.reveal = show;
  if(mode !== 'exam'){ var prev = get('ans', {})[q.id]; if(prev !== undefined) show(prev); }
  return d;
}

/* ---- khối câu hỏi cuối mỗi bài ---- */
function lectureQuiz(){
  var host = document.getElementById('quiz'), data = document.getElementById('qdata');
  if(!host || !data) return;
  var qs = JSON.parse(data.textContent), sc = document.getElementById('qscore');
  function score(){
    var a = get('ans', {}), done = 0, ok = 0;
    qs.forEach(function(q){ if(a[q.id] !== undefined){ done++; if(a[q.id] === q.ans) ok++; } });
    sc.innerHTML = 'Đã làm <b>' + done + '/' + qs.length + '</b> · đúng <b>' + ok + '</b>';
  }
  function draw(){ host.innerHTML = ''; qs.forEach(function(q){ host.appendChild(qbox(q, 'practice', score)); }); score(); math(host); }
  document.getElementById('qreset').addEventListener('click', function(){ var a = get('ans', {}); qs.forEach(function(q){ delete a[q.id]; }); put('ans', a); draw(); });
  draw();
}

/* ---- trang Câu hỏi và thi thử ---- */
function quizPage(){
  var app = document.getElementById('quizapp');
  if(!app) return;
  var all = [], lecs = [], sel = {}, timer = null;
  var $ = function(id){ return document.getElementById(id); };
  function shuffle(a){ a = a.slice(); for(var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function chosen(){ return all.filter(function(q){ return sel[q.lec]; }); }
  function chips(){
    $('lecs').innerHTML = lecs.map(function(l){ return '<button type="button" data-l="' + l + '" class="' + (sel[l] ? 'on' : '') + '">' + (l.charAt(0) === 'P' ? 'Đồ án' : l) + '</button>'; }).join('') +
      '<button type="button" data-l="*">Tất cả</button>';
    [].forEach.call($('lecs').querySelectorAll('button'), function(b){
      b.addEventListener('click', function(){
        var l = b.getAttribute('data-l');
        if(l === '*'){ var on = lecs.some(function(x){ return !sel[x]; }); lecs.forEach(function(x){ sel[x] = on; }); } else sel[l] = !sel[l];
        chips(); $('nsel').textContent = chosen().length;
      });
    });
  }
  function practice(onlyWrong){
    stop(); var a = get('ans', {}), list = chosen().filter(function(q){ return !onlyWrong || (a[q.id] !== undefined && a[q.id] !== q.ans); });
    $('out').innerHTML = '<div class="score" id="sc"></div>';
    function sc(){ var a = get('ans', {}), d = 0, o = 0; list.forEach(function(q){ if(a[q.id] !== undefined){ d++; if(a[q.id] === q.ans) o++; } }); $('sc').innerHTML = 'Luyện tập: <b>' + list.length + '</b> câu · đã làm <b>' + d + '</b> · đúng <b>' + o + '</b>'; }
    if(!list.length) $('out').insertAdjacentHTML('beforeend', '<p class="muted">Không có câu nào' + (onlyWrong ? ' làm sai' : '') + ' trong các bài đã chọn.</p>');
    list.forEach(function(q){ $('out').appendChild(qbox(q, 'practice', sc)); });
    sc(); math($('out'));
  }
  function stop(){ if(timer){ clearInterval(timer); timer = null; } }
  function exam(){
    stop(); var n = Math.min(+$('nq').value || 20, chosen().length), mins = +$('mins').value || 20;
    if(!n){ $('out').innerHTML = '<p class="muted">Chọn ít nhất một bài.</p>'; return; }
    var list = shuffle(chosen()).slice(0, n), picks = {}, end = Date.now() + mins * 60000;
    $('out').innerHTML = '<div class="score"><span>Thi thử: <b>' + n + '</b> câu</span><span class="timer" id="tm"></span><span id="cnt">0/' + n + ' đã chọn</span><button type="button" class="btn red" id="submit">Nộp bài</button></div>';
    var boxes = list.map(function(q){ var b = qbox(q, 'exam', function(q, i){ picks[q.id] = i; $('cnt').textContent = Object.keys(picks).length + '/' + n + ' đã chọn'; }); $('out').appendChild(b); return b; });
    math($('out'));
    function tick(){ var s = Math.max(0, Math.round((end - Date.now()) / 1000)); $('tm').textContent = '⏱ ' + Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); if(!s) submit(); }
    function submit(){
      stop(); var ok = 0;
      list.forEach(function(q, k){ var i = picks[q.id]; if(i === q.ans) ok++; boxes[k].querySelectorAll('.opt').forEach(function(b){ b.classList.remove('ok'); }); boxes[k].reveal(i === undefined ? -1 : i); });
      var h = get('hist', []); h.unshift({t: new Date().toISOString().slice(0, 16).replace('T', ' '), n: n, ok: ok}); put('hist', h.slice(0, 20));
      $('out').firstChild.innerHTML = 'Kết quả: <b>' + ok + '/' + n + '</b> (' + Math.round(100 * ok / n) + '%). Xem lời giải từng câu bên dưới.';
      hist(); window.scrollTo(0, $('out').offsetTop - 70);
    }
    $('submit').addEventListener('click', submit); tick(); timer = setInterval(tick, 1000);
  }
  function hist(){
    var h = get('hist', []);
    $('hist').innerHTML = h.length ? '<b>Lịch sử thi thử:</b> ' + h.map(function(x){ return x.t + ': ' + x.ok + '/' + x.n; }).join(' · ') : '';
  }
  fetch((window.ADL_BASE || '') + 'data/questions.json').then(function(r){ return r.json(); }).then(function(d){
    all = d; d.forEach(function(q){ if(lecs.indexOf(q.lec) < 0) lecs.push(q.lec); }); lecs.forEach(function(l){ sel[l] = true; });
    var h = location.hash.slice(1); if(h && lecs.indexOf(h) >= 0){ lecs.forEach(function(l){ sel[l] = l === h; }); }
    chips(); $('nsel').textContent = chosen().length; hist();
    $('bprac').addEventListener('click', function(){ practice(false); });
    $('bwrong').addEventListener('click', function(){ practice(true); });
    $('bexam').addEventListener('click', exam);
    $('breset').addEventListener('click', function(){ put('ans', {}); put('hist', []); hist(); $('out').innerHTML = '<p class="muted">Đã xoá tiến độ.</p>'; });
    practice(false);
  }).catch(function(){ app.insertAdjacentHTML('beforeend', '<p class="callout warn">Không tải được ngân hàng câu hỏi. Tải lại trang để thử lại.</p>'); });
}

/* ---- tiến độ trên thẻ bài ---- */
function progress(){
  var a = get('ans', {});
  [].forEach.call(document.querySelectorAll('[data-qids]'), function(el){
    var ids = el.getAttribute('data-qids').split(','), d = ids.filter(function(i){ return a[i] !== undefined; }).length;
    el.innerHTML = '<i style="width:' + Math.round(100 * d / ids.length) + '%"></i>'; el.title = 'Đã làm ' + d + '/' + ids.length + ' câu';
  });
}

document.addEventListener('DOMContentLoaded', function(){
  var t = document.getElementById('theme');
  if(t) t.addEventListener('click', function(){ var v = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'; root.setAttribute('data-theme', v); put('theme', v); });
  math(document.body); lectureQuiz(); quizPage(); progress();
});
})();
