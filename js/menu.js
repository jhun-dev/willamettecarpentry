/* MobileMenu — src/components/MobileMenu.astro <script>
   Opens the full-screen menu (popup 488 on the live site) from any [data-menu-open] button. */
(function () {
  var menu = document.getElementById('site-menu');
  if (!menu) return;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var panel = menu.querySelector('.menu__panel');
  var closeBtn = menu.querySelector('[data-menu-close]');
  var opener = null;

  function focusables() {
    return Array.prototype.filter.call(panel.querySelectorAll('a[href], button'), function (el) { return el.offsetParent !== null; });
  }
  function setExpanded(value) {
    document.querySelectorAll('[data-menu-open]').forEach(function (b) { b.setAttribute('aria-expanded', value); });
  }
  function openMenu(btn) {
    opener = btn;
    setExpanded('true');
    menu.hidden = false;
    document.documentElement.classList.add('is-menu-open');
    void panel.offsetWidth;
    menu.classList.add('is-open');
    closeBtn.focus();
  }
  function closeMenu() {
    menu.classList.remove('is-open');
    setExpanded('false');
    document.documentElement.classList.remove('is-menu-open');
    setTimeout(function () { menu.hidden = true; }, reduceMotion.matches ? 0 : 1200);
    var visibleOpener = document.querySelector('.site-header--a [data-menu-open]');
    (opener && opener.tabIndex !== -1 ? opener : visibleOpener).focus();
  }

  document.querySelectorAll('[data-menu-open]').forEach(function (btn) {
    btn.addEventListener('click', function () { openMenu(btn); });
  });
  closeBtn.addEventListener('click', closeMenu);
  menu.addEventListener('click', function (e) {
    if (e.target.closest('a[href]')) closeMenu();
  });
  menu.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeMenu(); return; }
    if (e.key !== 'Tab') return;
    var items = focusables(); var first = items[0]; var last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });

  var subToggle = menu.querySelector('[data-menu-sub]');
  if (subToggle) {
    subToggle.addEventListener('click', function () {
      var open = subToggle.getAttribute('aria-expanded') === 'true';
      subToggle.setAttribute('aria-expanded', String(!open));
      document.getElementById('menu-services').hidden = open;
    });
  }
})();
