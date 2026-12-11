/* Section theme switch — imported once in src/layouts/BaseLayout.astro
   Live site (GSAP ScrollTrigger, start "top 60%", end "bottom 40%"): when a section marked
   data-theme="dark" crosses the middle band of the viewport, the page background turns black,
   text turns white and the fixed header inverts; data-theme="light" sections switch it back.
   The observer band (40%–60% of the viewport height) reproduces those trigger points. */
(function () {
  var sections = document.querySelectorAll('[data-theme]');
  if (!sections.length || !('IntersectionObserver' in window)) return;
  var root = document.documentElement;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) root.classList.toggle('is-dark', entry.target.dataset.theme === 'dark');
    });
  }, { rootMargin: '-40% 0px -40% 0px', threshold: 0 });
  sections.forEach(function (s) { io.observe(s); });
})();
