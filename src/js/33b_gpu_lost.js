/* ---------- v0.9.9941 when the browser has lost the graphics chip (owner's phone, 25 and 26 Dec: ground 90 ms instead of 2, no graphics switch helped) ----------
   GW watches what drawing costs in script time (normally 2-10 ms). Two bad windows in a row, not right after entering a map:
   1 note it down (place, parts of a frame, what plain copies cost) for the owner's pages, 2 put a fresh canvas in place of the old one, 3 if that did not help:
   light mode: ground and map edge are kept as one picture that moves along (gndLay). Every 45 s it checks whether drawing is quick again and goes back by itself. */
const GWLK='lumina-gpulog';
const GW={st:0,n:0,ms:0,t0:0,bad:0,ok:0,rec:0,s:[0,0,0,0,0],p:0,sn:0,ask:0,test:null,chk:0,g0:-1,said:0,ov:null,last:null};
let gwLog=[];try{const a=JSON.parse(localStorage.getItem(GWLK)||'[]');if(Array.isArray(a))gwLog=a.filter(x=>x&&typeof x==='object').slice(-5)}catch(e){}
function gwSave(){try{localStorage.setItem(GWLK,JSON.stringify(gwLog.slice(-5)))}catch(e){}}
/* ms of one plain step on the screen's canvas (best of three): solid colour, ground pattern, copy from a canvas kept in main memory, copy from an ordinary one. Runs before a frame, which paints over it */
function gwTest(){const o={},w=cv.width,h=cv.height,tm=f=>{let b=1e9;for(let i=0;i<3;i++){const a=performance.now();f();const d=performance.now()-a;if(!i)(o.f1=o.f1||[]).push(+d.toFixed(1));b=Math.min(b,d)}return +b.toFixed(1)};main.save();try{main.setTransform(1,0,0,1,0,0);main.globalAlpha=1;main.globalCompositeOperation='source-over';main.fillStyle='#223';o.fill=tm(()=>main.fillRect(0,0,w,h));
  if(MAP&&GNT[MAP.id]){main.fillStyle=grdPat(GNT[MAP.id]);o.pat=tm(()=>main.fillRect(0,0,w,h))}
  const mk=c=>{const q=c.getContext('2d');q.fillStyle='#456';q.fillRect(0,0,512,512);q.fillStyle='#89a';q.fillRect(99,99,99,99);return c},A=mk(rcv(512,512)),B=document.createElement('canvas');B.width=B.height=512;mk(B);o.cpu=tm(()=>main.drawImage(A,0,0,w,h));o.gpu=tm(()=>main.drawImage(B,0,0,w,h))}catch(e){o.err=String(e).slice(0,40)}finally{main.restore()}return o}
