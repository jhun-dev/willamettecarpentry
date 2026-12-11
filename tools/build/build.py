# Static page generator for the Willamette Carpentry HTML conversion.
# Reads <project>/data/*.json and writes <project>/*.html with shared partials,
# so the header/footer/menu stay identical on every page (mirrors Astro components).
import glob, json, os, re, subprocess, html as H

SCRATCH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tools/
ROOT = os.path.dirname(SCRATCH)                                         # project root
A = 'Web%20assets/'
LIVE = 'https://willamettecarpentry.com'

def load(name):
    return json.load(open(os.path.join(ROOT, 'data', name), encoding='utf-8'))

NAV = load('navigation.json')['items']
SERVICES = load('services.json')['items']
FOOTER = load('footer.json')
TESTI = load('testimonials.json')
TEAM = load('team.json')
PORT = load('portfolio.json')
SVC = load('services-content.json')
META = json.load(open(os.path.join(SCRATCH, 'build-meta.json'), encoding='utf-8'))

e = lambda s: H.escape(s, quote=False)
ea = lambda s: H.escape(s, quote=True)
url = lambda p: p.replace(' ', '%20')

_dims = {}
def dims(rel):
    if rel not in _dims:
        p = os.path.join(ROOT, rel.replace('%20', ' '))
        if p.endswith('.svg'):
            s = open(p, encoding='utf-8').read(600)
            vb = re.search(r'viewBox="([\d.\s-]+)"', s).group(1).split()
            _dims[rel] = (round(float(vb[2])), round(float(vb[3])))
            return _dims[rel]
        o = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', p], capture_output=True, text=True).stdout.split()
        _dims[rel] = (int(o[o.index('pixelWidth:') + 1]), int(o[o.index('pixelHeight:') + 1]))
    return _dims[rel]

def img(rel, alt='', cls='', lazy=True, extra=''):
    w, h = dims(rel)
    c = f' class="{cls}"' if cls else ''
    l = ' loading="lazy"' if lazy else ''
    return f'<img{c} src="{url(rel)}" width="{w}" height="{h}" alt="{ea(alt)}"{l}{extra}>'

def icon(name, cls='icon'):
    rel = f'Web assets/Icons/{name}'
    w, h = dims(rel)
    return f'<img class="{cls}" src="{url(rel)}" width="{w}" height="{h}" alt="">'

def comp(name, body, indent='    '):
    return (f'{indent}<!-- ===== Component: {name} (src/components/{name}.astro) ===== -->\n'
            f'{body.rstrip()}\n'
            f'{indent}<!-- ===== /Component: {name} ===== -->\n')

def ind(s, n):
    pad = ' ' * n
    return '\n'.join(pad + l if l.strip() else l for l in s.strip('\n').split('\n'))

# ---------------------------------------------------------------- partials
def head(title, desc, css):
    links = '\n'.join(f'  <link rel="stylesheet" href="css/components/{c}.css">' for c in css)
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{ea(desc)}">
  <link rel="icon" type="image/png" sizes="32x32" href="{A}Favicon/favicon-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="{A}Favicon/favicon-192.png">
  <link rel="apple-touch-icon" href="{A}Favicon/apple-touch-icon.png">
  <!-- Lato + Roboto are the site's Google fonts. Times Now is self-hosted (css/global.css @font-face). -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400&family=Roboto:wght@400&display=swap">
  <!-- Layout: src/layouts/BaseLayout.astro imports global.css; each component imports its own CSS -->
  <link rel="stylesheet" href="css/global.css">
{links}
</head>
'''

def nav_items(active, hidden):
    ti = ' tabindex="-1"' if hidden else ''
    out = []
    for it in NAV:
        cur = ' aria-current="page"' if it['key'] == active else ''
        if it.get('children'):
            hp = '' if hidden else ' aria-haspopup="true"'
            sub = '\n'.join(f'      <li><a href="{ea(s["href"])}"{ti}{" aria-current=\"page\"" if s["href"] == active else ""}>{e(s["label"])}</a></li>' for s in SERVICES)
            out.append(f'''<li class="nav__item nav__item--has-sub">
  <a class="nav__link" href="#"{hp}{ti}>Services {icon("icon-caret-down.svg")}</a>
  <ul class="nav__sub">
{sub}
  </ul>
