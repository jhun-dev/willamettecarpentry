/* Preloader — src/components/Preloader.astro <script>
   Locks page scroll until the CSS fade finishes (3000ms + 300ms, as on the live site). */
(function () {
  var preloader = document.querySelector('.preloader');
  if (!preloader) return;
  document.documentElement.classList.add('is-preloading');
  preloader.addEventListener('animationend', function (e) {
    if (e.animationName === 'preloader-hide') document.documentElement.classList.remove('is-preloading');
  });
})();
