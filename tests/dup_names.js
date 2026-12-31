// two functions of the same name in the same scope: the later one silently replaces the earlier one (tlOpen in v0.99627 broke trading)
// node tests/dup_names.js index.html
const fs=require('fs');let ac;for(const p of['acorn','/tmp/node_modules/acorn','/home/claude/src/proj/node_modules/acorn'])try{ac=require(p);break}catch(e){}
const h=fs.readFileSync(process.argv[2]||'index.html','utf8');let bad=0;
for(const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g)){let t;try{t=ac.parse(m[1],{ecmaVersion:'latest',allowReturnOutsideFunction:true})}catch(e){continue}
 const walk=n=>{if(!n||typeof n!=='object')return;if(Array.isArray(n)){const s=new Map();for(const x of n)if(x&&x.type==='FunctionDeclaration'){if(s.has(x.id.name)){bad++;console.log('DUPLICATE',x.id.name)}s.set(x.id.name,1)}n.forEach(walk);return}for(const k in n)if(k!=='loc')walk(n[k])};walk(t)}
console.log('duplicate functions:',bad)
