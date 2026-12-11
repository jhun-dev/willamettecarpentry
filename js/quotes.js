/* TestimonialSlider — src/components/TestimonialSlider.astro <script>
   Infinite loop (clones at both ends), autoplay from data-autoplay, 500ms slide, pauses on hover/focus.
   Works for every [data-quotes] on the page. */
(function () {
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  document.querySelectorAll('[data-quotes]').forEach(function (quotes) {
    var track = quotes.querySelector('.quotes__track');
    var slides = track.children;
    var count = slides.length;
    var dots = quotes.querySelectorAll('.quotes__dot');
    var delay = parseInt(quotes.dataset.autoplay, 10) || 5000;
    var index = 1;
    var timer = null;
    var busy = false;

    track.insertBefore(slides[count - 1].cloneNode(true), slides[0]);
    track.appendChild(slides[1].cloneNode(true));
    Array.prototype.forEach.call(track.children, function (s, i) {
      if (i === 0 || i === count + 1) {
        s.setAttribute('aria-hidden', 'true');
        s.querySelectorAll('a').forEach(function (a) { a.tabIndex = -1; });
      }
    });

    function place(animate) {
      track.classList.toggle('is-animating', animate && !reduceMotion.matches);
      track.style.transform = 'translateX(' + (-index * 100) + '%)';
      var real = (index - 1 + count) % count;
      dots.forEach(function (d, i) {
        if (i === real) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current');
      });
    }
    function go(to) {
      if (busy) return;
      index = to;
      if (reduceMotion.matches) { index = ((index - 1 + count) % count) + 1; place(false); return; }
      busy = true;
      place(true);
    }
    track.addEventListener('transitionend', function () {
      busy = false;
      if (index === 0) { index = count; place(false); }
      else if (index === count + 1) { index = 1; place(false); }
    });
    function stop() { clearInterval(timer); timer = null; }
    function start() { stop(); if (!reduceMotion.matches) timer = setInterval(function () { go(index + 1); }, delay); }

    quotes.querySelector('[data-quotes-prev]').addEventListener('click', function () { go(index - 1); });
    quotes.querySelector('[data-quotes-next]').addEventListener('click', function () { go(index + 1); });
    dots.forEach(function (d, i) { d.addEventListener('click', function () { go(i + 1); }); });
    quotes.addEventListener('mouseenter', stop);
    quotes.addEventListener('mouseleave', start);
    quotes.addEventListener('focusin', stop);
    quotes.addEventListener('focusout', start);

    place(false);
    quotes.classList.add('is-ready');
    start();
  });
})();
