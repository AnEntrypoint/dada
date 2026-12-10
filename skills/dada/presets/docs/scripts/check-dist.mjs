// Verify the committed dist/ export: every page present, one h1, no private strings, deploy config, local links resolve.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {load} from 'cheerio';
import {pages, route, renderBody} from './render.mjs';
const html = file => fs.readFileSync(path.join('dist', file), 'utf8');
const errors = [];
const need = (ok, msg) => { if (!ok) errors.push(msg); };
const json = file => JSON.parse(fs.readFileSync(file, 'utf8'));
const rv = json('vercel.json'), dv = json('dist/vercel.json'), fl = json('fluid.json');
need(rv.framework === null && rv.outputDirectory === 'dist' && rv.cleanUrls === true && rv.fluid === true, 'root vercel.json');
need(dv.framework === null && dv.outputDirectory === '.', 'dist/vercel.json');
need(fl.static_dir === 'dist' && JSON.stringify(fl.routes) === JSON.stringify([{pattern: '/', target: 'static'}]), 'fluid.json');
need(!fs.existsSync('next.config.js') && !fs.existsSync('next.config.mjs'), 'no framework config at the repo root');
need(!('next' in (json('package.json').dependencies || {})) && !('next' in (json('package.json').devDependencies || {})), 'root package.json has no framework dependency');
const ids = new Map();
let links = 0;
for (const page of pages) {
  const file = route(page.file);
  need(fs.existsSync(path.join('dist', file)), 'missing ' + file);
  if (!fs.existsSync(path.join('dist', file))) continue;
  const text = html(file);
  const $ = load(text);
  need($('article h1').length === 1, file + ': one h1');
  need($('meta[name=robots]').attr('content') === 'noindex, nofollow', file + ': robots');
  need($('link[rel=icon]').length >= 1, file + ': favicon');
  need($('a[aria-current=page]').length === 1, file + ': current page marker');
  need($('article').text().replace(/\s+/g, ' ').trim() === renderBody(page.file).text, file + ': body parity with Markdown');
  need(!/AUTHEO-PLANNING|FINAL DOCS|github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----/.test(text), file + ': private pattern');
  ids.set(file, new Set($('[id]').toArray().map(e => $(e).attr('id'))));
  for (const el of $('a[href]').toArray()) {
    const href = $(el).attr('href');
    if (/^(?:[a-z]+:|\/\/)/i.test(href)) continue;
    const [p, frag] = href.split('#');
    const target = p === '' ? file : p.startsWith('/') ? p.slice(1) || 'index.html' : path.posix.normalize(path.posix.join(path.posix.dirname(file), p));
    links++;
    if (!fs.existsSync(path.join('dist', target))) { errors.push(file + ' -> missing ' + href); continue; }
    if (frag && target.endsWith('.html')) { const set = ids.get(target) || new Set(load(html(target))('[id]').toArray().map(e => load(html(target))(e).attr('id'))); need(set.has(decodeURIComponent(frag)), file + ' -> missing fragment ' + href); }
  }
}
for (const f of ['docs.js', 'search-index.json', 'favicon.svg', 'assets/platform-map.svg']) need(fs.existsSync(path.join('dist', f)), 'missing dist/' + f);
const idx = json('dist/search-index.json');
need(idx.length === pages.length, 'search index covers every page');
assert.deepEqual(errors, [], errors.slice(0, 20).join('\n'));
console.log(JSON.stringify({pages: pages.length, localLinks: links, failures: 0}, null, 2));