/* a fresh canvas for the screen; the finger's events move along (CVL in 00_core) */
function gwSwap(){const n=document.createElement('canvas');n.id='cv';const q=n.getContext('2d');if(!q)return false;for(const[k,f]of CVL)n.addEventListener(k,f);cv.replaceWith(n);cv.width=cv.height=0;cv=n;main=q;g=q;hold=false;resize();return true}
function gwBegin(){if(GW.ask){GW.ask=0;GW.test=gwTest();if(GW.cb){const f=GW.cb;GW.cb=null;f(GW.test)}}}
/* ms = script time of this frame's drawing */
function gwFrame(ms){const n=performance.now();if(!me||document.hidden||GP.on||$('#start').hidden===false||fpWarm(n)&&!window.__gwT){GW.n=0;GW.ms=0;GW.t0=n;GW.bad=0;GW.rec=0;return}
 GW.n++;GW.ms+=ms;if(n-GW.t0<(window.__gwT?600:2000)||GW.n<4)return;const a=GW.ms/GW.n,sec=GW.rec?GW.s.map(v=>+(v/GW.n).toFixed(1)):null;GW.last=a;GW.n=0;GW.ms=0;GW.t0=n;GW.s.fill(0);
 if(GW.st===0){if(a>30&&!(sec&&sec[0]>a*.5)&&(window.__gwT||n-(GW.lt||-1e9)>60000)){GW.bad++;GW.rec=1;if(GW.bad===1){GW.ask=1;return}
   if(GW.bad>=3&&GW.test&&!GW.test.err&&Math.max(GW.test.fill||0,GW.test.pat||0,GW.test.cpu||0,GW.test.gpu||0)<4&&!window.__gwT){GW.bad=0;GW.rec=0;GW.lt=n;gwLog.push({t:Date.now(),v:VER,m:MAP.id,x:Math.round(me.x),y:Math.round(me.y),gfx:GFX,dpr:+DPR.toFixed(2),ms:+a.toFixed(0),s:sec,c:GW.test,g:smoGpu(),r:'chip ok',w:gmTop()});gwLog=gwLog.slice(-5);gwSave();return}
   if(GW.bad>=3){const L={t:Date.now(),v:VER,m:MAP.id,x:Math.round(me.x),y:Math.round(me.y),gfx:GFX,dpr:+DPR.toFixed(2),ms:+a.toFixed(0),s:sec,c:GW.test,g:smoGpu(),r:'?'};gwLog.push(L);gwLog=gwLog.slice(-5);gwSave();GW.ov=L;GW.bad=0;GW.st=1;GW.sn=0;GW.lt=n;try{gwSwap()}catch(e){L.r='swap '+String(e).slice(0,40)}}}
  else{GW.bad=0;GW.rec=0}return}
 if(GW.st===1){if(++GW.sn<2)return;/* the first window after the change still makes pictures */const L=GW.ov;if(a<18){L.r='swap ok '+a.toFixed(0);GW.st=0;GW.rec=0}else{L.r='light '+a.toFixed(0);GW.st=2;GW.g0=GFX;GW.chk=n+(window.__gwT?2500:45000);if(GFX>0)slowSave();else gwSay();gndDrop()}gwSave();return}
 if(GW.st===2){if(!GW.w2){GW.w2=1;GW.ov.r+=' > '+a.toFixed(0);gwSave()}if(n>GW.chk){GW.chk=n+(window.__gwT?2500:45000);GW.ask=1;GW.cb=t=>{if((t.pat==null?t.fill:t.pat)<4&&t.cpu<4&&t.gpu<4&&GW.last<25)gwBack()}}}}
