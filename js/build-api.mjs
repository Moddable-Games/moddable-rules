import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, copyFileSync } from 'fs';
import { resolve } from 'path';
import matter from 'gray-matter';
import { listComponentGames } from './component-games.mjs';
import { resolveArrayKey } from './rpg-data.mjs';
import { rpgSections } from './rpg-sections.mjs';

const ROOT = resolve(import.meta.dirname, '..');
const GAMES_DIR = resolve(ROOT, 'games');
const DIST_DIR = resolve(ROOT, 'dist');
const API_DIR = resolve(DIST_DIR, 'api');

mkdirSync(API_DIR, { recursive: true });

const allSlugs = readdirSync(GAMES_DIR, { withFileTypes: true })
  .filter(d => d.isDirectory())
  .map(d => d.name)
  .filter(slug => existsSync(resolve(GAMES_DIR, slug, 'content/rulebook.md')));

const catalogue = [];
const index = { endpoints: [], generated: new Date().toISOString().split('T')[0] };

const diagramsManifestPath = resolve(ROOT, 'diagrams-manifest.json');
const diagramsManifest = existsSync(diagramsManifestPath)
  ? JSON.parse(readFileSync(diagramsManifestPath, 'utf8'))
  : [];

function getDiagramForVariant(family, variant) {
  return diagramsManifest.find(d => d.family === family && d.variant === variant) || null;
}

function stripFrontmatter(raw) {
  const { content } = matter(raw);
  return content.trim();
}

function writeJson(filepath, data) {
  mkdirSync(resolve(filepath, '..'), { recursive: true });
  writeFileSync(filepath, JSON.stringify(data, null, 2));
}

function writeMd(filepath, content) {
  mkdirSync(resolve(filepath, '..'), { recursive: true });
  writeFileSync(filepath, content);
}

function trackEndpoint(path, description, type) {
  index.endpoints.push({ path, description, type });
}

