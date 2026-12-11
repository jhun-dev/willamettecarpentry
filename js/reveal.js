/* Entrance animations — imported once in src/layouts/BaseLayout.astro
   Adds .is-visible the first time a [data-anim] element enters the viewport (CSS in global.css). */
(function () {
  var animated = document.querySelectorAll('[data-anim]');
  if (!('IntersectionObserver' in window)) {
    animated.forEach(function (el) { el.classList.add('is-visible'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) { entry.target.classList.add('is-visible'); io.unobserve(entry.target); }
    });
  }, { threshold: 0 });
  animated.forEach(function (el) { io.observe(el); });
})();
