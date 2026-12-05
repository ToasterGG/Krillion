// Extract the current puzzle bank from the bundled HTML into JSON.
import fs from 'node:fs';
const HTML = process.argv[2] || 'jlSQ5K1m_ScyVFaCPHHpnRIl8pkr2xUbeyb0dTrMKd4.html';
const T = ["plankton","tooclever","schooler","rare","deepcut","krillion"];
const src = fs.readFileSync(HTML,'utf8');
const lines = src.split('\n');
const line = lines.find(l => l.includes('var Ze=[n("geo-country"'));
if (!line) throw new Error('bank not found');
let code = `const TL=${JSON.stringify(T)};
function n(id,text,r){const out=[];["P","T","S","R","D","K"].forEach((t,l)=>{const list=r[t]||[];for(const o of list){let d,als;if(Array.isArray(o)){d=o[0];als=o.slice(1);}else{d=o;als=[];}const q={answer:d,tier:TL[l]};if(als.length)q.aliases=als;out.push(q);}});return {id,text,answers:out};}\n`;
const m = line.match(/var Ze=\[/);
// Slice from "var Ze=[" to the closing of the aggregate "...ua];" and rewrite declarations
const start = line.indexOf('var Ze=[');
const end = line.indexOf('];', line.indexOf('var ae=[')) + 2;
let block = line.slice(start, end);
// Strip the aggregate statement, keep declarations
block = block.replace(/var ae=\[[^\]]*\];?\s*$/, '');
block = block.replace(/var ([A-Za-z$_]+)=/g, 'const $1 = ');
code += block + '\nexport const all = [' + ['Ze','Qe','$e','Xe','_e','ea','aa','ra','ia','oa','na','ta','la','sa','ua'].map(v=>'...'+v).join(',') + '];\n';
fs.writeFileSync('/tmp/bank_extract.mjs', code);
const mod = await import('/tmp/bank_extract.mjs?' + Date.now());
const out = mod.all.map(p => ({ id: p.id, text: p.text, answers: p.answers }));
fs.writeFileSync('data/puzzles.json', JSON.stringify(out, null, 1) + '\n');
console.log('wrote data/puzzles.json:', out.length, 'prompts,', out.reduce((s,p)=>s+p.answers.length,0), 'answers');
