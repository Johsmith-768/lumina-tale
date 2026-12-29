// the automatic sharpness (33_gfx_salon_guide.js) fed with frame times: stuck at 50 % in a trial, then calm. usage: node tests/t417_sharp.js [file]
const fs=require('fs');const s=fs.readFileSync(process.argv[2]||__dirname+'/../src/js/33_gfx_salon_guide.js','utf8').split('\n');
const at=p=>s.findIndex(l=>l.startsWith(p)),sg=s[at('const SG=')]+'\n'+s.slice(at('function sgStep'),at('function sgStep')+4).join('\n'),body=s.slice(at('{let fs=0,fn=0'),at('{let fs=0,fn=0')+4).join('\n');
let cb,t=1000;const G={};new Function('winOpen','requestAnimationFrame','document','me','performance','fpWarm','navigator','window','G','slowSave',`let FPSC=0,DMS=8,NOGLW=0,DRS=1,DRSP=0;${sg}\n${body}\nG.sg=SG;G.d=()=>DRS`)(()=>!!G.win,c=>cb=c,{hidden:false},{},{now:()=>t},()=>false,{},{},G,()=>{});
const go=(sec,ms,every,big)=>{const e=t+sec*1000;let i=0;while(t<e){t+=(every&&++i%every===0)?big:ms;cb(t)}return G.d()};
go(10,16.7);G.sg.m=8;G.sg.up=t-1000;for(let i=0;i<30&&!G.sg.on;i++)go(1,16.7,12,55);go(8,16.7);const on=G.sg.on;go(12,26,9,70);const low=G.d(),h=Math.round((G.sg.hold-t)/1000);const a=[go(30,16.7),go(30,16.7),go(60,16.7),go(80,16.7)];
console.log(JSON.stringify({trial:on,low,hold:h,after30s:a[0],after1m:a[1],after2m:a[2],after3m20:a[3]}));process.exit(on&&a[1]>=.72&&a[3]===1?0:1)