</li>''')
        else:
            out.append(f'<li class="nav__item"><a class="nav__link" href="{it["href"]}"{ti}{cur}>{e(it["label"])}</a></li>')
    return '\n'.join(out)

LOGO = f'<img src="{A}Logos/willamette-logo-white.png" width="1024" height="326" alt="">'

def header(active):
    a = f'''  <!-- Header A: transparent over the hero -->
  <header class="site-header site-header--a">
    <div class="container site-header__inner">
      <div class="site-header__top">
        <a class="site-header__phone t-label" href="tel:971-500-0996">971-500-0996</a>
        <a class="site-header__logo" href="index.html" aria-label="Willamette Carpentry home">
          {LOGO}
        </a>
        <a class="site-header__email t-label" href="mailto:office@willamettecarpentry.com">office@willamettecarpentry.com</a>
      </div>
      <div class="site-header__bar">
        <button class="site-header__toggle" type="button" aria-controls="site-menu" aria-expanded="false" aria-label="Open menu" data-menu-open>
          {icon("icon-menu.svg")}
        </button>
        <nav class="nav" aria-label="Primary">
          <ul class="nav__list">
{ind(nav_items(active, False), 12)}
          </ul>
        </nav>
        <a class="site-header__bar-logo" href="index.html" aria-label="Willamette Carpentry home">
          {LOGO}
        </a>
      </div>
    </div>
  </header>

  <!-- Header B: scrolled-state copy, fixed behind the hero (visual duplicate; follows the section theme) -->
  <header class="site-header site-header--b" aria-hidden="true">
    <div class="container site-header__inner">
      <div class="site-header__bar">
        <button class="site-header__toggle" type="button" tabindex="-1" aria-controls="site-menu" aria-expanded="false" aria-label="Open menu" data-menu-open>
          {icon("icon-menu.svg")}
        </button>
        <nav class="nav">
          <ul class="nav__list">
{ind(nav_items(active, True), 12)}
          </ul>
        </nav>
        <a class="site-header__bar-logo" href="index.html" tabindex="-1">
          {LOGO}
        </a>
      </div>
    </div>
  </header>
'''
    return comp('SiteHeader', a, '  ')

def social_links(cls=''):
    return '\n'.join(f'<a{cls} href="{s["href"]}" aria-label="{s["label"]}">{icon(s["icon"])}</a>' for s in FOOTER['social'])

def footer():
    cols = []
    for c in FOOTER['columns']:
        lists = []
        for L in c['lists']:
            lis = '\n'.join(f'  <li><a href="{ea(i["href"])}">{e(i["label"])}</a></li>' for i in L)
            lists.append(f'<ul class="footer-list">\n{lis}\n</ul>')
        body = lists[0] if len(lists) == 1 else '<div class="footer-col__lists">\n' + ind('\n'.join(lists), 2) + '\n</div>'
        cols.append(f'''<nav class="footer-col" aria-labelledby="footer-{c["id"]}">
  <h2 class="t-label" id="footer-{c["id"]}">{e(c["title"])}</h2>
{ind(body, 2)}
</nav>''')
    lic = '\n'.join(f'        <li>{e(l)}</li>' for l in FOOTER['licenses'])
    cta = FOOTER['cta']
    f = f'''  <footer class="site-footer" data-theme="light">
    <div class="container site-footer__main">
      <div class="site-footer__cta">
        <h2 class="t-h2 site-footer__heading">{e(cta["heading"])}</h2>
        <p class="t-label">{e(cta["text"])}</p>
        <a class="site-footer__button t-label" href="{cta["button"]["href"]}">{e(cta["button"]["label"])}</a>
      </div>

      <div class="site-footer__grid">
{ind(chr(10).join(cols), 8)}
      </div>

      <div class="site-footer__social">
{ind(social_links(), 8)}
      </div>
    </div>

    <div class="container site-footer__legal">
      <p class="site-footer__copy">{e(FOOTER["copyright"])}</p>
      <ul class="site-footer__licenses t-label">
{lic}
      </ul>
    </div>
  </footer>
'''
    return comp('SiteFooter', f, '  ')

def menu(active):
    items = []
    for it in NAV:
        if it.get('children'):
            sub = '\n'.join(f'    <li><a href="{ea(s["href"])}">{e(s["label"])}</a></li>' for s in SERVICES)
            items.append(f'''<li>
  <button class="menu__sub-toggle" type="button" aria-expanded="false" aria-controls="menu-services" data-menu-sub>Services {icon("icon-caret-down.svg")}</button>
  <!-- Placeholder styling: the live expanded submenu could not be read -->
  <ul class="menu__sub" id="menu-services" hidden>
{sub}
  </ul>
</li>''')
        else:
            cur = ' aria-current="page"' if it['key'] == active else ''
            items.append(f'<li><a class="menu__link" href="{it["href"]}"{cur}>{e(it["label"])}</a></li>')
    m = f'''  <!-- Menu overlay (tablet/mobile hamburger) -->
  <div class="menu" id="site-menu" hidden>
    <div class="menu__panel" role="dialog" aria-modal="true" aria-label="Menu">
      <img class="menu__logo" src="{A}Logos/willamette-logo-white.png" width="1024" height="326" alt="Willamette Carpentry">
      <button class="menu__close" type="button" aria-label="Close menu" data-menu-close></button>
      <nav class="menu__nav" aria-label="Main">
        <ul>
{ind(chr(10).join(items), 10)}
        </ul>
      </nav>
      <hr class="menu__rule">
      <div class="menu__social">
{ind(social_links(), 8)}
      </div>
    </div>
  </div>
