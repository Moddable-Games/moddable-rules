import { readFileSync, mkdirSync, existsSync, readdirSync, copyFileSync, rmSync } from 'fs';
import { resolve } from 'path';
import { execSync } from 'child_process';
import puppeteer from 'puppeteer';
import matter from 'gray-matter';
import { buildPaginateScript } from './pdf-paginate.mjs';
import { listComponentGames } from './component-games.mjs';
import { rpgDataPages } from './rpg-data-pages.mjs';

const ROOT = resolve(import.meta.dirname, '..');
const GAMES_DIR = resolve(ROOT, 'games');
const DIST_DIR = resolve(ROOT, 'dist');

const PAGE_H_MM = 297;
const PAD_MM = 20;
const PAGINATE_JS = buildPaginateScript(PAGE_H_MM, PAD_MM);

// Pages whose content the paginator had to clip. Each is reported as it
// happens and the run exits non-zero at the end: a PDF missing part of its
// page is otherwise indistinguishable from a complete one.
const clipped = [];

async function paginate(page, label) {
  await page.evaluate(PAGINATE_JS);
  const overflow = await page.evaluate(() => window.__pdfOverflow || []);
  for (const o of overflow) {
    clipped.push({ label, ...o });
    console.warn(`    CLIPPED ${label} page ${o.page}: ${o.overflowPx}px lost after "${o.lastText}"`);
  }
}

// --- Parse CLI arguments ---
const args = process.argv.slice(2);
let targetSlug = null;
const gameIdx = args.indexOf('--game');
if (gameIdx !== -1) {
  // `--game` with nothing after it used to fall through to "every game", so a
  // command that asked for one rulebook quietly rebuilt all 582 PDFs and took
  // twenty minutes doing it. Asking for a game and not naming one is a mistake,
  // not a request for everything.
  if (!args[gameIdx + 1] || args[gameIdx + 1].startsWith('--')) {
    console.error('--game needs a game slug: node js/pdf.mjs --game chess');
    process.exit(1);
  }
  targetSlug = args[gameIdx + 1];
}

// --- Discover games ---
function getGameSlugs() {
  if (targetSlug) return [targetSlug];
  return readdirSync(GAMES_DIR, { withFileTypes: true })
    .filter(d => d.isDirectory())
    .map(d => d.name)
    .filter(slug => existsSync(resolve(GAMES_DIR, slug, 'content/rulebook.md')));
}

// --- Generate a single-page section (cover, back-cover) ---
async function generateSinglePage(browser, htmlPath, sectionSel, opts) {
  const page = await browser.newPage();
  await page.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
  await page.emulateMediaType('print');
  await page.setViewport({ width: 794, height: 1123 });

  await page.evaluate((sel, ver, slug, firstPub) => {
    const target = document.querySelector(sel);
    if (sel === '.back-cover') {
      const now = new Date();
      const printed = now.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      const firstLine = firstPub ? `<p class="back-cover-date">First published ${firstPub}</p>` : '';
      const bc = document.createElement('div');
      bc.className = 'back-cover';
      bc.innerHTML = `
        <img class="back-cover-logo" src="../../shared/logos/moddable-white.png" alt="Moddable Games">
        ${firstLine}
        <p class="back-cover-date">Printed ${printed}</p>
        <p class="back-cover-version">v${ver}</p>
      `;
      document.body.innerHTML = '';
      document.body.appendChild(bc);
    } else if (sel === '.cover' && target) {
      const now = new Date();
      const printed = now.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      const pub = target.querySelector('.cover-pub');
      if (pub) pub.textContent = pub.textContent + ' · Printed ' + printed;
      document.body.innerHTML = '';
      document.body.appendChild(target);
    } else if (target) {
      document.body.innerHTML = '';
      document.body.appendChild(target);
    }
  }, sectionSel, opts.version || '', opts.slug || '', opts.firstPublished || '');

  await page.addStyleTag({ content: `
    html, body { background: ${opts.bg} !important; margin: 0; padding: 0; }
  `});

  const pdfPath = opts.outPath;
  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    margin: { top: 0, bottom: 0, left: 0, right: 0 }
  });

  await page.close();
  return pdfPath;
}

