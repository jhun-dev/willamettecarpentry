/**
 * Seeds one Payload page per root HTML file.
 * Run from apps/cms after .env is filled: npm run seed
 */
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import dotenv from 'dotenv'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const CMS_ROOT = path.resolve(__dirname, '..')
const REPO_ROOT = path.resolve(CMS_ROOT, '../..')

dotenv.config({ path: path.join(CMS_ROOT, '.env'), override: true })

const { emit } = await import('../../web/scripts/emit.mjs')
const { getPayload } = await import('payload')
const { default: config } = await import('../src/payload.config')

async function upsert(payload: Awaited<ReturnType<typeof getPayload>>, slug: string, data: Record<string, unknown>) {
  const existing = await payload.find({
    collection: 'pages',
    where: { slug: { equals: slug } },
    limit: 1,
    depth: 0,
    overrideAccess: true,
  })
  const ctx = { skipRevalidate: true }
  if (existing.docs[0]) {
    await payload.update({
      collection: 'pages',
      id: existing.docs[0].id,
      data: { ...data, _status: 'published' },
      overrideAccess: true,
      context: ctx,
    })
    console.log(`update ${slug}`)
  } else {
    await payload.create({
      collection: 'pages',
      data: { ...data, _status: 'published' },
      overrideAccess: true,
      context: ctx,
    })
    console.log(`create ${slug}`)
  }
}

async function ensureAdmin(payload: Awaited<ReturnType<typeof getPayload>>) {
  const email = process.env.SEED_ADMIN_EMAIL || 'admin@willamettecarpentry.com'
  const password = process.env.SEED_ADMIN_PASSWORD || 'change-me-now'
  const found = await payload.find({
    collection: 'users',
    where: { email: { equals: email } },
    limit: 1,
    overrideAccess: true,
  })
  if (found.docs[0]) {
    console.log(`admin exists: ${email}`)
    return
  }
  await payload.create({
    collection: 'users',
    data: { email, password },
    overrideAccess: true,
  })
  console.log(`created admin: ${email}`)
}

async function main() {
  if (!process.env.POSTGRES_URL && !process.env.DATABASE_URL) {
    throw new Error('POSTGRES_URL (or DATABASE_URL) is required in apps/cms/.env')
  }
  if (!process.env.PAYLOAD_SECRET) throw new Error('PAYLOAD_SECRET is required in apps/cms/.env')
  process.env.POSTGRES_URL ||= process.env.DATABASE_URL || ''

  const pages = emit()
  const payload = await getPayload({ config })
  await ensureAdmin(payload)
  for (const page of pages) {
    await upsert(payload, page.slug, {
      title: page.title,
      slug: page.slug,
      path: page.path,
      sourceHtml: page.main,
      styles: page.styles,
      editorHtml: '',
      editorCss: '',
      editorProject: {},
    })
  }
  console.log(`seeded ${pages.length} pages`)
  process.exit(0)
}

main().catch((err) => {
  console.error(err)
  process.exit(1)
})
