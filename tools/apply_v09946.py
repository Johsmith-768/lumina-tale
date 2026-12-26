import sys
sys.path.insert(0,'tools')
from srcpatch import rep,done
# --- 1. pictures painted in main memory are handed to the graphics chip once, instead of being sent again and again while they are drawn (owner's phone: ground 45-56 ms at the edge of starfall, volcano and abyss, the three maps with such pictures)
rep("function rcv(w,h){","/* a picture made in main memory (rcv) that is drawn every frame: an ordinary canvas takes its place */\nfunction gcv(c){const o=document.createElement('canvas');o.width=c.width;o.height=c.height;o.getContext('2d').drawImage(c,0,0);c.width=c.height=0;return o}\nfunction rcv(w,h){")
rep("g=og;q.setTransform(1,0,0,1,0,0);const p=main.createPattern(c,'repeat');return DCACHE[vk]={c,p,T}};","g=og;q.setTransform(1,0,0,1,0,0);const c2=gcv(c),p=main.createPattern(c2,'repeat');return DCACHE[vk]={c:c2,p,T}};")
rep(" g=og;return DCACHE[key]={c,W0,H0}};"," g=og;return DCACHE[key]={c:gcv(c),W0,H0}};")
# --- 2. big baked grounds: many soft circles and paths are slow on the chip, quick in main memory
rep("function pkBakeO(){const s=.5,N=1800*s,c=document.createElement('canvas');c.width=c.height=N;","function pkBakeO(){const s=.5,N=1800*s,c=rcv(N,N);")
rep("const PD2=6,cv=document.createElement('canvas');cv.width=Math.ceil((TW+PD2*2)*SC);cv.height=Math.ceil((TH+PD2*2)*SC);","const PD2=6,cv=rcv(Math.ceil((TW+PD2*2)*SC),Math.ceil((TH+PD2*2)*SC));")
rep("PKG=function(t){if(!PKM.O)PKM.O=pkBakeO();if(!PKM.PV)PKM.PV=bakeR(X0,Y0,NC*TW,NR*TH,.3);let bk=0;","/* one big picture a frame */PKG=function(t){let bk=0;if(!PKM.O){PKM.O=pkBakeO();return}if(!PKM.PV){PKM.PV=bakeR(X0,Y0,NC*TW,NR*TH,.3);bk=1}")
rep("  c.restore();return cv}\n PKM.T=TILES;","  c.restore();return gcv(cv)}\n PKM.T=TILES;")
rep("x.lineWidth=2;x.stroke()}return c}","x.lineWidth=2;x.stroke()}return gcv(c)}")
# --- 3. the check for a lost chip: when plain steps are quick the chip is fine, so graphics are not lowered (three false alarms in the owner's log, each made the game paint everything anew)
rep("if(GW.bad>=3){const L=","if(GW.bad>=3&&GW.test&&!GW.test.err&&Math.max(GW.test.fill||0,GW.test.pat||0,GW.test.cpu||0,GW.test.gpu||0)<4&&!window.__gwT){GW.bad=0;GW.rec=0;GW.lt=n;gwLog.push({t:Date.now(),v:VER,m:MAP.id,x:Math.round(me.x),y:Math.round(me.y),gfx:GFX,dpr:+DPR.toFixed(2),ms:+a.toFixed(0),s:sec,c:GW.test,g:smoGpu(),r:'chip ok',w:gmTop()});gwLog=gwLog.slice(-5);gwSave();return}\n   if(GW.bad>=3){const L=")
rep("const mk=()=>{const c=GW.test&&GW.test.cpu>GW.test.gpu?document.createElement('canvas'):rcv(w,h);","const mk=()=>{const c=GW.test&&GW.test.cpu+2<GW.test.gpu?rcv(w,h):document.createElement('canvas');")
rep("tm=f=>{let b=1e9;for(let i=0;i<3;i++){const a=performance.now();f();b=Math.min(b,performance.now()-a)}return +b.toFixed(1)}","tm=f=>{let b=1e9;for(let i=0;i<3;i++){const a=performance.now();f();const d=performance.now()-a;if(!i)(o.f1=o.f1||[]).push(+d.toFixed(1));b=Math.min(b,d)}return +b.toFixed(1)}")
rep("function gwLine(){if(!gwLog.length)return'';const L=gwLog[gwLog.length-1],","function gwLine(){if(!gwLog.length)return'';const L=gwLog[gwLog.length-1],ok=L.r==='chip ok',")
rep("return`การ์ดจอหลุด ${gwLog.length} ครั้ง ·","return`${ok?'วาดช้าทั้งที่การ์ดจอปกติ'+(L.w?' ('+L.w+')':''):'การ์ดจอหลุด'} ${gwLog.length} ครั้ง ·")
# --- 4. which part of the ground was slow (owner's log only)
rep("function pfm(i){","""/* v0.9.9946 parts inside the ground: gmk(name) = time since the last mark; the log names the biggest one of a slow frame */
const GNM={t:0,m:{}};function gmk(n){if(!SMOON&&!GW.rec)return;const t=performance.now();if(n)GNM.m[n]=(GNM.m[n]||0)+t-GNM.t;else GNM.m={};GNM.t=t}
function gmTop(){let k='',b=0;for(const n in GNM.m)if(GNM.m[n]>b){b=GNM.m[n];k=n}return k?k+' '+b.toFixed(0):''}
function pfm(i){""")
rep(" const gl=GW.st===2;if(gl)gndLay("," gmk();const gl=GW.st===2;if(gl)gndLay(")
rep("g.fillRect(ax,ay,Math.min(WS,x1)-ax,Math.min(WS,y1)-ay)}edgeRim();\n if(MAP.roads)roadDraw()}","g.fillRect(ax,ay,Math.min(WS,x1)-ax,Math.min(WS,y1)-ay)}gmk('ผืนดิน');edgeRim();gmk('ขอบแมพ');\n if(MAP.roads)roadDraw()}gmk('ถนน');")
rep("g.fillStyle=f.c;el(f.x,f.y-5,2.4,2.4)}\n if(MAP.id==='mfactory')","g.fillStyle=f.c;el(f.x,f.y-5,2.4,2.4)}gmk('ดอกไม้');\n if(MAP.id==='mfactory')")
rep("for(const p of MAP.portals)if(vis(p.x,p.y))gateDraw(p,t);\n","for(const p of MAP.portals)if(vis(p.x,p.y))gateDraw(p,t);gmk('ของบนพื้น');\n")
rep(" scnClouds(t);\n const Ls=[]"," gmk('วงเตือน');scnClouds(t);gmk('เงาเมฆ');\n const Ls=[]")
rep(" pfm(1);if(PERF)PF.ob+=Ls.length;"," gmk('จัดลำดับ');pfm(1);if(PERF)PF.ob+=Ls.length;")
rep("if(SMOF.f[i]>SMOF.f[j])j=i;c=SMOSN[j]}","if(SMOF.f[i]>SMOF.f[j])j=i;c=SMOSN[j];if(j===1){const w=SMOF.gm;if(w)c+=':'+w.split(' ')[0]}}")
rep("function smoEnd(){","function smoEnd(){SMOF.gm=gmTop();")
# --- 5. windows: icons that were never shown are made a few at a time; the portrait is kept while the look is the same
rep("const iconURL=id=>iconU[id]||(iconU[id]=wmIcon(icon(id)).toDataURL());","""const icMake=id=>iconU[id]||(iconU[id]=wmIcon(icon(id)).toDataURL());
/* v0.9.9946: opening a bag tab made 50+ icons at once (1.4 s on the owner's phone). The first few of a moment are made at once, the rest stand empty and are filled in 9 ms steps; quiet moments make the bag's icons ahead */
const ICQ={t:0,ms:0,w:0},IC0="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='96' height='96'/%3E#ic=";
const iconURL=id=>{if(iconU[id]||window.__icnow)return icMake(id);const n=performance.now();if(n-ICQ.t>40){ICQ.t=n;ICQ.ms=0}if(ICQ.ms<14){const u=icMake(id);ICQ.ms+=performance.now()-n;ICQ.t=performance.now();return u}if(!ICQ.w){ICQ.w=1;setTimeout(icFill,0)}return IC0+encodeURIComponent(id)};
function icFill(){ICQ.w=0;const a=performance.now();for(const e of document.querySelectorAll('img[src*="#ic="]')){const id=decodeURIComponent(e.getAttribute('src').split('#ic=')[1]);if(IT[id])e.src=icMake(id);else e.removeAttribute('src');if(performance.now()-a>9){ICQ.w=1;setTimeout(icFill,12);return}}}
setInterval(()=>{if(!me||document.hidden||vPerf>24||fpWarm(performance.now())||me.atkA&&now()-me.atkA<2500)return;const x=me.inv.find(x=>IT[x.id]&&!iconU[x.id]);if(!x)return;const f=()=>icMake(x.id);if(window.requestIdleCallback)requestIdleCallback(d=>{if(d.timeRemaining()>6||d.didTimeout)f()},{timeout:4000});else f()},350);""")
rep("function ivPort(){const cv=$('#ivPor');if(!cv||!me)return;","""const PORC=new Map();/* finished portraits by look: v0.9.9946 */function porPut(cv,k,f){k+='|'+cv.width+'x'+cv.height;const c=cv.getContext('2d');let P=PORC.get(k);if(P){c.clearRect(0,0,cv.width,cv.height);c.drawImage(P,0,0);return}f();if(!P){P=document.createElement('canvas');P.width=cv.width;P.height=cv.height;P.getContext('2d').drawImage(cv,0,0);PORC.set(k,P);if(PORC.size>6){const k0=PORC.keys().next().value;PORC.get(k0).width=0;PORC.delete(k0)}}}
function ivPort(){const cv=$('#ivPor');if(!cv||!me)return;""")
rep("skn:sknOf(me),atkA:0};\n const T=document.createElement('canvas');T.width=T.height=360;","skn:sknOf(me),atkA:0};\n porPut(cv,'iv'+pcLook(o.c,o),()=>ivPort0(cv,o))}\nfunction ivPort0(cv,o){const T=rcv(360,360);")
rep("function mePor(){const cv=$('#mePor');if(!cv)return;const c=","function mePor(){const cv=$('#mePor');if(!cv)return;const o=meOpts();porPut(cv,'me'+pcLook(o.c,o),()=>mePor0(cv))}\nfunction mePor0(cv){const c=")
rep("VER='0.9.9945',NEWSD='26 ธ.ค.',NEWSN=215;","VER='0.9.9946',NEWSD='26 ธ.ค.',NEWSN=217;")
rep("เกมต่อกลับให้เอง'];","เกมต่อกลับให้เอง','🌋 แก้ภาพกระตุกตอนเดินใกล้ขอบแมพ วิหารดาราร้าง ภูเขาไฟอัคนี และซากเมืองใต้สมุทร','🎒 เปิดกระเป๋าและหน้าต่างต่าง ๆ ไวขึ้น'];")
done()
