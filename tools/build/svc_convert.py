# Convert captured live pages into project data files + an image download manifest.
#   services: tools/svc/<live>.json (+ css/, .html)  -> data/services/<slug>.json, services-<slug>.html
#   areas:    tools/areas/<slug>.json (+ .html)      -> data/areas/<slug>.json,    area-<slug>.html
#   blog:     tools/blog/posts/<slug>.json (+ .meta.json, .html) -> data/blog/posts/<slug>.json, blog-<slug>.html
# Usage: python3 svc_convert.py [services|areas|blog]   (default: all)
import json, os, re, sys, hashlib, html

SCR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tools/
ROOT = os.path.dirname(SCR)                                      # project root
SVC = os.path.join(SCR, 'svc')
AREAS_DIR = os.path.join(SCR, 'areas')
BLOG_DIR = os.path.join(SCR, 'blog', 'posts')
LIVE = 'https://willamettecarpentry.com'

# live slug -> local slug (file services-<local>.html, data/services/<local>.json)
PAGES = {
    'crown': 'crown', 'barn-doors': 'barn-doors', 'door-install': 'door-install',
    'benches-built-ins': 'benches-built-ins', 'closet-shelving': 'closet-shelving',
    'custom-woodwork': 'custom-woodwork', 'wall-paneling': 'wall-paneling', 'pivot-doors': 'pivot-doors',
    'mantels-fireplace': 'mantels-fireplace', 'secrete-doors': 'secret-doors', 'beams-ceilings': 'beams-ceilings',
    'custom-sauna': 'custom-sauna', 'window-baseboard-trim': 'window-baseboard-trim',
}
LOCAL_PAGES = {'': 'index.html', 'about': 'about.html', 'portfolio-services': 'portfolio.html',
               'testimonials': 'testimonials.html', 'career': 'careers.html', 'contact': 'contact.html',
               'contact-us': 'contact.html', 'services/staircase-components': 'services-staircase.html'}
for live, loc in PAGES.items():
    LOCAL_PAGES[f'services/{live}'] = f'services-{loc}.html'
AREAS = ['felida-wa', 'salmon-creek-wa', 'ridgefield-wa', 'la-center-wa', 'battleground-wa', 'camas-wa', 'washougal-wa',
         'tigard-or', 'beaverton-or', 'lake-oswego-or', 'west-linn-or', 'happy-valley-or', 'hillsboro-or', 'clackamas-or']
for a in AREAS:
    LOCAL_PAGES[a] = f'area-{a}.html'
LOCAL_PAGES['portfolio-services'] = 'portfolio.html'

# icon-box icons (live inline SVGs) -> Web assets/Icons
ICONS = {'e-fas-tools': 'icon-tools.svg', 'e-fas-house-user': 'icon-house-user.svg', 'e-fas-check-double': 'icon-check-double.svg',
         'path:M2355 4841 c': 'icon-carpenter.svg', 'path:M2582 5105 c': 'icon-hand-care.svg'}

# Sections where live keeps the text above the image on mobile (most put the image first).
# Checked against live at 390px; key = (live slug, start of the section title).
MOBILE_TEXT_FIRST = {('closet-shelving', 'Customization at Every'), ('barn-doors', 'Our Barn Door Services')}

def local_href(h):
    if not h:
        return h
    m = re.match(r'^(?:https?://(?:www\.)?willamettecarpentry\.com)?/([^?#]*?)/?$', h)
    if m and (h.startswith('/') or 'willamettecarpentry.com' in h):
        key = m.group(1).strip('/')
        if key in LOCAL_PAGES:
            return LOCAL_PAGES[key]
        if h.startswith('/'):
            return LIVE + h
    return h

def fix_html(s):
    s = re.sub(r'href="([^"]*)"', lambda m: f'href="{local_href(m.group(1))}"', s)
    s = re.sub(r'<p>(\s|&nbsp;|<br>)*</p>', '', s)
    s = re.sub(r' (target|rel)="[^"]*"', '', s)
    s = s.replace('<div>', '').replace('</div>', '')
    return s.strip()

