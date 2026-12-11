# Portfolio project pages rendered from data/projects/<name>.json (executed inside build.py after services.py).
# Astro: src/pages/portfolio-page/[slug].astro → getStaticPaths() over data/projects/*.json, sections:
#   PageHero (heading over the hero image) → Gallery (--toggle: first 9 tiles + Load More)
#   → RelatedProjects (heading, text, View Portfolio, 2 × ProjectCard)
PRJ_DIR = os.path.join(ROOT, 'data', 'projects')
PORTFOLIO = {p['href'].rstrip('/').split('/')[-1]: p for p in json.load(open(os.path.join(ROOT, 'data', 'portfolio.json'), encoding='utf-8'))['projects']}

def project_card(live_slug):
    p = PORTFOLIO[live_slug]
    return f'''<a class="project-card" href="{ea(p["href"])}">
  {img(p["image"], "", "project-card__img")}
  <h3 class="t-h3">{e(p["title"])}</h3>
</a>'''

def project_gallery(d):
    g = d['gallery']
    n = g['visible']
    tiles = '\n'.join(
        f'<a class="gallery__item{" gallery__item--more" if i >= n else ""}" href="{url(im["src"])}">{img(im["src"], im["alt"], "gallery__img")}</a>'
        for i, im in enumerate(g['images']))
    more = len(g['images']) > n
    toggle = ('\n    <button class="gallery__toggle t-label" type="button" aria-expanded="false" '
              'data-label-more="Load More" data-label-less="Load Less">Load More</button>') if more else ''
    return comp('Gallery', ind(f'''<section class="surface-light gallery gallery--project"{" data-gallery-toggle" if more else ""} aria-label="{ea(d["heading"])} gallery" data-theme="light">
  <div class="container gallery__inner">
    <!-- Live tiles open an Elementor lightbox (not converted); here they link to the full image.
         Tiles after the first {n} carry gallery__item--more and stay hidden until "Load More" (js/gallery-toggle.js). -->
    <div class="gallery__grid">
{ind(tiles, 6)}
    </div>{toggle}
  </div>
</section>''', 4))

def related_projects(d):
    r = d['related']
    cards = '\n'.join(project_card(s) for s in r['projects'] if s in PORTFOLIO)
    return comp('RelatedProjects', ind(f'''<section class="surface-light related-projects" aria-labelledby="related-title" data-theme="light">
  <div class="container related-projects__inner">
    <div class="related-projects__head">
      <div class="related-projects__intro">
        <h2 class="t-h2" id="related-title" data-anim="fade-in-left">{e(r["title"])}</h2>
        <a class="text-btn" href="{ea(r["button"]["href"])}">{e(r["button"]["text"])}</a>
      </div>
      <div class="t-body prose">
{ind(r["html"], 8)}
      </div>
    </div>
    <div class="related-projects__grid">
{ind(cards, 6)}
    </div>
  </div>
</section>''', 4))

def project_page(path):
    d = json.load(open(path, encoding='utf-8'))
    main = '\n'.join([
        page_hero(d['hero']['image'], e(d['heading']), pos=d['hero']['pos'] if d['hero']['pos'] != '50% 50%' else '', mod='page-hero--project'),
        project_gallery(d),
        related_projects(d),
    ])
    page(d['file'], 'portfolio', d['title'], d['description'], ['PageHero', 'Gallery', 'RelatedProjects', 'ProjectCard'], main,
         ['gallery-toggle'])

for p in sorted(glob.glob(os.path.join(PRJ_DIR, '*.json'))):
    project_page(p)
