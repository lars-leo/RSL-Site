// ============================================================
// RSL Inc. website - main.js
// ------------------------------------------------------------
// 2026-12-10  Original creation: mobile navigation toggle, footer year
// ============================================================
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var year = document.getElementById('year');
  if (year) { year.textContent = new Date().getFullYear(); }
})();
