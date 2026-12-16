/**
 * Which GitHub release holds a game's PDFs.
 *
 * A release holds at most 1,000 assets. Everything once went to the one `pdfs`
 * release, and when the RPG hubs' sub-page PDFs took the total past 1,000 GitHub
 * refused every further upload (HTTP 422, "file_count limited to 1000 assets per
 * release"), so new hubs had PDF links that went nowhere.
 *
 * Each RPG hub (rulebook frontmatter `type: rpg`) now has its own release,
 * `pdfs-{slug}`; the largest, pathfinder-1e, holds a few hundred. Every other
 * game stays in `pdfs`, which also carries the source record
 * (release-manifest.json) for all of them.
 *
 * The site's PDF links, the uploader and the release check all ask here, so
 * they cannot disagree about where a file lives.
 */
import { readFileSync, existsSync } from 'fs'
import { join, dirname } from 'path'
import { fileURLToPath } from 'url'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
export const REPO = 'Moddable-Games/moddable-rules'
export const RECORD_TAG = 'pdfs'

const cache = new Map()

export function releaseFor(slug, root = ROOT) {
  const key = `${root}\0${slug}`
  if (!cache.has(key)) {
    const rulebook = join(root, 'games', slug, 'content', 'rulebook.md')
    const head = existsSync(rulebook) ? readFileSync(rulebook, 'utf8').split(/^---$/m)[1] || '' : ''
    cache.set(key, /^type:\s*["']?rpg["']?\s*$/m.test(head) ? `pdfs-${slug}` : RECORD_TAG)
  }
  return cache.get(key)
}

export function pdfUrl(slug, asset, root = ROOT) {
  return `https://github.com/${REPO}/releases/download/${releaseFor(slug, root)}/${asset}`
}
