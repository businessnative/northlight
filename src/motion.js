/* Northlight – motion and micro-interactions. No dependencies.
   Slow, one-off, calm movement. With reduced motion nothing starts; without JavaScript everything shows at once. */
(function () {
  'use strict';
  var root = document.documentElement;
  var header = document.getElementById('fejlec');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function all(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  /* Header: steps aside when scrolling down, returns when scrolling up (never while the menu is open or it has focus) */
  var lastY = window.scrollY;
  function headerDir() {
    var y = window.scrollY;
    if (!header || root.classList.contains('nav-open')) { lastY = y; return; }
    if (y > lastY + 6 && y > 260) header.classList.add('is-hidden');
    else if (y < lastY - 6 || y <= 260) header.classList.remove('is-hidden');
    lastY = y;
  }
  if (header) header.addEventListener('focusin', function () { header.classList.remove('is-hidden'); });

  if (reduce || !('IntersectionObserver' in window)) {
    window.addEventListener('scroll', headerDir, { passive: true });
    return;
  }

  /* Reveal on scroll: only elements below the fold start hidden */
  var revealSel = '.section h2, .sec-head .eyebrow, .prose > p, .sit-list li, .sit-close, .prg-list li, .pillar, .step, ' +
    '.quote, .quote-photo, .intro-photo, .qa, .more, .cta-box, .person-text, .value, .walk-text, .walk-photo, .jump, .program, ' +
    '.rule, .note, .fees, .fee-note, .contact-info, .contact-form, .faq-aside, .cards li, .legal h2, .legal-list, ' +
    '.article-body > *, .footer-grid > *';
  var vh = window.innerHeight;
  var io = new IntersectionObserver(function (entries) {
    var n = 0;
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      io.unobserve(el);
      el.style.setProperty('--d', Math.min(n++, 5) * 90 + 'ms');
      el.classList.add('in');
      window.setTimeout(function () { el.classList.remove('rv', 'in'); el.style.removeProperty('--d'); }, 1900);
    });
  }, { rootMargin: '0px 0px -7% 0px', threshold: 0.01 });
  all(revealSel).forEach(function (el) {
    if (el.hasAttribute('data-words') || el.parentElement.closest('.rv')) return;
    if (el.getBoundingClientRect().top < vh * 0.94) return;
    el.classList.add('rv');
    io.observe(el);
  });

  /* Words that light up one by one (the intro sentence and the quote) */
  var wordEls = all('[data-words]').map(function (el) {
    var words = [];
    all('*', el).length || (function () {
      var parts = el.textContent.split(' ');
      el.textContent = '';
      parts.forEach(function (p, i) {
        var s = document.createElement('span');
        s.className = 'w';
        s.textContent = p;
        el.appendChild(s);
        if (i < parts.length - 1) el.appendChild(document.createTextNode(' '));
        words.push(s);
      });
      el.classList.add('js-words');
    })();
    return { el: el, words: words, lit: -1 };
  });

  /* Icons draw themselves line by line when they reach the screen (theme.css); the class is removed afterwards so the
     hover movement runs cleanly */
  var icIO = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      icIO.unobserve(el);
      window.setTimeout(function () {
        el.classList.remove('ic-pre');
        el.classList.add('ic-in');
        window.setTimeout(function () { el.classList.remove('ic-in'); }, 2800);
      }, 160);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.35 });
  all('.ic').forEach(function (el) {
    if (el.getBoundingClientRect().top < vh * 0.9) return;
    el.classList.add('ic-pre');
    icIO.observe(el);
  });

  /* Scroll-linked: the steps line and the word-by-word text */
  var hero = document.querySelector('.hero');
  var stepLists = all('.steps').map(function (el) {
    el.classList.add('js-steps');
    return { el: el, steps: all('.step', el), p: 0 };
  });
  var ticking = false;
  function update() {
    ticking = false;
    vh = window.innerHeight;
    var y = window.scrollY;
    var atEnd = y + vh >= root.scrollHeight - 4;
    stepLists.forEach(function (o) {
      var r = o.el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var p = Math.max(o.p, atEnd ? 1 : clamp((vh * 0.62 - r.top) / r.height));
      o.p = p;
      o.el.style.setProperty('--p', p.toFixed(3));
      o.steps.forEach(function (s) { s.classList.toggle('is-on', s.offsetTop <= p * r.height + 4); });
    });
    wordEls.forEach(function (o) {
      if (!o.words.length) return;
      var r = o.el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var p = atEnd ? 1 : clamp((vh * 0.9 - r.top) / (vh * 0.42 + r.height * 0.5));
      var lit = Math.max(o.lit, Math.round(p * o.words.length));
      if (lit === o.lit) return;
      o.lit = lit;
      o.words.forEach(function (w, i) { w.classList.toggle('on', i < lit); });
    });
  }
  function onScroll() {
    headerDir();
    if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();

  /* Opening: the soft window light follows the pointer a little (mouse only, slowly); the photo and the text stay still */
  if (hero && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    var tx = 0, ty = 0, gx = 0, gy = 0, running = false;
    var frame = function () {
      gx += (tx - gx) * 0.06; gy += (ty - gy) * 0.06;
      hero.style.setProperty('--mx', gx.toFixed(3));
      hero.style.setProperty('--my', gy.toFixed(3));
      if (Math.abs(tx - gx) + Math.abs(ty - gy) > 0.003) window.requestAnimationFrame(frame); else running = false;
    };
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      tx = (e.clientX - r.left) / r.width * 2 - 1; ty = (e.clientY - r.top) / r.height * 2 - 1;
      if (!running) { running = true; window.requestAnimationFrame(frame); }
    });
  }

  /* The main buttons lean towards the pointer (mouse only; theme.css turns --bx/--by into a few pixels) */
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    all('.hero .btn--primary, .cta-box .btn--primary').forEach(function (btn) {
      btn.addEventListener('pointermove', function (e) {
        var r = btn.getBoundingClientRect();
        btn.style.setProperty('--bx', ((e.clientX - r.left) / r.width * 2 - 1).toFixed(2));
        btn.style.setProperty('--by', ((e.clientY - r.top) / r.height * 2 - 1).toFixed(2));
      });
      btn.addEventListener('pointerleave', function () {
        btn.style.removeProperty('--bx'); btn.style.removeProperty('--by');
      });
    });
  }

  /* FAQ: answers open and close smoothly (native <details> behaviour is kept) */
  if (Element.prototype.animate) {
    all('details.qa').forEach(function (d) {
      var sum = d.querySelector('summary'), body = d.querySelector('.qa-body'), anim = null, want = d.open;
      if (!sum || !body) return;
      sum.addEventListener('click', function (e) {
        e.preventDefault();
        if (anim) anim.cancel();
        want = !want;
        var opening = want;
        if (opening) d.open = true;
        var cs = window.getComputedStyle(body);
        var frames = [{ height: '0px', paddingBottom: '0px', opacity: 0 },
                      { height: body.offsetHeight + 'px', paddingBottom: cs.paddingBottom, opacity: 1 }];
        anim = body.animate(opening ? frames : frames.reverse(), { duration: opening ? 520 : 380, easing: 'cubic-bezier(.2,.7,.1,1)' });
        anim.onfinish = function () { if (!opening) d.open = false; anim = null; };
      });
    });
  }
})();
