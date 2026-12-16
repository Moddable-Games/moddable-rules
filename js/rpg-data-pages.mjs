/**
 * Pages that print an RPG hub's data records, one page per manifest category.
 *
 * Many hubs keep part of their transcribed text only as JSON: Knave's 100
 * spells, Cairn's bestiary, Dungeon World's monster settings, the Ironsworn and
 * Starforged oracles. Search results and data cards for those records had
 * nowhere to link but the hub, and a reader had nothing to read but raw JSON.
 *
 * Each category without a `linkPath` (whose records are not already written up
 * on a rules page) gets `{hub}/data/{category}/`, built from the data file as
 * it stands. Nothing here is written by hand: every word comes from the record.
 * Every record has its own heading, so it has an anchor to link to.
 */
import { readFileSync, existsSync } from 'fs'
import { resolve, relative } from 'path'
import { resolveArrayKey } from './rpg-data.mjs'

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
  const pages = []
  for (const cat of manifest.categories) {
    if (cat.linkPath) continue
    const file = resolve(root, manifest.dataPath, cat.file)
    if (!existsSync(file)) continue
    const raw = JSON.parse(readFileSync(file, 'utf8'))
    const title = `${cat.label}`
    let body = ''
    if (cat.dataType === 'oracle' || cat.dataType === 'table') {
      const tables = (raw.tables || []).filter(t => (t.entries || []).length)
      body = tables.map(tableMarkdown).join('\n')
    } else {
      const records = resolveArrayKey(raw, cat.arrayKey)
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
