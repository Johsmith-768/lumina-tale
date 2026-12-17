// v0.9.50 step 2: move pure-literal item blocks (const IT={..} / Object.assign(IT,{..})) out of src/js into data/items.json.
// Each block becomes a named group; the code keeps its place and order: Object.assign(IT,ITJ.group). Run once.
const fs=require('fs'),acorn=require('/tmp/acn/node_modules/acorn');
const D=__dirname+'/../src/',O=fs.readFileSync(D+'order.txt','utf8').split('\n').filter(Boolean);
const F={};for(const f of O)F[f]=fs.readFileSync(D+f,'utf8');
const html=O.map(f=>F[f]).join(''),i0=html.indexOf('<script>')+8,i1=html.lastIndexOf('</script>');
const js=html.slice(i0,i1),ast=acorn.parse(js,{ecmaVersion:'latest'});
function val(n){switch(n.type){
 case'Literal':if(n.regex||typeof n.value==='bigint')throw 0;return n.value;
 case'UnaryExpression':if(n.operator==='-'&&n.argument.type==='Literal'&&typeof n.argument.value==='number')return -n.argument.value;throw 0;
 case'TemplateLiteral':if(n.expressions.length)throw 0;return n.quasis[0].value.cooked;
 case'ArrayExpression':return n.elements.map(e=>{if(!e)throw 0;return val(e)});
 case'ObjectExpression':{const o={};for(const p of n.properties){if(p.type!=='Property'||p.computed||p.method||p.kind!=='init'||p.shorthand)throw 0;const k=p.key.type==='Identifier'?p.key.name:String(p.key.value);if(k==='__proto__'||k in o)throw 0;o[k]=val(p.value)}return o}
 default:throw 0}}
const pure=n=>{try{const v=val(n);return JSON.stringify(v)===JSON.stringify(JSON.parse(JSON.stringify(v)))?v:null}catch(e){return null}};
const body=ast.body.length===1&&ast.body[0].type==='BlockStatement'?ast.body[0].body:ast.body;
// which src file does an offset (in html) fall in
const starts=[];let a=0;for(const f of O){starts.push([a,f]);a+=F[f].length}
const fileAt=p=>{let r=null;for(const[s,f]of starts)if(s<=p)r=[s,f];return r};
const out={},edits=[],cnt={};let kept=0,moved=0,items=0;
for(const st of body){let obj=null,isConst=false;
 if(st.type==='VariableDeclaration'&&st.declarations.length===1&&st.declarations[0].id.name==='IT'){obj=st.declarations[0].init;isConst=true}
 else if(st.type==='ExpressionStatement'&&st.expression.type==='CallExpression'){const c=st.expression;if(c.callee.type==='MemberExpression'&&c.callee.object.name==='Object'&&c.callee.property.name==='assign'&&c.arguments.length===2&&c.arguments[0].type==='Identifier'&&c.arguments[0].name==='IT')obj=c.arguments[1]}
 if(!obj||obj.type!=='ObjectExpression')continue;
 const v=pure(obj);if(!v){kept++;continue}
 const S=i0+obj.start,E=i0+obj.end,[fs0,f]=fileAt(S);if(E>fs0+F[f].length)throw'block spans files '+f;
 const base=f.replace(/^js\/\d+_/,'').replace(/\.js$/,'');cnt[base]=(cnt[base]||0)+1;const gname=base+(cnt[base]>1?'_'+cnt[base]:'');
 out[gname]=v;moved++;items+=Object.keys(v).length;
 edits.push({f,s:S-fs0,e:E-fs0,t:isConst?`Object.assign({},ITJ.${gname})`:`ITJ.${gname}`})}
for(const e of edits.sort((x,y)=>y.s-x.s))F[e.f]=F[e.f].slice(0,e.s)+e.t+F[e.f].slice(e.e);
// ITJ is declared right before const IT
const k='const IT=Object.assign({},ITJ.';const fd=O.find(f=>F[f].includes(k));
F[fd]=F[fd].replace(k,'const ITJ=/*@json:data/items.json*/{};\n'+k);
fs.mkdirSync(D+'data',{recursive:true});
// one item per line: easy to read and to diff
const J='{\n'+Object.entries(out).map(([g,o])=>` ${JSON.stringify(g)}:{\n`+Object.entries(o).map(([id,it])=>`  ${JSON.stringify(id)}:${JSON.stringify(it)}`).join(',\n')+'\n }').join(',\n')+'\n}\n';
JSON.parse(J);fs.writeFileSync(D+'data/items.json',J);
for(const f of O)fs.writeFileSync(D+f,F[f]);
console.log({moved,kept,items,groups:Object.keys(out).length});
