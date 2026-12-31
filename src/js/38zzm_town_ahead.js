/* ===== v0.99645 the town's buildings before you get there =====
   Owner's log (v0.99644, opened in the dungeon, warped to the town 4 s later): the statue took 0.85 s in the first frame and then every stall 0.12-0.15 s, one a frame, 12 of them after the cover had opened (37 fps).
   1) on any other map the buildings are written down (pahJob, 38zzl) and painted 2 ms a frame, so they wait ready in TSS / TSP;
   2) what is left when you arrive is made behind the cover (tnCover), which waits for it. */
const TNA={S:0,k:'',L:null,J:null,j:null};
const tnScale=()=>Math.min(3,Math.round(DPS*Z*10)/10);
/* the statue's pictures, as drawStatue asks for them: nothing is painted here */
function tnStatue(){const L=[],B0=tsBake,g0=g,f=LSF,h=LSFT;tsBake=function(k,x,y,w,h,d){if(k.startsWith('lst'))L.push({k,x,y,w,h,d,m:TSP});return null};try{g=document.createElement('canvas').getContext('2d');drawStatue(LSFT)}catch(e){}finally{tsBake=B0;g=g0;LSF=f;LSFT=h}return L}
const tnStall=(k,p)=>({k:k+p,x:-90,y:-152,w:180,h:180,m:TSS,d(){if(p===0){g.fillStyle='rgba(30,20,40,.25)';el(0,TSB[k]&&TSB[k].v?3:2,TSB[k]&&TSB[k].v?64:58,TSB[k]&&TSB[k].v?10:9)}const f=k==='anvil'?0:TSB[k].v?VCD[TSB[k].v].d:SHD[k][p];if(k==='anvil')shAnvil(0);else for(SHM=1;SHM<3;SHM++)f(500)}});
function tnList(){const S=tnScale(),k=S+'|'+(GFX>0?1:0)+(sqDone()?1:0);if(!TNA.L||TNA.k!==k){TNA.k=k;TNA.S=S;TNA.J=null;const L=[tnStall('anvil',1)];for(const n in TSB){L.push(tnStall(n,0));if(TSB[n].f)L.push(tnStall(n,1))}TNA.L=[...tnStatue(),...L]}return TNA.L}
const tnHas=j=>{const e=j.m.get(j.k);return!!e&&e.S===TNA.S},tnNext=()=>tnList().find(j=>!tnHas(j)),tnPut=(j,o)=>j.m.set(j.k,Object.assign(o,{S:TNA.S}));
const tnLeft=()=>!!me&&!!MAP&&MAP.id==='field'&&!!tnNext();
/* one picture, finished now or up to a moment */
function tnMake(j,until){const sm=SHM;try{if(TNA.j!==j||!TNA.J){TNA.j=j;TNA.J=pahJob('tn:'+j.k,TNA.S,j.x,j.y,j.w,j.h,j.d);SHM=sm;if(performance.now()>until)return false}const o=pahRun(TNA.J,until);if(!o)return false;TNA.J=null;tnPut(j,o);return true}catch(e){TNA.J=null;TNA.L=TNA.L.filter(q=>q!==j);return true}finally{SHM=sm}}
function tnCover(ms){const a=performance.now();while(performance.now()-a<ms){const j=tnNext();if(!j)return;tnMake(j,1/0)}}
/* elsewhere: only in quiet frames, with room in memory, and after the map's own pictures */
function tnTick(){if(!me||!MAP||me.dead||GRDN<=2||document.hidden)return;if(ENT.on){if(MAP.id==='field')tnCover(60);return}if(MAP.id==='field'||MAP.tower||PWQ.length||MKN||now()-mapT0<1500||me.atkA&&now()-me.atkA<1200)return;const j=tnNext();if(j)tnMake(j,performance.now()+2.2)}