ANIM = {'fadeInLeft': 'fade-in-left', 'fadeInRight': 'fade-in-right', 'fadeInUp': 'fade-in-up', 'fadeIn': 'fade-in'}

def text(s):
    return re.sub(r'<[^>]+>', '', s).strip()

manifest = []  # (src, fallback, dest, maxdim)
_by_url = {}

def strip_size(u):
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', u)

def asset(u, slug, name, maxdim, try_original=True):
    if MODE == 'areas':  # shared folder, one file per source image (area pages reuse many photos)
        base = os.path.basename(strip_size(u.split('?')[0])).lower()
        stem, ext = os.path.splitext(base)
        stem = re.sub(r'[^a-z0-9]+', '-', stem).strip('-')
        rel = f'Web assets/Images/Areas/{stem}{ext or ".jpg"}'
        if rel not in _by_url.values():
            manifest.append((strip_size(u), u, rel, maxdim))
        _by_url[u] = rel
        return rel
    ext = os.path.splitext(u.split('?')[0])[1].lower() or '.jpg'
    rel = f'Web assets/Images/{"Blog" if MODE == "blog" else "Services"}/{slug}/{name}{ext}'
    src = strip_size(u) if try_original else u
    manifest.append((src, u, rel, maxdim))
    return rel

def work_order(raw):
    i = raw.find('Our Work')
    seen = []
    for m in re.findall(r'portfolio-page/([a-z0-9-]+)', raw[i:i + 300000]):
        if m not in seen:
            seen.append(m)
    return seen

def css_bg(css, el_id):
    m = re.search(r'elementor-element-' + el_id + r'[^{]*\{[^}]*?background-image:url\("([^"]+)"\)(?:[^}]*?background-position:([^;}]+))?', css)
    return (m.group(1), (m.group(2) or '').strip()) if m else (None, None)

