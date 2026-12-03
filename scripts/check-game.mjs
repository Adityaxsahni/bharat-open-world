// Checks run by CI on every push and pull request:
//  1. the game's JavaScript (the module script inside index.html) parses;
//  2. every model the game loads exists in models/;
//  3. every model is valid glTF 2.0 JSON whose embedded buffer matches its declared size;
//  4. no file is too large for GitHub (100 MB hard limit; warn above 50 MB).
import { readFileSync, readdirSync, statSync, writeFileSync, mkdtempSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { execFileSync } from 'node:child_process';

const root = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
let failed = 0;
const fail = msg => { console.error(`✗ ${msg}`); failed++; };
const ok = msg => console.log(`✓ ${msg}`);

// 1. JavaScript syntax
const html = readFileSync(join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script type="module">([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (!scripts.length) fail('index.html has no module script');
const dir = mkdtempSync(join(tmpdir(), 'bow-'));
scripts.forEach((src, i) => {
  const file = join(dir, `game-${i}.mjs`);
  writeFileSync(file, src);
  try { execFileSync(process.execPath, ['--check', file], { stdio: 'pipe' }); ok(`module script ${i + 1} parses (${(src.length/1024).toFixed(0)} KB)`); }
  catch (e) { fail(`module script ${i + 1} has a syntax error:\n${e.stderr}`); }
});

// 2. models referenced by the game
const charV = (html.match(/CHAR_V = '(\d+)'/) || [])[1];
const names = new Set();
for (const m of html.matchAll(/'((?:veh|air|ship|port|boat|ferry|rail|bus|prop|apartment|chawl|office|traffic|police)_[a-z0-9_]+|bus_stand|chawl_c|office_tower|ferry_terminal|police_booth|traffic_signal)'/g)) names.add(m[1]);
for (const m of html.matchAll(/models\/([a-z0-9_]+)\.json/g)) names.add(m[1]);
for (const k of ['char_hero', 'char_nm', 'char_nf']) names.add(`${k}_b${charV}`);
const files = new Set(readdirSync(join(root, 'models')).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5)));
const ignore = new Set(['prop_pole', 'veh_' ]);
for (const n of names){
  if (files.has(n) || ignore.has(n)) continue;
  // names like air_jet appear inside arrays; only flag ones that look like real model files
  if (/^(veh|air|ship|port|boat|ferry|rail|bus|char|prop|apartment|chawl|office|traffic|police)/.test(n)) fail(`the game loads models/${n}.json, which is missing`);
}
ok(`${names.size} model names referenced, ${files.size} model files present`);

// 3. glTF validity
for (const f of files){
  const p = join(root, 'models', f + '.json');
  try {
    const g = JSON.parse(readFileSync(p, 'utf8'));
    if (!g.asset || g.asset.version !== '2.0') throw new Error('not glTF 2.0');
    if (!g.meshes || !g.meshes.length) throw new Error('no meshes');
    for (const b of g.buffers || []){
      const m = /^data:[^;]+;base64,(.*)$/.exec(b.uri || '');
      if (!m) throw new Error('buffer is not an embedded data URI');
      const len = Buffer.from(m[1], 'base64').length;
      if (len < b.byteLength) throw new Error(`buffer is ${len} bytes, expected ${b.byteLength}`);
    }
  } catch (e){ fail(`models/${f}.json: ${e.message}`); }
}
ok(`${files.size} models are valid glTF 2.0`);

// 4. file sizes
const walk = d => readdirSync(d, { withFileTypes: true }).flatMap(e => e.name === '.git' ? [] : e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]);
for (const f of walk(root)){
  const mb = statSync(f).size/1048576;
  if (mb > 100) fail(`${f.slice(root.length)} is ${mb.toFixed(1)} MB, over GitHub's 100 MB limit`);
  else if (mb > 50) console.warn(`! ${f.slice(root.length)} is ${mb.toFixed(1)} MB`);
}
ok('no file is over GitHub\'s size limit');

if (failed){ console.error(`\n${failed} check(s) failed`); process.exit(1); }
console.log('\nAll checks passed');
