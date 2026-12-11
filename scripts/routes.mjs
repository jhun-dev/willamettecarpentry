/**
 * Root HTML file → public path. Matches the live Willamette URLs.
 */
export function routeFor(file) {
  if (file === 'index.html') return { slug: 'home', path: '/' }
  if (file === 'about.html') return { slug: 'about', path: '/about/' }
  if (file === 'portfolio.html') return { slug: 'portfolio', path: '/portfolio-services/' }
  if (file === 'testimonials.html') return { slug: 'testimonials', path: '/testimonials/' }
  if (file === 'careers.html') return { slug: 'careers', path: '/career/' }
  if (file === 'contact.html') return { slug: 'contact', path: '/contact-us/' }
  if (file === 'blog.html') return { slug: 'blog', path: '/blog/' }
  if (file === 'services-staircase.html') return { slug: 'services-staircase', path: '/services/staircase-components/' }
  if (file.startsWith('services-') && file.endsWith('.html')) {
    const name = file.slice('services-'.length, -'.html'.length)
    return { slug: `services-${name}`, path: `/services/${name}/` }
  }
  if (file.startsWith('area-') && file.endsWith('.html')) {
    const name = file.slice('area-'.length, -'.html'.length)
    return { slug: `area-${name}`, path: `/${name}/` }
  }
  if (file.startsWith('project-') && file.endsWith('.html')) {
    const name = file.slice('project-'.length, -'.html'.length)
    return { slug: `project-${name}`, path: `/portfolio-page/${name}-project/` }
  }
  if (file.startsWith('blog-') && file.endsWith('.html')) {
    const name = file.slice('blog-'.length, -'.html'.length)
    return { slug: `blog-${name}`, path: `/${name}/` }
  }
  return null
}

export function fileToPath(files) {
  const map = {}
  for (const file of files) {
    const route = routeFor(file)
    if (route) map[file] = route.path
  }
  return map
}
