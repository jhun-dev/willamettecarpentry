/**
 * Static pages are served from the edge. A GrapesJS save is stored in KV and
 * swapped into <main id="content"> without calling Payload on each view.
 */
function pagePath(pathname) {
  if (pathname === '/' || pathname === '' || pathname === '/index.html') return '/'
  const trimmed = pathname.replace(/\/index\.html$/, '')
  return trimmed.endsWith('/') ? trimmed : `${trimmed}/`
}

function wantsHtml(request, url) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return false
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

function sameText(a, b) {
  if (!a || !b || a.length !== b.length) return false
  let d = 0
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i)
  return d === 0
}

function applyDesign(html, design) {
  const main = /<main\b[^>]*\bid=["']content["'][^>]*>[\s\S]*?<\/main>/i
  if (!main.test(html)) return null
  const css = design.css
    ? `<style data-wc-editor>${design.css.replace(/<\/style/gi, '<\\/style')}</style>`
    : ''
  return html.replace(main, `${css}${design.html}`)
}

async function saveDesign(request, env) {
  if (request.method !== 'POST') return new Response('Method not allowed', { status: 405 })
  if (!env.REVALIDATE_SECRET) return new Response('Not configured', { status: 503 })
  const auth = request.headers.get('authorization') || ''
  const token = auth.startsWith('Bearer ') ? auth.slice(7) : ''
  if (!sameText(token, env.REVALIDATE_SECRET)) return new Response('Invalid secret', { status: 401 })
  const body = await request.json().catch(() => null)
  const path = typeof body?.path === 'string' ? pagePath(body.path) : ''
  if (!path) return new Response('Missing path', { status: 400 })
  const html = fragment(body.html || '')
  if (!html) {
    await env.EDITS.delete(path)
    return new Response('cleared', { status: 200 })
  }
  await env.EDITS.put(path, JSON.stringify({ html, css: String(body.css || '') }))
  return new Response('saved', { status: 200 })
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url)
    const publicSite = String(env.PUBLIC_SITE || '').replace(/\/$/, '')
    if (publicSite && url.hostname.endsWith('.workers.dev') && url.pathname !== '/__design') {
      return Response.redirect(`${publicSite}${url.pathname}${url.search}`, 301)
    }
    if (url.pathname === '/__design') return saveDesign(request, env)
    if (!wantsHtml(request, url) || !env.EDITS) return env.ASSETS.fetch(request)

    const key = pagePath(url.pathname)
    const [asset, raw] = await Promise.all([
      env.ASSETS.fetch(request),
      env.EDITS.get(key, { cacheTtl: 60 }),
    ])
    if (!raw || asset.status !== 200) return asset
    const type = asset.headers.get('content-type') || ''
    if (!type.includes('text/html')) return asset
    let design
    try { design = JSON.parse(raw) } catch { return asset }
    if (!design?.html) return asset
    const html = await asset.text()
    const next = applyDesign(html, design)
    if (!next) return new Response(html, { status: 200, headers: asset.headers })
    const headers = new Headers(asset.headers)
    headers.delete('content-length')
    headers.set('cache-control', 'public, max-age=0, must-revalidate')
    return new Response(next, { status: 200, headers })
  },
}
