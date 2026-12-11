# Service + area pages rendered from data/services/<slug>.json and data/areas/<slug>.json
# (executed inside build.py after pages.py). Each section "type" maps to one Astro component, so
# src/pages/services/[slug].astro and src/pages/[area].astro can loop over the sections:
#   hero → PageHero, mediaText → MediaText, cards → TextCards, imageCards → ImageCards,
#   stickyCards → StickyCards, textBlock → TextBlock, gallery → Gallery, features → Features,
#   workCarousel → PortfolioCarousel, otherServices → ServiceCards, cta → CtaPanel
# Any section may carry "wordStrip" ({word, count, top}) → WordStrip rendered behind it.
import glob

SVC_DIR = os.path.join(ROOT, 'data', 'services')
AREA_DIR = os.path.join(ROOT, 'data', 'areas')

# Home-page "Our Work" carousel, reused on the area pages (cards reordered per page)
_src = open(os.path.join(SCRATCH, 'index.renamed.html'), encoding='utf-8').read()
WORK = _src[_src.index('<!-- Our Work -->') + len('<!-- Our Work -->'):_src.index('<!-- As Featured In -->')].strip('\n').rstrip()
WORK = WORK.replace('href="/portfolio-services"', 'href="portfolio.html"').replace('<section class="work"', '<section class="work" data-theme="light"', 1)

def work_carousel(order):
    cards = re.findall(r'^\s*<a class="work-card" href="[^"]*portfolio-page/([a-z0-9-]+)/".*?</a>$', WORK, re.M)
    lines = {m.group(1): m.group(0) for m in re.finditer(r'^\s*<a class="work-card" href="[^"]*portfolio-page/([a-z0-9-]+)/".*?</a>$', WORK, re.M)}
    ordered = [lines[s] for s in order if s in lines] + [lines[s] for s in cards if s not in order]
    first = WORK.index(lines[cards[0]])
    last = WORK.index(lines[cards[-1]]) + len(lines[cards[-1]])
    return comp('PortfolioCarousel', '    ' + (WORK[:first] + '\n'.join(ordered) + WORK[last:]).strip())

def word_strip(html, ws):
    words = '\n'.join(f'    <span class="word-strip__word">{e(ws["word"])}</span>' for _ in range(ws['count']))
    strip = comp('WordStrip', f'  <div class="word-strip" aria-hidden="true" style="--strip-top: {ws["top"] / 16:g}rem">\n{words}\n  </div>', '  ')
    m = re.search(r'<section class="', html)
    html = html[:m.end()] + 'has-word-strip ' + html[m.end():]
    end = html.index('>', m.end()) + 1
    return html[:end] + '\n' + ind(strip, 6) + html[end:]

def blocks_html(blocks, sid):
    out, n = [], 0
    for b in blocks:
        if b['type'] == 'html':
            out.append(f'<div class="prose t-body">\n{ind(b["html"], 2)}\n</div>')
        elif b['type'] == 'heading':
            out.append(f'<h3 class="t-h4">{b["html"]}</h3>')
        elif b['type'] == 'accordion':
            n += 1
            out.append(accordion(f'{sid}-acc{n}', [(H.unescape(i['title']), i['html']) for i in b['items']], b['openFirst']).rstrip())
    return '\n'.join(out)

def svc_media(sec):
    mod = {'pair': ' media-text__media--pair', 'collage': ' media-text__media--collage'}.get(sec['layout'], '')
    imgs = []
    for im in sec['images']:
        cls = 'media-text__img' + (' media-text__img--h700' if sec['tall'] else '')
        vars_ = []
        if im['pos'] != '50% 50%':
            vars_.append(f'--img-pos: {im["pos"]}')
        if sec['layout'] != 'collage' and im.get('h') and im['h'] not in (600, 700):
            vars_.append(f'--img-h: {im["h"] / 16:g}rem')
        st = f' style="{"; ".join(vars_)}"' if vars_ else ''
        imgs.append(img(im['src'], H.unescape(im['alt']), cls, extra=st))
    return f'<div class="media-text__media{mod}">\n{ind(chr(10).join(imgs), 2)}\n</div>'

def svc_section(sec, i, slug):
    html = _section(sec, i, slug)
    return word_strip(html, sec['wordStrip']) if sec.get('wordStrip') else html

