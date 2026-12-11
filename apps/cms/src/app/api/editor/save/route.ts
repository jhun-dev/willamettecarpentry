import config from '@payload-config'
import { headers } from 'next/headers'
import { NextResponse } from 'next/server'
import { getPayload } from 'payload'

export async function POST(req: Request) {
  const payload = await getPayload({ config })
  const { user } = await payload.auth({ headers: await headers() })
  if (!user) return NextResponse.json({ error: 'Sign in to the CMS first.' }, { status: 401 })

  const body = await req.json().catch(() => null) as {
    id?: string
    editorHtml?: string
    editorCss?: string
    editorProject?: unknown
  } | null
  if (!body?.id) return NextResponse.json({ error: 'Missing page id.' }, { status: 400 })

  const updated = await payload.update({
    collection: 'pages',
    id: body.id,
    data: {
      editorHtml: String(body.editorHtml ?? ''),
      editorCss: String(body.editorCss ?? ''),
      editorProject: body.editorProject && typeof body.editorProject === 'object' ? body.editorProject : {},
      _status: 'published',
    },
    user,
    overrideAccess: false,
  })

  const site = (process.env.NEXT_PUBLIC_SITE_URL || '').replace(/\/$/, '')
  const secret = process.env.REVALIDATE_SECRET
  if (site && secret && updated && typeof updated.path === 'string') {
    await fetch(`${site}/__design`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${secret}`,
        'content-type': 'application/json',
      },
      body: JSON.stringify({
        path: updated.path,
        html: typeof updated.editorHtml === 'string' ? updated.editorHtml : '',
        css: typeof updated.editorCss === 'string' ? updated.editorCss : '',
      }),
    }).catch(() => {})
  }

  return NextResponse.json({ ok: true })
}
