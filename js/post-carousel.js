/* post-carousel — becomes the <script> of src/components/PostCarousel.astro
   Arrows scroll the scroll-snap track by one card; the progress bar shows (first visible card + 1) / total,
   like the live Swiper "progressbar" pagination. */
(function () {
  document.querySelectorAll('[data-post-carousel]').forEach(function (root) {
    var track = root.querySelector('.post-carousel__track');
    var fill = root.querySelector('.post-carousel__progress-fill');
    var slides = track.children;
    if (!slides.length) return;
    function step() {
      var gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      return slides[0].getBoundingClientRect().width + gap;
    }
    function update() {
      var i = Math.round(track.scrollLeft / step());
      fill.style.setProperty('--progress', ((i + 1) / slides.length * 100) + '%');
    }
    root.querySelector('[data-carousel-prev]').addEventListener('click', function () {
      track.scrollBy({ left: -step() });
    });
    root.querySelector('[data-carousel-next]').addEventListener('click', function () {
      track.scrollBy({ left: step() });
    });
    track.addEventListener('scroll', update, { passive: true });
    update();
  });
})();
