# Willamette Carpentry

The public site is the static HTML in this repo, deployed to Cloudflare. Payload on Vercel is the CMS, with a GrapesJS editor per page. A save shows up on the live page after a refresh.

- Site: https://sbd5263a2729e8e43.pages.dev
- The previous workers.dev address redirects here.
- CMS: https://willamette-cms.vercel.app/admin

`apps/web` copies the HTML onto the live URL paths (`about.html` → `/about/`, and so on). `apps/cms` stores each page. Until a page is saved from the visual editor, the site keeps the original HTML.

# Willamette Carpentry: static HTML, ready for Astro

Static conversion of willamettecarpentry.com (the Elementor site). The markup, CSS, JS and data are already split along the lines an Astro project uses, so converting is mostly moving files.

## Pages → `src/pages/`

| HTML file | Astro route | Live URL |
|---|---|---|
| `index.html` | `src/pages/index.astro` | `/` |
| `about.html` | `src/pages/about.astro` | `/about/` |
| `portfolio.html` | `src/pages/portfolio-services.astro` | `/portfolio-services/` |
| `testimonials.html` | `src/pages/testimonials.astro` | `/testimonials/` |
| `careers.html` | `src/pages/career.astro` | `/career/` |
| `contact.html` | `src/pages/contact-us.astro` | `/contact-us/` |
| `services-staircase.html` | `src/pages/services/staircase-components.astro` | `/services/staircase-components/` |
| `services-<slug>.html` (13 files) | `src/pages/services/[slug].astro` | `/services/<slug>/` |
| `area-<slug>.html` (14 files) | `src/pages/[area].astro` | `/<slug>/` |
| `project-<name>.html` (15 files) | `src/pages/portfolio-page/[slug].astro` | `/portfolio-page/<name>-project/` |
| `blog.html` | `src/pages/blog.astro` | `/blog/` |
| `blog-<slug>.html` (3 sample posts) | `src/pages/[post].astro` | `/<slug>/` |

Portfolio projects come from `data/projects/<name>.json` (hero, gallery with "Load More" after 9 tiles via `js/gallery-toggle.js`, 2 related projects). The blog index comes from `data/blog/index.json` (the newest 100 of 294 posts, as on live). Posts come from `data/blog/posts/<slug>.json`, which use the same section types as the service pages, plus `hero` and `other` ("Other Blog" carousel, `js/post-carousel.js`). Only 3 sample posts are built; the other index cards link to live. To add more, capture them with `tools/capture-blog-post.js` and `tools/capture-svcjson.js` (root `[data-elementor-type=wp-post]`), then run `svc_convert.py blog`.

The 13 generated service pages are crown, barn-doors, door-install, benches-built-ins, closet-shelving, custom-woodwork, wall-paneling, pivot-doors, mantels-fireplace, secret-doors (live URL `/services/secrete-doors/`), beams-ceilings, custom-sauna and window-baseboard-trim.

The 14 service-area pages (footer → Service Areas) are felida-wa, salmon-creek-wa, ridgefield-wa, la-center-wa, battleground-wa, camas-wa, washougal-wa, tigard-or, beaverton-or, lake-oswego-or, west-linn-or, happy-valley-or, hillsboro-or and clackamas-or. They live at the site root on live (`/felida-wa/`), so in Astro they become a root-level dynamic route.

Every page has the same shell: `<head>` → `SiteHeader` (Header A, which sits over the hero, plus Header B, the fixed header) → `MobileMenu` → `<main>` → `SiteFooter`. That shell becomes `src/layouts/BaseLayout.astro`, with props `title`, `description` and `active` (the key of the current nav item).

## Components → `src/components/`

Each component in the HTML sits between marker comments:

```html
<!-- ===== Component: PageHero (src/components/PageHero.astro) ===== -->
…markup…
<!-- ===== /Component: PageHero ===== -->
```

To convert one, copy the markup between its markers into `src/components/<Name>.astro` and move `css/components/<Name>.css` into that component's `<style>`. The top of each CSS file names its component.

| Component | Used on | Props / data |
|---|---|---|
| SiteHeader, MobileMenu, SiteFooter | all (layout) | `data/navigation.json`, `data/services.json`, `data/footer.json` |
| Preloader, SocialFloat, HomeHero, HomeWelcome, PortfolioCarousel, FeaturedIn, Stats, WhoWeAre, ContactSection, ContactForm | home | inline content |
| MediaSplit | home | image, title, text, `--end` modifier |
| Features | home, careers, area pages | list of `{icon, title, text}`; `--cols`; `--compact` (70px icons) |
| TestimonialsSection + TestimonialSlider | home, about | `testimonials.json` → `featured` (home) / `about` (`quotes--simple`) |
| PageHero | every inner page | `image`, `title`, `text?`, modifiers `--narrow`, `--about`, `--portfolio`; `--hero-pos` for the image position |
| WordStrip | about, area pages | `word`, `count`, `--strip-top`; on generated pages the host section gets `.has-word-strip` |
| AboutMission, CounterStrip, LeadershipBanner, OwnerSignature, ProcessSection | about | inline content |
| MediaText | about, careers, staircase, service + area pages | `title`, body slot, images, `mediaFirst`, `inset`; `--media-top` (image above text below 1024px), `--narrow` (1300px row), `--join-next` / `--joined` |
| Accordion | about, staircase | `name`, `items[{title, html}]`, `openFirst`; uses native `<details name>` |
| TeamGrid | about | `data/team.json` |
| PortfolioGrid | portfolio | `data/portfolio.json` |
| TestimonialsIntro, CtaBand | testimonials | inline content |
| FormSplit + LightForm | careers, contact | form fields; `--soft` and `--spaced` modifiers |
| ContactIntro | contact | inline content |
| StickyCards, Gallery, ServiceCards, CtaPanel | service pages | `data/services/<slug>.json` sections; `services-content.json` → `otherServices` |
| TextCards, ImageCards, TextBlock | service + area pages | `data/services/<slug>.json`, `data/areas/<slug>.json` sections; TextBlock modifiers `--dark`, `--center`, `--faq`, `--inset` |
| PortfolioCarousel | home, area pages | home markup; area pages reorder the cards (`workCarousel.order`) |
| ProjectCard | portfolio, project pages | `title`, `href`, `image` (shared card, 576px → 350px at ≤1440px) |
| RelatedProjects | project pages | `data/projects/<name>.json` → `related` |
| BlogList + BlogCard | blog | `data/blog/index.json` → `intro`, `posts` |
| PostBody, PostCarousel | blog posts | body sections (slot); `other.posts` (cards reuse the index thumbnails) |

