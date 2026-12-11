# Portfolio project pages: tools/portfolio/<live-slug>.json (captured with tools/capture-portfolio.js)
#   -> data/projects/<name>.json + tools/portfolio/manifest.json (images for svc_download.py)
# Usage: python3 pf_convert.py && python3 svc_download.py ../portfolio/manifest.json
import glob, html, json, os, re

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(TOOLS)
SRC = os.path.join(TOOLS, 'portfolio')
OUT = os.path.join(ROOT, 'data', 'projects')
os.makedirs(OUT, exist_ok=True)

def name_of(slug):
    return re.sub(r'-project$', '', slug)

def orig(u):
    """WordPress original upload (drop the -WxH size suffix)."""
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', u)

def ext(u):
    e = os.path.splitext(u.split('?')[0])[1].lower()
    return e if e in ('.jpg', '.jpeg', '.png', '.webp') else '.jpg'

manifest = []
for f in sorted(glob.glob(os.path.join(SRC, '*.json'))):
    if f.endswith('manifest.json'):
        continue
    live = os.path.basename(f)[:-5]
    d = json.load(open(f, encoding='utf-8'))
    n = name_of(live)
    base = f'Web assets/Images/Projects/{n}'
    hero = f'{base}/hero{ext(d["hero"]["src"])}'
    manifest.append([orig(d['hero']['src']), d['hero']['src'], hero, 1920])
    gallery = []
    for i, it in enumerate(d['gallery']['items'], 1):
        rel = f'{base}/{n}-{i:02d}{ext(it["full"])}'
        manifest.append([orig(it['full']), it['full'], rel, 1600])
        gallery.append({'src': rel, 'alt': html.unescape(it['alt'])})
    title = html.unescape(d['title']).replace(' | Willamette Carpentry', '')
    text = re.sub(r'\s+', ' ', re.sub(r'<(?!/?(p|a|strong|em|br)\b)[^>]+>', '', d['related']['text'])).strip()
    data = {
        '_comment': f'Live: https://willamettecarpentry.com/portfolio-page/{live}/ (portfolio-page post, Elementor single template 2251)',
        'slug': n,
        'liveSlug': live,
        'file': f'project-{n}.html',
        'astroHref': f'/portfolio-page/{live}/',
        'title': d['title'],
        'description': html.unescape(d['desc']),
        'heading': html.unescape(d['heading']),
        'date': d['date'],
        'category': d['cat'],
        'hero': {'image': hero, 'pos': d['hero']['pos']},
        'gallery': {'visible': 9, 'images': gallery},
        'related': {
            'title': d['related']['title'],
            'html': text,
            'button': {'text': d['related']['button'].title(), 'href': 'portfolio.html'},
            'projects': [c['href'].rstrip('/').split('/')[-1] for c in d['related']['cards']],
        },
    }
    json.dump(data, open(os.path.join(OUT, n + '.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(n, len(gallery), data['related']['projects'])

json.dump(manifest, open(os.path.join(SRC, 'manifest.json'), 'w'), indent=1)
print(len(manifest), 'images in manifest')
