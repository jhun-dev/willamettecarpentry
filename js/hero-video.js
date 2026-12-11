/* HomeHero — src/components/HomeHero.astro <script>
   Pauses the background video under reduced motion (the poster shows instead). */
(function () {
  var video = document.querySelector('.hero__video');
  if (video && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    video.removeAttribute('autoplay');
    video.pause();
  }
})();