// --- Generate a multi-page section with pagination ---
async function generateMultiPage(browser, htmlPath, sectionSel, opts) {
  const page = await browser.newPage();
  await page.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
  await page.emulateMediaType('print');
  await page.setViewport({ width: 794, height: 1123 });

  await page.evaluate((sel, stripSelectors) => {
    const target = document.querySelector(sel);
    if (!target) return;

    if (stripSelectors && stripSelectors.length) {
      for (const ss of stripSelectors) {
        target.querySelectorAll(ss).forEach(el => {
          const section = el.closest('.section');
          if (section) section.remove();
          else el.remove();
        });
      }
    }

    document.body.innerHTML = '';
    const wrapper = document.createElement('div');
    wrapper.id = 'pdf-source';

    function flatten(parent) {
      for (const child of Array.from(parent.children)) {
        const tag = child.tagName;
        const cls = child.className;
        const isSection = tag === 'DIV' && (cls.includes('section') || cls === 'content');
        if (isSection) {
          flatten(child);
        } else {
          wrapper.appendChild(child);
        }
      }
    }
    flatten(target);
    document.body.appendChild(wrapper);
  }, sectionSel, opts.stripSelectors || []);

  await page.addStyleTag({ content: `
    html, body { background: ${opts.bg} !important; margin: 0; padding: 0; }
    #pdf-source { padding: ${PAD_MM}mm; box-sizing: border-box; }
    ${opts.css || ''}
  `});

  await paginate(page, htmlPath.replace(DIST_DIR + '/', ''));

  const pdfPath = opts.outPath;
  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    margin: { top: 0, bottom: 0, left: 0, right: 0 }
  });

  await page.close();
  return pdfPath;
}

// --- Game-specific section configurations ---
function getSections(slug, meta, gameDir) {
  const hasRefPage = existsSync(resolve(DIST_DIR, slug, 'index.html'));

  // Nukes has custom sections
  if (slug === 'nukes') {
    const TEAL_CSS = `.clar-q{color:#c9a84c!important}.clar-a{color:#f2ece0!important}.clar-a strong{color:#fff!important}.clar-new{color:#fff!important;background:#c9a84c!important;border-color:#c9a84c!important}.eyebrow{color:#f2ece0!important}h2{color:#f2ece0!important}hr{border-color:rgba(242,236,224,.25)!important}p{color:#f2ece0!important}`;
    return [
      { sel: '.cover', bg: '#0e0a06', multi: false },
      { sel: '.content', bg: '#f2ece0', multi: true, stripSelectors: ['.variant-grid'] },
      { sel: '.ref-page', bg: '#2a4a4b', multi: true, css: TEAL_CSS },
      { sel: '.appendix', bg: '#2a4a4b', multi: true, css: TEAL_CSS },
      { sel: '.back-cover', bg: '#0e0a06', multi: false },
    ];
  }

  // Default: cover + content + back-cover
  const sections = [];
  sections.push({ sel: '.cover', bg: 'var(--bg-dark, #1a1a2e)', multi: false });
  sections.push({ sel: '.content', bg: 'var(--bg-primary, #f8f4ef)', multi: true });
  sections.push({ sel: '.back-cover', bg: 'var(--bg-dark, #1a1a2e)', multi: false });
  return sections;
}

// --- Main ---

