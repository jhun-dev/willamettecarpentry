/* Home hero video starts after the page has loaded so it does not compete with the first paint. */
(function () {
  var video = document.querySelector('.hero__video')
  if (!video) return
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    video.removeAttribute('autoplay')
    video.pause()
    return
  }
  var start = function () {
    video.play().catch(function () {})
  }
  if (document.readyState === 'complete') start()
  else window.addEventListener('load', start, { once: true })
})()
