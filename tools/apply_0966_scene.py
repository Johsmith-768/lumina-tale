import re
A='/home/claude/mock/scene2/'
def R(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
a=open(A+'art2.js').read();gd=open(A+'ground2.js').read()
# --- 38x from the drafts
a=R(a,"const BIG={};const bigSpr=(key,Wd,U,B,fn)=>{const S0=pxScale(),k=key+'@'+S0;if(BIG[k])return BIG[k];","const bigSpr=(key,Wd,U,B,fn)=>{const S0=pxScale(),k='b:'+key;if(DCACHE[k])return DCACHE[k];")
a=R(a,"return BIG[k]={","return DCACHE[k]={");a=R(a,"window.__big={","BIGP={");a=R(a,"window.__tpNew=x=>","tpKit=x=>")
a=R(a,"window.__road=(t)=>{","roadDraw=()=>{if(!RD&&CF===undefined)return;");a=R(a,"if(!RD&&CF===undefined)return;","")
a=R(a,"window.__camp=()=>{","campDraw=()=>{");a=R(a,"let RD=null,CF=null;","")
assert 'window' not in a
i=gd.index("const KM=");j=gd.index("const life2=");k=gd.index("const carpet=")
km=gd[i:j].replace("mfac:{","arena:{pillar:'pillar_t',torch:'torch_t'},mfac:{");carp=gd[k:];gt=gd[:i];gt=gt[:gt.index(",GN2=")]+";"+gt[gt.index("\nconst slabs"):]
tail='''
/* torches and star lamps: stamps of small flame and glow pictures */
function propFire(d,k){const t=now(),x=d.x,y=d.y,s=d.s,A=g.globalAlpha,w=GFX>0?Math.sin(t/90+x)*.05+Math.sin(t/47+y)*.04:0;g.globalAlpha=A*(.75+w*2);if(k==='torch_s'){const fx=pHash(y,x)>.5?-11:11;prSt('glW',x+fx*s,y-38*s,s*.7,s*.7);g.globalAlpha=A;prSt('starL',x+fx*s,y-37*s,s*(1+w),s*(1+w))}else{prSt('glO',x,y-39.4*s,s*.88,s*.88);g.globalAlpha=A;prSt('flameO',x,y+(-33+12*(1+w))*s,s*.8*(1-w*.8),s*.8*(1+w))}g.globalAlpha=A}
const gmSeen=(x,y,a,b)=>Math.abs(x-cam.x)<W/Z/2+a&&Math.abs(y-cam.y)<H/Z/2+b;
/* called by setMap: only the pictures of the map being played are kept */
function sceneReset(){DCACHE={};PWM='';PWQ=[];if(!MAP.roads)RD=CF=null}
/* big pictures a map needs (made ahead by propWarm) */
function bigList(){const id=MAP.id,L=[];if(id==='mushwood'){for(let i=0;i<12;i++)L.push(()=>BIGP.gm(i));L.push(()=>BIGP.pad())}else if(id==='canyon'){for(let i=0;i<12;i++)L.push(()=>BIGP.mesa(i));L.push(()=>BIGP.totem())}else if(id==='mfactory'){for(let i=0;i<6;i++)L.push(()=>BIGP.mf(i));L.push(()=>BIGP.pv())}else if(id==='cathedral'){for(const p of CP)if(!/candle|cflame|grave/.test(p.k))L.push(()=>BIGP.cp(p.k,p.v));for(const k of['candle','cgrave','cflame'])SCART[k].forEach((_,v)=>L.push(()=>propSprite(k,v,0)));L.push(()=>BIGP.cp('font',0))}return L}
'''
open('src/js/38x_scene_art2.js','w').write("/* ===== v0.9.966 the rest of the scenery redrawn (owner 23 ธ.ค.): camp and road of the field, mushroom wood, canyon, sunken city, tomb, cathedral, tower, star temple, factory.\n   tpKit keeps the names and anchor points of the old kit. Pictures live in DCACHE and are dropped on every map change (sceneReset). */\nlet BIGP=null,tpKit=null,roadDraw=null,campDraw=null,RD=null,CF=null;\n"+a+gt+km+carp+tail)
o=open('src/order.txt').read()
if '38x_' not in o:open('src/order.txt','w').write(o.replace('js/38w_scene_art.js\n','js/38w_scene_art.js\njs/38x_scene_art2.js\n'))
# --- 38w hooks
f='src/js/38w_scene_art.js';s=open(f).read()
s=R(s,"return{tree,ftree,bush,","return{H:{Q,f,ln,rnd,sh,blob,can,leafs,trunk,grs,flr,shroom,stone,lav,ice},tree,ftree,bush,")
s=R(s,"arena:'grass'};","arena:'grass',abyss:'sea',canyon:'canyon',mushwood:'mushw',tower:'tower',dungeon:'dung',cathedral:'cath',starfall:'star',mfactory:'mfac'};")
s=R(s,"lava:[[42,28,38],[64,46,52],[88,66,66]]}[th]","lava:[[42,28,38],[64,46,52],[88,66,66]],...PL2}[th]")
s=R(s,"}finally{g=og;q.setTransform(1,0,0,1,0,0)}"," else if(GDET[th])GDET[th](wrap,r,st,el,q);\n }finally{g=og;q.setTransform(1,0,0,1,0,0)}")
s=R(s,"try{SCART[k][v](X)}finally{g=og}const tc","try{SCART[k][v](X);const TT=MAP.id==='canyon'&&/dune|cactus|rock_s|ruin|bone|bigskull/.test(k)?'rgba(196,84,48,.26)':MAP.id==='abyss'&&k==='dune'?'rgba(70,160,160,.62)':'';if(TT){g.globalCompositeOperation='source-atop';g.fillStyle=TT;g.fillRect(-62,-124,124,160)}}finally{g=og}const tc")
s=R(s,",NTH={grass:1,forest:1,sand:1,ice:1,lava:1},\n propKind=k=>k==='rock'&&MAP.theme==='sand'?'rock_s':k,propHas=k=>!!(MAP&&NTH[MAP.theme]&&SCART[k]);",",\n propKind=k=>{const M=KM[MAP.arena?'arena':GNT[MAP.id]];return M&&M[k]||(k==='rock'&&MAP.theme==='sand'?'rock_s':k)};")
s=R(s,"if(k==='vent')propLife(d)}","if(k==='vent')propLife(d);else if(k==='torch_t'||k==='torch_d'||k==='torch_s')propFire(d,k)}")
s=R(s,"function flwPut(f){if(!NTH[MAP.theme])return false;const c=f.c;","function flwPut(f){const c=f.c;if(c==='crack')return true;")
s=R(s,"if(!MAP||!NTH[MAP.theme])return;","if(!MAP)return;")
s=R(s,"PWQ=[];const S=new Set","PWQ=bigList();const S=new Set");s=R(s,"X&&NSNOW[k]]))}","X&&NSNOW[k]]));if(S.has('torch_t')||S.has('torch_d'))PWQ.push(['flameO',0,0],['glO',0,0])}")
s=R(s,"const j=PWQ.pop();propSprite(j[0],j[1],j[2])","const j=PWQ.pop();if(typeof j==='function')j();else propSprite(j[0],j[1],j[2])")
open(f,'w').write(s)
# --- 27 frame
f='src/js/27_flight_frame.js';s=open(f).read()
s=R(s,"g.fillStyle=GNT[MAP.id]?grdPat(GNT[MAP.id]):grass;const ax=Math.max(0,x0),ay=Math.max(0,y0);g.fillRect(","const ax=Math.max(0,x0),ay=Math.max(0,y0);if(GNT[MAP.id])g.fillStyle=grdPat(GNT[MAP.id]);g.fillRect(")
i=s.index("if(MAP.roads){g.fillStyle");j=s.index("\n",i);s=s[:i]+"if(MAP.roads)roadDraw();"+s[j:]
i=s.index("if(f.c==='snow'){g.fillStyle='rgba(255,255,255,.85)'");j=s.index("else{g.fillStyle=MAP.theme==='forest'?'#2f6a2a'");s=s[:i]+s[j+4:];s=R(s,"continue;{g.fillStyle=MAP.theme==='forest'","continue;g.fillStyle=MAP.theme==='forest'");s=R(s,"el(f.x,f.y-5,2.4,2.4)}}","el(f.x,f.y-5,2.4,2.4)}")
open(f,'w').write(s)
# --- 22 scenery: old drawings out
f='src/js/22_scenery.js';s=open(f).read()
s=R(s,"const DANIM={vent:1,bluefire:1,torch:1,glowshroom:1,crystal:1,web:1};","")
i=s.index("function decoSprite(k)");j=s.index("/* screen-wide atmosphere per map");s=s[:i]+"const drawDeco0=d=>{if(SCART[propKind(d.k)])propPut(d)};\n"+s[j:]
i=s.index("function drawDecoRaw(d)");j=s.index("/* ---------- caravan outpost");s=s[:i]+s[j:]
i=s.index("function tpKit(x)");j=s.index("const TPC={}");s=s[:i]+s[j:]
i=s.index("function cpDraw(x,k,v)");j=s.index("function cpGlow(col)");s=s[:i]+s[j:];s=R(s,"const CPS={},CPG={};","const CPG={};")
i=s.index("function drawOutpost(t){");j=s.index("const NPCC={}");s=s[:i]+"function drawOutpost(){campDraw()}\n"+s[j:]
# cathedral
i=s.index("Ls.push([-1e9,()=>{const y0=");j=s.index("}]);",i);s=s[:i]+"Ls.push([-1e9,carpet]);"+s[j+4:]
i=s.index("Ls.push([f.y,()=>{const x=f.x,y=f.y;")+len("Ls.push([f.y,()=>{const x=f.x,y=f.y;");j=s.index("g.globalAlpha=.75+.2*Math.sin(t/300);g.drawImage(cpGlow('rgba(140,220,255,.85)')",i);s=s[:i]+"BIGP.put(BIGP.cp('font',0),x,y);\n   "+s[j:]
i=s.index("if(p.k==='candle')Ls.push");j=s.index("Ls.push([p.y,()=>g.drawImage(S.c,p.x-S.W0/2",i);j=s.index("\n",j)
s=s[:i]+"""if(p.k==='candle')Ls.push([p.y,()=>{const n=3+p.v,P0=propSprite('candle',p.v,0);g.globalAlpha=.8+.15*Math.sin(t/170+p.x);prSt('glO',p.x,p.y-20,1.1,1);g.globalAlpha=1;g.drawImage(P0.c,p.x+P0.x,p.y+P0.y,P0.w,P0.h);for(let i=0;i<n;i++){const fl=1+.15*Math.sin(t/90+i*2+p.x);prSt('flameO',p.x+(i-(n-1)/2)*7,p.y-10-((i*37+p.v*11)%14)+3.9*fl,.26,.26*fl)}}]);
  else if(p.k==='cflame')Ls.push([p.y,()=>{const fl=1+.1*Math.sin(t/110+p.x);prSt('glP',p.x,p.y-26,1.1,1.1);prSt('cflame',p.x,p.y,1.1,1.1);prSt('flameP',p.x,p.y-11+15*fl,1,fl)}]);
  else Ls.push([p.y,()=>{if(p.k==='grave')propDraw('cgrave',p.x,p.y,1.05,0);else BIGP.put(BIGP.cp(p.k,p.v),p.x,p.y)}])}}"""+s[j:]
# factory
i=s.index("g.globalAlpha=1;g.fillStyle='#2a2420';g.beginPath();g.ellipse(x,y,14,6,0,0,7);");j=s.index("for(let k=0;k<4;k++){const q=((t/1400)",i);s=s[:i]+"g.globalAlpha=1;BIGP.put(BIGP.pv(),x,y);"+s[j:]
i=s.index("const k=i%6;g.globalAlpha=1;g.save();g.translate(x,y);");j=s.index("g.restore()}g.restore()}",i);s=s[:i]+"const k=i%6;g.globalAlpha=1;if(k===5){g.globalAlpha=.8+.2*Math.sin(t/300+i);prSt('glO',x,y-50,1.2,1.2);g.globalAlpha=1}BIGP.put(BIGP.mf(k),x,y)}g.restore()}"+s[j+len("g.restore()}g.restore()}"):]
open(f,'w').write(s)
# --- mushroom wood, canyon
f='src/js/25c_mushwood.js';s=open(f).read()
s=R(s," const C=['#4fa8e8','#b07ae8','#e84a7a','#4fd8b8'];\n","")
i=s.index("  const c=C[i%4],h=70+(i%4)*26");j=s.index(" // bounce pads");s=s[:i]+"  BIGP.put(BIGP.gm(i),x,y)}\n"+s[j:]
i=s.index("const sq=1+.06*Math.sin(t/180+i);");j=s.index(" // drifting spores");s=s[:i]+"const sq=1+.05*Math.sin(t/180+i);g.save();g.translate(x,y);g.scale(sq,1/sq);BIGP.put(BIGP.pad(),0,0);g.restore()}\n"+s[j:]
open(f,'w').write(s)
f='src/js/25b_canyon.js';s=open(f).read()
i=s.index("g.strokeStyle='rgba(120,60,30,.28)';g.lineWidth=3;for(let i=0;i<40;i++)");j=s.index(" for(let i=0;i<34;i++){const x=(i*811+260)",i);s=s[:i]+s[j+1:]
i=s.index("  g.save();g.translate(x,y);const w=120+(i%3)*40");j=s.index(" // wind-chime totems");s=s[:i]+"  BIGP.put(BIGP.mesa(i),x,y)}\n"+s[j:]
i=s.index("  g.save();g.translate(x,y);g.fillStyle='rgba(0,0,0,.15)';el(0,2,10,3);cP(-3,-58");j=s.index("  for(let k=-2;k<=2;k++){const sw=",i);j2=s.index(" // wind streaks",j);s=s[:i]+"  BIGP.put(BIGP.totem(),x,y)}\n"+s[j2:]
open(f,'w').write(s)
# --- 24, 01, 05
f='src/js/24_xmas.js';s=open(f).read();i=s.index("function xmDecoSnow");j=s.index("\n",i);s=s[:i]+s[j+1:];open(f,'w').write(s)
f='src/js/01_world.js';s=open(f).read();i=s.index("function mkPat(");j=s.index("main.createPattern(c,'repeat')}",i)+len("main.createPattern(c,'repeat')}");s=s[:i]+s[j:].lstrip('\n');s=R(s,",grass=null;",";");open(f,'w').write(s)
f='src/js/05_state_maps_save.js';s=open(f).read();i=s.index("const PAT={}");j=s.index("\n",i);s=s[:i]+s[j+1:];s=R(s,"grass=PAT[MAP.id];genWorld(MAP);","sceneReset();genWorld(MAP);");open(f,'w').write(s)
f='src/js/39_start_news.js';s=open(f).read();s=R(s,"VER='0.9.965',NEWSD='23 ธ.ค.',NEWSN=120","VER='0.9.966',NEWSD='23 ธ.ค.',NEWSN=121");i=s.index('];',s.index('const NEWS=['))
N="ฉากใหม่ครบทุกแมพ: ค่ายและถนนทุ่งลูมินา ป่าเห็ดเรืองแสง หุบผาวายุ ซากเมืองใต้สมุทร สุสาน มหาวิหาร หอคอย วิหารดาราร้าง และโรงงานจักรกล"
s=s[:i]+",'🏕️ "+N+"'"+s[i:];open(f,'w').write(s)
import json;d=json.load(open('i18n/en.json'));d[N]="New scenery on every map: the Lumina Fields camp and road, Glowing Mushroom Wood, Gale Canyon, the Sunken City, the Tomb, the Cathedral, the Tower, the Star Temple and the Machine Factory";json.dump(d,open('i18n/en.json','w'),indent=1,ensure_ascii=False)
