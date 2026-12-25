document.addEventListener('DOMContentLoaded', function () {
  var navToggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('global-nav');
  if (navToggle && nav) {
    navToggle.addEventListener('click', function () {
      var open = navToggle.getAttribute('aria-expanded') === 'true';
      navToggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
    });
  }

  var fab = document.querySelector('.floating-cta__toggle');
  var fabWrap = document.querySelector('.floating-cta');
  if (fab && fabWrap) {
    fab.addEventListener('click', function () {
      var open = fabWrap.classList.toggle('is-open');
      fab.setAttribute('aria-expanded', String(open));
    });
  }
});