// Where Chrome is. This was one hardcoded macOS path, which meant the
// publish-on-push workflow died on the Linux runner before it rendered a
// single page - the automated PDF publish had never once succeeded. Ask the
// filesystem instead, and let CHROME_PATH override for anything unusual.
function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    process.env.PUPPETEER_EXECUTABLE_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
  ].filter(Boolean);

  for (const path of candidates) {
    if (existsSync(path)) return path;
  }
  // Last resort: the browser puppeteer downloaded for itself, if it did.
  try {
    const bundled = puppeteer.executablePath();
    if (bundled && existsSync(bundled)) return bundled;
  } catch { /* puppeteer-core has none, which is the normal case here */ }
  throw new Error(
    `No Chrome found. Looked in:\n  ${candidates.join('\n  ')}\n` +
    `Set CHROME_PATH to the browser to render with.`
  );
}

const browser = await puppeteer.launch({
  executablePath: findChrome(),
  args: ['--no-sandbox', '--disable-dev-shm-usage'],
});

const slugs = getGameSlugs();

for (const slug of slugs) {
  const gameDir = resolve(GAMES_DIR, slug);
  const src = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(src);
  const version = meta.version || '0.0.0';

  const htmlPath = resolve(DIST_DIR, slug, 'index.html');
  if (!existsSync(htmlPath)) {
    console.warn(`  Skipping ${slug} — no built HTML`);
    continue;
  }

  const outDir = resolve(gameDir, 'pdf');
  mkdirSync(outDir, { recursive: true });
  const outPath = resolve(outDir, `${slug}-rulebook-v${version}.pdf`);

  const sections = getSections(slug, meta, gameDir);
  const pdfPaths = [];

  for (let i = 0; i < sections.length; i++) {
    const s = sections[i];
    const sectionPath = resolve(outDir, `_section_${i}.pdf`);
    const opts = { bg: s.bg, css: s.css || '', outPath: sectionPath, version, slug, firstPublished: meta.first_published || '', stripSelectors: s.stripSelectors || [] };

    try {
      if (s.multi) {
        await generateMultiPage(browser, htmlPath, s.sel, opts);
      } else {
        await generateSinglePage(browser, htmlPath, s.sel, opts);
      }
      pdfPaths.push(sectionPath);
    } catch (e) {
      console.warn(`  Warning: section "${s.sel}" not found in ${slug}, skipping`);
    }
  }

  if (pdfPaths.length === 0) {
    console.warn(`  Skipping ${slug} — no sections rendered`);
    continue;
  }

  // Merge sections
  if (pdfPaths.length === 1) {
    execSync(`mv "${pdfPaths[0]}" "${outPath}"`);
  } else {
    execSync(`pdfunite ${pdfPaths.map(p => `"${p}"`).join(' ')} "${outPath}"`);
    for (const p of pdfPaths) execSync(`rm "${p}"`);
  }

  const finalPages = parseInt(
    execSync(`pdfinfo "${outPath}" | grep Pages | awk '{print $2}'`).toString().trim()
  );
  console.log(`  Generated ${slug}/pdf/${slug}-rulebook-v${version}.pdf (${finalPages} pages)`);
  const stableRulebookPath = resolve(outDir, `${slug}-rulebook.pdf`);
  copyFileSync(outPath, stableRulebookPath);
}

