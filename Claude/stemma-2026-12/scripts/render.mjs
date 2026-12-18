import fs from 'node:fs'; import { createRequire } from 'node:module';
const require = createRequire(process.env.EDITOR_JS || '/home/user/saktumiva2-editor/tests/js/package.json');
const { JSDOM } = require('jsdom');
const m = await import((process.env.EDITOR_APP || '/home/user/saktumiva2-editor/src/saktumiva_editor/app') + '/stemma.mjs');
const [file, out] = process.argv.slice(2);
const doc = new (new JSDOM('').window.DOMParser)().parseFromString(fs.readFileSync(file,'utf8'),'application/xml');
const r = m.findStemmata(doc);
const parts = r.stemmata.map(s => `<div style="display:inline-block;margin:10px;font:14px sans-serif"><div><b>${s.title.replace('Stemma 1 · ','')}</b></div>${m.renderSVG(m.layoutTree(s.tree.root), {lines:'straight', standalone:true})}</div>`);
fs.writeFileSync(out, `<html><body style="margin:0;background:#fff">${parts.join('')}</body></html>`);
