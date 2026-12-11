/**
 * Copy the static HTML site into dist/ with the live URL paths.
 * Asset links become root-absolute so nested routes still load CSS, JS, and images.
 */
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { fileToPath, routeFor } from '../../../scripts/routes.mjs'

const WEB = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const ROOT = path.resolve(WEB, '../..')
const DIST = path.join(WEB, 'dist')

function rewriteUrl(url, paths) {
  if (/^(https?:|mailto:|tel:|#|data:)/i.test(url)) return url
  const hashAt = url.indexOf('#')
  const hash = hashAt >= 0 ? url.slice(hashAt) : ''
  const before = hashAt >= 0 ? url.slice(0, hashAt) : url
  const qAt = before.indexOf('?')
  const query = qAt >= 0 ? before.slice(qAt) : ''
  const clean = (qAt >= 0 ? before.slice(0, qAt) : before).replace(/^\.\//, '')
  if (paths[clean]) return `${paths[clean]}${query}${hash}`
  if (/^(css\/|js\/|Web%20assets\/|Web assets\/)/i.test(clean)) {
    return `/${clean.replace(/ /g, '%20')}${query}${hash}`
  }
  return url
}

export function rewriteHtml(html, paths) {
  const attr = html.replace(/\b(href|src|poster)=("|\')([^"\']+)\2/gi, (m, name, q, url) => {
    const next = rewriteUrl(url, paths)
    return next === url ? m : `${name}=${q}${next}${q}`
  })
  return attr.replace(/\bsrcset=("|\')([^"\']+)\1/gi, (m, q, value) => {
    const next = value
      .split(',')
      .map((part) => {
        const bits = part.trim().split(/\s+/)
        if (!bits[0]) return part
        bits[0] = rewriteUrl(bits[0], paths)
        return bits.join(' ')
      })
      .join(', ')
    return `srcset=${q}${next}${q}`
  })
}

const SPECULATION = `<script type="speculationrules">${JSON.stringify({
  prefetch: [{ where: { href_matches: '/*' }, eagerness: 'moderate' }],
  prerender: [{ where: { href_matches: '/*' }, eagerness: 'moderate' }],
})}</script>`

function optimizeHtml(html) {
  let next = html.replace(/<!-- ===== Component: Preloader[\s\S]*?<!-- ===== \/Component: Preloader ===== -->\s*/g, '')
  next = next.replace(/<script[^>]+src=["'][^"']*preloader\.js["'][^>]*>\s*<\/script>\s*/gi, '')
  next = next.replace(/<link[^>]+(?:fonts\.googleapis\.com|fonts\.gstatic\.com)[^>]*>\s*/gi, '')
  next = next.replace(/<link[^>]+rel=["']stylesheet["'][^>]*href=["']\/css\/[^"']+["'][^>]*>\s*/gi, '')
  next = next.replace(/<video class="hero__video"([^>]*)>/i, (tag, attrs) => {
    const cleaned = attrs.replace(/\sautoplay/gi, '').replace(/\spreload=["'][^"']*["']/i, '')
    return `<video class="hero__video"${cleaned} preload="none">`
  })
  const poster = next.match(/<video[^>]*poster=["']([^"']+)["']/i)?.[1]
  const preload = poster ? `<link rel="preload" as="image" href="${poster}" fetchpriority="high">` : ''
  const headExtra = `<link rel="stylesheet" href="/css/site.css">${preload}${SPECULATION}<link rel="preload" href="/js/instant.js" as="script">`
  next = next.replace('</head>', `${headExtra}</head>`)
  if (!next.includes('/js/instant.js')) {
    next = next.replace('</body>', '<script src="/js/instant.js" defer></script></body>')
  }
  return next
}

function pages() {
  const files = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html'))
  const paths = fileToPath(files)
  return files
    .map((file) => {
      const route = routeFor(file)
      if (!route) return null
      const raw = fs.readFileSync(path.join(ROOT, file), 'utf8')
      const rewritten = rewriteHtml(raw, paths)
      const html = optimizeHtml(rewritten)
      const title = (html.match(/<title>([^<]*)<\/title>/i)?.[1] || route.slug).replace(/\s+/g, ' ').trim()
      const description = html.match(/<meta[^>]+name=["']description["'][^>]*>/i)?.[0]
      const desc = description?.match(/content=["']([^"']*)["']/i)?.[1] || ''
      const main = rewritten.match(/<main\b[^>]*\bid=["']content["'][^>]*>[\s\S]*?<\/main>/i)?.[0] || ''
      const styles = ['/css/site.css']
      return { file, ...route, title, description: desc, html, styles, main }
    })
    .filter(Boolean)
}

function buildSiteCss() {
  const files = []
  const walk = (dir) => {
    for (const name of fs.readdirSync(dir)) {
      const full = path.join(dir, name)
      if (fs.statSync(full).isDirectory()) walk(full)
      else if (name.endsWith('.css')) files.push(full)
    }
  }
  walk(path.join(ROOT, 'css'))
  files.sort((a, b) => {
    if (a.endsWith(`${path.sep}global.css`)) return -1
    if (b.endsWith(`${path.sep}global.css`)) return 1
    return a.localeCompare(b)
  })
  let css = fs.readFileSync(path.join(WEB, 'fonts.latin.css'), 'utf8') + '\n'
  for (const file of files) {
    let text = fs.readFileSync(file, 'utf8')
    if (file.includes(`${path.sep}components${path.sep}`)) {
      text = text.replace(/url\((['"]?)\.\.\/\.\.\//g, 'url($1../')
    }
    css += `${text}\n`
  }
  fs.mkdirSync(path.join(DIST, 'css'), { recursive: true })
  fs.writeFileSync(path.join(DIST, 'css', 'site.css'), css)
}

function copyDir(from, to) {
  fs.cpSync(from, to, { recursive: true })
}

export function emit() {
  fs.rmSync(DIST, { recursive: true, force: true })
  fs.mkdirSync(DIST, { recursive: true })
  copyDir(path.join(ROOT, 'css'), path.join(DIST, 'css'))
  copyDir(path.join(ROOT, 'js'), path.join(DIST, 'js'))
  copyDir(path.join(ROOT, 'Web assets'), path.join(DIST, 'Web assets'))
  buildSiteCss()
  fs.writeFileSync(path.join(DIST, '_headers'), [
    '/css/*',
    '  Cache-Control: public, max-age=31536000, immutable',
    '/js/*',
    '  Cache-Control: public, max-age=31536000, immutable',
    '/Web assets/*',
    '  Cache-Control: public, max-age=31536000, immutable',
    '/Web%20assets/*',
    '  Cache-Control: public, max-age=31536000, immutable',
    '/',
    '  Cache-Control: public, max-age=0, must-revalidate',
    '',
  ].join('\n'))
  fs.writeFileSync(path.join(DIST, '.assetsignore'), '_worker.js\n')
  for (const svg of fs.readdirSync(ROOT).filter((f) => f.endsWith('.svg'))) {
    fs.copyFileSync(path.join(ROOT, svg), path.join(DIST, svg))
  }
  const built = pages()
  for (const page of built) {
    const dir = page.path === '/' ? DIST : path.join(DIST, page.path.replace(/^\/|\/$/g, ''))
    fs.mkdirSync(dir, { recursive: true })
    fs.writeFileSync(path.join(dir, 'index.html'), page.html)
  }
  console.log(`emitted ${built.length} pages`)
  return built
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  emit()
}
