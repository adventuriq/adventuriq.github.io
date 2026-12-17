// Ajusta las anclas (#...) de los enlaces de las páginas en inglés.
// Los títulos traducidos generan anclas nuevas; este script empareja los títulos
// de cada página ES/EN por posición y reescribe las anclas en i18n/en.
// Uso: node scripts/i18n/fix_anchors.mjs [--write]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import GithubSlugger from 'github-slugger';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const ES = path.join(ROOT, 'docs');
const EN = path.join(ROOT, 'i18n/en/docusaurus-plugin-content-docs/current');
const WRITE = process.argv.includes('--write');

const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
  e.isDirectory() ? walk(path.join(d, e.name)) : /\.mdx?$/.test(e.name) ? [path.join(d, e.name)] : []);

function headings(src) {
  const slugger = new GithubSlugger();
  const out = [];
  let fence = false;
  for (const line of src.replace(/\r\n/g, '\n').split('\n')) {
    if (/^\s*(```|~~~)/.test(line)) { fence = !fence; continue; }
    if (fence) continue;
    const m = /^(#{1,6})\s+(.*?)\s*#*\s*$/.exec(line);
    if (!m) continue;
    let t = m[2];
    const ex = /\s*\{#([^}]+)\}\s*$/.exec(t);
    if (ex) { out.push(ex[1]); continue; }
    t = t.replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*_`]/g, '').replace(/<[^>]+>/g, '');
    out.push(slugger.slug(t));
  }
  return out;
}

const rels = walk(ES).map((f) => path.relative(ES, f).split(path.sep).join('/'));
const map = {};      // rel -> { esSlug: enSlug }
const routeToRel = {};
for (const rel of rels) {
  const es = fs.readFileSync(path.join(ES, rel), 'utf8');
  const fm = /^---\r?\n([\s\S]*?)\r?\n---/.exec(es);
  const slug = fm && /^slug:\s*(\S+)/m.exec(fm[1]);
  let route = '/' + rel.replace(/\.mdx?$/, '').replace(/(^|\/)index$/, '');
  if (slug) route = slug[1].startsWith('/') ? slug[1] : path.posix.join(path.posix.dirname(route), slug[1]);
  routeToRel[route.replace(/\/$/, '') || '/'] = rel;
  const enPath = path.join(EN, rel);
  if (!fs.existsSync(enPath)) continue;
  const a = headings(es), b = headings(fs.readFileSync(enPath, 'utf8'));
  if (a.length !== b.length) { console.log(`AVISO títulos distintos en ${rel}: ES ${a.length} / EN ${b.length}`); continue; }
  map[rel] = Object.fromEntries(a.map((s, i) => [s, b[i]]));
}

let changed = 0, unresolved = 0, same = 0;
for (const rel of rels) {
  const enPath = path.join(EN, rel);
  if (!fs.existsSync(enPath)) continue;
  const src = fs.readFileSync(enPath, 'utf8');
  const out = src.replace(/(\]\()([^)\s#]*)#([^)\s]+)(\))/g, (all, a, target, anchor, z) => {
    if (/^[a-z]+:\/\//i.test(target)) return all;
    let trel;
    if (target === '') trel = rel;
    else if (target.startsWith('/')) trel = routeToRel[target.replace(/\/$/, '') || '/'];
    else if (/\.mdx?$/.test(target)) trel = path.posix.normalize(path.posix.join(path.posix.dirname(rel), target));
    else {
      const base = path.posix.normalize(path.posix.join(path.posix.dirname(rel), target));
      trel = [base + '.md', base + '/index.md', base + '.mdx'].find((c) => rels.includes(c));
    }
    let dec = anchor; try { dec = decodeURIComponent(anchor); } catch {}
    const m = trel && map[trel];
    if (!m || !(dec in m)) {
      if (m && Object.values(m).includes(dec)) { same++; return all; }
      unresolved++; console.log(`SIN RESOLVER ${rel}: (${target}#${anchor}) -> ${trel || '?'}`); return all;
    }
    if (m[dec] === dec) { same++; return all; }
    changed++;
    return `${a}${target}#${m[dec]}${z}`;
  });
  if (WRITE && out !== src) fs.writeFileSync(enPath, out);
}
console.log(`\nAnclas cambiadas: ${changed} · ya correctas: ${same} · sin resolver: ${unresolved}${WRITE ? '' : '  (simulación: añade --write para aplicar)'}`);
