/**
 * Pages that print an RPG hub's data records, one page per manifest category.
 *
 * Many hubs keep part of their transcribed text only as JSON: Knave's 100
 * spells, Cairn's bestiary, Dungeon World's monster settings, the Ironsworn and
 * Starforged oracles. Search results and data cards for those records had
 * nowhere to link but the hub, and a reader had nothing to read but raw JSON.
 *
 * Each category without a `linkPath` gets `{hub}/data/{category}/`, built from
 * the data file as it stands, unless its records are already printed on the
 * rules pages: a category whose every record has a heading on a rules page for
 * it (Fate Core's skills), a table whose name heads a rules page for it, and a
 * table that names its source `page` (the Pathfinder generators, transcribed
 * from their rules pages) get no copy.
 * Runs after the hub's rules pages are built, since it reads their headings. Nothing here is written by hand: every word comes from the record.
 * Every record has its own heading, so it has an anchor to link to.
 * js/pdf.mjs prints each page as `pdf/data/{category}.pdf` and appends them,
 * in manifest order, to the hub's complete PDF.
 */
import { readFileSync, existsSync, readdirSync } from 'fs'
import { resolve, relative } from 'path'
import { resolveArrayKey } from './rpg-data.mjs'
import { rpgSections, pageSections, headingFinder } from './rpg-sections.mjs'

// Fields that identify or place a record rather than describe it
const HIDDEN = new Set(['name', 'index', 'id', 'page', 'anchor', 'url', 'slug', 'source', 'game', 'licence', 'license', 'attribution'])
// Fields printed as paragraphs under the record's heading, in this order
const PROSE = ['description', 'desc', 'text', 'effect', 'usage_note']

const label = key => {
  if (key.length <= 3) return key.toUpperCase()  // hp, str, dex, wil
  const words = key.replace(/_/g, ' ').replace(/([a-z])([A-Z])/g, '$1 $2').toLowerCase()
  return words.charAt(0).toUpperCase() + words.slice(1)
}

const cell = text => String(text ?? '').replace(/\|/g, '\\|').replace(/\n+/g, ' ')

// One value as inline text: lists joined, objects by their name or their parts
function inline(value) {
  if (value == null || value === '') return ''
  if (Array.isArray(value)) return value.map(inline).filter(Boolean).join('; ')
  if (typeof value === 'object') {
    if (value.name && Object.keys(value).length <= 3) return String(value.name)
    if ('quantity' in value && 'unit' in value) return `${value.quantity} ${value.unit}`
    return Object.entries(value)
      .filter(([k, v]) => !HIDDEN.has(k) && v != null && v !== '')
      .map(([k, v]) => `${label(k)}: ${inline(v)}`)
      .join(', ')
  }
  if (typeof value === 'boolean') return value ? 'yes' : 'no'
  return String(value)
}

function nestedItem(item, skip = []) {
  if (!item || typeof item !== 'object') return inline(item)
  const lead = item.text || item.name || ''
  const rest = Object.entries(item)
    .filter(([k, v]) => k !== 'text' && k !== 'entries' && !skip.includes(k) && !(k === 'name' && lead === item.name) && !HIDDEN.has(k) && inline(v) !== '')
    .map(([k, v]) => `${label(k)}: ${inline(v)}`)
    .join(', ')
  return lead ? (rest ? `${lead} (${rest})` : String(lead)) : rest
}

function recordMarkdown(record) {
  const out = [`### ${String(record.name || record.index).trim()}`, '']
  for (const key of PROSE) {
    const v = record[key]
    if (!v) continue
    for (const para of Array.isArray(v) ? v : [v]) out.push(inline(para), '')
  }
  const facts = Object.entries(record)
    .filter(([k, v]) => !HIDDEN.has(k) && !PROSE.includes(k) && inline(v) !== '')
    .flatMap(([k, v]) => {
      // A list of objects (an asset's abilities) reads as a nested list, its text first
      if (Array.isArray(v) && v.some(x => x && typeof x === 'object')) {
        return [`- **${label(k)}:**`, ...v.flatMap(x => [
          `    - ${nestedItem(x)}`,
          // A nested roll table (a Cairn background's tables) lists its entries beneath
          ...(Array.isArray(x?.entries) ? x.entries.map((e, i) => `        - ${rollLabel(typeof e === 'object' && e?.roll != null ? { min: e.roll, max: e.roll } : e, i)}: ${nestedItem(e, ['roll', 'min', 'max'])}`) : []),
        ])]
      }
      return [`- **${label(k)}:** ${inline(v)}`]
    })
  if (facts.length) out.push(...facts, '')
  return out.join('\n')
}

