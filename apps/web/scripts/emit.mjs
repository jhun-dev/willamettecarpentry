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
  const attr = html.replace(/\b(href|src)=("|\')([^"\']+)\2/gi, (m, name, q, url) => {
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

function pages() {
  const files = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html'))
  const paths = fileToPath(files)
  return files
    .map((file) => {
      const route = routeFor(file)
      if (!route) return null
      const raw = fs.readFileSync(path.join(ROOT, file), 'utf8')
      const html = rewriteHtml(raw, paths)
      const title = (html.match(/<title>([^<]*)<\/title>/i)?.[1] || route.slug).replace(/\s+/g, ' ').trim()
      const description = html.match(/<meta[^>]+name=["']description["'][^>]*>/i)?.[0]
      const desc = description?.match(/content=["']([^"']*)["']/i)?.[1] || ''
      const styles = [...html.matchAll(/<link[^>]+rel=["']stylesheet["'][^>]*>/gi)]
        .map((tag) => tag[0].match(/href=["']([^"']+)["']/i)?.[1])
        .filter((href) => href && (href.startsWith('/') || href.startsWith('http')))
      const main = html.match(/<main\b[^>]*\bid=["']content["'][^>]*>[\s\S]*?<\/main>/i)?.[0] || ''
      return { file, ...route, title, description: desc, html, styles, main }
    })
    .filter(Boolean)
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
