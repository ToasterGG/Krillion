import fs from 'node:fs';
const T = ["plankton","tooclever","schooler","rare","deepcut","krillion"];
let code = `const TL=${JSON.stringify(T)};
function n(id,text,r){const out=[];["P","T","S","R","D","K"].forEach((t,l)=>{const list=r[t]||[];for(const o of list){let d,als; if(Array.isArray(o)){d=o[0];als=o.slice(1);}else{d=o;als=[];} const q={answer:d,tier:TL[l]}; if(als.length) q.aliases=als; out.push(q);}}); return {id,text,answers:out};}
`;
const vars = ['Ze','Qe','$e','Xe','_e','ea','aa','ra','ia','oa','na','ta','la','sa','ua'];
for (const v of vars) code += `var ${v}=${fs.readFileSync('/tmp/bank_'+v+'.txt','utf8')};\n`;
code += `export const all=[${vars.map(v=>'...'+v).join(',')}];\n`;
fs.writeFileSync('/tmp/bank.mjs', code);
const m = await import('/tmp/bank.mjs');
const out = m.all.map(p=>({id:p.id,text:p.text,tiers:Object.fromEntries(T.map(t=>[t,p.answers.filter(a=>a.tier===t).length])),total:p.answers.length,answers:p.answers}));
fs.writeFileSync('/tmp/bank.json', JSON.stringify(out,null,1));
console.log('puzzles',out.length,'answers',out.reduce((s,p)=>s+p.total,0));
for(const p of out) console.log(p.id.padEnd(20), String(p.total).padStart(4), p.text);
