/* gallery-toggle — becomes the <script> of src/components/Gallery.astro (portfolio project pages)
   Live: custom jQuery on .wc-gallery shows the first 9 tiles; the button toggles all / 9
   ("Load More" ↔ "Load Less"). Hidden tiles carry .gallery__item--more. */
(function () {
  document.querySelectorAll('[data-gallery-toggle]').forEach(function (gallery) {
    var btn = gallery.querySelector('.gallery__toggle');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var open = gallery.classList.toggle('is-expanded');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? btn.dataset.labelLess : btn.dataset.labelMore;
      if (!open) gallery.scrollIntoView({ block: 'start' });
    });
  });
})();
