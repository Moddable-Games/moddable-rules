/**
 * Every heading on a hub's sub-pages, read from the built pages.
 *
 * The built HTML is the one place where a heading's anchor is certain: the
 * renderer slugifies the text and numbers repeats (`armor`, `armor-2`), so a
 * link composed from the markdown can name an id the page never has. Reading
 * the page means a link built from this list always lands.
 *
 * Used by build-index.mjs (links for data records whose manifest category has
 * no linkPath) and build-api.mjs (the per-hub sub-page search files).
 * Run after the pages are built.
 */
import { readFileSync, existsSync, readdirSync } from 'fs'
import { resolve } from 'path'
import matter from 'gray-matter'
import { rpgDataPages } from './rpg-data-pages.mjs'

const SKIP = new Set(['variants', 'games'])

// The same rule the page renderer uses for heading ids (js/build.mjs slugify)
export function slugify(text) {
  return String(text)
    .toLowerCase()
    .replace(/[^\w\s-]/g, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .replace(/^-|-$/g, '')
}

const ENTITIES = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', rsquo: '’', lsquo: '‘', rdquo: '”', ldquo: '“', ndash: '–', mdash: '—', hellip: '…', times: '×' }

function toText(html) {
  return html
    .replace(/<(script|style|svg)[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
    .replace(/&([a-z]+);/gi, (m, name) => ENTITIES[name.toLowerCase()] ?? m)
    .replace(/\s+/g, ' ')
    .trim()
}

/**
 * @param {object} [opts]
 * @param {boolean} [opts.dataPages] also read the generated data pages
 *   (js/rpg-data-pages.mjs), after every rules page
 * @returns {Array<{page: string, title: string, heading: string, anchor: string, level: number, content: string}>}
 *   in page order; `page` is `{section}/{page}` relative to the hub
 */
export function rpgSections(gamesDir, distDir, slug, opts = {}) {
  const contentDir = resolve(gamesDir, slug, 'content')
  if (!existsSync(contentDir)) return []
  const out = []
  const read = (page, title, htmlPath) => {
    if (!existsSync(htmlPath)) return
    const main = (readFileSync(htmlPath, 'utf8').match(/<main\b[\s\S]*?<\/main>/i) || [''])[0]
    // Split the page body at every heading that carries an id
    const found = [...main.matchAll(/<h([1-6])\s+id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/gi)]
    found.forEach((m, i) => {
      const end = i + 1 < found.length ? found[i + 1].index : main.length
      out.push({
        page,
        title,
        heading: toText(m[3]),
        anchor: m[2],
        level: Number(m[1]),
        content: toText(main.slice(m.index + m[0].length, end)),
      })
    })
  }
  const sections = readdirSync(contentDir, { withFileTypes: true })
    .filter(d => d.isDirectory() && !SKIP.has(d.name))
    .map(d => d.name)
    .sort()
  for (const section of sections) {
    const files = readdirSync(resolve(contentDir, section)).filter(f => f.endsWith('.md')).sort()
    for (const file of files) {
      const { data: meta } = matter(readFileSync(resolve(contentDir, section, file), 'utf8'))
      if (meta.published === false) continue
      const pageSlug = meta.slug || file.replace(/\.md$/, '')
      read(`${section}/${pageSlug}`, meta.title || pageSlug, resolve(distDir, slug, section, pageSlug, 'index.html'))
    }
  }
  if (opts.dataPages) {
    for (const page of rpgDataPages(resolve(gamesDir, '..'), slug)) {
      read(`data/${page.slug}`, page.title, resolve(distDir, slug, 'data', page.slug, 'index.html'))
    }
  }
  return out
}

/**
 * Finds where a record is written up, for records whose manifest category has
 * no linkPath: the heading whose id is the record's name, on a page named for
 * the record's category. A rules page wins over the generated data page, which
 * comes last in `sections` and holds every record, so a record of a category
 * with a data page always finds a heading.
 *
 * Only exact matches on the category's own pages count. A loose match (the
 * name appearing in a section's text, or a heading on any page) found passing
 * mentions, a monster named in an example of play or an item that shares a
 * spell's name, and those mislead more than the hub link does. Character
 * sheets are never a target.
 */
export function headingFinder(sections) {
  const byId = new Map()
  for (const s of sections) {
    if (s.page.endsWith('/character-sheet')) continue
    // The first use of a heading on a page has the plain id; repeats are numbered
    const key = slugify(s.heading)
    if (!key || s.anchor !== key) continue
    if (!byId.has(key)) byId.set(key, [])
    byId.get(key).push(s)
  }

  return function find(name, category = '') {
    const words = slugify(category).split(/[-_]/).filter(w => w.length > 2).map(w => w.replace(/s$/, ''))
    const namesCategory = page => words.some(w => page.split('/').pop().includes(w))
    const hit = (byId.get(slugify(name)) || []).find(h => namesCategory(h.page))
    return hit ? `${hit.page}/#${hit.anchor}` : null
  }
}
