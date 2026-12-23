/* nicklaskarpaty.com: allt innehåll finns redan i HTML. Skriptet sköter bara meny, filmfönster,
   referenser, ramguide och bildjämförelse. Utan skript fungerar sidan och alla länkar ändå. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Meny
  var header = $('.site-header');
  if (header && !document.body.classList.contains('page')) {
    var sc = function () { header.classList.toggle('solid', window.scrollY > 60); };
    sc(); window.addEventListener('scroll', sc, { passive: true });
  }
  var mb = $('.menu-btn'), nav = $('#nav');
  if (mb && nav) {
    mb.addEventListener('click', function () { var o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); mb.textContent = o ? 'Close' : 'Menu'; });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) { nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); mb.textContent = 'Menu'; } });
  }

  // Filmfönster för Vimeo och YouTube
  var dlg = document.createElement('dialog');
  dlg.className = 'player'; dlg.setAttribute('aria-label', 'Video');
  dlg.innerHTML = '<div class="pbox"></div><div class="pbar"><span></span><button type="button">Close</button></div>';
  var st = document.createElement('style');
  st.textContent = '.player{border:0;padding:0;background:#000;width:min(1200px,94vw);max-width:none;max-height:94vh;overflow:hidden;color:#f1ece6}' +
    '.player::backdrop{background:rgba(0,0,0,.88)}.pbox{position:relative;aspect-ratio:16/9}.pbox iframe{position:absolute;inset:0;width:100%;height:100%;border:0}' +
    '.pbar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 16px;font:300 14px/1.4 Montserrat,system-ui,sans-serif;border-top:1px solid #222}' +
    '.pbar button{font:400 12px Jost,sans-serif;letter-spacing:.16em;text-transform:uppercase;background:none;color:#f1ece6;border:1px solid #b87333;padding:9px 16px;cursor:pointer}.pbar button:hover{background:#b87333;color:#000}';
  document.head.appendChild(st); document.body.appendChild(dlg);
  var box = $('.pbox', dlg), cap = $('.pbar span', dlg);
  function close() { box.innerHTML = ''; if (dlg.open) dlg.close(); }
  $('.pbar button', dlg).addEventListener('click', close);
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  dlg.addEventListener('cancel', function () { box.innerHTML = ''; });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-play]'); if (!b) return;
    e.preventDefault();
    var p = b.getAttribute('data-play').split(':'), src = p[0] === 'bunny'
      ? 'https://iframe.mediadelivery.net/embed/836696/' + p[1] + '?autoplay=true&preload=true&responsive=true'
      : p[0] === 'vimeo'
      ? 'https://player.vimeo.com/video/' + p[1] + '?autoplay=1&dnt=1&title=0&byline=0&portrait=0'
      : 'https://www.youtube-nocookie.com/embed/' + p[1] + '?autoplay=1&rel=0';
    var f = document.createElement('iframe');
    f.src = src; f.allow = 'accelerometer; gyroscope; autoplay; encrypted-media; fullscreen; picture-in-picture'; f.allowFullscreen = true; f.title = b.getAttribute('data-title') || 'Video';
    box.innerHTML = ''; box.appendChild(f); cap.textContent = b.getAttribute('data-title') || '';
    if (dlg.showModal) dlg.showModal(); else window.open(src, '_blank', 'noopener');
  });

  // Referenser
  var figs = $$('.qbox figure'), dots = $$('.qdots i'), qi = 0, qt;
  function show(n) { qi = (n + figs.length) % figs.length; figs.forEach(function (f, i) { f.classList.toggle('on', i === qi); }); dots.forEach(function (d, i) { d.classList.toggle('on', i === qi); }); }
  function auto() { clearInterval(qt); if (figs.length > 1) qt = setInterval(function () { show(qi + 1); }, 7000); }
  if (figs.length) {
    var qp = $('#qp'), qn = $('#qn');
    if (qp) qp.addEventListener('click', function () { show(qi - 1); auto(); });
    if (qn) qn.addEventListener('click', function () { show(qi + 1); auto(); });
    // Pausa bara med mus. På pekskärm finns ingen "mouseleave", då skulle bläddringen stanna för gott.
    var qb = $('.qbox');
    if (window.matchMedia('(hover: hover)').matches) { qb.addEventListener('mouseenter', function () { clearInterval(qt); }); qb.addEventListener('mouseleave', auto); }
    show(0); auto();
  }

  // Ramguide och tidkod
  var v = $('#hero-video'), tc = $('#tc'), gd = $('#guide'), gt = $('#gt');
  if (v) {
    // Bakgrundsfilmen är lugn och utan ljud och spelas för alla (Nicklas beslut 2026-12-23).
    // Säger webbläsaren nej, till exempel i strömsparläge, startar den vid första beröringen.
    var seen = true;
    var start = function () { v.muted = true; var p = v.play(); if (p && p.catch) p.catch(function () {}); };
    var onTouch = function () { if (v.paused && seen) start(); if (!v.paused) ['touchend', 'click'].forEach(function (n) { document.removeEventListener(n, onTouch); }); };
    ['touchend', 'click'].forEach(function (n) { document.addEventListener(n, onTouch, { passive: true }); });
    start();
    // Mjuk slinga: tona till svart strax före slutet, starta om, tona upp
    var veil = $('.hero .veil');
    if (veil) {
      v.loop = false;
      var watch = function () {
        if (v.duration && !v.paused && v.duration - v.currentTime < 0.55) veil.classList.add('on');
        requestAnimationFrame(watch);
      };
      requestAnimationFrame(watch);
      v.addEventListener('ended', function () {
        veil.classList.add('on');
        setTimeout(function () {
          v.currentTime = 0;
          var r = v.play();
          var lift = function () { veil.classList.add('up'); veil.classList.remove('on'); setTimeout(function () { veil.classList.remove('up'); }, 800); };
          if (r && r.then) r.then(lift, lift); else lift();
        }, 100);
      });
    }
    // Pausa filmen när den inte syns, spara batteri och processor
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          seen = en.isIntersecting;
          if (seen) { if (v.paused && !v.ended) start(); }
          else if (!v.paused) v.pause();
        });
      }, { threshold: 0.05 }).observe(v);
    }
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var tick = function () { var t = v.currentTime || 0; if (tc) tc.textContent = pad(Math.floor(t / 3600)) + ':' + pad(Math.floor(t / 60) % 60) + ':' + pad(Math.floor(t) % 60) + ':' + pad(Math.floor((t % 1) * 25)); if (!v.paused) requestAnimationFrame(tick); };
    v.addEventListener('play', tick); v.addEventListener('timeupdate', function () { if (v.paused) tick(); });
  }
  if (gd && gt) {
    var toggle = function () { var on = gd.hidden; gd.hidden = !on; gt.setAttribute('aria-pressed', on); gt.textContent = 'Frame guide: ' + (on ? 'on' : 'off'); };
    gt.addEventListener('click', toggle);
  }

  // Moodboard och storyboard: klick öppnar bilden i full storlek
  $$('.still img[src*="-brotherhood"], .still img[src*="ai-moodboard"]').forEach(function (i) {
    i.style.cursor = 'zoom-in'; i.title = 'Open full size';
    i.addEventListener('click', function () { window.open(i.src.split('?')[0], '_blank', 'noopener'); });
  });

  // LOG mot gradering
  var wipe = $('.wipe'), wr = $('#wr');
  if (wipe && wr) wr.addEventListener('input', function () { wipe.style.setProperty('--p', wr.value + '%'); });

  // Loggor som inte laddar ersätts med namnet
  $$('img.lg').forEach(function (im) { var swap = function () { var s = document.createElement('span'); s.className = 'lgtxt'; s.textContent = im.alt; im.replaceWith(s); }; if (im.complete && im.naturalWidth === 0 && im.currentSrc) swap(); else im.addEventListener('error', swap); });

  // Block som ligger under första skärmen glider in när de kommer i bild, några i taget
  if ('IntersectionObserver' in window && !reduce) {
    var els = $$('main .tile, main .block h2, main .quotes, main .logos, main .post-list > *').filter(function (el) {
      return el.getBoundingClientRect().top > window.innerHeight;
    });
    var io = new IntersectionObserver(function (es) {
      var n = 0;
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.style.setProperty('--d', (n++ * 0.08) + 's');
        en.target.classList.add('in'); io.unobserve(en.target);
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -5% 0px' });
    els.forEach(function (el) { el.classList.add('rv'); io.observe(el); });
  }
})();
