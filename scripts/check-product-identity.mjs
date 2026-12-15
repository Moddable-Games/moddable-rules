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
 * A hub opts in with games/{slug}/product-identity.json:
 *   { "declaredBy": "...", "source": "...", "terms": ["Asmodeus", ...] }
 *
 * Every markdown file under content/ and every JSON file under data/ is scanned
 * for each term as a whole word. Any hit fails the run.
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

  const { terms } = JSON.parse(fs.readFileSync(listFile, 'utf8'))
  const pattern = new RegExp(`\\b(${terms.map(escapeRegex).join('|')})\\b`, 'g')

  const files = [
    ...filesUnder(path.join(gamesDir, slug, 'content'), '.md'),
    ...filesUnder(path.join(gamesDir, slug, 'data'), '.json'),
  ]

  for (const file of files) {
    const lines = fs.readFileSync(file, 'utf8').split('\n')
    lines.forEach((line, index) => {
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
console.log(`No Product Identity found (${hubsChecked} OGL hub(s) checked)`)