def convert(live, loc):
    src_dir = {'areas': AREAS_DIR, 'blog': BLOG_DIR}.get(MODE, SVC)
    d = json.load(open(os.path.join(src_dir, live + '.json')))
    css_p = os.path.join(src_dir, 'css', live + '.css')
    css = open(css_p, encoding='utf-8').read() if os.path.exists(css_p) else ''
    raw = open(os.path.join(src_dir, live + '.html'), encoding='utf-8').read()
    secs_out = []
    n_img = [0]

    def sec_img(w):
        n_img[0] += 1
        return {'src': asset(w['src'], loc, f'{loc}-{n_img[0]:02d}', 1600), 'alt': w.get('alt', ''), 'pos': w.get('pos', '50% 50%'),
                'h': w['box'][3]}

    def blocks_of(ws, skip):
        out = []
        for w in ws:
            if w is skip:
                continue
            t = w['type']
            if t == 'text-editor':
                h = fix_html(w['html'])
                if h:
                    out.append({'type': 'html', 'html': h})
            elif t == 'heading':
                out.append({'type': 'heading', 'html': fix_html(w['html'])})
            elif t in ('nested-accordion', 'n-accordion'):
                out.append({'type': 'accordion', 'openFirst': bool(w['items'] and w['items'][0]['open']),
                            'items': [{'title': text(i['title']), 'html': fix_html(i['html'])} for i in w['items']]})
        return out

    pending = None  # (index of first section produced, strip) -> attached once the live section is converted

    def attach():
        if pending and pending[1]:
            for sec in secs_out[pending[0]:]:
                sec['wordStrip'] = pending[1]

    for i, s in enumerate(d['secs']):
        attach()
        pending = None
        if not s['w']:
            continue
        ws = [w for w in s['w'] if w['box'][2] > 0 or w['type'] in ('heading', 'text-editor')]
        # decorative word strip: the same heading repeated 3+ times behind the section
        strip = None
        texts = [text(w['html']) for w in ws if w['type'] == 'heading']
        rep = [t for t in set(texts) if texts.count(t) >= 3]
        if rep:
            sw = [w for w in ws if w['type'] == 'heading' and text(w['html']) == rep[0]]
            strip = {'word': rep[0], 'count': len(sw), 'top': min(w['box'][1] for w in sw) - s['box'][1]}
            ws = [w for w in ws if w not in sw]
        heads = [w for w in ws if w['type'] == 'heading']
        h2 = next((w for w in heads if w['tag'] in ('h1', 'h2')), None)
        cons = {c['id']: c for c in s['cons']}
        pending = (len(secs_out), strip)

        def under(cid, anc):
            while cid:
                if cid == anc:
                    return True
                cid = cons.get(cid, {}).get('parent')
            return False

        if i == 0 and MODE != "blog":  # blog posts: the hero is in the single-post template (meta.json)
            txt = next((w for w in ws if w['type'] == 'text-editor'), None)
            body = fix_html(txt['html']) if txt else ''
            paras = re.findall(r'<p>(.*?)</p>', body, re.S) or [body]
            top = [c for c in s['cons'] if c['parent'] == s['id']]
            maxw = next((c['maxw'] for c in s['cons'] if c['maxw'] not in ('none', '100%') and c['maxw'].endswith('px') and float(c['maxw'][:-2]) < 1300), '')
            secs_out.append({'type': 'hero', 'tag': h2['tag'], 'title': fix_html(h2['html']), 'text': '<br><br>'.join(p.strip() for p in paras),
                             'image': asset(s['bg']['src'], loc, 'hero', 1920), 'pos': s['bg']['pos'],
                             'width': 'md' if h2['box'][2] < 800 else ('' if h2['box'][2] > 1100 else 'lg')})  # md 706.8 / lg 900.8 / default 1200.8
            continue
        if any(w['type'] == 'template' for w in ws):
            secs_out.append({'type': 'workCarousel', 'order': work_order(raw)})
            continue
        if any(w['type'] == 'icon-box' for w in ws):
            boxes = [w for w in ws if w['type'] == 'icon-box']
            secs_out.append({'type': 'features', 'title': fix_html(h2['html']), 'cols': len(boxes),
                             'items': [{'icon': ICONS.get(b['icon'], ''), 'title': fix_html(b['title']).strip(), 'html': fix_html(b['html'])} for b in boxes]})
            continue
        if any(w['type'] == 'loop-grid' for w in ws):
            lg = next(w for w in ws if w['type'] == 'loop-grid')
            imgs = []
            for k, g in enumerate(lg['gallery'], 1):
                imgs.append({'src': asset(g['full'], f'{loc}/Gallery', f'{loc}-{k:02d}', 1200, try_original=False)})
            # live loop-grid may hold several gallery widgets (Secret Doors: 6); each starts a new row
            raw = open(os.path.join(SVC, live + '.html'), encoding='utf-8').read()
            parts = raw.split('elementor-widget-gallery')[1:]
            groups = [p.count('class="e-gallery-item') for p in parts]
            groups = [g for g in groups if g]
            if sum(groups) != len(imgs):
                groups = [len(imgs)]
            secs_out.append({'type': 'gallery', 'title': fix_html(h2['html']), 'groups': groups, 'images': imgs})
            continue
        if h2 and (text(h2['html']).startswith('Other Services') or re.match(r'^(Services We Offered|Our Services)', text(h2['html']))):
            sec = {'type': 'otherServices'}
            if not text(h2['html']).startswith('Other Services'):
                sec['title'] = text(h2['html']).replace('\u200b', '')
            secs_out.append(sec)
            continue
        cta = next((c for c in s['cons'] if c['radius'] == '50px'), None)
        if cta:
            bg, pos = css_bg(css, cta['id'])
            btn = next(w for w in ws if w['type'] in ('button', 'global') and w.get('text'))
            txt = [w for w in ws if w['type'] == 'text-editor']
            secs_out.append({'type': 'cta', 'title': fix_html(h2['html']), 'html': '\n'.join(fix_html(t['html']) for t in txt),
                             'button': {'text': btn['text'], 'href': local_href(btn['href'])},
                             'image': asset(bg, loc, 'cta', 1920) if bg else None, 'pos': pos or 'bottom center'})
            continue
        cards = [c for c in s['cons'] if c['radius'] == '2px']
        if cards:
            items = []
            for c in cards:
                cw = [w for w in ws if under(w['con'], c['id'])]
                hd = next((w for w in cw if w['type'] == 'heading'), None)
                items.append({'title': fix_html(hd['html']) if hd else '', 'blocks': blocks_of(cw, hd)})
            title = next(w for w in heads if not any(under(w['con'], c['id']) for c in cards))
            extra = [w for w in ws if w is not title and not any(under(w['con'], c['id']) for c in cards)]
            secs_out.append({'type': 'stickyCards', 'title': fix_html(title['html']), 'reverse': title['box'][0] > cards[0]['box'][0],
                             'centerTitle': title.get('align') == 'center', 'items': items, 'after': blocks_of(extra, None)})
            continue
        imgs = [w for w in ws if w['type'] == 'image']
        if imgs:
            wide = all(w['box'][2] >= 800 for w in imgs)
            tops = sorted({w['box'][1] for w in imgs})
            rows = []
            if wide and len(imgs) > 1 and tops[-1] - tops[0] > 400:
                for im in sorted(imgs, key=lambda w: w['box'][1]):
                    rows.append({'imgs': [im], 'y0': im['box'][1], 'y1': im['box'][1] + im['box'][3]})
            else:
                rows.append({'imgs': imgs, 'y0': min(w['box'][1] for w in imgs), 'y1': max(w['box'][1] + w['box'][3] for w in imgs)})
            for r in rows:
                r['ws'] = []
            for w in ws:
                if w['type'] == 'image':
                    continue
                cy = w['box'][1] + w['box'][3] / 2
                best = min(rows, key=lambda r: 0 if r['y0'] <= cy <= r['y1'] else min(abs(cy - r['y0']), abs(cy - r['y1'])))
                best['ws'].append(w)
            for k, r in enumerate(rows):
                # one live section split into several rows: keep the live gap between them
                join = {}
                if len(rows) > 1:
                    if k < len(rows) - 1:
                        join['joinNext'] = True
                    if k > 0:
                        join['joinGap'] = r['y0'] - rows[k - 1]['y1']
                t = next((w for w in r['ws'] if w['type'] == 'heading' and w['tag'] in ('h1', 'h2')), None) or \
                    next((w for w in r['ws'] if w['type'] == 'heading'), None)
                tx = min((w['box'][0] for w in r['ws']), default=9999)
                n = len(r['imgs'])
                layout = 'single' if n == 1 else ('pair' if n == 2 else 'collage')
                tall = r['imgs'][0]['box'][3] >= 700
                secs_out.append({'type': 'mediaText', **join, 'tag': t['tag'] if t else 'h2', 'title': fix_html(t['html']) if t else '',
                                 'narrow': all(w['box'][2] == 650 for w in r['imgs']),
                                 'narrowTitle': bool(t and t['box'][2] < 600), 'anim': ANIM.get(t['anim'] if t else '', 'fade-in'),
                                 'mediaFirst': r['imgs'][0]['box'][0] < tx, 'layout': layout, 'tall': tall,
                                 'images': [sec_img(w) for w in r['imgs']], 'blocks': blocks_of(r['ws'], t)})
                ttl = re.sub('<[^>]+>', '', html.unescape(t['html'])) if t else ''
                if any(live == s_ and ttl.startswith(p_) for s_, p_ in MOBILE_TEXT_FIRST):
                    secs_out[-1]['mobileTextFirst'] = True
            continue
        bgcards = [c for c in s['cons'] if c['bg']] if MODE == 'services' else []
        if bgcards:
            items = []
            for c in bgcards:
                label = next((w for w in ws if w['type'] == 'heading' and w['tag'] == 'div' and under(w['con'], c['id'])), None)
                back = [b for b in s['cons'] if b['parent'] == c['id'] and not b['bg']]
                bw = [w for w in ws if back and under(w['con'], back[0]['id'])]
                bh = next((w for w in bw if w['type'] == 'heading'), None)
                n_img[0] += 1
                items.append({'label': fix_html(label['html']) if label else '', 'title': fix_html(bh['html']) if bh else '',
                              'blocks': blocks_of(bw, bh),
                              'image': asset(c['bg']['src'], loc, f'{loc}-{n_img[0]:02d}', 1200), 'pos': c['bg']['pos']})
            secs_out.append({'type': 'imageCards', 'title': fix_html(h2['html']), 'items': items})
            continue
        grid = next((c for c in s['cons'] if len(c['grid'].split()) >= 2 and len([x for x in s['cons'] if x['parent'] == c['id']]) >= 2), None)
        if grid:
            kids = [x for x in s['cons'] if x['parent'] == grid['id']]
            items = []
            for k in kids:
                kw = [w for w in ws if under(w['con'], k['id'])]
                hd = next((w for w in kw if w['type'] == 'heading'), None)
                items.append({'title': fix_html(hd['html']) if hd else '', 'blocks': blocks_of(kw, hd)})
            narrow = any(c['maxw'] == '1400px' for c in s['cons'])
            secs_out.append({'type': 'cards', 'title': fix_html(h2['html']), 'cols': len(grid['grid'].split()),
                             'narrow': narrow, 'items': items})
            continue
        dark = s['bgcolor'] in ('rgb(0, 0, 0)',)
        tops = [w['box'][1] for w in ws if w['box'][3]]; bots = [w['box'][1] + w['box'][3] for w in ws if w['box'][3]]
        min_h = s['box'][3] if tops and s['box'][3] - (max(bots) - min(tops)) - 200 > 40 else None
        secs_out.append({'type': 'textBlock', **({'minHeight': min_h} if min_h else {}), 'title': fix_html(h2['html']) if h2 else '', 'dark': dark,
                         'center': bool(h2 and h2.get('align') == 'center'), 'blocks': blocks_of(ws, h2)})

    attach()
    title = re.sub(r'\s+', ' ', d['title']).replace('&amp;', '&').strip()
    if MODE == 'blog':
        m = json.load(open(os.path.join(BLOG_DIR, live + '.meta.json'), encoding='utf-8'))
        hero = m['hero']
        out = {'slug': loc, 'liveSlug': live, 'file': f'blog-{loc}.html', 'astroHref': f'/{live}/',
               'title': title, 'description': d['desc'], 'date': hero['date'],
               'hero': {'image': asset(hero['bg']['src'], loc, 'hero', 1920), 'pos': hero['bg']['pos'],
                        'title': hero['heading'], 'excerpt': hero['excerpt']},
               'sections': secs_out,
               'other': {'title': m['other']['title'], 'button': {'text': m['other']['button'].title(), 'href': 'blog.html'},
                         'posts': [c['href'].rstrip('/').split('/')[-1] for c in m['other']['cards']]}}
        folder = 'blog/posts'
    elif MODE == 'areas':
        out = {'slug': loc, 'liveSlug': live, 'file': f'area-{loc}.html', 'astroHref': f'/{live}/',
               'title': title, 'description': d['desc'], 'sections': secs_out}
        folder = 'areas'
    else:
        out = {'slug': loc, 'liveSlug': live, 'file': f'services-{loc}.html', 'astroHref': f'/services/{live}/',
               'title': title, 'description': d['desc'], 'sections': secs_out}
        folder = 'services'
    os.makedirs(os.path.join(ROOT, 'data', folder), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data', folder, loc + '.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(loc, [s['type'] + ('+strip' if s.get('wordStrip') else '') for s in secs_out])

which = sys.argv[1:] or ['services', 'areas', 'blog']
for MODE in which:
    manifest.clear()
    if MODE == 'services':
        for live, loc in PAGES.items():
            convert(live, loc)
        json.dump(manifest, open(os.path.join(SVC, 'manifest.json'), 'w'), indent=0)
    elif MODE == 'blog':
        for f in sorted(os.listdir(BLOG_DIR)):
            if f.endswith('.meta.json'):
                convert(f[:-10], f[:-10])
        json.dump(manifest, open(os.path.join(SCR, 'blog', 'manifest.json'), 'w'), indent=0)
    else:
        for a in AREAS:
            convert(a, a)
        json.dump(manifest, open(os.path.join(AREAS_DIR, 'manifest.json'), 'w'), indent=0)
    print(MODE, 'images', len(manifest))
