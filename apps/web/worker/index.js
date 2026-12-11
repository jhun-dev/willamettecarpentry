/**
 * Static Willamette site. When a page has GrapesJS HTML saved in Payload,
 * swap that HTML into <main id="content"> so a refresh shows the edit.
 */
const PAYLOAD_ORIGIN = 'https://willamette-cms.vercel.app'

function pagePath(pathname) {
  if (pathname === '/' || pathname === '' || pathname === '/index.html') return '/'
  const trimmed = pathname.replace(/\/index\.html$/, '')
  return trimmed.endsWith('/') ? trimmed : `${trimmed}/`
}

function wantsHtml(request, url) {
  if (request.method !== 'GET') return false
  const last = url.pathname.split('/').pop() || ''
  if (last.includes('.') && !last.endsWith('.html')) return false
  return true
}

function fragment(html) {
  return String(html || '')
    .trim()
    .replace(/^<!doctype[^>]*>/i, '')
    .replace(/^<html[^>]*>/i, '')
    .replace(/<\/html>\s*$/i, '')
    .replace(/^<head\b[^>]*>[\s\S]*?<\/head>/i, '')
    .replace(/^<body\b[^>]*>/i, '')
    .replace(/<\/body>\s*$/i, '')
    .trim()
}

async function savedDesign(pathname, env) {
  const origin = (env.PAYLOAD_URL || PAYLOAD_ORIGIN).replace(/\/$/, '')
  const path = pagePath(pathname)
  const api = new URL('/api/pages', origin)
  api.searchParams.set('where[path][equals]', path)
  api.searchParams.set('limit', '1')
  api.searchParams.set('depth', '0')
  api.searchParams.set('select[editorHtml]', 'true')
  api.searchParams.set('select[editorCss]', 'true')
  const ctrl = new AbortController()
  const timer = setTimeout(() => ctrl.abort(), 2000)
  try {
    const res = await fetch(api, { headers: { Accept: 'application/json' }, signal: ctrl.signal })
    if (!res.ok) return null
    const json = await res.json()
    const doc = json.docs?.[0]
    const html = fragment(doc?.editorHtml)
    if (!html) return null
    const css = typeof doc.editorCss === 'string' ? doc.editorCss : ''
    return { html, css }
  } catch {
    return null
  } finally {
    clearTimeout(timer)
  }
}

function applyDesign(html, design) {
  const main = /<main\b[^>]*\bid=["']content["'][^>]*>[\s\S]*?<\/main>/i
  if (!main.test(html)) return null
  const css = design.css
    ? `<style data-wc-editor>${design.css.replace(/<\/style/gi, '<\\/style')}</style>`
    : ''
  return html.replace(main, `${css}${design.html}`)
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url)
    if (!wantsHtml(request, url)) return env.ASSETS.fetch(request)
    const [asset, design] = await Promise.all([env.ASSETS.fetch(request), savedDesign(url.pathname, env)])
    if (!design || asset.status !== 200) return asset
    const type = asset.headers.get('content-type') || ''
    if (!type.includes('text/html')) return asset
    const html = await asset.text()
    const next = applyDesign(html, design)
    if (!next) return new Response(html, { status: 200, headers: asset.headers })
    const headers = new Headers(asset.headers)
    headers.delete('content-length')
    headers.set('cache-control', 'public, max-age=0, must-revalidate')
    return new Response(next, { status: 200, headers })
  },
}
