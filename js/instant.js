/* Prefetch same-origin pages on hover and prerender them in Chromium. */
(function () {
  if (window.__wcInstant) return
  window.__wcInstant = true

  var seen = Object.create(null)
  function warm(href) {
    if (!href || seen[href]) return
    var url
    try { url = new URL(href, location.href) } catch (e) { return }
    if (url.origin !== location.origin) return
    if (url.pathname === location.pathname) return
    seen[href] = true
    var link = document.createElement('link')
    link.rel = 'prefetch'
    link.href = url.pathname + url.search
    link.as = 'document'
    document.head.appendChild(link)
  }

  document.addEventListener('pointerover', function (e) {
    var a = e.target.closest && e.target.closest('a')
    if (a && a.href) warm(a.href)
  }, { passive: true })
  document.addEventListener('touchstart', function (e) {
    var a = e.target.closest && e.target.closest('a')
    if (a && a.href) warm(a.href)
  }, { passive: true })
})()
