let BOARDS = []
let state = { search: '', family: 'all', topology: 'all', status: 'all', size: '240' }

// Where the built rules pages sit, relative to this gallery.
//
// The deploy copies `diagrams/` and `dist/*` into the same root, so a card's
// `../chess/variants/alice/` resolves in production. Serving the repo itself -
// which is how anyone works on it - puts the built pages under `dist/`, so the
// same link 404s locally and works deployed, which reads as a broken link
// rather than as two different trees.
//
// Asked rather than assumed: one HEAD request at load decides it, because the
// page cannot know which tree it is being served from and guessing gets it
// wrong half the time.
let RULES_PREFIX = '../'

async function resolveRulesPrefix(boards) {
  // Several samples, not one: a single entry naming a page that does not exist
  // would otherwise decide the prefix for the whole gallery, and pick wrong.
  const samples = boards.filter(b => b.rulesUrl).slice(0, 5)
  if (!samples.length) return '../'
  for (const prefix of ['../', '../dist/']) {
    for (const sample of samples) {
      try {
        const res = await fetch(prefix + sample.rulesUrl, { method: 'HEAD' })
        if (res.ok) return prefix
      } catch { /* try the next sample */ }
    }
  }
  return '../'
}

async function init() {
  const res = await fetch('../diagrams-manifest.json')
  BOARDS = await res.json()
  RULES_PREFIX = await resolveRulesPrefix(BOARDS)
  renderIntro()
  populateFilters()
  render()
  bindControls()
}

function renderIntro() {
  const families = [...new Set(BOARDS.map(b => b.family))]
  const rendered = BOARDS.filter(b => b.status === 'rendered').length
  const missing = BOARDS.filter(b => !b.svg).length
  document.getElementById('gallery-intro').textContent =
    `${BOARDS.length} game entries across ${families.length} families. ${rendered} boards rendered, ${missing} without a diagram.`
}

function populateFilters() {
  const familyFilter = document.getElementById('family-filter')
  const families = [...new Set(BOARDS.map(b => b.family))].sort()
  for (const f of families) {
    const count = BOARDS.filter(b => b.family === f).length
    const opt = document.createElement('option')
    opt.value = f
    opt.textContent = `${f.replace(/-/g, ' ')} (${count})`
    familyFilter.appendChild(opt)
  }

  const topoFilter = document.getElementById('topology-filter')
  const topos = [...new Set(BOARDS.map(b => b.topology))].sort()
  for (const t of topos) {
    const opt = document.createElement('option')
    opt.value = t
    opt.textContent = t.charAt(0).toUpperCase() + t.slice(1)
    topoFilter.appendChild(opt)
  }
}

function getFiltered() {
  return BOARDS.filter(b => {
    if (state.family !== 'all' && b.family !== state.family) return false
    if (state.topology !== 'all' && b.topology !== state.topology) return false
    if (state.status !== 'all' && b.status !== state.status) return false
    if (state.search) {
      const q = state.search.toLowerCase()
      const haystack = `${b.family} ${b.variant} ${b.familyTitle} ${b.variantTitle} ${b.topology} ${b.reason || ''}`.toLowerCase()
      if (!haystack.includes(q)) return false
    }
    return true
  })
}

const REASON_LABELS = {
  'pending': 'Render pending',
  'no-topology': 'No topology defined',
  'unsupported-topology': 'Topology not yet supported',
  'multi-board': 'Multi-board (not yet supported)',
  'component-game': 'Card/tile/dice game (engine#8)',
  'rpg-provider': 'Roleplaying rules: no board',
  'rpg-chargen': 'Character sheet pending',
  'hex-generator': 'Map generated in play',
}

