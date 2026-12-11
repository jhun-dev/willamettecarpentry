import type { CollectionConfig } from 'payload'

/** One document per static HTML page. GrapesJS saves over the original <main>. */
export const Pages: CollectionConfig = {
  slug: 'pages',
  admin: {
    useAsTitle: 'title',
    defaultColumns: ['title', 'slug', 'path', 'updatedAt'],
  },
  versions: {
    drafts: true,
  },
  access: {
    read: () => true,
  },
  fields: [
    { name: 'title', type: 'text', required: true },
    {
      name: 'slug',
      type: 'text',
      required: true,
      unique: true,
      index: true,
    },
    {
      name: 'path',
      type: 'text',
      required: true,
      admin: { description: 'Public URL path, e.g. /about/' },
    },
    {
      name: 'visualEditor',
      type: 'ui',
      admin: {
        components: {
          Field: '@/components/OpenEditor#OpenEditor',
        },
      },
    },
    {
      name: 'sourceHtml',
      type: 'textarea',
      maxLength: 1000000,
      admin: { hidden: true, description: 'Original page <main>, used until a design is saved.' },
    },
    {
      name: 'styles',
      type: 'json',
      admin: { hidden: true, description: 'Stylesheet URLs loaded in the visual editor.' },
    },
    {
      name: 'editorHtml',
      type: 'textarea',
      maxLength: 1000000,
      admin: { hidden: true, description: 'HTML saved by the GrapesJS editor.' },
    },
    {
      name: 'editorCss',
      type: 'textarea',
      maxLength: 1000000,
      admin: { hidden: true, description: 'CSS saved by the GrapesJS editor.' },
    },
    {
      name: 'editorProject',
      type: 'json',
      admin: { hidden: true, description: 'GrapesJS project data so the editor reopens the same canvas.' },
    },
  ],
}
