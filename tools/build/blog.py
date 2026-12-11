# Blog index + posts (executed inside build.py after projects.py; reuses svc_section from services.py).
# Astro:
#   src/pages/blog.astro      ← data/blog/index.json:  PageHero → BlogList (intro, search, BlogCard × n) → FeaturedIn
#   src/pages/[post].astro    ← data/blog/posts/*.json (getStaticPaths; or a Payload "posts" collection):
#                               PageHero (--post: date, title, excerpt) → body sections (same types as the
#                               service pages: mediaText, textBlock, …) → PostCarousel ("Other Blog")
BLOG_DIR = os.path.join(ROOT, 'data', 'blog')

def blog_card(p):
    return f'''<a class="blog-card" href="{ea(p["href"])}">
  <div class="blog-card__media">{img(p["image"], "", "blog-card__img")}</div>
  <div class="blog-card__body">
    <p class="t-label">Post Category</p>
    <h3 class="t-h3 blog-card__title">{e(p["title"])}</h3>
    <p class="t-body">{e(p["excerpt"])}</p>
    <hr class="blog-card__rule">
    <ul class="blog-card__meta t-body">
      <li>{icon("icon-calendar-solid.svg", "blog-card__icon")}<time>{e(p["date"])}</time></li>
      <li>{icon("icon-comment-dots.svg", "blog-card__icon")}{e(p["comments"])}</li>
    </ul>
  </div>
</a>'''

def featured_three(f):
    logos = '\n'.join(f'<li><a href="{ea(l["href"])}">{img(l["image"], l["alt"], "featured__logo--" + l["mod"])}</a></li>' for l in f['logos'])
    return comp('FeaturedIn', ind(f'''<section class="featured featured--three" data-theme="light" aria-labelledby="featured-title">
  <div class="container container--narrow featured__inner">
    <div class="featured__head">
      <h2 class="t-h2" id="featured-title" data-anim="fade-in-left">{e(f["title"])}</h2>
      <p class="t-body">{e(f["text"])}</p>
    </div>
    <ul class="featured__logos">
{ind(logos, 6)}
    </ul>
  </div>
</section>''', 4))

def blog_index():
    d = json.load(open(os.path.join(BLOG_DIR, 'index.json'), encoding='utf-8'))
    it = d['intro']
    cards = '\n'.join(blog_card(p) for p in d['posts'])
    main = '\n'.join([
        page_hero(d['hero']['image'], e(d['hero']['title']), width='narrow', content='lg'),
        comp('BlogList', ind(f'''<section class="surface-light blog-list" aria-labelledby="blog-list-title" data-theme="light">
  <div class="container container--narrow blog-list__inner">
    <div class="blog-list__head">
      <h2 class="t-h2" id="blog-list-title" data-anim="fade-in-left">{e(it["title"])}</h2>
      <div class="t-body prose">
{ind(it["html"], 8)}
      </div>
    </div>
    <!-- Live search (WordPress ?s=). Kept as a plain GET form to the live site; swap for Pagefind/Payload search in Astro. -->
    <form class="blog-search" role="search" action="https://willamettecarpentry.com/" method="get">
      <label class="visually-hidden" for="blog-search-input">Search</label>
      <input class="blog-search__input t-body" id="blog-search-input" type="search" name="s" placeholder="{ea(it["searchPlaceholder"])}">
      <button class="blog-search__submit" type="submit" aria-label="Search">{icon("icon-search.svg", "blog-search__icon")}</button>
    </form>
    <!-- {len(d["posts"])} newest posts (live loop grid). Cards for posts not built here link to the live article. -->
    <div class="blog-list__items">
{ind(cards, 6)}
    </div>
  </div>
</section>''', 4)),
        featured_three(d['featured']),
    ])
    page(d['file'], 'blog', d['title'], d['description'], ['PageHero', 'BlogList', 'BlogCard', 'FeaturedIn'], main, [])
    return {p['slug']: p for p in d['posts']}

def post_carousel(o, index):
    cards = []
    for s in o['posts']:
        p = index.get(s)
        if not p:
            continue
        cards.append(f'''<li class="post-carousel__slide">
  <a class="post-card" href="{ea(p["href"])}">
    {img(p["image"], "", "post-card__img")}
    <h3 class="t-h4 post-card__title">{e(p["title"])}</h3>
    <time class="t-body post-card__date">{e(p["date"])}</time>
  </a>
</li>''')
    return comp('PostCarousel', ind(f'''<section class="surface-light post-carousel" data-post-carousel aria-labelledby="other-title" data-theme="light">
  <div class="container post-carousel__inner">
    <div class="post-carousel__head">
      <h2 class="t-h2" id="other-title">{e(o["title"])}</h2>
      <a class="text-btn" href="{ea(o["button"]["href"])}">{e(o["button"]["text"])}</a>
    </div>
    <!-- Live: Elementor loop carousel (Swiper, infinite, 3 / 2 / 1 per view, progress bar). Here: CSS scroll-snap
         track + js/post-carousel.js for the arrows and progress bar (no infinite loop). -->
    <div class="post-carousel__viewport">
      <ul class="post-carousel__track" data-anim="fade-in-up">
{ind(chr(10).join(cards), 8)}
      </ul>
      <button class="post-carousel__arrow post-carousel__arrow--prev" type="button" aria-label="Previous posts" data-carousel-prev>{icon("icon-chevron-left.svg", "post-carousel__arrow-icon")}</button>
      <button class="post-carousel__arrow post-carousel__arrow--next" type="button" aria-label="Next posts" data-carousel-next>{icon("icon-chevron-right.svg", "post-carousel__arrow-icon")}</button>
    </div>
    <div class="post-carousel__progress" aria-hidden="true"><span class="post-carousel__progress-fill"></span></div>
  </div>
</section>''', 4))

def blog_post(path, index):
    d = json.load(open(path, encoding='utf-8'))
    h = d['hero']
    css = ['PageHero']
    for s in d['sections']:
        for c in CSS_FOR[s['type']] + (['WordStrip'] if s.get('wordStrip') else []):
            if c not in css:
                css.append(c)
    css += ['PostBody', 'PostCarousel']
    hero = page_hero(h['image'], e(h['title']), text=e(h['excerpt']), mod='page-hero--post',
                     pos=h['pos'] if h['pos'] != '50% 50%' else '',
                     kicker=f'<time class="t-label page-hero__kicker">{e(d["date"])}</time>')
    body = '\n'.join(svc_section(s, i + 1, d['slug']) for i, s in enumerate(d['sections']))
    body = body.replace('class="surface-light media-text', 'class="surface-light media-text media-text--post')
    body = comp('PostBody', '    <div class="post-body">\n' + ind(body.strip('\n'), 2) + '\n    </div>')
    page(d['file'], 'blog', d['title'], d['description'], css, '\n'.join([hero, body, post_carousel(d['other'], index)]),
         ['post-carousel'])

if os.path.exists(os.path.join(BLOG_DIR, 'index.json')):
    _index = blog_index()
    for p in sorted(glob.glob(os.path.join(BLOG_DIR, 'posts', '*.json'))):
        blog_post(p, _index)