function render() {
  const container = document.getElementById('gallery-container')
  const filtered = getFiltered()
  const stats = document.getElementById('gallery-stats')
  const rendered = filtered.filter(b => b.status === 'rendered').length
  const missing = filtered.filter(b => !b.svg).length
  stats.textContent = `Showing ${filtered.length} of ${BOARDS.length} — ${rendered} rendered, ${missing} without a diagram`

  if (filtered.length === 0) {
    container.innerHTML = '<div class="gallery-empty">No boards match your filters</div>'
    return
  }

  const size = state.size
  const isFull = size === 'full'
  const gridClass = isFull ? 'board-grid board-grid--full' : 'board-grid'

  const cards = filtered.map(b => {
    const title = b.variantTitle || b.variant
    const family = b.familyTitle || b.family
  // The engine plays the variants this corpus describes, at engine.moddable.games.
// A board that is only a diagram gets no Play link, because following one would
// land on a page that cannot start a game.
const PLAY_BASE = 'https://engine.moddable.games/play/'
const playHref = (b) => `${PLAY_BASE}?family=${encodeURIComponent(b.family)}&variant=${encodeURIComponent(b.variant)}`
const playLinkFor = (b) => (b.playable
  ? `<a href="${playHref(b)}" class="board-card-link" title="Play this variant" target="_blank" rel="noopener">Play</a>`
  : '')

  // Anything without an SVG (pending renders, RPG reference entries, generated maps) gets a labelled card, never an empty image
  const isMissing = b.status === 'missing' || !b.svg

    if (isMissing) {
      const reason = REASON_LABELS[b.reason] || b.reason || 'Pending'
      const rulesLink = b.rulesUrl ? `<a href="${RULES_PREFIX}${b.rulesUrl}" class="board-card-link" title="View rules">Rules</a>` : ''
      return `<div class="board-card board-card--missing" data-family="${b.family}" data-variant="${b.variant}">
      <div class="board-card-preview board-card-preview--missing">
        <div class="missing-badge">${reason}</div>
      </div>
      <div class="board-card-info">
        <span class="board-card-title">${title}</span>
        <span class="board-card-family">${family}</span>
        <span class="board-card-topo">${b.topology}</span>
      </div>
      <div class="board-card-actions">
        ${rulesLink}${playLinkFor(b)}
      </div>
    </div>`
    }

    const svgSrc = '../' + b.svg
    const rulesLink = b.rulesUrl ? `<a href="${RULES_PREFIX}${b.rulesUrl}" class="board-card-link" title="View rules">Rules</a>` : ''
    return `<div class="board-card" data-family="${b.family}" data-variant="${b.variant}">
      <div class="board-card-preview">
        <img src="${svgSrc}" alt="${family} — ${title}" loading="lazy">
      </div>
      <div class="board-card-info">
        <span class="board-card-title">${title}</span>
        <span class="board-card-family">${family}</span>
        <span class="board-card-topo">${b.topology}</span>
      </div>
      <div class="board-card-actions">
        <button class="btn-icon" data-action="svg" title="Download SVG">SVG</button>
        <button class="btn-icon" data-action="png" title="Download PNG">PNG</button>
        ${rulesLink}${playLinkFor(b)}
      </div>
    </div>`
  })

  container.innerHTML = `<div class="${gridClass}">${cards.join('')}</div>`
}

function bindControls() {
  document.getElementById('search-input').addEventListener('input', e => {
    state.search = e.target.value
    render()
  })
  document.getElementById('family-filter').addEventListener('change', e => {
    state.family = e.target.value
    render()
  })
  document.getElementById('topology-filter').addEventListener('change', e => {
    state.topology = e.target.value
    render()
  })
  document.getElementById('status-filter').addEventListener('change', e => {
    state.status = e.target.value
    render()
  })
  document.getElementById('size-select').addEventListener('change', e => {
    state.size = e.target.value
    render()
  })

  document.getElementById('gallery-container').addEventListener('click', e => {
    const btn = e.target.closest('[data-action]')
    if (!btn) return
    const card = btn.closest('.board-card')
    const family = card.dataset.family
    const variant = card.dataset.variant
    const board = BOARDS.find(b => b.family === family && b.variant === variant)
    if (!board || !board.svg) return

    if (btn.dataset.action === 'svg') downloadSvg(board)
    if (btn.dataset.action === 'png') downloadPng(board)
  })
}

async function downloadSvg(board) {
  const res = await fetch('../' + board.svg)
  const svg = await res.text()
  const blob = new Blob([svg], { type: 'image/svg+xml' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `${board.family}--${board.variant}.svg`
  a.click()
  URL.revokeObjectURL(url)
}

async function downloadPng(board) {
  const res = await fetch('../' + board.svg)
  const svgText = await res.text()

  const parser = new DOMParser()
  const doc = parser.parseFromString(svgText, 'image/svg+xml')
  const svgEl = doc.documentElement
  const w = parseFloat(svgEl.getAttribute('width')) || 400
  const h = parseFloat(svgEl.getAttribute('height')) || 400
  const scale = 2
  const canvas = document.createElement('canvas')
  canvas.width = w * scale
  canvas.height = h * scale
  const ctx = canvas.getContext('2d')

  const img = new Image()
  img.onload = () => {
    ctx.drawImage(img, 0, 0, canvas.width, canvas.height)
    canvas.toBlob(blob => {
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `${board.family}--${board.variant}.png`
      a.click()
      URL.revokeObjectURL(url)
    }, 'image/png')
  }
  const blob = new Blob([svgText], { type: 'image/svg+xml;charset=utf-8' })
  img.src = URL.createObjectURL(blob)
}

document.addEventListener('DOMContentLoaded', init)
