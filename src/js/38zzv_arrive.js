/* ===== v0.99674 the first seconds in the town (owner's log v0.99672: 39 fps in the first 4 s, then 55).
   What was still made after the cover had opened, one a frame, whole: the 32 pictures of the statue's water (and the water drawn live until they were there), its 12 candles, the moving parts of the stalls, the Christmas tree, pieces of the flat ground.
   Now they join the list of 38zzm: written down on any other map 2 ms a frame, the heavy ones and every eighth picture of the water behind the cover, the rest afterwards in small steps. While a picture of the water is missing, the nearest one before it stands in. window.__noarr = the old way, for comparing. */
const ARR={S:0,k:'',H:null,L:null,J:null,j:null,n:0,w:0};
const arLsw=i=>({k:'lsw'+i+(GFX>0?1:0),x:8,y:-128,w:64,h:112,m:TSP,d(){const s=!!sqDone();g.scale(LSK,LSK);LSTAT.all(i/LSW*LSWT,s,16)}}),arCan=i=>({k:'lcan'+i,x:-84,y:-24,w:168,h:28,m:TSP,d(){g.scale(LSK,LSK);LSTAT.all(i/12*6.2832*160,!!sqDone(),8)}});
/* what the moving parts ask for, without painting anything */
function arAsk(f){const L=new Map(),B0=tsBake,g0=g;tsBake=function(k,x,y,w,h,d){if(!L.has(k))L.set(k,{k,x,y,w,h,d,m:TSP});return null};try{g=document.createElement('canvas').getContext('2d');f()}catch(e){}finally{tsBake=B0;g=g0;g.globalAlpha=1}return[...L.values()]}
function arList(){const S=tnScale(),k=S+'|'+(GFX>0?1:0)+(sqDone()?1:0)+(XMA?1:0);if(ARR.k!==k){ARR.k=k;ARR.S=S;ARR.J=null;const X=XMA?arAsk(()=>xmTree(0,0,0,0)):[],V=arAsk(()=>{for(const n in TSL)tsLive(n,700)}),W=[];for(const s of[8,4,2,1])for(let i=0;i<LSW;i+=s)if(!W.includes(i))W.push(i);
  const fk=NPC.find(n=>n.fk==='G');ARR.H=[...X,...(fk?arAsk(()=>fokSit(fk)):[]),...W.slice(0,4).map(arLsw),arCan(0)];ARR.L=[...W.slice(4).map(arLsw),...Array.from({length:11},(_,i)=>arCan(i+1)),...V,...vlPieces.map((p,i)=>({v:i,x:p[0],y:p[1],w:p[2],h:p[3],K:p[4],d:p[5]}))]}return ARR}
const arHas=j=>j.v!=null?!!VGC[j.v]:(e=>!!e&&e.S===ARR.S)(j.m.get(j.k));
function arNext(hard){const A=arList();return A.H.find(j=>!arHas(j))||(hard?null:A.L.find(j=>!arHas(j)))}
/* one picture up to a moment; true = ready */
function arMake(j,until){const sm=SHM;try{if(ARR.j!==j||!ARR.J){ARR.j=j;SHM=j.v!=null||/^(lsw|lcan|fk)/.test(j.k)?SHM:2;ARR.J=pahJob('ar'+(j.k||'v'+j.v),j.K||ARR.S,j.x,j.y,j.w,j.h,j.d);ARR.J.nt=j.v!=null;SHM=sm;if(performance.now()>until)return false}const o=pahRun(ARR.J,until);if(!o)return false;ARR.J=null;if(j.v!=null){if(!VGC[j.v])VGC[j.v]=gcv(o.c)}else j.m.set(j.k,Object.assign(o,{S:ARR.S}));ARR.n++;return true}catch(e){ARR.J=null;ARR.H=ARR.H.filter(q=>q!==j);ARR.L=ARR.L.filter(q=>q!==j);return true}finally{SHM=sm}}
{const L0=tnLeft,C0=tnCover,T0=tnTick;
 tnLeft=()=>L0()||!window.__noarr&&!!me&&!!MAP&&MAP.id==='field'&&GRDN>2&&!!arNext(1);
 tnCover=ms=>{const a=performance.now();C0(ms);if(window.__noarr||GRDN<=2||tnNext())return;while(performance.now()-a<ms){const j=arNext(1);if(!j)return;arMake(j,1/0)}};
 tnTick=function(){T0();if(window.__noarr||!me||!MAP||me.dead||GRDN<=2||document.hidden||ENT.on||MAP.tower||TNA.J)return;const t=now(),f=MAP.id==='field';if(!f&&(PWQ.length||MKN||t-mapT0<1500||me.atkA&&t-me.atkA<1200||tnNext()))return;/* in the town: not in a frame that is full already, and never together with a pose */if(f&&(PJ.J||PWQ.length||performance.now()-PF.f0>11)&&++ARR.w<8)return;ARR.w=0;/* every eighth frame in any case, or a slow device would never get there */const j=arNext(0);if(j)arMake(j,performance.now()+2)}}
/* the water: the nearest picture before the missing one */
{const B0=tsBake;tsBake=function(k,...a){if(!window.__noarr&&GRDN>2&&me&&ARR.S&&(k[1]==='s'||k[1]==='c')&&/^(lsw|lcan)/.test(k)){const e=TSP.get(k);if(e&&e.S===ARR.S)return e;const w=k[1]==='s',q=w?String(GFX>0?1:0):'',i=+(w?k.slice(3,-1):k.slice(4)),n=w?LSW:12;for(let d=1;d<n;d++){const h=TSP.get((w?'lsw':'lcan')+((i-d+n)%n)+q);if(h&&h.S===ARR.S)return h}}
  /* others of the list are on their way: shown live until then, not painted whole in the middle of a walk */if(!window.__noarr&&GRDN>2&&me&&!ENT.on&&ARR.L&&k.startsWith('tl_')&&!TSP.has(k)&&ARR.L.some(j=>j.k===k))return null;return B0.call(this,k,...a)}}
/* poses made ahead take less of the first seconds after the cover */
const arCalm=()=>!window.__noarr&&!!MAP&&MAP.id==='field'&&performance.now()-ENT.e<6000&&!(me.atkA&&now()-me.atkA<3000);
