# Blog index: tools/blog/index.json (captured with tools/capture-blog-index.js from live /blog/)
#   -> data/blog/index.json + tools/blog/index-manifest.json (card thumbnails, featured logo)
# Posts themselves: python3 svc_convert.py blog (tools/blog/posts/*) -> data/blog/posts/<slug>.json
# Usage: python3 blog_convert.py && python3 svc_download.py ../blog/index-manifest.json
import html, json, os, re

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(TOOLS)
d = json.load(open(os.path.join(TOOLS, 'blog', 'index.json'), encoding='utf-8'))
manifest = []

def orig(u):
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', u)

def ext(u):
    e = os.path.splitext(u.split('?')[0])[1].lower()
    return e if e in ('.jpg', '.jpeg', '.png', '.webp') else '.jpg'

def get(u, rel, maxdim):
    manifest.append([orig(u), u, rel, maxdim])
    return rel

posts = []
for c in d['cards']:
    slug = c['href'].rstrip('/').split('/')[-1]
    date, comments = (c['info'] + ['', ''])[:2]
    posts.append({
        'slug': slug,
        'href': c['href'],                       # live URL; build.py points it at blog-<slug>.html when that post is built
        'title': html.unescape(c['title']),
        'excerpt': html.unescape(c['excerpt'] or ''),
        'date': date,
        'comments': comments,
        'categories': c['cats'],
        'image': get(c['img'], f'Web assets/Images/Blog/cards/{slug}{ext(c["img"])}', 1200),
    })

intro = re.sub(r'\s+', ' ', re.sub(r'<(?!/?(p|a|strong|em|br)\b)[^>]+>', '', d['intro'])).strip()
data = {
    '_comment': 'Live /blog/ (page 921). The index lists the newest 100 of the 294 posts (live loop grid limit). '
                'Only the posts in data/blog/posts/ are built locally; the other cards link to live.',
    'file': 'blog.html',
    'astroHref': '/blog/',
    'title': 'Blog | Willamette Carpentry',
    'description': 'Explore expert insights, tips, and trends in woodworking and carpentry on the Willamette Carpentry blog. '
                   'Stay informed with our latest articles and projects.',
    'hero': {'title': 'Blogs', 'image': get('https://willamettecarpentry.com/wp-content/uploads/2024/11/Add-to-crown-services5.jpg',
                                            'Web assets/Images/Blog/blog-hero.jpg', 1920)},
    'intro': {'title': 'Explore Our Blogs', 'html': intro, 'searchPlaceholder': 'Search Blogs...'},
    'posts': posts,
    'featured': {
        'title': 'As Featured In',
        'text': 'Willamette Company’s exceptional finished carpentry has been proudly featured in renowned publications, '
                'showcasing our dedication to craftsmanship and design excellence.',
        'logos': [
            {'image': 'Web assets/Images/Featured/luxe.png', 'alt': 'Luxe Interiors + Design', 'mod': 'luxe',
             'href': 'https://luxesource.com/article/oregon-coast-home-one-surroundings'},
            {'image': get(d['featured']['imgs'][1]['src'], 'Web assets/Images/Featured/st-jude-full-color.webp', 600),
             'alt': 'St. Jude Dream Home', 'mod': 'stjude-color', 'href': 'https://marnellahomes.com/stjude/'},
            {'image': 'Web assets/Images/Featured/portrait.png', 'alt': 'Portrait magazine', 'mod': 'portrait',
             'href': 'https://www.portraitmagazine.com/56-northwest-hilltop'},
        ],
    },
}
os.makedirs(os.path.join(ROOT, 'data', 'blog'), exist_ok=True)
json.dump(data, open(os.path.join(ROOT, 'data', 'blog', 'index.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
json.dump(manifest, open(os.path.join(TOOLS, 'blog', 'index-manifest.json'), 'w'), indent=0)
print(len(posts), 'posts;', len(manifest), 'images')
