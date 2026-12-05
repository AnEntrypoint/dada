// Render every Markdown page to HTML and write the data the Next.js app reads.
//   node scripts/prebuild-web.mjs
import fs from 'node:fs';
import {manifest, pages, route, renderBody} from './render.mjs';
const out = 'web/data/docs.json';
const rendered = pages.map(p => {
  const body = renderBody(p.file);
  return {file: p.file, route: route(p.file), title: p.title, reviewed: p.reviewed || null, html: body.html, headings: body.headings.filter(h => h.level === 2 || h.level === 3), text: body.text};
});
fs.mkdirSync('web/data', {recursive: true});
fs.writeFileSync(out, JSON.stringify({groups: manifest.groups.map(g => ({title: g.title, pages: g.pages.map(p => ({file: p.file, title: p.title, route: route(p.file)}))})), pages: rendered.map(({text, ...r}) => r)}));
fs.mkdirSync('web/public/assets', {recursive: true});
fs.writeFileSync('web/public/search-index.json', JSON.stringify(rendered.map(p => ({title: p.title, path: p.route, text: p.text}))));
fs.copyFileSync('web/assets-src/platform-map.svg', 'web/public/assets/platform-map.svg');
fs.copyFileSync('web/assets-src/favicon.svg', 'web/public/favicon.svg');
console.log('Prepared ' + rendered.length + ' pages for the Next.js build.');