// --- Variant PDF generation (for games with variants: true) ---
for (const slug of slugs) {
  const gameDir = resolve(GAMES_DIR, slug);
  const src = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(src);
  if (!meta.variants) continue;

  const version = meta.version || '0.0.0';
  const variantsDir = resolve(gameDir, 'content/variants');
  if (!existsSync(variantsDir)) continue;

  const variantFiles = readdirSync(variantsDir).filter(f => f.endsWith('.md'));
  const variants = variantFiles.map(f => {
    const vsrc = readFileSync(resolve(variantsDir, f), 'utf8');
    const { data: vmeta } = matter(vsrc);
    return { file: f, slug: vmeta.slug || f.replace('.md', ''), meta: vmeta };
  }).sort((a, b) => {
    const ao = a.meta.order ?? Infinity;
    const bo = b.meta.order ?? Infinity;
    if (ao !== bo) return ao - bo;
    return (a.meta.title || a.slug).localeCompare(b.meta.title || b.slug);
  });

  const variantPdfDir = resolve(gameDir, 'pdf/variants');
  mkdirSync(variantPdfDir, { recursive: true });

  const allVariantPdfs = [];
  console.log(`  Generating ${variants.length} variant PDFs for ${slug}...`);

  for (const v of variants) {
    const htmlPath = resolve(DIST_DIR, slug, 'variants', v.slug, 'index.html');
    if (!existsSync(htmlPath)) {
      console.warn(`    Skipping variant ${v.slug} — no built HTML`);
      continue;
    }

    const variantPdfPath = resolve(variantPdfDir, `${v.slug}.pdf`);

    // --- Page 1: Cover ---
    const coverPage = await browser.newPage();
    await coverPage.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
    await coverPage.emulateMediaType('print');
    await coverPage.setViewport({ width: 794, height: 1123 });

    await coverPage.evaluate(() => {
      const cover = document.querySelector('.variant-cover');
      if (!cover) return;
      document.body.innerHTML = '';
      document.body.appendChild(cover);
    });

    await coverPage.addStyleTag({ content: `
      html, body { margin: 0; padding: 0; background: #0a1628; }
      .variant-cover {
        width: 210mm; height: 297mm; box-sizing: border-box;
        display: flex; align-items: center; justify-content: center;
        padding: 40mm 20mm;
        background: linear-gradient(160deg, #0a1628 0%, #112240 100%);
        border-bottom: none;
      }
      .variant-cover-inner { text-align: center; }
      .variant-cover-title { font-size: 42px; }
      .variant-cover-label { font-size: 11px; margin-bottom: 16px; }
    `});

    const coverPath = resolve(variantPdfDir, `_${v.slug}_cover.pdf`);
    await coverPage.pdf({
      path: coverPath,
      format: 'A4',
      printBackground: true,
      margin: { top: 0, bottom: 0, left: 0, right: 0 }
    });
    await coverPage.close();

    // --- Page 2+: Content (paginated) ---
    const contentPage = await browser.newPage();
    await contentPage.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
    await contentPage.emulateMediaType('print');
    await contentPage.setViewport({ width: 794, height: 1123 });

    await contentPage.evaluate(() => {
      const content = document.querySelector('.content');
      if (!content) return;
      document.body.innerHTML = '';
      const wrapper = document.createElement('div');
      wrapper.id = 'pdf-source';
      for (const child of Array.from(content.querySelectorAll('.section > *'))) {
        wrapper.appendChild(child);
      }
      document.body.appendChild(wrapper);
    });

    await contentPage.addStyleTag({ content: `
      html, body { margin: 0; padding: 0; background: #f8f4ef; }
      #pdf-source { padding: ${PAD_MM}mm; box-sizing: border-box; }
      h2 { margin-top: 0; }
      svg { max-width: 100%; height: auto; margin: 16px 0; padding: 16px; background: #fff; border: 1px solid #ddd; border-radius: 4px; }
    `});

    await paginate(contentPage, `${slug}/variants/${v.slug}`);

    const contentPath = resolve(variantPdfDir, `_${v.slug}_content.pdf`);
    await contentPage.pdf({
      path: contentPath,
      format: 'A4',
      printBackground: true,
      margin: { top: 0, bottom: 0, left: 0, right: 0 }
    });
    await contentPage.close();

    // Merge cover + content
    execSync(`pdfunite "${coverPath}" "${contentPath}" "${variantPdfPath}"`);
    execSync(`rm "${coverPath}" "${contentPath}"`);

    allVariantPdfs.push(variantPdfPath);
  }

  console.log(`  Generated ${allVariantPdfs.length} individual variant PDFs`);

  // Combined library PDF (rulebook + all variants)
  const skipLibrary = ['nukes'];
  if (allVariantPdfs.length > 0 && !skipLibrary.includes(slug)) {
    const combinedPath = resolve(gameDir, 'pdf', `${slug}-variant-library-v${version}.pdf`);
    const rulebookPdf = resolve(gameDir, 'pdf', `${slug}-rulebook.pdf`);
    const libraryParts = existsSync(rulebookPdf)
      ? [rulebookPdf, ...allVariantPdfs]
      : allVariantPdfs;
    execSync(`pdfunite ${libraryParts.map(p => `"${p}"`).join(' ')} "${combinedPath}"`);
    const totalPages = parseInt(
      execSync(`pdfinfo "${combinedPath}" | grep Pages | awk '{print $2}'`).toString().trim()
    );
    console.log(`  Generated ${slug}/pdf/${slug}-variant-library-v${version}.pdf (${totalPages} pages)`);
    const stableLibraryPath = resolve(gameDir, 'pdf', `${slug}-variant-library.pdf`);
    copyFileSync(combinedPath, stableLibraryPath);
  }
}

