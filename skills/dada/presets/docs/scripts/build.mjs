// Build the documentation site: Markdown -> data -> Next.js static export -> committed dist/.
//   node scripts/build.mjs
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
const run = (cmd, args, cwd) => execFileSync(cmd, args, {cwd, stdio: 'inherit', shell: process.platform === 'win32'});
run('node', ['scripts/prebuild-web.mjs'], '.');
run('npx', ['next', 'build'], 'web');
const out = path.resolve('web/out');
if (!fs.existsSync(path.join(out, 'index.html'))) throw Error('web/out/index.html missing');
fs.mkdirSync('dist', {recursive: true});
for (const entry of fs.readdirSync('dist')) fs.rmSync(path.join('dist', entry), {recursive: true, force: true});
fs.cpSync(out, 'dist', {recursive: true});
fs.writeFileSync('dist/vercel.json', JSON.stringify({framework: null, installCommand: '', buildCommand: '', outputDirectory: '.', cleanUrls: true, fluid: true}, null, 2) + '\n');
console.log('Wrote dist/ (' + fs.readdirSync('dist').length + ' entries). Commit it with the source.');
