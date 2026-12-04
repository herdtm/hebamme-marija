/* Keine Tracker, keine Cookies, keine externen Aufrufe. */
(function () {
  var doc = document.documentElement;

  // Menü (mobil)
  var toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav-links a').forEach(function (a) {
      a.addEventListener('click', function () {
        document.body.classList.remove('menu-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Header-Schatten beim Scrollen
  var header = document.querySelector('.site-header');
  var onScroll = function () {
    header && header.classList.toggle('scrolled', window.scrollY > 10);
    document.body.classList.toggle('show-fab', window.scrollY > window.innerHeight * 0.8);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Sanftes Einblenden
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // Hero-Video: bei "Bewegung reduzieren" pausiert, Play/Pause-Knopf
  var video = document.querySelector('.hero-video');
  var vbtn = document.querySelector('.video-toggle');
  if (video && vbtn) {
    var icons = {
      pause: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>',
      play: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>'
    };
    var sync = function () {
      var paused = video.paused;
      vbtn.innerHTML = paused ? icons.play : icons.pause;
      vbtn.setAttribute('aria-label', paused ? 'Video abspielen' : 'Video anhalten');
    };
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { video.removeAttribute('autoplay'); video.pause(); }
    else { var p = video.play(); if (p && p.catch) p.catch(function () {}); }
    video.addEventListener('play', sync); video.addEventListener('pause', sync); sync();
    vbtn.addEventListener('click', function () { video.paused ? video.play() : video.pause(); });
  }

  // Heutigen Tag in den Sprechzeiten markieren
  var day = new Date().getDay();
  var row = document.querySelector('.hours tr[data-day="' + day + '"]');
  if (row) row.classList.add('today');

  // Galerie: mehr anzeigen + Lightbox
  var gallery = document.querySelector('.gallery');
  var more = document.querySelector('.gallery-more button');
  if (gallery && more) {
    more.addEventListener('click', function () {
      var collapsed = gallery.classList.toggle('collapsed');
      more.textContent = collapsed ? 'Alle Bilder anzeigen' : 'Weniger anzeigen';
      more.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    });
  }
  var lb = document.querySelector('.lightbox');
  if (gallery && lb) {
    var items = Array.prototype.slice.call(gallery.querySelectorAll('button'));
    var img = lb.querySelector('img'), count = lb.querySelector('.lb-count');
    var idx = 0, lastFocus = null;
    var show = function (i) {
      idx = (i + items.length) % items.length;
      var it = items[idx];
      img.src = it.getAttribute('data-full');
      img.alt = it.querySelector('img').alt;
      count.textContent = (idx + 1) + ' / ' + items.length;
    };
    var open = function (i) { lastFocus = document.activeElement; show(i); lb.classList.add('open'); doc.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus(); };
    var close = function () { lb.classList.remove('open'); doc.style.overflow = ''; if (lastFocus) lastFocus.focus(); };
    items.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(idx - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
    var sx = null;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (sx === null) return; var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); sx = null;
    });
  }

  // Jahr im Footer
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