// --- Per-game processing ---
for (const slug of allSlugs) {
  const rulebookPath = resolve(GAMES_DIR, slug, 'content/rulebook.md');
  const raw = readFileSync(rulebookPath, 'utf8');
  const { data: meta, content } = matter(raw);

  if (meta.published === false) continue;

  const gameTitle = (meta.title || slug).replace(/\s*[—–-]\s*Official Rulebook$/i, '');
  const gameApiDir = resolve(API_DIR, 'rules', slug);
  mkdirSync(gameApiDir, { recursive: true });

  // --- Variants ---
  const variantsDir = resolve(GAMES_DIR, slug, 'content/variants');
  const variants = [];
  const variantDetails = [];
  if (existsSync(variantsDir)) {
    const vfiles = readdirSync(variantsDir).filter(f => f.endsWith('.md'));
    for (const vf of vfiles) {
      const vraw = readFileSync(resolve(variantsDir, vf), 'utf8');
      const { data: vmeta } = matter(vraw);
      const vslug = vmeta.slug || vf.replace('.md', '');

      const diagram = getDiagramForVariant(slug, vslug);

      variants.push({
        slug: vslug,
        title: vmeta.title || vslug,
        players: vmeta.players || null,
        board: vmeta.board || null,
        win: vmeta.win || null,
        special: vmeta.special || null,
        order: vmeta.order || 99,
      });

      const variantDetail = {
        slug: vslug,
        parent: slug,
        title: vmeta.title || vslug,
        players: vmeta.players || null,
        board: vmeta.board || null,
        win: vmeta.win || null,
        special: vmeta.special || null,
        playable: vmeta.playable || false,
        order: vmeta.order || 99,
        designer: vmeta.designer || null,
        category: vmeta.category || null,
        engine: vmeta.engine || null,
        diagram: diagram ? {
          svg: diagram.svg || null,
          topology: diagram.topology || null,
          status: diagram.status || null,
        } : null,
        urls: {
          rules: `/api/rules/${slug}/variants/${vslug}.md`,
          meta: `/api/rules/${slug}/variants/${vslug}.json`,
          page: `/${slug}/variants/${vslug}/`,
        },
      };
      variantDetails.push(variantDetail);

      const variantApiDir = resolve(gameApiDir, 'variants');
      mkdirSync(variantApiDir, { recursive: true });
      writeMd(resolve(variantApiDir, `${vslug}.md`), stripFrontmatter(vraw));
      writeJson(resolve(variantApiDir, `${vslug}.json`), variantDetail);
    }
    variants.sort((a, b) => a.order - b.order);
    variantDetails.sort((a, b) => (a.order || 99) - (b.order || 99));

    if (variants.length > 0) {
      trackEndpoint(`/api/rules/${slug}/variants/`, `${gameTitle} variant files (${variants.length} md + json)`, 'directory');
    }
  }

  // --- Component hub games ---
  const hubGamesDir = resolve(GAMES_DIR, slug, 'content/games');
  const games = [];
  if (existsSync(hubGamesDir)) {
    for (const g of listComponentGames(hubGamesDir)) {
      games.push({
        slug: g.slug,
        title: g.meta.title || g.slug,
        players: g.meta.players || null,
      });

      const gamesApiDir = resolve(gameApiDir, 'games');
      mkdirSync(gamesApiDir, { recursive: true });
      writeMd(resolve(gamesApiDir, `${g.slug}.md`), stripFrontmatter(g.raw));
    }

    if (games.length > 0) {
      trackEndpoint(`/api/rules/${slug}/games/`, `${gameTitle} component games (${games.length})`, 'directory');
    }
  }

  // --- Sub-pages (RPGs, deep content) ---
  const contentDir = resolve(GAMES_DIR, slug, 'content');
  const pages = [];
  if (existsSync(contentDir)) {
    const subdirs = readdirSync(contentDir, { withFileTypes: true })
      .filter(d => d.isDirectory() && d.name !== 'variants' && d.name !== 'games')
      .map(d => d.name);

    for (const section of subdirs) {
      const sectionDir = resolve(contentDir, section);
      const mdFiles = readdirSync(sectionDir).filter(f => f.endsWith('.md'));
      for (const pf of mdFiles) {
        const praw = readFileSync(resolve(sectionDir, pf), 'utf8');
        const { data: pmeta } = matter(praw);
        if (pmeta.published === false) continue;
        const pslug = pmeta.slug || pf.replace('.md', '');
        pages.push({ section, slug: pslug, title: pmeta.title || pslug });

        const pagesApiDir = resolve(gameApiDir, 'pages', section);
        mkdirSync(pagesApiDir, { recursive: true });
        writeMd(resolve(pagesApiDir, `${pslug}.md`), stripFrontmatter(praw));
      }
    }

    if (pages.length > 0) {
      trackEndpoint(`/api/rules/${slug}/pages/`, `${gameTitle} sub-pages (${pages.length})`, 'directory');
    }
  }

  // --- Sub-page search: every heading of the hub's pages with the text under it ---
  // Kept per hub rather than in the site-wide search index, which every client
  // downloads whole: the RPG pages' text would more than double it. A client
  // loads a hub's file only when that hub is searched.
  let searchCount = 0;
  if (pages.length > 0) {
    const entries = rpgSections(GAMES_DIR, DIST_DIR, slug).map(s => ({
      page: s.page,
      title: s.title,
      heading: s.heading,
      anchor: s.anchor,
      level: s.level,
      url: `${slug}/${s.page}/#${s.anchor}`,
      content: s.content,
    }));
    if (entries.length > 0) {
      // Compact: Pathfinder's text alone is several megabytes
      writeFileSync(resolve(gameApiDir, 'search.json'), JSON.stringify({ game: slug, entries }));
      trackEndpoint(`/api/rules/${slug}/search.json`, `${gameTitle} sub-page search (${entries.length} sections)`, 'json');
      searchCount = entries.length;
    }
  }

  // --- Data files (passthrough) ---
  const dataDir = resolve(GAMES_DIR, slug, 'data');
  const dataFiles = [];
  if (existsSync(dataDir)) {
    const jsonFiles = readdirSync(dataDir).filter(f => f.endsWith('.json') && f !== 'schema.json');
    for (const df of jsonFiles) {
      const dataApiDir = resolve(gameApiDir, 'data');
      mkdirSync(dataApiDir, { recursive: true });
      copyFileSync(resolve(dataDir, df), resolve(dataApiDir, df));
      dataFiles.push(df.replace('.json', ''));
    }

    if (dataFiles.length > 0) {
      trackEndpoint(`/api/rules/${slug}/data/`, `${gameTitle} data files (${dataFiles.length})`, 'directory');
    }
  }

  // --- Oracle files (per-game aggregate) ---
  // Sources: dedicated oracles/ dir + table-type categories in rpg-manifest
  const oraclesDir = resolve(GAMES_DIR, slug, 'oracles');
  const oracleTables = [];

  if (existsSync(oraclesDir)) {
    const oracleFiles = readdirSync(oraclesDir).filter(f => f.endsWith('.json') && f !== 'schema.json');
    for (const of_ of oracleFiles) {
      const oraw = JSON.parse(readFileSync(resolve(oraclesDir, of_), 'utf8'));
      const tables = (oraw.tables || []).map(t => withCategory(t, of_.replace('.json', '')));
      oracleTables.push(...tables);
    }
  }

  const manifestPath = resolve(GAMES_DIR, slug, 'rpg-manifest.json');
  if (existsSync(manifestPath)) {
    const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'));
    const dataBasePath = resolve(ROOT, manifest.dataPath);
    for (const cat of manifest.categories) {
      if (cat.dataType !== 'table') continue;
      const filePath = resolve(dataBasePath, cat.file);
      if (!existsSync(filePath)) continue;
      const traw = JSON.parse(readFileSync(filePath, 'utf8'));
      const tables = (traw.tables || []).map(t => withCategory(t, cat.id));
      oracleTables.push(...tables);
    }
  }

  let oracleCount = oracleTables.length;
  if (oracleTables.length > 0) {
    writeJson(resolve(gameApiDir, 'oracles.json'), {
      game: slug,
      label: gameTitle,
      tableCount: oracleTables.length,
      tables: oracleTables,
    });
    trackEndpoint(`/api/rules/${slug}/oracles.json`, `${gameTitle} oracle tables (${oracleCount})`, 'json');
  }

  // --- Hub rulebook markdown ---
  writeMd(resolve(gameApiDir, 'rulebook.md'), stripFrontmatter(raw));

  // --- Per-game meta.json ---
  const sections = [];
  for (const line of content.split('\n')) {
    const h2 = line.match(/^## (.+)$/);
    if (h2) sections.push(h2[1].trim());
  }

  const gameMeta = {
    slug,
    title: gameTitle,
    players: meta.players || null,
    duration: meta.duration || null,
    age: meta.age || null,
    tagline: meta.tagline || null,
    type: meta.type || null,
    status: meta.status || null,
    updated: meta.updated || null,
    version: meta.version || null,
    mechanics: meta.mechanics || [],
    complexity: meta.complexity || null,
    how_to_play: meta.how_to_play || null,
    related: meta.related || [],
    hub_type: meta.hub_type || null,
    variants: variants.map(v => ({ slug: v.slug, title: v.title, players: v.players, board: v.board, win: v.win, special: v.special })),
    games: games.map(g => ({ slug: g.slug, title: g.title, players: g.players })),
    pages: pages,
    data: dataFiles,
    oracleCount,
    sections,
    urls: {
      rulebook: `/api/rules/${slug}/rulebook.md`,
      meta: `/api/rules/${slug}/meta.json`,
      ...(variants.length > 0 ? { variants: `/api/rules/${slug}/variants/` } : {}),
      ...(games.length > 0 ? { games: `/api/rules/${slug}/games/` } : {}),
      ...(pages.length > 0 ? { pages: `/api/rules/${slug}/pages/` } : {}),
      ...(searchCount > 0 ? { search: `/api/rules/${slug}/search.json` } : {}),
      ...(dataFiles.length > 0 ? { data: `/api/rules/${slug}/data/` } : {}),
      ...(oracleCount > 0 ? { oracles: `/api/rules/${slug}/oracles.json` } : {}),
    },
  };

  writeJson(resolve(gameApiDir, 'meta.json'), gameMeta);
  trackEndpoint(`/api/rules/${slug}/meta.json`, `${gameTitle} metadata`, 'json');
  trackEndpoint(`/api/rules/${slug}/rulebook.md`, `${gameTitle} hub rulebook`, 'markdown');

  // --- Per-game data.json (enriched aggregate for engine/tools) ---
  const familyDiagrams = diagramsManifest.filter(d => d.family === slug);
  const gameData = {
    slug,
    title: gameTitle,
    type: meta.type || null,
    hub_type: meta.hub_type || null,
    players: meta.players || null,
    status: meta.status || null,
    mechanics: meta.mechanics || [],
    complexity: meta.complexity || null,
    engine: meta.engine || null,
    variants: variantDetails,
    games: games.map(g => ({ slug: g.slug, title: g.title, players: g.players })),
    diagrams: {
      total: familyDiagrams.length,
      rendered: familyDiagrams.filter(d => d.svg).length,
      entries: familyDiagrams,
    },
    stats: {
      variantCount: variantDetails.length,
      playable: variantDetails.filter(v => v.playable).length,
      withDiagram: familyDiagrams.filter(d => d.svg).length,
      topologies: [...new Set(variantDetails.map(v => v.engine?.topology?.type).filter(Boolean))],
    },
  };
  writeJson(resolve(gameApiDir, 'data.json'), gameData);
  trackEndpoint(`/api/rules/${slug}/data.json`, `${gameTitle} enriched data (variants + diagrams + engine)`, 'json');

  catalogue.push(gameMeta);
}

// --- Aggregate: catalogue.json ---
catalogue.sort((a, b) => a.title.localeCompare(b.title));
const catalogueStats = {
  totalGames: catalogue.length,
  totalVariants: catalogue.reduce((sum, g) => sum + g.variants.length, 0),
  totalComponentGames: catalogue.reduce((sum, g) => sum + g.games.length, 0),
  totalPages: catalogue.reduce((sum, g) => sum + g.pages.length, 0),
  totalOracleTables: catalogue.reduce((sum, g) => sum + g.oracleCount, 0),
  totalDataFiles: catalogue.reduce((sum, g) => sum + g.data.length, 0),
  byType: {},
  byStatus: {},
};
for (const g of catalogue) {
  const t = g.type || 'unknown';
  const s = g.status || 'unknown';
  catalogueStats.byType[t] = (catalogueStats.byType[t] || 0) + 1;
  catalogueStats.byStatus[s] = (catalogueStats.byStatus[s] || 0) + 1;
}

writeJson(resolve(API_DIR, 'catalogue.json'), {
  generated: new Date().toISOString().split('T')[0],
  stats: catalogueStats,
  games: catalogue,
});
trackEndpoint('/api/catalogue.json', `Game catalogue (${catalogue.length} games)`, 'json');

// --- Aggregate: oracles.json ---
// Sources: dedicated oracles/ dirs + table-type categories in rpg-manifests
// Categories format: { categoryName: [tableId, ...] } — derived from filenames/manifest IDs
const allOracles = {};
for (const slug of allSlugs) {
  const rulebookRaw = readFileSync(resolve(GAMES_DIR, slug, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(rulebookRaw);
  if (meta.published === false) continue;
  const gameTitle = (meta.title || slug).replace(/\s*[—–-]\s*Official Rulebook$/i, '');

  const categories = {};
  const tables = [];

  const oraclesDir = resolve(GAMES_DIR, slug, 'oracles');
  if (existsSync(oraclesDir)) {
    const oracleFiles = readdirSync(oraclesDir).filter(f => f.endsWith('.json') && f !== 'schema.json');
    for (const of_ of oracleFiles) {
      const oraw = JSON.parse(readFileSync(resolve(oraclesDir, of_), 'utf8'));
      const catName = of_.replace('.json', '');
      const fileTables = (oraw.tables || []).map(t => withCategory(t, catName));
      tables.push(...fileTables);
      if (fileTables.length > 0) {
        categories[catName] = fileTables.map(t => t.id || t.name);
      }
    }
  }

  const mPath = resolve(GAMES_DIR, slug, 'rpg-manifest.json');
  if (existsSync(mPath)) {
    const manifest = JSON.parse(readFileSync(mPath, 'utf8'));
    const dataBasePath = resolve(ROOT, manifest.dataPath);
    for (const cat of manifest.categories) {
      if (cat.dataType !== 'table') continue;
      const filePath = resolve(dataBasePath, cat.file);
      if (!existsSync(filePath)) continue;
      const traw = JSON.parse(readFileSync(filePath, 'utf8'));
      const fileTables = (traw.tables || []).map(t => withCategory(t, cat.id));
      tables.push(...fileTables);
      if (fileTables.length > 0) {
        categories[cat.id] = fileTables.map(t => t.id || t.name);
      }
    }
  }

  if (tables.length > 0) {
    allOracles[slug] = { label: gameTitle, categories, tables };
  }
}

writeJson(resolve(API_DIR, 'oracles.json'), allOracles);
trackEndpoint('/api/oracles.json', `All oracle tables (${Object.keys(allOracles).length} games)`, 'json');

// --- Aggregate: entities.json ---
const allEntities = {};
for (const slug of allSlugs) {
  const manifestPath = resolve(GAMES_DIR, slug, 'rpg-manifest.json');
  if (!existsSync(manifestPath)) continue;

  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'));
  const dataBasePath = resolve(ROOT, manifest.dataPath);

  const categories = {};
  for (const cat of manifest.categories) {
    if (cat.dataType === 'table' || cat.dataType === 'oracle') continue;
    const filePath = resolve(dataBasePath, cat.file);
    if (!existsSync(filePath)) continue;

    const raw = JSON.parse(readFileSync(filePath, 'utf8'));
    const items = resolveArrayKey(raw, cat.arrayKey);

    categories[cat.id] = {
      label: cat.label,
      color: cat.color || null,
      displayField: cat.displayField || 'name',
      searchFields: cat.searchFields || ['name'],
      tag: cat.tag || null,
      cardFields: cat.cardFields || null,
      linkPath: cat.linkPath || null,
      count: items.length,
      items,
    };
  }

  if (Object.keys(categories).length > 0) {
    allEntities[slug] = { label: manifest.label, categories };
  }
}

writeJson(resolve(API_DIR, 'entities.json'), allEntities);
trackEndpoint('/api/entities.json', `All RPG entities (${Object.keys(allEntities).length} games)`, 'json');

// --- Aggregate: diagrams.json ---
const diagramsApi = {
  generated: new Date().toISOString().split('T')[0],
  total: diagramsManifest.length,
  rendered: diagramsManifest.filter(d => d.svg).length,
  missing: diagramsManifest.filter(d => !d.svg).length,
  families: [...new Set(diagramsManifest.map(d => d.family))].length,
  topologies: {},
  entries: diagramsManifest,
};
for (const d of diagramsManifest) {
  const topo = d.topology || 'unknown';
  diagramsApi.topologies[topo] = (diagramsApi.topologies[topo] || 0) + 1;
}
writeJson(resolve(API_DIR, 'diagrams.json'), diagramsApi);
trackEndpoint('/api/diagrams.json', `Board diagram manifest (${diagramsApi.rendered} rendered)`, 'json');

// --- Aggregate: data.json (global enriched data for all consumers) ---
const globalData = {
  generated: new Date().toISOString().split('T')[0],
  families: {},
  stats: {
    totalFamilies: 0,
    totalVariants: 0,
    totalPlayable: 0,
    totalDiagrams: diagramsApi.rendered,
    topologies: diagramsApi.topologies,
    byType: {},
  },
};
for (const slug of allSlugs) {
  const dataPath = resolve(API_DIR, 'rules', slug, 'data.json');
  if (!existsSync(dataPath)) continue;
  const gd = JSON.parse(readFileSync(dataPath, 'utf8'));
  globalData.families[slug] = {
    title: gd.title,
    type: gd.type,
    hub_type: gd.hub_type,
    players: gd.players,
    status: gd.status,
    mechanics: gd.mechanics,
    complexity: gd.complexity,
    stats: gd.stats,
    engine: gd.engine,
  };
  globalData.stats.totalFamilies++;
  globalData.stats.totalVariants += gd.stats.variantCount;
  globalData.stats.totalPlayable += gd.stats.playable;
  const t = gd.type || 'unknown';
  globalData.stats.byType[t] = (globalData.stats.byType[t] || 0) + 1;
}
writeJson(resolve(API_DIR, 'data.json'), globalData);
trackEndpoint('/api/data.json', `Global enriched data (${globalData.stats.totalFamilies} families, ${globalData.stats.totalVariants} variants)`, 'json');

// --- Aggregate: search-index.json (delegate to existing build-index logic) ---
// The existing build-index.mjs writes dist/rules-index.json (full content) and rules-index-lite.json (200-char snippets).
// We copy both into /api/ for unified access.
const existingIndex = resolve(DIST_DIR, 'rules-index.json');
if (existsSync(existingIndex)) {
  copyFileSync(existingIndex, resolve(API_DIR, 'search-index.json'));
  trackEndpoint('/api/search-index.json', 'Full-text search index (complete content)', 'json');
}
const existingLiteIndex = resolve(DIST_DIR, 'rules-index-lite.json');
if (existsSync(existingLiteIndex)) {
  copyFileSync(existingLiteIndex, resolve(API_DIR, 'search-index-lite.json'));
  trackEndpoint('/api/search-index-lite.json', 'Lightweight search index (200-char snippets, for autocomplete)', 'json');
}

// --- Compute total entities for stats ---
let totalEntities = 0;
for (const game of Object.values(allEntities)) {
  for (const cat of Object.values(game.categories)) {
    totalEntities += cat.count || 0;
  }
}
catalogueStats.totalEntities = totalEntities;

// --- Directory listings ---
// A static host serves no listing for a folder, so every directory endpoint gets
// an index.json naming the files under it (paths relative to the folder).
function filesBelow(dir, prefix = '') {
  return readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    if (entry.name === 'index.json' && !prefix) return [];
    const rel = prefix + entry.name;
    return entry.isDirectory() ? filesBelow(resolve(dir, entry.name), rel + '/') : [rel];
  }).sort();
}
for (const ep of index.endpoints) {
  if (ep.type !== 'directory') continue;
  const dir = resolve(DIST_DIR, ep.path.replace(/^\//, ''));
  writeJson(resolve(dir, 'index.json'), { path: ep.path, files: filesBelow(dir) });
  ep.listing = `${ep.path}index.json`;
}

// --- Discovery: index.json ---
index.endpoints.sort((a, b) => a.path.localeCompare(b.path));
index.stats = catalogueStats;
index.deprecations = [
  { old: 'workers/mcp/rules-index.json', replacement: '/api/search-index.json', consumer: 'rules-tools.js' },
  { old: 'workers/mcp/games-meta.json', replacement: '/api/catalogue.json', consumer: 'rules-tools.js' },
  { old: 'workers/mcp/oracle-data.json', replacement: '/api/oracles.json', consumer: 'oracle-tools.js' },
  { old: 'workers/mcp/rpg-entities.json', replacement: '/api/entities.json', consumer: 'oracle-tools.js' },
  { old: 'workers/mcp/dnd-monsters.json', replacement: '/api/rules/dnd-5e/data/monsters.json', consumer: 'oracle-tools.js' },
  { old: 'workers/mcp/dnd-loot.json', replacement: '/api/rules/dnd-5e/data/loot.json', consumer: 'oracle-tools.js' },
  { old: 'workers/mcp/pf-monsters.json', replacement: '/api/rules/pathfinder-1e/data/monsters.json', consumer: 'oracle-tools.js' },
  { old: 'workers/mcp/pf-loot.json', replacement: '/api/rules/pathfinder-1e/data/loot.json', consumer: 'oracle-tools.js' },
  { old: 'dist/rules-index.json', replacement: '/api/search-index.json', consumer: 'rules-referee widget' },
];

writeJson(resolve(API_DIR, 'index.json'), index);

// --- Sitemap (covers rules pages + API endpoints + discovery) ---
const sitemapBase = 'https://rules.moddable.games';
const sitemapUrls = [
  `${sitemapBase}/`,
  `${sitemapBase}/api/index.json`,
  `${sitemapBase}/llms.txt`,
  `${sitemapBase}/auth.md`,
  `${sitemapBase}/.well-known/mcp.json`,
  `${sitemapBase}/.well-known/mcp/server-card.json`,
  `${sitemapBase}/.well-known/api-catalog`,
  `${sitemapBase}/.well-known/agent-skills/index.json`,
];
for (const g of catalogue) {
  sitemapUrls.push(`${sitemapBase}/${g.slug}/`);
  for (const v of g.variants) {
    sitemapUrls.push(`${sitemapBase}/${g.slug}/variants/${v.slug}/`);
  }
  for (const game of g.games) {
    sitemapUrls.push(`${sitemapBase}/${g.slug}/games/${game.slug}/`);
  }
  for (const p of g.pages) {
    sitemapUrls.push(`${sitemapBase}/${g.slug}/${p.section}/${p.slug}/`);
  }
}

const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${sitemapUrls.map(url => `  <url><loc>${url}</loc></url>`).join('\n')}
</urlset>`;
writeFileSync(resolve(ROOT, 'sitemap.xml'), sitemapXml);

// --- Comprehensive stats.json (single source of truth for all counts) ---
function countFiles(dir, ext) {
  if (!existsSync(dir)) return 0;
  let count = 0;
  const walk = (d) => {
    for (const entry of readdirSync(d, { withFileTypes: true })) {
      if (entry.isDirectory()) walk(resolve(d, entry.name));
      else if (entry.name.endsWith(ext)) count++;
    }
  };
  walk(dir);
  return count;
}

const diagramStats = {
  total: diagramsManifest.length,
  rendered: diagramsManifest.filter(e => e.svg).length,
  missing: diagramsManifest.filter(e => !e.svg).length,
  families: new Set(diagramsManifest.map(e => e.family)).size,
};

const totalHtmlPages = countFiles(DIST_DIR, '.html');

const pdfManifestPath = resolve(ROOT, 'pdf-manifest.json');
let pdfStats = { total: 0, totalPages: 0, families: 0, byType: {} };
if (existsSync(pdfManifestPath)) {
  const pm = JSON.parse(readFileSync(pdfManifestPath, 'utf8'));
  pdfStats = { total: pm.total, totalPages: pm.totalPages, families: pm.families, byType: pm.byType };
}

const stats = {
  generated: new Date().toISOString().split('T')[0],
  games: {
    total: catalogue.length,
    byType: catalogueStats.byType,
    byStatus: catalogueStats.byStatus,
  },
  content: {
    variants: catalogueStats.totalVariants,
    componentGames: catalogueStats.totalComponentGames,
    // What the homepage calls "variants": every variant and component game.
    variantsAndGames: catalogueStats.totalVariants + catalogueStats.totalComponentGames,
    subPages: catalogueStats.totalPages,
    totalRulePages: catalogueStats.totalVariants + catalogueStats.totalComponentGames + catalogueStats.totalPages,
  },
  data: {
    oracleTables: catalogueStats.totalOracleTables,
    entities: totalEntities,
    dataFiles: catalogueStats.totalDataFiles,
    rpgSystems: new Set([...Object.keys(allOracles), ...Object.keys(allEntities)]).size,
  },
  diagrams: diagramStats,
  pdfs: pdfStats,
  site: {
    htmlPages: totalHtmlPages,
    apiEndpoints: index.endpoints.length,
    sitemapUrls: sitemapUrls.length,
  },
};

writeJson(resolve(API_DIR, 'stats.json'), stats);
trackEndpoint('/api/stats.json', 'Comprehensive project statistics (single source of truth)', 'json');

// --- Generate discovery files (llms.txt, mcp.json, server-card, etc.) ---
const searchCount = existsSync(existingIndex)
  ? JSON.parse(readFileSync(existingIndex, 'utf8')).length
  : 0;
const gameCount = catalogueStats.totalGames;
const variantCount = catalogueStats.totalVariants;
const oracleCount = catalogueStats.totalOracleTables;
const entityCount = totalEntities;

const llmsTxt = `# Moddable Rules Library

> Board game rules, variants, oracle tables, and RPG entity data. ${gameCount} games, ${variantCount} variants, ${entityCount.toLocaleString()} searchable entities.

This site serves game rulebooks in markdown format. Agents can consume pages directly without content negotiation.

## Machine-Readable API

All structured data is available at predictable URLs under \`/api/\`:

- Discovery index: https://rules.moddable.games/api/index.json
- Game catalogue: https://rules.moddable.games/api/catalogue.json
- Enriched data (all families): https://rules.moddable.games/api/data.json
- Board diagrams: https://rules.moddable.games/api/diagrams.json
- Oracle tables (${oracleCount}): https://rules.moddable.games/api/oracles.json
- RPG entities (${entityCount.toLocaleString()}): https://rules.moddable.games/api/entities.json
- Full-text search: https://rules.moddable.games/api/search-index.json
- Lightweight search (autocomplete): https://rules.moddable.games/api/search-index-lite.json

Per-game content follows the pattern:
- Metadata: /api/rules/{slug}/meta.json
- Enriched data: /api/rules/{slug}/data.json (variants + engine config + diagrams + stats)
- Full rules: /api/rules/{slug}/rulebook.md
- Variant rules: /api/rules/{slug}/variants/{variant}.md
- Variant metadata: /api/rules/{slug}/variants/{variant}.json (engine, topology, setup, playable)
- Data files: /api/rules/{slug}/data/{file}.json
- Oracle tables: /api/rules/{slug}/oracles.json

## MCP Tools

Interactive tools (search, oracle rolls, entity lookup, random game) are available via MCP:

- MCP endpoint: https://tools.moddable.games/mcp
- REST API: https://tools.moddable.games/api/call
- OpenAPI spec: https://tools.moddable.games/openapi.json

## Content Types

- **Variant hubs** — families of related games (Draughts, Backgammon, Chess, Go, Shogi, Xiangqi)
- **Component hubs** — different games using shared equipment (Standard 52-Card Deck, Mahjong, Dominoes)
- **RPG systems** — SRD 5.1, Pathfinder 1e, Ironsworn, Starforged, Maze Rats, Cairn, Knave, BRP, Dungeon World, Fate Core
- **Original games** — Nukes, Dungeon Chess, Hyper Imperium, Econopoly

## Licence

Public domain game rules are freely available. RPG content is sourced from open SRDs (OGL, CC BY, Creative Commons). Original game rules are proprietary to Moddable Games Ltd.
`;
writeFileSync(resolve(ROOT, 'llms.txt'), llmsTxt);

const mcpJson = {
  schema_version: '1.0',
  name: 'Moddable Rules Library',
  description: `Board game rules library with ${gameCount} games, ${variantCount}+ variants, ${oracleCount} oracle tables, and ${entityCount.toLocaleString()} searchable entities. Content available as markdown and structured JSON via static API.`,
  url: 'https://tools.moddable.games/mcp',
  transport: 'sse',
  homepage: 'https://rules.moddable.games',
  documentation: 'https://rules.moddable.games/llms.txt',
  openapi: 'https://tools.moddable.games/openapi.json',
  static_api: 'https://rules.moddable.games/api/index.json',
  server_card: 'https://rules.moddable.games/.well-known/mcp/server-card.json',
  configSchema: {
    type: 'object',
    properties: {},
    additionalProperties: false,
    description: 'No configuration required. All content is freely accessible.',
  },
};
writeJson(resolve(ROOT, '.well-known/mcp.json'), mcpJson);

const serverCard = {
  schema_version: '2025-03-26',
  name: 'Moddable Rules Library',
  description: `Board game rules, variants, oracle tables, and RPG entity data. ${gameCount} games, ${variantCount}+ variants, ${oracleCount} oracle tables, ${entityCount.toLocaleString()} searchable entities. Static API for structured data; full MCP tool suite at tools.moddable.games.`,
  homepage: 'https://rules.moddable.games',
  provider: { name: 'Moddable Games', url: 'https://moddable.games' },
  server: { url: 'https://tools.moddable.games/mcp', transport: 'sse' },
  capabilities: { tools: true, resources: false, prompts: false },
  authentication: { type: 'none', description: 'All content is freely accessible. No API keys or authentication required.' },
  documentation: {
    llms_txt: 'https://rules.moddable.games/llms.txt',
    openapi: 'https://tools.moddable.games/openapi.json',
    api_index: 'https://rules.moddable.games/api/index.json',
  },
  contacts: { support: 'https://github.com/AbandonedLand/moddable-rules/issues' },
};
writeJson(resolve(ROOT, '.well-known/mcp/server-card.json'), serverCard);

const apiCatalog = {
  schema_version: '1.0.0',
  apis: [
    {
      name: 'Moddable Rules Static API',
      description: `Game catalogue, rulebook markdown, variant data, oracle tables, and RPG entities for ${gameCount} games and ${variantCount}+ variants.`,
      url: 'https://rules.moddable.games/api/index.json',
      type: 'json',
      lifecycle: 'production',
      documentation: 'https://rules.moddable.games/llms.txt',
    },
    {
      name: 'Moddable Games MCP Tools',
      description: 'AI-callable tools for board game rules lookup, oracle rolls, entity search, chess variants, hex maps, and game utilities.',
      url: 'https://tools.moddable.games/openapi.json',
      type: 'openapi',
      lifecycle: 'production',
      documentation: 'https://tools.moddable.games/llms.txt',
      mcp_endpoint: 'https://tools.moddable.games/mcp',
    },
  ],
};
writeJson(resolve(ROOT, '.well-known/api-catalog'), apiCatalog);

const agentSkills = {
  $schema: 'https://schemas.agentskills.io/discovery/0.2.0/schema.json',
  skills: [
    {
      name: 'moddable-rules-api',
      type: 'api',
      description: `Static JSON API serving game metadata, rulebook markdown, variant rules, oracle tables, and RPG entities for ${gameCount} games and ${variantCount}+ variants`,
      url: 'https://rules.moddable.games/api/index.json',
    },
    {
      name: 'moddable-games-tools',
      type: 'skill-md',
      description: 'AI-callable board game tools: rules lookup, chess variants, hex maps, piece gallery, RPG oracles, and game utilities via MCP',
      url: 'https://tools.moddable.games/llms.txt',
    },
  ],
};
mkdirSync(resolve(ROOT, '.well-known/agent-skills'), { recursive: true });
writeJson(resolve(ROOT, '.well-known/agent-skills/index.json'), agentSkills);

// --- Summary ---
const endpointsByType = {};
for (const ep of index.endpoints) {
  endpointsByType[ep.type] = (endpointsByType[ep.type] || 0) + 1;
}

console.log(`Built dist/api/ — ${index.endpoints.length} endpoints`);
console.log(`  ${catalogueStats.totalGames} games, ${catalogueStats.totalVariants} variants, ${catalogueStats.totalComponentGames} component games`);
console.log(`  ${catalogueStats.totalPages} sub-pages, ${catalogueStats.totalOracleTables} oracle tables, ${catalogueStats.totalDataFiles} data files`);
console.log(`  Types: ${Object.entries(endpointsByType).map(([k,v]) => `${k}(${v})`).join(', ')}`);
console.log(`  Discovery: /api/index.json (${index.deprecations.length} tracked deprecations)`);

// Each table carries the category (oracle file or manifest category) it came
// from. Table ids are unique only within a category: Starforged has a
// first_look table for characters, creatures, settlements and starships, and a
// generator recipe names the one it means by { table, category }.
function withCategory(table, category) {
  return { ...table, category };
}
