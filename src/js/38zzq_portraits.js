/* ===== v0.99655 portraits in windows no longer stop the game (owner's log of v0.99653: 34 of 51 long frames came from windows, 93-220 ms).
   Every window with a townsperson painted his portrait anew, whole, also for the next line of a talk, and its outline is read back pixel by pixel: on the phone that waits for the graphics chip.
   Now a portrait is painted once, by the processor, a few ms a frame (pjMake / pjRun, 38zzn), and kept: PONP for townspeople, PORC (31) for me. It is made ahead for whoever is near (ponTick); if a window is faster, his small picture from the map stands in until it is ready.
   Monster pictures of the quest window are painted in the same small steps (winPics). window.__nojob = the old way, for comparing. ===== */
const PONP=new Map(),PONW=[];let PONJ=null,PONT=0;
const ponMax=()=>GRDN>2?26:9;
/* one portrait as a job: f = where the figure stands on the canvas */
const ponNpc=n=>({k:'n'+n.k+'|'+(n.c||'')+'|'+(n.hair||'')+'|'+(n.hs|0)+'|'+(n.skn||'')+'|'+GFX,M:PONP,c:n.c,t:900,o:{f:1,wk:0,mv:false,sit:false,dead:false,hair:n.hair,hs:n.hs|0,skn:n.skn,wt:n.wt,wr:0,hv:'',we:'',atkA:0},W:186,H:186,S:3.6,tx:93,ty:205});
const ponLumi=()=>ponNpc({k:'kpor',c:'ac',hair:'#8a4232',hs:11,skn:'lumi',wt:'none'});
const ponShow=(cv,P)=>{const c=cv.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);c.drawImage(P,0,0)};
function ponKeep(j,P){j.M.set(j.k,P);const cap=j.M===PONP?ponMax():8;while(j.M.size>cap){const k=j.M.keys().next().value;j.M.get(k).width=0;j.M.delete(k)}for(let i=PONW.length-1;i>=0;i--){const w=PONW[i];if(w.j.k===j.k&&w.j.M===j.M){if(w.cv.isConnected)ponShow(w.cv,P);PONW.splice(i,1)}}}
const ponHave=j=>j.M.has(j.k);
/* begin: the strokes are written down (1-3 ms), the painting follows in pjRun */
function ponStart(j){const rp=RIMON,make=(S,W,H,tx,ty,done)=>{RIMON=NORIM?0:1;try{if(j.c==='jm'&&!(j.o.skn&&SKN[j.o.skn])&&!(j.o.jh!=null?j.o.jh:me&&me.c==='jm'&&j.o.hair===HAIR[me.hr]?me.jmh:0))j.o.hair=JMHAIR;return!!pjMake('por'+j.k,j.c,j.o,j.t,S,W,H,tx,ty,put=>{const c=document.createElement('canvas');c.width=W;c.height=H;const q=c.getContext('2d',{willReadFrequently:true});put(q);done(c,q)})}finally{RIMON=rp}};
 const end=c=>{const P=gcv(c);PONJ=null;ponKeep(j,P)};
 if(!j.fit)return make(j.S,j.W,j.H,j.tx,j.ty,end);
 /* the figure of the bag fills its frame: first a small one to measure, then the real one */
 return make(3.5,360,360,180,270,(c,q)=>{let x0=360,y0=360,x1=0,y1=0;const d=q.getImageData(0,0,360,360).data;for(let y=0;y<360;y+=2)for(let x=0;x<360;x+=2)if(d[(y*360+x)*4+3]>24){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}if(x1<=x0){PONJ=null;return}
  const bw=(x1-x0)/3.5,bh=(y1-y0)/3.5,lx=(x0-180)/3.5,ty=(y0-270)/3.5,sc=Math.min(j.W/bw,j.H/bh)*.9;PONJ={j,next:()=>make(sc,j.W,j.H,j.W/2-(lx+bw/2)*sc,j.H/2-(ty+bh/2)*sc,end)}})}
