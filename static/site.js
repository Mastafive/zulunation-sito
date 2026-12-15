// consenso cookie e contenuti esterni (Linee guida Garante privacy 2021)
(function () {
  var KEY = 'zn-consent', MAX = 182 * 24 * 3600 * 1000;
  var banner = document.getElementById('cc');
  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && v.t && Date.now() - v.t < MAX) return v.c;
    } catch (e) {}
    return null;
  }
  function save(c) { try { localStorage.setItem(KEY, JSON.stringify({ c: c, t: Date.now() })); } catch (e) {} }
  function load(ph) {
    var f = document.createElement('iframe');
    f.src = ph.dataset.src;
    f.title = 'Contenuto da ' + (ph.dataset.provider || 'sito esterno');
    f.setAttribute('allowfullscreen', '');
    f.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen');
    f.setAttribute('loading', 'lazy');
    ph.replaceWith(f);
  }
  function loadAll() { document.querySelectorAll('.ext-ph').forEach(load); }
  function show() { if (banner) { banner.hidden = false; } }
  function hide() { if (banner) banner.hidden = true; }

  var choice = read();
  if (choice === 'all') loadAll(); else if (!choice) show();

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-cc]');
    if (b) {
      var prev = read();
      save(b.dataset.cc);
      hide();
      if (b.dataset.cc === 'all') loadAll();
      else if (prev === 'all') location.reload();  // revoca: toglie i contenuti già caricati
      return;
    }
    if (e.target.closest('[data-cc-open]')) { e.preventDefault(); show(); return; }
    var l = e.target.closest('.ext-load');
    if (l) {
      var ph = l.closest('.ext-ph');
      var always = ph.querySelector('.ext-always input');
      if (always && always.checked) { save('all'); hide(); loadAll(); } else load(ph);
    }
  });
})();

// Zulu Nation Italia — piccole funzioni lato browser
(function () {
  // copia link
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.copy');
    if (!b) return;
    navigator.clipboard && navigator.clipboard.writeText(b.dataset.url).then(function () {
      var t = b.textContent; b.textContent = 'Copiato!'; setTimeout(function () { b.textContent = t; }, 1600);
    });
  });

  // lightbox immagini negli articoli
  document.addEventListener('click', function (e) {
    var a = e.target.closest('.prose a.lightbox');
    if (!a) return;
    e.preventDefault();
    var box = document.createElement('div');
    box.className = 'lb';
    var img = document.createElement('img');
    img.src = a.getAttribute('href');
    img.alt = '';
    box.appendChild(img);
    box.addEventListener('click', function () { box.remove(); });
    document.addEventListener('keydown', function esc(k) { if (k.key === 'Escape') { box.remove(); document.removeEventListener('keydown', esc); } });
    document.body.appendChild(box);
  });

  // ricerca
  var out = document.getElementById('results');
  var q = document.getElementById('q');
  if (!out || !q) return;
  var count = document.getElementById('qcount');
  var data = [];
  var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var mesi = ['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'];
  var fmt = function (d) { var p = d.split('-'); return (+p[2]) + ' ' + mesi[+p[1] - 1] + ' ' + p[0]; };

  function render() {
    var terms = norm(q.value).split(/\s+/).filter(Boolean);
    var list = !terms.length ? data.slice(0, 24) : data.filter(function (p) {
      var hay = norm(p.t + ' ' + p.l.join(' ') + ' ' + p.e);
      return terms.every(function (t) { return hay.indexOf(t) > -1; });
    });
    count.textContent = terms.length ? list.length + ' risultati' : '';
    out.innerHTML = list.slice(0, 120).map(function (p) {
      return '<article class="card card-md"><a class="card-img" href="' + p.u + '">' +
        (p.i ? '<img src="' + esc(p.i) + '" alt="" loading="lazy">' : '<div class="ph"><span>ZN</span></div>') +
        '</a><div class="card-body"><span class="kicker">' + esc(p.l[0] || 'Zulu Nation') + '</span>' +
        '<h3 class="card-title"><a href="' + p.u + '">' + esc(p.t) + '</a></h3>' +
        '<div class="byline">' + fmt(p.d) + '</div></div></article>';
    }).join('') || '<p>Nessun risultato.</p>';
    var url = new URL(location.href);
    if (q.value) url.searchParams.set('q', q.value); else url.searchParams.delete('q');
    history.replaceState(null, '', url);
  }

  fetch(out.dataset.index).then(function (r) { return r.json(); }).then(function (j) {
    data = j;
    var init = new URLSearchParams(location.search).get('q');
    if (init) q.value = init;
    render();
  });
  var timer;
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(render, 120); });
})();

// carosello siti partner
document.querySelectorAll('.partners').forEach(function (box) {
  var track = box.querySelector('.ptrack');
  var slides = box.querySelectorAll('.pslide');
  var dots = box.querySelectorAll('.pdot');
  var count = box.querySelector('.pcount');
  var n = slides.length, cur = 0, timer;
  function go(i) {
    cur = (i + n) % n;
    track.scrollTo({ left: track.clientWidth * cur, behavior: 'smooth' });
    mark();
  }
  function mark() {
    dots.forEach(function (d, k) { d.setAttribute('aria-current', k === cur ? 'true' : 'false'); });
    if (count) count.textContent = (cur + 1) + ' / ' + n;
  }
  box.querySelector('.prev').addEventListener('click', function () { go(cur - 1); restart(); });
  box.querySelector('.next').addEventListener('click', function () { go(cur + 1); restart(); });
  dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); restart(); }); });
  var st;
  track.addEventListener('scroll', function () {
    clearTimeout(st);
    st = setTimeout(function () { var i = Math.round(track.scrollLeft / track.clientWidth); if (i !== cur) { cur = i; mark(); } }, 80);
  });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function restart() { clearInterval(timer); if (!reduce) timer = setInterval(function () { go(cur + 1); }, 6000); }
  box.addEventListener('mouseenter', function () { clearInterval(timer); });
  box.addEventListener('mouseleave', restart);
  box.addEventListener('focusin', function () { clearInterval(timer); });
  mark(); restart();
});
