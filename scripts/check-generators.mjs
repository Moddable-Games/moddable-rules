#!/usr/bin/env node
/**
 * Every table a generator recipe names must be exactly one table.
 *
 * moddable-tools rolled its oracle recipes from table ids alone, and took the
 * first table with that id. Starforged has four tables called first_look (for
 * characters, creatures, settlements and starships), so a creature encounter
 * described a person's first look, a starship encounter rolled a settlement's
 * initial contact, and a settlement introduction rolled a faction's projects.
 * Every roll succeeded, and none of them was the table meant.
 *
 * A recipe in `generators.<name>.tables` (and in each of its `variants`
 * options) names a table by id, and adds `category` or `page` where the id
 * alone is not enough. This refuses any reference that matches no table, or
 * more than one. The tables are gathered the way js/build-api.mjs gathers them
 * for oracles.json: the hub's oracles/ files, then its manifest's table
 * categories, each table tagged with the category it came from.
 */

import { readFileSync, readdirSync, existsSync } from 'fs';
import { resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const GAMES = resolve(ROOT, 'games');

const errors = [];
let checked = 0;

function hubTables(slug, manifest) {
  const tables = [];
  const oraclesDir = resolve(GAMES, slug, 'oracles');
  if (existsSync(oraclesDir)) {
    for (const file of readdirSync(oraclesDir).filter(f => f.endsWith('.json') && f !== 'schema.json')) {
      const data = JSON.parse(readFileSync(resolve(oraclesDir, file), 'utf8'));
      for (const table of data.tables || []) tables.push({ ...table, category: file.replace('.json', '') });
    }
  }
  const dataBase = resolve(ROOT, manifest.dataPath || `games/${slug}/data/`);
  for (const category of manifest.categories || []) {
    if (category.dataType !== 'table') continue;
    const path = resolve(dataBase, category.file);
    if (!existsSync(path)) continue;
    const data = JSON.parse(readFileSync(path, 'utf8'));
    for (const table of data.tables || []) tables.push({ ...table, category: category.id });
  }
  return tables;
}

function checkReference(slug, where, entry, tables) {
  const ref = typeof entry === 'string' ? { table: entry } : entry;
  if (!ref || typeof ref.table !== 'string') {
    errors.push(`${slug}: ${where} has a table reference without a table id`);
    return;
  }
  const matches = tables.filter(t =>
    t.id === ref.table &&
    (ref.category === undefined || t.category === ref.category) &&
    (ref.page === undefined || t.page === ref.page));
  checked++;
  if (matches.length === 0) {
    errors.push(`${slug}: ${where} names table "${ref.table}"${ref.category ? ` in ${ref.category}` : ''}, which does not exist`);
  } else if (matches.length > 1) {
    const where_ = matches.map(t => t.category + (t.page ? `/${t.page}` : '')).join(', ');
    errors.push(`${slug}: ${where} names table "${ref.table}", which matches ${matches.length} tables (${where_}): add its category`);
  }
}

for (const slug of readdirSync(GAMES)) {
  const manifestPath = resolve(GAMES, slug, 'rpg-manifest.json');
  if (!existsSync(manifestPath)) continue;
  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'));
  const generators = manifest.generators || {};
  const recipes = Object.entries(generators).filter(([, g]) => Array.isArray(g.tables));
  if (!recipes.length) continue;
  const tables = hubTables(slug, manifest);

  for (const [name, recipe] of recipes) {
    for (const field of ['name', 'description']) {
      if (typeof recipe[field] !== 'string' || !recipe[field].trim()) {
        errors.push(`${slug}: generators.${name} needs a ${field}`);
      }
    }
    recipe.tables.forEach((entry, i) => checkReference(slug, `generators.${name}.tables[${i}]`, entry, tables));
    if (recipe.variants) {
      const { by, default: fallback, options } = recipe.variants;
      if (!by || !options || !(fallback in options)) {
        errors.push(`${slug}: generators.${name}.variants needs "by", "options" and a "default" that is one of the options`);
      }
      for (const [option, entries] of Object.entries(options || {})) {
        entries.forEach((entry, i) => checkReference(slug, `generators.${name}.variants.${option}[${i}]`, entry, tables));
      }
    }
    if (!recipe.tables.length && !recipe.variants) {
      errors.push(`${slug}: generators.${name} rolls no tables`);
    }
  }
}

if (errors.length) {
  console.error(`Generator recipes: ${errors.length} problem(s)\n`);
  for (const e of errors) console.error(`  ${e}`);
  process.exit(1);
}
console.log(`Generator recipes: all ${checked} table references name exactly one table`);
