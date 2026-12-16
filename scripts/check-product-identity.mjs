#!/usr/bin/env node
/**
 * Product Identity check for Open Game License hubs.
 *
 * OGL 1.0a Section 7 forbids using a publisher's Product Identity. Paizo, for
 * example, declares "proper names (characters, deities, etc.), dialogue, plots,
 * storylines, locations, characters, artworks, and trade dress" as Product
 * Identity, so a deity or town named in a source book must not reach our pages
 * or data even though the surrounding rule is Open Game Content.
 *
 * The same check guards a trademark that a licence keeps out of the text (the
 * d100-fantasy SRD may name its game only in the attribution notice).
 * A hub opts in with games/{slug}/product-identity.json:
 *   { "declaredBy": "...", "source": "...", "terms": ["Asmodeus", ...] }
 *
 * Every markdown file under content/ and every JSON file under data/ is scanned
 * for each term as a whole word. Any hit fails the run.
 *
 * The licence itself must name some of these terms: Section 6 requires the
 * copyright notice word for word, and a publisher's legal page lists its own
 * Product Identity. An optional "exempt" block says where:
 *   "exempt": { "files": ["content/rules/legal-information.md"],
 *               "lines": ["text of the required notice"] }
 * A listed file is not scanned; a line containing a listed text is skipped.
 *
 * Run: node scripts/check-product-identity.mjs
 */

import fs from 'fs'
import path from 'path'
import { fileURLToPath } from 'url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const gamesDir = path.resolve(__dirname, '..', 'games')

function filesUnder(dir, extension) {
  if (!fs.existsSync(dir)) return []
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const full = path.join(dir, entry.name)
    if (entry.isDirectory()) return filesUnder(full, extension)
    return entry.name.endsWith(extension) ? [full] : []
  })
}

function escapeRegex(text) {
  return text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

let failures = 0
let hubsChecked = 0

for (const slug of fs.readdirSync(gamesDir)) {
  const listFile = path.join(gamesDir, slug, 'product-identity.json')
  if (!fs.existsSync(listFile)) continue
  hubsChecked++

  const { terms, exempt = {} } = JSON.parse(fs.readFileSync(listFile, 'utf8'))
  const exemptFiles = new Set((exempt.files || []).map(file => path.join(gamesDir, slug, file)))
  const exemptLines = exempt.lines || []
  const pattern = new RegExp(`\\b(${terms.map(escapeRegex).join('|')})\\b`, 'g')

  const files = [
    ...filesUnder(path.join(gamesDir, slug, 'content'), '.md'),
    ...filesUnder(path.join(gamesDir, slug, 'data'), '.json'),
  ].filter(file => !exemptFiles.has(file))

  for (const file of files) {
    const lines = fs.readFileSync(file, 'utf8').split('\n')
    lines.forEach((line, index) => {
      if (exemptLines.some(text => line.includes(text))) return
      const hits = [...new Set([...line.matchAll(pattern)].map(match => match[1]))]
      if (hits.length === 0) return
      failures++
      const where = path.relative(path.resolve(gamesDir, '..'), file)
      console.error(`  ${where}:${index + 1}  ${hits.join(', ')}`)
    })
  }
}

if (failures > 0) {
  console.error(`\n${failures} line(s) use declared Product Identity. Remove the entry, or reword the example without the proper name.`)
  process.exit(1)
}
console.log(`No Product Identity or guarded trademark found (${hubsChecked} hub(s) checked)`)
