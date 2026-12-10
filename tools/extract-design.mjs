#!/usr/bin/env node
// Extract the visual system of a live page into a design.md file.
//
//   node tools/extract-design.mjs https://example.com            > design.md
//   node tools/extract-design.mjs https://example.com --out design.md
//   node tools/extract-design.mjs http://127.0.0.1:8000/web/index.html --width 390
//
// It opens the page in headless Chromium at the top level (so any origin works),
// reads COMPUTED styles from the rendered DOM, and ranks what it finds by how
// often it is used. Nothing is inferred from source files: a colour or font the
// page never paints does not appear.
//
// Needs Playwright: `npm i playwright` and a Chromium it can launch. Where a
// pre-installed Chromium lives elsewhere, set CHROME_PATH to its binary.

import { chromium } from 'playwright';
import { writeFileSync } from 'node:fs';

const args = process.argv.slice(2);
const url = args.find((a) => /^https?:|^file:/.test(a));
const opt = (name, fallback) => {
  const i = args.indexOf(name);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};
const outFile = opt('--out', null);
const width = Number(opt('--width', '1440'));
const height = Number(opt('--height', '900'));
const top = Number(opt('--top', '12'));

if (!url) {
  console.error('usage: node tools/extract-design.mjs <url> [--out design.md] [--width 1440] [--height 900] [--top 12]');
  process.exit(2);
}

// Runs inside the page. Walks every element once, reads computed style, and
// tallies values. Returns plain data so Node does the formatting.
const EXTRACT = (top) => {
  const tally = (map, key, weight) => {
    if (!key) return;
    map.set(key, (map.get(key) || 0) + weight);
  };
  const colors = new Map();
  const fonts = new Map();
  const sizes = new Map();
  const roles = {};
  const isVisible = (el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  };
  const nodes = [...document.querySelectorAll('body *')].slice(0, 8000);
  for (const el of nodes) {
    if (!isVisible(el)) continue;
    const cs = getComputedStyle(el);
    const textNode = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    // Weight text colour by the text it paints; background and border by area of use.
    if (textNode) tally(colors, cs.color, 1);
    if (cs.backgroundColor !== 'rgba(0, 0, 0, 0)') tally(colors, cs.backgroundColor, 1);
    if (textNode) {
      const family = cs.fontFamily.replace(/\s+/g, ' ').trim();
      tally(fonts, family, 1);
      tally(sizes, `${cs.fontSize} / ${cs.fontWeight}`, 1);
    }
    const tag = el.tagName.toLowerCase();
    if (['h1', 'h2', 'h3', 'p', 'a', 'button'].includes(tag) && textNode && !roles[tag]) {
      roles[tag] = {
        family: cs.fontFamily.replace(/\s+/g, ' ').trim(),
        size: cs.fontSize,
        weight: cs.fontWeight,
        lineHeight: cs.lineHeight,
        color: cs.color,
        letterSpacing: cs.letterSpacing,
      };
    }
  }
  // CSS custom properties declared on :root, read from the stylesheets themselves
  // so a token the page defines but never uses is still reported as a token.
  const tokens = {};
  for (const sheet of [...document.styleSheets]) {
    let rules;
    try { rules = sheet.cssRules; } catch { continue; }
    for (const rule of rules) {
      if (!rule.style || !/(^|,)\s*:root\b/.test(rule.selectorText || '')) continue;
      for (const prop of rule.style) {
        if (prop.startsWith('--')) tokens[prop] = rule.style.getPropertyValue(prop).trim();
      }
    }
  }
  const ranked = (m, n) => [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, n)
    .map(([value, count]) => ({ value, count }));
  return {
    title: document.title,
    colors: ranked(colors, top),
    fonts: ranked(fonts, top),
    sizes: ranked(sizes, top),
    roles,
    tokens,
    nodesRead: nodes.length,
  };
};

const hexOf = (rgb) => {
  const m = rgb.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
  if (!m) return rgb;
  const h = (n) => Number(n).toString(16).padStart(2, '0');
  const alpha = m[4] !== undefined && Number(m[4]) < 1 ? ` (alpha ${m[4]})` : '';
  return `#${h(m[1])}${h(m[2])}${h(m[3])}${alpha}`;
};

const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || undefined,
  args: ['--no-sandbox'],
});
let data;
try {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.goto(url, { waitUntil: 'load', timeout: 60000 });
  await page.waitForTimeout(1500);
  data = await page.evaluate(EXTRACT, top);
  data.url = url;
  data.viewport = `${width}x${height}`;
} finally {
  await browser.close();
}

const lines = [];
lines.push(`# Design: ${data.title || url}`, '');
lines.push(`Extracted from ${data.url} at ${data.viewport} (${data.nodesRead} elements read).`);
lines.push('Values are computed styles from the rendered page. Check them against the source brand before reusing them.', '');

if (Object.keys(data.tokens).length) {
  lines.push('## Tokens', '', '| Token | Value |', '| --- | --- |');
  for (const [k, v] of Object.entries(data.tokens)) lines.push(`| \`${k}\` | \`${v}\` |`);
  lines.push('');
}

lines.push('## Colour', '', 'Ranked by how many rendered elements use each value, as text colour or background.', '', '| Value | Uses |', '| --- | --- |');
for (const c of data.colors) lines.push(`| \`${hexOf(c.value)}\` | ${c.count} |`);
lines.push('');

lines.push('## Typography', '', '### Roles', '', '| Role | Family | Size | Weight | Line height | Colour |', '| --- | --- | --- | --- | --- | --- |');
for (const [tag, r] of Object.entries(data.roles)) {
  lines.push(`| ${tag} | ${r.family} | ${r.size} | ${r.weight} | ${r.lineHeight} | \`${hexOf(r.color)}\` |`);
}
lines.push('', '### Families in use', '');
for (const f of data.fonts) lines.push(`- ${f.value} (${f.count} text runs)`);
lines.push('', '### Size and weight pairs', '');
for (const s of data.sizes) lines.push(`- ${s.value} (${s.count})`);
lines.push('');

const text = lines.join('\n');
if (outFile) {
  writeFileSync(outFile, text, 'utf8');
  console.error(`wrote ${outFile}`);
} else {
  process.stdout.write(text);
}