// --- Component hub game PDF generation (content/games/{game}/) ---
for (const slug of slugs) {
  const gameDir = resolve(GAMES_DIR, slug);
  const src = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(src);
  if (meta.hub_type !== 'component') continue;

  const gamesDir = resolve(gameDir, 'content/games');
  if (!existsSync(gamesDir)) continue;

  const gameSlugs = listComponentGames(gamesDir).map(g => g.slug);

  const gamePdfDir = resolve(gameDir, 'pdf/games');
  mkdirSync(gamePdfDir, { recursive: true });

  console.log(`  Generating ${gameSlugs.length} game PDFs for component hub ${slug}...`);

  for (const gameSlug of gameSlugs) {
    const htmlPath = resolve(DIST_DIR, slug, 'games', gameSlug, 'index.html');
    if (!existsSync(htmlPath)) {
      console.warn(`    Skipping game ${gameSlug} — no built HTML`);
      continue;
    }

    const gamePdfPath = resolve(gamePdfDir, `${gameSlug}.pdf`);

    // Cover page
    const coverPage = await browser.newPage();
    await coverPage.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
    await coverPage.emulateMediaType('print');
    await coverPage.setViewport({ width: 794, height: 1123 });
    await coverPage.evaluate(() => {
      const cover = document.querySelector('.variant-cover');
      if (!cover) return;
      document.body.innerHTML = '';
      document.body.appendChild(cover);
    });
    await coverPage.addStyleTag({ content: `
      html, body { margin: 0; padding: 0; background: #0a1628; }
      .variant-cover {
        width: 210mm; height: 297mm; box-sizing: border-box;
        display: flex; align-items: center; justify-content: center;
        padding: 40mm 20mm;
        background: linear-gradient(160deg, #0a1628 0%, #112240 100%);
        border-bottom: none;
      }
      .variant-cover-inner { text-align: center; }
      .variant-cover-title { font-size: 42px; }
      .variant-cover-label { font-size: 11px; margin-bottom: 16px; }
    `});
    const coverPath = resolve(gamePdfDir, `_${gameSlug}_cover.pdf`);
    await coverPage.pdf({ path: coverPath, format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
    await coverPage.close();

    // Content pages
    const contentPath = resolve(gamePdfDir, `_${gameSlug}_content.pdf`);
    const opts = { bg: '#f8f4ef', css: '', outPath: contentPath, version: meta.version || '0.0.0', slug, firstPublished: '', stripSelectors: [] };
    try {
      await generateMultiPage(browser, htmlPath, '.content', opts);
      execSync(`pdfunite "${coverPath}" "${contentPath}" "${gamePdfPath}"`);
      execSync(`rm "${coverPath}" "${contentPath}"`);
    } catch (e) {
      console.warn(`    Failed to generate PDF for ${gameSlug}: ${e.message}`);
      execSync(`rm -f "${coverPath}" "${contentPath}"`);
    }
  }

  console.log(`  Generated game PDFs for ${slug}`);
}

// --- Sub-page PDF generation (content/{section}/*.md — RPGs etc.) ---
for (const slug of slugs) {
  const gameDir = resolve(GAMES_DIR, slug);
  const contentDir = resolve(gameDir, 'content');
  const src = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(src);

  const skipDirs = new Set(['variants', 'games']);
  const subdirs = readdirSync(contentDir, { withFileTypes: true })
    .filter(d => d.isDirectory() && !skipDirs.has(d.name));
  if (subdirs.length === 0) continue;

  let totalGenerated = 0;

  for (const subdir of subdirs) {
    const sectionPdfDir = resolve(gameDir, 'pdf', subdir.name);
    mkdirSync(sectionPdfDir, { recursive: true });

    const dirPath = resolve(contentDir, subdir.name);
    const files = readdirSync(dirPath).filter(f => f.endsWith('.md'));

    for (const file of files) {
      const pageSlug = file.replace('.md', '');
      const htmlPath = resolve(DIST_DIR, slug, subdir.name, pageSlug, 'index.html');
      if (!existsSync(htmlPath)) continue;

      const pdfPath = resolve(sectionPdfDir, `${pageSlug}.pdf`);
      const opts = { bg: '#f8f4ef', css: '', outPath: pdfPath, version: meta.version || '0.0.0', slug, firstPublished: '', stripSelectors: [] };
      try {
        await generateMultiPage(browser, htmlPath, '.content', opts);
        totalGenerated++;
      } catch (e) {
        console.warn(`    Failed: ${subdir.name}/${pageSlug}: ${e.message}`);
      }
    }
  }

  // Generated data pages (js/rpg-data-pages.mjs): records kept only as JSON,
  // printed so a hub's complete PDF carries its spells, bestiary and tables
  const dataPages = rpgDataPages(ROOT, slug);
  const dataPdfDir = resolve(gameDir, 'pdf', 'data');
  // Cleared first: a category that no longer gets a page must not leave a PDF to upload
  rmSync(dataPdfDir, { recursive: true, force: true });
  if (dataPages.length > 0) {
    mkdirSync(dataPdfDir, { recursive: true });
    for (const page of dataPages) {
      const htmlPath = resolve(DIST_DIR, slug, 'data', page.slug, 'index.html');
      if (!existsSync(htmlPath)) continue;
      const pdfPath = resolve(dataPdfDir, `${page.slug}.pdf`);
      const opts = { bg: '#f8f4ef', css: '', outPath: pdfPath, version: meta.version || '0.0.0', slug, firstPublished: '', stripSelectors: [] };
      try {
        await generateMultiPage(browser, htmlPath, '.content', opts);
        totalGenerated++;
      } catch (e) {
        console.warn(`    Failed: data/${page.slug}: ${e.message}`);
      }
    }
  }

  if (totalGenerated > 0) {
    console.log(`  Generated ${totalGenerated} sub-page PDFs for ${slug}`);

    // Generate consolidated library PDF from all sub-page PDFs
    // Order: hub rulebook first, then sub-pages in hub link order (not alphabetical)
    const allSubPdfs = [];
    const rulebookPdf = resolve(gameDir, 'pdf', `${slug}-rulebook.pdf`);
    if (existsSync(rulebookPdf)) allSubPdfs.push(rulebookPdf);

    // Derive page order from hub markdown links
    const hubSrc = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
    const linkOrder = [...hubSrc.matchAll(/\(rules\/([a-z0-9-]+)\/\)/g)].map(m => m[1]);

    for (const subdir of subdirs) {
      const sectionPdfDir = resolve(gameDir, 'pdf', subdir.name);
      if (!existsSync(sectionPdfDir)) continue;
      const available = readdirSync(sectionPdfDir).filter(f => f.endsWith('.pdf'));
      const ordered = linkOrder
        .map(slug => available.find(f => f === `${slug}.pdf`))
        .filter(Boolean);
      const remaining = available.filter(f => !ordered.includes(f)).sort();
      for (const p of [...ordered, ...remaining]) allSubPdfs.push(resolve(sectionPdfDir, p));
    }
    // Data pages last, in manifest order: they are the reference behind the rules
    for (const page of dataPages) {
      const p = resolve(gameDir, 'pdf', 'data', `${page.slug}.pdf`);
      if (existsSync(p)) allSubPdfs.push(p);
    }
    if (allSubPdfs.length > 1) {
      const version = meta.version || '0.0.0';
      const libraryPath = resolve(gameDir, 'pdf', `${slug}-complete-v${version}.pdf`);
      execSync(`pdfunite ${allSubPdfs.map(p => `"${p}"`).join(' ')} "${libraryPath}"`);
      const stablePath = resolve(gameDir, 'pdf', `${slug}-complete.pdf`);
      copyFileSync(libraryPath, stablePath);
      const pages = parseInt(execSync(`pdfinfo "${libraryPath}" | grep Pages | awk '{print $2}'`).toString().trim());
      console.log(`  Generated ${slug}/pdf/${slug}-complete-v${version}.pdf (${pages} pages)`);
    }
  }
}

// --- Consolidated library PDFs for component hubs ---
for (const slug of slugs) {
  const gameDir = resolve(GAMES_DIR, slug);
  const src = readFileSync(resolve(gameDir, 'content/rulebook.md'), 'utf8');
  const { data: meta } = matter(src);
  if (meta.hub_type !== 'component') continue;

  const gamePdfDir = resolve(gameDir, 'pdf/games');
  if (!existsSync(gamePdfDir)) continue;

  const gamePdfs = readdirSync(gamePdfDir).filter(f => f.endsWith('.pdf') && !f.startsWith('_')).sort();
  if (gamePdfs.length === 0) continue;

  const version = meta.version || '0.0.0';
  const rulebookPdf = resolve(gameDir, 'pdf', `${slug}-rulebook.pdf`);
  const allPaths = existsSync(rulebookPdf)
    ? [rulebookPdf, ...gamePdfs.map(f => resolve(gamePdfDir, f))]
    : gamePdfs.map(f => resolve(gamePdfDir, f));
  const libraryPath = resolve(gameDir, 'pdf', `${slug}-complete-v${version}.pdf`);
  execSync(`pdfunite ${allPaths.map(p => `"${p}"`).join(' ')} "${libraryPath}"`);
  const stablePath = resolve(gameDir, 'pdf', `${slug}-complete.pdf`);
  copyFileSync(libraryPath, stablePath);
  const pages = parseInt(execSync(`pdfinfo "${libraryPath}" | grep Pages | awk '{print $2}'`).toString().trim());
  console.log(`  Generated ${slug}/pdf/${slug}-complete-v${version}.pdf (${pages} pages)`);
}

await browser.close();
// Pages known to clip are listed in pdf-clip-baseline.json with the reason.
// They are reported but do not fail the run; any other clipped page does. A
// listed page that no longer clips is reported so the list only ever shrinks.
// A single-game run (--game) only judges the pages it generated.
const BASELINE_PATH = resolve(ROOT, 'pdf-clip-baseline.json');
const baseline = existsSync(BASELINE_PATH) ? JSON.parse(readFileSync(BASELINE_PATH, 'utf8')) : {};
const clippedLabels = new Set(clipped.map(c => c.label));
const unexpected = clipped.filter(c => !baseline[c.label]);
if (clipped.length) {
  console.error(`\n${clipped.length} page(s) clipped: content was lost from these PDFs.`);
  for (const c of clipped) {
    const known = baseline[c.label] ? ' (baselined)' : '';
    console.error(`  ${c.label} page ${c.page} (${c.overflowPx}px)${known}`);
  }
}
const cleared = Object.keys(baseline).filter(label =>
  !clippedLabels.has(label) && (!targetSlug || label.startsWith(`${targetSlug}/`)));
if (cleared.length) {
  console.log(`\nNo longer clipped; remove from pdf-clip-baseline.json:`);
  for (const label of cleared) console.log(`  ${label}`);
}
if (unexpected.length) process.exitCode = 1;
console.log('PDF generation complete.');
