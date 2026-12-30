/* Northlight – shared behaviour: header, mobile menu, form validation. No dependencies. */
(function () {
  'use strict';
  var root = document.documentElement;

  /* Header: a hairline once the page scrolls */
  var header = document.getElementById('fejlec');
  function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Mobile menu: full screen, focus trap, closes on Esc */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('fomenu');
  var mq = window.matchMedia('(max-width: 1079px)');
  function focusables() {
    return [toggle].concat(Array.prototype.slice.call(nav.querySelectorAll('a')));
  }
  function setOpen(open) {
    root.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.querySelector('.nav-toggle-label').textContent = open ? 'Bezárás' : 'Menü';
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () { setOpen(!root.classList.contains('nav-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (!root.classList.contains('nav-open')) return;
      if (e.key === 'Escape') { setOpen(false); toggle.focus(); return; }
      if (e.key !== 'Tab') return;
      var f = focusables(), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(function () {
      if (!mq.matches) setOpen(false);
    });
  }

  /* Contact form: validation with Hungarian messages. Demo site: nothing is sent; a note is shown instead. */
  var form = document.getElementById('kapcsolat-urlap');
  if (form) {
    var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var checks = [
      { el: form.elements.nev, err: 'e-nev', ok: function (el) { return el.value.trim().length > 1; } },
      { el: form.elements.email, err: 'e-email', ok: function (el) { return emailRe.test(el.value.trim()); } },
      { el: form.elements.adatkezeles, err: 'e-adat', ok: function (el) { return el.checked; } }
    ];
    function validate(c) {
      var good = c.ok(c.el);
      c.el.setAttribute('aria-invalid', String(!good));
      document.getElementById(c.err).hidden = good;
      return good;
    }
    checks.forEach(function (c) {
      c.el.addEventListener('blur', function () { if (c.el.hasAttribute('aria-invalid')) validate(c); });
      c.el.addEventListener('change', function () { if (c.el.hasAttribute('aria-invalid')) validate(c); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var firstBad = null;
      checks.forEach(function (c) { if (!validate(c) && !firstBad) firstBad = c.el; });
      if (firstBad) { firstBad.focus(); return; }
      var done = document.getElementById('urlap-kesz');
      form.hidden = true;
      done.hidden = false;
      done.focus();
    });
  }
})();