// Records without names (a ladder of ratings) read best as one table
function recordTable(records) {
  const keys = [...new Set(records.flatMap(r => Object.keys(r)))].filter(k => !HIDDEN.has(k))
  return [
    `| ${keys.map(label).join(' | ')} |`,
    `| ${keys.map(() => '---').join(' | ')} |`,
    ...records.map(r => `| ${keys.map(k => cell(inline(r[k]))).join(' | ')} |`),
    '',
  ].join('\n')
}

function rollLabel(entry, i) {
  if (entry && typeof entry === 'object' && entry.min != null) {
    return entry.min === entry.max ? String(entry.min) : `${entry.min}–${entry.max}`
  }
  return String(i + 1)
}

function tableMarkdown(table) {
  const out = [`### ${String(table.name || table.id).trim()}`, '']
  if (table.usage_note) out.push(String(table.usage_note), '')
  const entries = table.entries || []
  const objects = entries.filter(e => e && typeof e === 'object')
  // Columns: the roll, then every field the entries carry other than the range
  const fields = [...new Set(objects.flatMap(e => Object.keys(e)))].filter(k => !['min', 'max'].includes(k))
  const ranged = objects.some(e => e.min != null)
  const numbered = ranged || Boolean(table.roll)
  const columns = fields.length ? fields : ['result']
  const head = [...(numbered ? ['Roll'] : []), ...columns.map(k => (/^col\d+$/.test(k) ? '' : label(k)))]
  out.push(`| ${head.join(' | ')} |`, `| ${head.map(() => '---').join(' | ')} |`)
  entries.forEach((e, i) => {
    const values = typeof e === 'object' && e !== null ? columns.map(k => cell(inline(e[k]))) : [cell(e)]
    out.push(`| ${[...(numbered ? [rollLabel(e, i)] : []), ...values].join(' | ')} |`)
  })
  out.push('')
  if (table.notes) out.push(inline(table.notes), '')
  return out.join('\n')
}

/**
 * @returns {Array<{slug: string, title: string, markdown: string, sourcePath: string}>}
 *   one per category with records and no linkPath; `sourcePath` is the data
 *   file relative to the repository root
 */
export function rpgDataPages(root, slug) {
  const manifestPath = resolve(root, 'games', slug, 'rpg-manifest.json')
  if (!existsSync(manifestPath)) return []
  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'))
  const findOnRules = headingFinder(rpgSections(resolve(root, 'games'), resolve(root, 'dist'), slug))
  const pages = []
  for (const cat of manifest.categories) {
    if (cat.linkPath) continue
    const file = resolve(root, manifest.dataPath, cat.file)
    if (!existsSync(file)) continue
    const raw = JSON.parse(readFileSync(file, 'utf8'))
    const title = `${cat.label}`
    let body = ''
    if (cat.dataType === 'oracle' || cat.dataType === 'table') {
      const tables = (raw.tables || []).filter(t => (t.entries || []).length && !tableSourcePage(root, slug, t) && !findOnRules(t.name || t.id, cat.id))
      body = tables.map(tableMarkdown).join('\n')
    } else {
      const records = resolveArrayKey(raw, cat.arrayKey)
      const named = records.filter(r => r.name || r.index)
      if (named.length && named.every(r => findOnRules(r.name || r.index, cat.id))) continue
      if (records.some(r => r.name || r.index)) body = records.filter(r => r.name || r.index).map(recordMarkdown).join('\n')
      else if (records.length) body = recordTable(records)
    }
    if (!body.trim()) continue
    const sourcePath = relative(root, file)
    const credit = raw.attribution ? `\n\n${inline(raw.attribution)}` : ''
    pages.push({
      slug: cat.id,
      title,
      sourcePath,
      markdown: `## ${title}\n\nEvery entry in this hub's ${title.toLowerCase()} data, printed from [${sourcePath.split('/').pop()}](../../../../${sourcePath}).${credit}\n\n${body}`,
    })
  }
  return pages
}

/**
 * The rules page a table was transcribed from, when its data names one
 * (`page`) and the hub has that page: `{section}/{page}`. Its rows are printed
 * there, so the table links there and is not printed again.
 */
export function tableSourcePage(root, slug, table) {
  if (!table?.page) return null
  const contentDir = resolve(root, 'games', slug, 'content')
  if (!existsSync(contentDir)) return null
  for (const section of readdirSync(contentDir)) {
    if (existsSync(resolve(root, 'dist', slug, section, String(table.page), 'index.html'))) return `${section}/${table.page}`
  }
  return null
}

/** The headings of the hub's data pages, as rpgSections gives the rules pages' */
export function dataPageSections(root, slug) {
  return rpgDataPages(root, slug).flatMap(page =>
    pageSections(`data/${page.slug}`, page.title, resolve(root, 'dist', slug, 'data', page.slug, 'index.html')))
}