def _section(sec, i, slug):
    sid = f's{i}'
    t = sec['type']
    if t == 'hero':
        return page_hero(sec['image'], sec['title'], content=sec['width'], text=sec['text'],  # '' = default 1200px column
                         pos=sec['pos'] if sec['pos'] != '50% 50%' else '', tag=sec.get('tag', 'h1'))
    if t == 'mediaText':
        mods = (['media-text--narrow'] if sec.get('narrow') else []) + (['media-text--join-next'] if sec.get('joinNext') else []) + \
               (['media-text--joined'] if sec.get('joinGap') is not None else [])
        attrs = f' style="--join-gap: {sec["joinGap"] / 16:g}rem"' if sec.get('joinGap') is not None else ''
        return media_text(sid, sec['title'], blocks_html(sec['blocks'], sid), svc_media(sec),
                          media_first=sec['mediaFirst'], anim=sec['anim'], tag=sec.get('tag', 'h2'),
                          mod=' '.join(mods), section_attrs=attrs,
                          media_top=sec['layout'] != 'collage' and not sec.get('joinNext') and sec.get('joinGap') is None \
                                    and not sec.get('mobileTextFirst'),
                          title_cls='media-text__title--narrow' if sec['narrowTitle'] else '')
    if t == 'workCarousel':
        return work_carousel(sec['order'])
    if t == 'features':
        arts = '\n'.join(f'''<article class="feature">
  {icon(it["icon"], "feature__icon") if it["icon"] else ""}
  <h3 class="t-h4 feature__title">{it["title"]}</h3>
  <div class="feature__text prose">
{ind(it["html"], 4)}
  </div>
</article>''' for it in sec['items'])
        return comp('Features', ind(f'''<section class="surface-light features features--compact" aria-labelledby="{sid}-title" data-theme="light" data-anim="fade-in-up">
  <div class="container features__inner">
    <h2 class="t-h2" id="{sid}-title">{sec["title"]}</h2>
    <div class="features__grid" style="--cols: {sec["cols"]}">
{ind(arts, 6)}
    </div>
  </div>
</section>''', 4))
    if t == 'cards':
        th = 't-h3' if sec['narrow'] else 't-h4'
        cards = '\n'.join(f'''<article class="text-card">
  <h3 class="{th}">{c["title"]}</h3>
{ind(blocks_html(c["blocks"], sid), 2)}
</article>''' for c in sec['items'])
        mod = ' text-cards--narrow' if sec['narrow'] else ''
        return comp('TextCards', ind(f'''<section class="surface-light text-cards{mod}" aria-labelledby="{sid}-title" data-theme="light" data-anim="fade-in-up">
  <div class="container text-cards__inner">
    <h2 class="t-h2 text-cards__title" id="{sid}-title">{sec["title"]}</h2>
    <div class="text-cards__grid" style="--cols: {sec["cols"]}">
{ind(cards, 6)}
    </div>
  </div>
</section>''', 4))
    if t == 'imageCards':
        cards = '\n'.join(f'''<article class="image-card" tabindex="0" style="--pos: {c["pos"]}">
  {img(c["image"], "", "image-card__img")}
  <p class="t-h4 image-card__label" aria-hidden="true">{c["label"]}</p>
  <div class="image-card__panel">
    <h3 class="t-h4">{c["title"]}</h3>
{ind(blocks_html(c["blocks"], sid), 4)}
  </div>
</article>''' for c in sec['items'])
        return comp('ImageCards', ind(f'''<section class="surface-light image-cards" aria-labelledby="{sid}-title" data-theme="light">
  <div class="container image-cards__inner">
    <h2 class="t-h2 image-cards__title" id="{sid}-title">{sec["title"]}</h2>
    <!-- Live: hovering a card slides in the description panel (kept, CSS only; also opens on keyboard focus) -->
    <div class="image-cards__grid">
{ind(cards, 6)}
    </div>
  </div>
</section>''', 4))
    if t == 'stickyCards':
        cards = '\n'.join(f'''<article class="info-card">
  <h3 class="t-h3">{c["title"]}</h3>
{ind(blocks_html(c["blocks"], sid), 2)}
</article>''' for c in sec['items'])
        mod = ' sticky-cards--reverse' if sec['reverse'] else ''
        tc = ' sticky-cards__title--center' if sec['centerTitle'] else ''
        return comp('StickyCards', ind(f'''<section class="surface-light sticky-cards{mod}" aria-labelledby="{sid}-title" data-theme="light" data-anim="fade-in">
  <div class="sticky-cards__inner">
    <div class="sticky-cards__aside">
      <h2 class="t-h2 sticky-cards__title{tc}" id="{sid}-title">{sec["title"]}</h2>
    </div>
    <div class="sticky-cards__list">
{ind(cards, 6)}{(chr(10) + ind(blocks_html(sec["after"], sid), 6)) if sec.get("after") else ""}
    </div>
  </div>
</section>''', 4))
    if t == 'textBlock':
        mod = (' text-block--dark' if sec['dark'] else ' surface-light') + (' text-block--center' if sec['center'] else '')
        theme = 'light'  # dark bands are hard-coded black on live; they don't switch the page theme
        cls = 'text-block' + mod
        if not sec['dark']:
            cls = 'surface-light text-block' + (' text-block--center' if sec['center'] else '')
            if sec['center'] and any(b['type'] == 'accordion' for b in sec['blocks']):
                cls += ' text-block--faq'
            if sec.get('wordStrip') and not sec['center']:
                cls += ' text-block--inset'   # live: Mission-style block (10% inset, 907px column) over a word strip
        mh = f' style="--min-h: {sec["minHeight"] / 16:g}rem"' if sec.get('minHeight') else ''
        return comp('TextBlock', ind(f'''<section class="{cls}"{mh} aria-labelledby="{sid}-title" data-theme="{theme}" data-anim="fade-in">
  <div class="container text-block__inner">
    <h2 class="t-h2" id="{sid}-title">{sec["title"]}</h2>
{ind(blocks_html(sec["blocks"], sid), 4)}
  </div>
</section>''', 4))
    if t == 'gallery':
        alt = H.unescape(re.sub('<[^>]+>', '', sec['title'])).replace(' Portfolio', '') + ' project by Willamette Carpentry'
        grids, k = [], 0
        for n in sec.get('groups', [len(sec['images'])]):
            tiles = '\n'.join(f'<a class="gallery__item" href="{url(g["src"])}">{img(g["src"], alt, "gallery__img")}</a>' for g in sec['images'][k:k + n])
            grids.append(f'<div class="gallery__grid">\n{ind(tiles, 2)}\n</div>')
            k += n
        items = grids[0] if len(grids) == 1 else '<div class="gallery__groups">\n' + ind('\n'.join(grids), 2) + '\n</div>'
        return comp('Gallery', ind(f'''<section class="surface-light gallery" aria-labelledby="{sid}-title" data-theme="light">
  <div class="container gallery__inner">
    <h2 class="t-h2" id="{sid}-title" data-anim="fade-in-left">{sec["title"]}</h2>
    <!-- Live tiles open an Elementor lightbox (not converted); here they link to the full image. -->
{ind(items, 4)}
  </div>
</section>''', 4))
    if t == 'otherServices':
        return other_services(sec.get('title', 'Other Services We Offered'))
    if t == 'cta':
        im = img(sec['image'], '', 'cta-panel__img', extra=f' style="object-position: {sec["pos"]}"' if sec['pos'] != 'bottom center' else '') if sec['image'] else ''
        return comp('CtaPanel', ind(f'''<section class="surface-light cta-panel" aria-labelledby="{sid}-title" data-theme="light">
  <div class="container">
    <div class="cta-panel__box">
      {im}
      <h2 class="t-h2" id="{sid}-title" data-anim="fade-in-up">{sec["title"]}</h2>
      <div class="t-body prose cta-panel__text">
{ind(sec["html"], 8)}
      </div>
      <a class="cta-panel__button t-label" href="{ea(sec["button"]["href"])}">{e(sec["button"]["text"])}</a>
    </div>
  </div>
</section>''', 4))
    raise ValueError(t)

CSS_FOR = {'workCarousel': ['PortfolioCarousel'], 'features': ['Features'], 'hero': ['PageHero'], 'mediaText': ['MediaText', 'Accordion'], 'cards': ['TextCards'], 'imageCards': ['ImageCards'],
           'stickyCards': ['StickyCards'], 'textBlock': ['TextBlock', 'Accordion'], 'gallery': ['Gallery'],
           'otherServices': ['ServiceCards'], 'cta': ['CtaPanel']}

def service_page(path):
    d = json.load(open(path, encoding='utf-8'))
    css = []
    for s in d['sections']:
        for c in CSS_FOR[s['type']] + (['WordStrip'] if s.get('wordStrip') else []):
            if c not in css:
                css.append(c)
    main = '\n'.join(svc_section(s, i, d['slug']) for i, s in enumerate(d['sections']))
    page(d['file'], d['file'], d['title'], d['description'], css, main, [])

for p in sorted(glob.glob(os.path.join(SVC_DIR, '*.json'))) + sorted(glob.glob(os.path.join(AREA_DIR, '*.json'))):
    service_page(p)