function gwSay(){if(GW.said)return;GW.said=1;toast('🐢 เบราว์เซอร์หยุดใช้การ์ดจอ เกมใช้โหมดเบาให้ชั่วคราว · ปิดแท็บที่ไม่ใช้ แล้วปิดเบราว์เซอร์ให้สนิทและเปิดใหม่ จะลื่นเหมือนเดิม')}
function gwBack(){GW.st=0;GW.w2=0;GW.bad=0;GW.rec=0;gndDrop();if(GW.g0>0&&GFX===0)gfxTo(GW.g0);GW.g0=-1;if(GW.ov){GW.ov.r+=' > back';gwSave()}toast('✨ การ์ดจอกลับมาทำงานแล้ว ภาพกลับเป็นปกติ')}
/* --- the ground as one picture, a little larger than the screen; walking copies it over and paints only the new strip --- */
const GNL={a:null,b:null,k:'',ox:0,oy:0};
function gndDrop(){for(const k of['a','b'])if(GNL[k]){GNL[k].width=GNL[k].height=0;GNL[k]=null}GNL.k=''}
/* everything that lies still under the map: land, what is outside it, rim, roads, flat things (not in towns: there they come after the paving) */
function gndPaint(x0,y0,x1,y1){g.fillStyle=MAP.bg;g.fillRect(x0-2,y0-2,x1-x0+4,y1-y0+4);const ax=Math.max(0,x0),ay=Math.max(0,y0);if(!edgeBack()){if(GNT[MAP.id])g.fillStyle=grdPat(GNT[MAP.id]);if(x1>0&&y1>0&&ax<WS&&ay<WS)g.fillRect(ax,ay,Math.min(WS,x1)-ax,Math.min(WS,y1)-ay)}edgeRim();if(MAP.roads)roadDraw();if(gndFlat())for(const f of flw)if(f.x>x0-80&&f.x<x1+80&&f.y>y0-60&&f.y<y1+130){if(flwPut(f))continue;g.fillStyle=MAP.theme==='forest'?'#2f6a2a':'#3f8f3a';g.fillRect(f.x-.5,f.y-4,1,4);g.fillStyle=f.c;el(f.x,f.y-5,2.4,2.4)}}
const gndFlat=()=>!TOWN&&!MAP.arena&&!MAP.peak&&!xmSnowOn();
function gndLay(tx,ty){const K=DPR*Z,m=Math.round(72*DPR),w=cv.width+2*m,h=cv.height+2*m,key=[MAP.id,K.toFixed(4),w,h,GFX,dresK].join('|'),nx=Math.round(-tx)-m,ny=Math.round(-ty)-m;let R=null;
 const mk=()=>{const c=GW.test&&GW.test.cpu+2<GW.test.gpu?rcv(w,h):document.createElement('canvas');c.width=w;c.height=h;return c};
 if(GNL.k!==key||!GNL.a){gndDrop();GNL.a=mk();GNL.b=mk();GNL.k=key;GNL.ox=nx;GNL.oy=ny;R=[[0,0,w,h]]}
 else{const dx=nx-GNL.ox,dy=ny-GNL.oy;if(Math.abs(dx)>=m||Math.abs(dy)>=m){if(Math.abs(dx)>=w||Math.abs(dy)>=h)R=[[0,0,w,h]];else{const q=GNL.b.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='copy';q.drawImage(GNL.a,-dx,-dy);q.globalCompositeOperation='source-over';const t=GNL.a;GNL.a=GNL.b;GNL.b=t;R=[];if(dx)R.push(dx>0?[w-dx,0,dx,h]:[0,0,-dx,h]);if(dy)R.push(dy>0?[0,h-dy,w,dy]:[0,0,w,-dy])}GNL.ox=nx;GNL.oy=ny}}
 if(R){const G=g,cx=cam.x,cy=cam.y,W0=W,H0=H,q=GNL.a.getContext('2d');g=q;EDK=0;try{for(const[x,y,rw,rh]of R){W=rw/DPR;H=rh/DPR;cam.x=(GNL.ox+x+rw/2)/K;cam.y=(GNL.oy+y+rh/2)/K;q.save();q.setTransform(1,0,0,1,0,0);q.beginPath();q.rect(x,y,rw,rh);q.clip();q.setTransform(K,0,0,K,-GNL.ox,-GNL.oy);try{gndPaint(cam.x-W/Z/2,cam.y-H/Z/2,cam.x+W/Z/2,cam.y+H/Z/2)}finally{q.restore()}}}finally{g=G;W=W0;H=H0;cam.x=cx;cam.y=cy;EDK=.45}}
 g.setTransform(1,0,0,1,0,0);g.drawImage(GNL.a,Math.round(tx)+GNL.ox,Math.round(ty)+GNL.oy)}
/* one line for the owner's pages */
function gwLine(){if(!gwLog.length)return'';const L=gwLog[gwLog.length-1],ok=L.r==='chip ok',d=new Date(L.t),t=L.c||{};return`${ok?'วาดช้าทั้งที่การ์ดจอปกติ'+(L.w?' ('+L.w+')':''):'การ์ดจอหลุด'} ${gwLog.length} ครั้ง · ล่าสุด ${d.getDate()}/${d.getMonth()+1} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')} ${MAPS[L.m]?MAPS[L.m].n:L.m} ${L.ms}ms${L.s?' (พื้น '+L.s[1]+' วัตถุ '+L.s[2]+')':''} · สี ${t.fill} ลาย ${t.pat} ภาพ ${t.cpu}/${t.gpu} · ${L.r}`}