'''
    return comp('MobileMenu', m, '  ')

def local_links():
    """Live URL → local file for pages that exist here (portfolio projects, blog). Applied to every page."""
    m = {}
    for f in glob.glob(os.path.join(ROOT, 'data', 'projects', '*.json')) + glob.glob(os.path.join(ROOT, 'data', 'blog', 'posts', '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        m['https://willamettecarpentry.com' + d['astroHref']] = d['file']
    if os.path.exists(os.path.join(ROOT, 'blog.html')) or os.path.exists(os.path.join(ROOT, 'data', 'blog', 'index.json')):
        m['https://willamettecarpentry.com/blog/'] = 'blog.html'
    return m

def page(file, active, title, desc, css, main, js, before_main=''):
    base_css_first = ['SiteHeader']
    css_all = base_css_first + [c for c in css if c not in base_css_first] + ['SiteFooter', 'MobileMenu']
    scripts = '\n'.join(f'  <script src="js/{j}.js"></script>' for j in js + ['menu', 'theme', 'reveal'])
    out = (head(title, desc, css_all) + '<body>\n' + before_main +
           '  <a class="skip-link" href="#content">Skip to content</a>\n\n' + header(active) + '\n' +
           '  <main id="content">\n' + main.rstrip() + '\n  </main>\n\n' + footer() + '\n' + menu(active) + '\n' +
           '  <!-- Scripts: component <script> blocks in Astro (menu.js → MobileMenu, theme.js + reveal.js → BaseLayout) -->\n' +
           scripts + '\n</body>\n</html>\n')
    for live, local in local_links().items():
        out = out.replace(f'href="{live}"', f'href="{local}"')
    open(os.path.join(ROOT, file), 'w', encoding='utf-8').write(out)
    print('wrote', file, len(out))

# ---------------------------------------------------------------- shared components
def page_hero(img_rel, title, *, width='', content='', text='', text_cls='', extra='', pos='', picture_tablet=None, mod='', tag='h1', kicker=''):
    cls = 'page-hero' + (f' page-hero--{width}' if width else '') + (f' {mod}' if mod else '')
    style = f' style="--hero-pos: {pos}"' if pos else ''
    ccls = 'page-hero__content' + (f' page-hero__content--{content}' if content else '')
    w, h = dims(img_rel)
    if picture_tablet:
        tw, th = dims(picture_tablet)
        bg = f'''<picture>
  <source media="(max-width: 1024px)" srcset="{url(picture_tablet)}" width="{tw}" height="{th}">
  <img class="page-hero__bg" src="{url(img_rel)}" width="{w}" height="{h}" alt="">
</picture>'''
    else:
        bg = f'<img class="page-hero__bg" src="{url(img_rel)}" width="{w}" height="{h}" alt="">'
    p = f'\n      <p class="t-body page-hero__text{(" " + text_cls) if text_cls else ""}">{text}</p>' if text else ''
    body = f'''<section class="{cls}"{style} aria-labelledby="page-title" data-theme="dark">
  {ind(bg, 2).strip()}
  <div class="page-hero__inner">
    <div class="{ccls}">
      {kicker + chr(10) + '      ' if kicker else ''}<{tag} class="t-display" id="page-title">{title}</{tag}>{p}{extra}
    </div>
  </div>
</section>'''
    return comp('PageHero', ind(body, 4))

def accordion(name, items, open_first=False):
    out = []
    for i, (title, content) in enumerate(items):
        op = ' open' if (open_first and i == 0) else ''
        out.append(f'''<details class="accordion__item" name="{name}"{op}>
  <summary class="accordion__title">
    <span>{e(title)}</span>
    {icon("icon-plus.svg", "icon accordion__icon accordion__icon--plus")}
    {icon("icon-minus.svg", "icon accordion__icon accordion__icon--minus")}
  </summary>
  <div class="accordion__content t-body">
{ind(content, 4)}
  </div>