/* a window asks. true = shown now or coming; false = paint it the old way */
function ponAsk(cv,j,small){if(j.M.has(j.k)){ponShow(cv,j.M.get(j.k));return true}if(!pjOn()||!cv.isConnected)return false;if(small)try{small(cv)}catch(e){}PONW.push({cv,j});return true}
const ponSmall=n=>cv=>{const E=NPCC[n.k],F=E&&E.fr[0];if(!F||F.w<2)return;const c=cv.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);c.drawImage(F.c,93+F.x*3.6,205+F.y*3.6,F.w*3.6,F.h*3.6)};
/* each frame: what a window waits for comes first and may take longer, nothing moves behind it; else, standing in a quiet moment, whoever is near and has none yet */
const ponMe=()=>{const o=meOpts();return[{k:'me'+pcLook(o.c,o)+'|186x186',M:PORC,c:o.c,o,t:0,W:186,H:186,S:3.6,tx:93,ty:205},{k:'iv'+pcLook(o.c,o)+'|300x600',M:PORC,c:o.c,o,t:0,W:300,H:600,fit:1}]};
function ponTick(){if(!me||!MAP)return;for(let i=PONW.length-1;i>=0;i--)if(!PONW[i].cv.isConnected)PONW.splice(i,1);
 if(!pjOn()){if(PONJ&&!PJ.J)PONJ=null;return}
 const t=now(),w=PONW[PONW.length-1];if(PONJ&&!PJ.J){if(PONJ.next){const n=PONJ.next;PONJ.next=null;if(!n())PONJ=null}else PONJ=null}
 if(w){if(PJ.J&&!PONJ)PJ.J=null;/* a pose for later gives way */if(!PJ.J){PONJ={j:w.j};if(!ponStart(w.j)){PONJ=null;PONW.pop();return}}try{pjRun(performance.now()+(me.mv?3:7))}catch(e){PJ.J=null;PONJ=null;PONW.pop()}return}
 if(PJ.J||t<PONT||me.at||me.mv&&MAP.id!=='field'||PWQ.length||mobs.size&&HWI<HWJ.length||t-mapT0<2500||me.atkA&&t-me.atkA<1500)return;PONT=t+120;
 let b=null,bd=340;for(const n of NPCS){if(n.k==='rim'||n.k==='wolf'||n.k==='finn'||n.skn==='lumi')continue;const d=dist(me.x,me.y,n.x,n.y);if(d<bd&&!ponHave(ponNpc(n))){bd=d;b=ponNpc(n)}}
 if(!b){const s=NPCS.find(n=>n.k==='stor'||n.k==='kout');if(s&&dist(me.x,me.y,s.x,s.y)<380&&!ponHave(ponLumi()))b=ponLumi()}
 if(!b&&!me.mv&&$('#dlg').hidden){if(!PONM||PONM.e!==me._eb){PONM={e:me._eb,at:t+1500};return}if(PONM.at&&t>PONM.at){b=ponMe().find(j=>!ponHave(j));if(!b)PONM.at=0}}
 if(b){PONJ={j:b};if(!ponStart(b)){PONJ=null;PONT=t+4000}}}
let PONM=null;
/* the first half second of a window belongs to the window: monster pictures for later wait */
let PONO=-1e9;{const O0=openDlg;openDlg=function(...a){const h=$('#dlg').hidden;O0(...a);if(h)PONO=now()};const B0=bWarmTick;bWarmTick=function(){if(now()-PONO<500&&!window.__nojob)return;B0()}}
{const T0=pjTick;pjTick=function(){ponTick();T0()}}
/* ---- pictures of monsters in the quest windows: painted in steps, packed in a turn of its own ---- */
const WPJ={id:'',J:null,S:0};
function wpPack(J){const S=WPJ.S,oc=J.c,D=J.q.getImageData(0,0,S*2,S*2).data;let a=1e4,b=1e4,x1=0,y1=0;for(let y=0;y<S*2;y++)for(let x=0;x<S*2;x++)if(D[(y*S*2+x)*4+3]>70){if(x<a)a=x;if(x>x1)x1=x;if(y<b)b=y;if(y>y1)y1=y}if(x1<=a)return oc.toDataURL();const o=document.createElement('canvas');o.width=x1-a+3;o.height=y1-b+3;o.getContext('2d',{willReadFrequently:true}).drawImage(oc,a-1,b-1,o.width,o.height,0,0,o.width,o.height);return o.toDataURL()}
winPics=function(){const e=document.querySelector('#dB [data-wmp]');if(!e||$('#dlg').hidden){WPJ.J=null;return}const id=e.dataset.wmp;const hb=id[0]==='h'?+id.slice(2):-1;let u=hb>=0?HBPIC[hb]:WPIC[id];
 if(!u){if(window.__nojob){const[t,k]=id.split('_');u=hb>=0?hbPic(hb):mobPicC(+t,+k)}
  else if(hb>=0&&(WPJ.id!==id||!WPJ.J)){WPJ.id=id;WPJ.J=pahJob('wp'+id,1,0,0,640,640,()=>{g.translate(320,422.4);g.scale(2,2);drawMob({t:hb,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)});setTimeout(winPics,8);return}
  else if(WPJ.id!==id||!WPJ.J){const[ti,k]=id.split('_').map(Number),S=WPJ.S=Math.round(200*k);WPJ.id=id;WPJ.J=pahJob('wp'+id,1,0,0,S*2,S*2,()=>{g.translate(S,S*1.55);g.scale(2*k,2*k);drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)});setTimeout(winPics,8);return}
  else if(WPJ.J.ops){pahRun(WPJ.J,performance.now()+6);setTimeout(winPics,8);return}
  else{try{u=hb>=0?HBPIC[hb]=hbCut(WPJ.J.c):WPIC[id]=wpPack(WPJ.J)}catch(x){u=''}WPJ.J=null}}
 for(const x of document.querySelectorAll(`#dB [data-wmp="${id}"]`)){x.removeAttribute('data-wmp');if(u){x.src=u;x.style.opacity=''}}setTimeout(winPics,16)};
