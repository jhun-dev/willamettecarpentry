import config from '@payload-config'
import { headers } from 'next/headers'
import { notFound, redirect } from 'next/navigation'
import { getPayload } from 'payload'
import React from 'react'

import { EditorClient } from './EditorClient'

const SITE = (process.env.NEXT_PUBLIC_SITE_URL || 'https://willamette-carpentry.luken-digital.workers.dev').replace(/\/$/, '')

type Args = { params: Promise<{ id: string }> }

function absolutize(html: string) {
  return html.replace(/(\s(?:href|src)=["'])\/(?!\/)/g, `$1${SITE}/`)
}

export default async function EditorPage({ params }: Args) {
  const { id } = await params
  const payload = await getPayload({ config })
  const { user } = await payload.auth({ headers: await headers() })
  if (!user) redirect(`/admin/login?redirect=${encodeURIComponent(`/editor/${id}`)}`)

  let page: Record<string, any>
  try {
    page = await payload.findByID({
      collection: 'pages',
      id,
      depth: 0,
      overrideAccess: false,
      user,
    })
  } catch {
    notFound()
  }

  const savedHtml = typeof page.editorHtml === 'string' ? page.editorHtml.trim() : ''
  const source = typeof page.sourceHtml === 'string' ? page.sourceHtml : ''
  const html = absolutize(savedHtml || source || '<main id="content"><p>This page has no content yet.</p></main>')
  const styles = Array.isArray(page.styles) ? page.styles.filter((s: unknown) => typeof s === 'string') : []
  const canvasStyles = styles.map((href: string) => (href.startsWith('http') ? href : `${SITE}${href.startsWith('/') ? '' : '/'}${href}`))
  const path = typeof page.path === 'string' && page.path.startsWith('/') ? page.path : '/'

  return (
    <EditorClient
      id={String(page.id)}
      title={String(page.title || page.slug || 'Page')}
      html={html}
      css={typeof page.editorCss === 'string' ? page.editorCss : ''}
      project={page.editorProject && typeof page.editorProject === 'object' ? page.editorProject : null}
      canvasStyles={canvasStyles}
      liveUrl={`${SITE}${path}`}
    />
  )
}