</details>''')
    body = '<div class="accordion">\n' + ind('\n'.join(out), 2) + '\n</div>'
    return comp('Accordion', body, '')

def ps(*paras):
    return '\n'.join(f'<p>{p}</p>' for p in paras)

def media_text(sid, title, body_html, media_html, *, media_first=False, inset='', theme='light', title_cls='', anim='fade-in-right', section_attrs='', fixed_light=True, tag='h2', mod='', media_top=False):
    bcls = 'media-text__body' + (f' media-text__body--inset-{inset}' if inset else '')
    tcls = 't-h2' + (f' {title_cls}' if title_cls else '')
    body = f'''<div class="{bcls}">
  <{tag} class="{tcls}" id="{sid}-title" data-anim="{anim}">{title}</{tag}>
{ind(body_html, 2)}
</div>'''
    cols = [media_html, body] if media_first else [body, media_html]
    surface = 'surface-light ' if fixed_light else ''  # About follows the page theme; other pages are fixed white
    mod = ' '.join(x for x in [mod, 'media-text--media-top' if media_top else ''] if x)
    s = f'''<section class="{surface}media-text{(" " + mod) if mod else ""}" aria-labelledby="{sid}-title" data-theme="{theme}" data-anim="fade-in"{section_attrs}>
  <div class="container media-text__grid">
{ind(chr(10).join(cols), 4)}
  </div>
</section>'''
    return comp('MediaText', ind(s, 4))

def media(imgs, cls=''):
    pair = ' media-text__media--pair' if len(imgs) > 1 else ''
    inner = '\n'.join(img(r, alt, 'media-text__img' + (f' {c}' if c else '')) for r, alt, c in imgs)
    return f'<div class="media-text__media{pair}">\n{ind(inner, 2)}\n</div>'

def quotes_featured(label='Testimonials'):
    slides = []
    n = len(TESTI['featured'])
    for i, q in enumerate(TESTI['featured'], 1):
        slides.append(f'''<figure class="quote" aria-roledescription="slide" aria-label="{i} of {n}">
  <span class="quote__avatar" aria-hidden="true">{q["initial"]}</span>
  <blockquote class="quote__text"><p>{e(q["text"])}</p></blockquote>
  <figcaption class="quote__author"><a class="t-h4 quote__name" href="{q["href"]}">{e(q["name"])}</a><span class="t-label quote__company">{e(q["company"])}</span></figcaption>
</figure>''')
    return quotes_shell(slides, label, '')

def quotes_simple(label='Testimonials'):
    slides = []
    n = len(TESTI['about'])
    for i, q in enumerate(TESTI['about'], 1):
        t = f'<span class="t-label quote__company">{e(q["title"])}</span>' if q.get('title') else ''
        slides.append(f'''<figure class="quote" aria-roledescription="slide" aria-label="{i} of {n}">
  <span class="quote__avatar" aria-hidden="true"></span>
  <blockquote class="quote__text"><p>{e(q["text"])}</p></blockquote>
  <figcaption class="quote__author"><span class="t-h4 quote__name">{e(q["name"])}</span>{t}</figcaption>
</figure>''')
    return quotes_shell(slides, label, ' quotes--simple')

def quotes_shell(slides, label, mod):
    n = len(slides)
    dots = '\n'.join(f'    <button class="quotes__dot" type="button" aria-label="Go to quote {i}"{" aria-current=\"true\"" if i == 1 else ""}></button>' for i in range(1, n + 1))
    body = f'''<div class="quotes{mod}" data-quotes data-autoplay="5000" aria-roledescription="carousel" aria-label="{label}">
  <div class="quotes__viewport">
    <div class="quotes__track">
{ind(chr(10).join(slides), 6)}
    </div>
  </div>
  <button class="quotes__arrow quotes__arrow--prev" type="button" aria-label="Previous quote" data-quotes-prev>{icon("icon-chevron-left.svg")}</button>
  <button class="quotes__arrow quotes__arrow--next" type="button" aria-label="Next quote" data-quotes-next>{icon("icon-chevron-right.svg")}</button>
  <div class="quotes__dots">
{dots}
  </div>
</div>'''
    return comp('TestimonialSlider', body, '')

def other_services(title='Other Services We Offered'):
    cards = []
    for c in SVC['otherServices']:
        pos = f' style="--pos: {c["position"]}"' if c['position'] != 'center center' else ''
        cards.append(f'''<a class="service-card" href="{ea(c["href"])}"{pos}>
  {img(c["image"], "", "service-card__img")}
  <div class="service-card__body">
    <h3 class="t-h3">{e(c["title"])}</h3>
    <p class="t-body">{e(c["text"])}</p>
  </div>
</a>''')
    s = f'''<section class="surface-light service-cards" aria-labelledby="other-services-title" data-theme="light">
  <div class="container service-cards__inner">
    <h2 class="t-h2" id="other-services-title">{e(title)}</h2>
    <div class="service-cards__grid">
{ind(chr(10).join(cards), 6)}
    </div>
  </div>
</section>'''
    return comp('ServiceCards', ind(s, 4))

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages.py'), encoding='utf-8').read())
