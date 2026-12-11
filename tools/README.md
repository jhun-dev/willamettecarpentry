# Page generator

Regenerates the static HTML pages in the project root from `data/*.json`.

```sh
cd tools/build
python3 svc_convert.py   # optional: rebuild data/services + data/areas from the live captures (arg: services | areas)
python3 build.py         # write every *.html page in the project root
```

- `build.py`: shared partials (header, footer, menu) and component helpers.
- `pages.py`: Home, About, Portfolio, Testimonials, Careers, Contact and Staircase.
- `services.py`: renders the 13 service pages from `data/services/<slug>.json` and the 14 area pages from `data/areas/<slug>.json`.
- `svc_convert.py`: turns the captured live pages (`tools/svc/` for services, `tools/areas/` for areas) into `data/services/*.json` and `data/areas/*.json`. `MOBILE_TEXT_FIRST` lists the sections where live keeps text above the image on mobile. It overwrites manual edits to those files, so run it only to re-import from the captures.
- `svc_download.py`: downloads the images listed in a manifest (`python3 svc_download.py ../svc/manifest.json` or `../areas/manifest.json`); files already present are skipped.
- `capture-svcjson.js`: puppeteer script that captured the live pages into `tools/svc/` and `tools/areas/`.
- `projects.py` / `pf_convert.py`: portfolio project pages (`tools/portfolio/` captures from `capture-portfolio.js` → `data/projects/`).
- `blog.py` / `blog_convert.py`: blog index (`tools/blog/index.json` → `data/blog/index.json`) and posts (`svc_convert.py blog`).
- `index.renamed.html`, `build-meta.json`: source markup for the home page and live page titles/descriptions.

Requires macOS `sips` (image sizes) and Python 3. Edit content in `data/`, then run `build.py`.