### Service and area pages are data-driven

Each service page has its own data file, `data/services/<slug>.json`, and each area page has `data/areas/<slug>.json` (same schema). It holds the page title and description, plus an ordered `sections` array where every entry has a `type`:

| `type` | Component | Fields |
|---|---|---|
| `hero` | PageHero | `title`, `text`, `image`, `pos`, `width` (`md` / `lg` / default), `tag` (`h1` / `h2`) |
| `mediaText` | MediaText (+ Accordion) | `title`, `tag`, `blocks`, `images` (`src`, `alt`, `pos`, `h`), `mediaFirst`, `layout` (`single` / `pair` / `collage`), `narrow`, `mobileTextFirst`, `joinNext` / `joinGap` (one live section split into rows) |
| `cards` | TextCards | `title`, `cols`, `narrow`, `items[{title, blocks}]` |
| `imageCards` | ImageCards | `title`, `items[{label, title, blocks, image}]` |
| `stickyCards` | StickyCards | `title`, `reverse`, `items[{title, blocks}]`, `after` (blocks under the cards) |
| `textBlock` | TextBlock | `title`, `dark`, `center`, `blocks`, `minHeight` |
| `features` | Features | `title`, `cols`, `items[{icon, title, html}]` (icons in `Web assets/Icons/`) |
| `workCarousel` | PortfolioCarousel | `order` (project slugs) |
| `gallery` | Gallery | `title`, `groups`, `images` |
| `otherServices` | ServiceCards | `title`; cards come from `services-content.json` |
| `cta` | CtaPanel | `title`, `html`, `button`, `image` |

Any section can also carry `wordStrip: {word, count, top}`, which renders a WordStrip behind it.

Live's Beaverton page lists Benches twice and leaves out Staircases in "Services We Offered"; the conversion uses the standard card list.

`blocks` are rich-text pieces: `{type: "html"}` (render with `set:html` inside `.prose`), `{type: "heading"}` or `{type: "accordion", items, openFirst}`. In Astro, `src/pages/services/[slug].astro` and `src/pages/[area].astro` use `getStaticPaths()` over these files and maps each section `type` to its component. The schema also maps cleanly onto a Payload blocks field.

Staircase is still hand-built (`services-staircase.html`, with its gallery in `services-content.json` → `galleries.staircase`). It uses the same components, so it can move to a data file later.

## Global CSS → `src/styles/global.css`

`css/global.css` holds the fonts, design tokens (colours, `clamp()` type scale, spacing), reset, utilities and the dark-theme variables (`:root.is-dark`). Import it once in BaseLayout. The `Web%20assets/...` font URLs become `/fonts/...` once the files move into `public/`.

## Scripts → `<script>` in a layout or component

| File | Goes to |
|---|---|
| `js/theme.js` | BaseLayout: sets `html.is-dark` while a `data-theme="dark"` section is in the middle 20% of the viewport (live ScrollTrigger points) |
| `js/menu.js` | MobileMenu / SiteHeader |
| `js/reveal.js` | BaseLayout (`data-anim` entrance animations) |
| `js/quotes.js` | TestimonialSlider (runs on every `[data-quotes]`) |
| `js/preloader.js`, `js/hero-video.js` | Preloader, HomeHero |

Every script is an IIFE with no dependencies, so it can be pasted straight into a `<script>` block.

## Assets → `public/`

Move `Web assets/` to `public/` (rename it, e.g. `public/assets/`, to drop the space) and update paths, or import the images through `astro:assets`.

## Section themes

Every section has `data-theme="light|dark"`, mirroring the live `bg-trigger` / `data-bg` setup. Sections with `.surface-light` keep a white background whatever the page theme is (live has their colours hard-coded).

## Not converted

- **Portfolio category filter:** live loads a gallery for each category over AJAX. Here, each category links to its service page, which carries that category's gallery.
- **Lightbox** on gallery tiles: each tile links to the full-size image instead.
- **Forms:** no submission handling, reCAPTCHA or "Start Your Project" popup. GTM and analytics are also left out.
- **Marquee motion** (WILLAMETTE, Leadership Team) and **counter count-up:** both are static.
- **Accordion open/close animation:** `<details>` opens instantly.
- **Not built yet:**
  - 291 of the 294 blog posts (template + 3 samples built)
  - blog search (form still submits to the live WordPress search)
  - Terms and Privacy (on live these point to the home page)
