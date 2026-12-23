import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/mock/scene2/'
s=open('/tmp/srv/dbg.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
r("return{tree,ftree,bush,","return{H:{Q,f,ln,rnd,sh,blob,can,leafs,trunk,grs,flr,shroom,stone,lav,ice},tree,ftree,bush,")
r("const NEWS=[",open(D+'art2.js').read()+open(D+'ground2.js').read()+"\nconst NEWS=[")
r("}finally{g=og;q.setTransform(1,0,0,1,0,0)}"," else if(GDET[th])GDET[th](wrap,r,st,el,q);\n}finally{g=og;q.setTransform(1,0,0,1,0,0)}")
r("lava:[[42,28,38],[64,46,52],[88,66,66]]}[th]","lava:[[42,28,38],[64,46,52],[88,66,66]],...PL2}[th]")
r("g.fillStyle=GNT[MAP.id]?grdPat(GNT[MAP.id]):grass;","{const G=window.__new&&GN2[MAP.id]||GNT[MAP.id];g.fillStyle=G?grdPat(G):grass}")
r("propKind=k=>k==='rock'","propKind=k=>window.__new&&KM[GN2[MAP.id]]&&KM[GN2[MAP.id]][k]?KM[GN2[MAP.id]][k]:k==='rock'")
r("propHas=k=>!!(MAP&&NTH[MAP.theme]&&SCART[k])","propHas=k=>!!(MAP&&(NTH[MAP.theme]||window.__new)&&SCART[k])")
r("propPut(d);return}","propPut(d);if(window.__new)life2(d);return}")
r("function flwPut(f){if(!NTH[MAP.theme])return false;","function flwPut(f){if(window.__new&&f.c==='crack')return true;if(!NTH[MAP.theme]&&!window.__new)return false;")
r("try{SCART[k][v](X)}finally{g=og}const tc","try{SCART[k][v](X);const TT=window.__new&&(MAP.id==='canyon'&&/dune|cactus|rock_s|ruin|bone|bigskull/.test(k)?'rgba(196,84,48,.26)':MAP.id==='abyss'&&k==='dune'?'rgba(70,160,160,.62)':0);if(TT){g.globalCompositeOperation='source-atop';g.fillStyle=TT;g.fillRect(-62,-124,124,160);g.globalCompositeOperation='source-over'}}finally{g=og}const tc")
r("if(MAP.roads){g.fillStyle","if(MAP.roads&&window.__new)__road();else if(MAP.roads){g.fillStyle")
r("function drawOutpost(t){","function drawOutpost(t){if(window.__new){__camp();return}")
r("const K=tpKit(q);","const K=window.__new?__tpNew(q):tpKit(q);")
r("const key=p.k+'|'+(p.c||'')","const key=(window.__new?'n':'')+p.k+'|'+(p.c||'')")
r("g.save();g.translate(x,y);const w=120+(i%3)*40","if(window.__new){__big.put(__big.mesa(i),x,y);continue}g.save();g.translate(x,y);const w=120+(i%3)*40")
r("g.save();g.translate(x,y);g.fillStyle='rgba(0,0,0,.15)';el(0,2,10,3);cP(-3,-58,6,58,2)","if(window.__new){__big.put(__big.totem(),x,y);continue}g.save();g.translate(x,y);g.fillStyle='rgba(0,0,0,.15)';el(0,2,10,3);cP(-3,-58,6,58,2)")
r("  const c=C[i%4],h=70+(i%4)*26","  if(window.__new){__big.put(__big.gm(i),x,y);continue}const c=C[i%4],h=70+(i%4)*26")
r("const sq=1+.06*Math.sin(t/180+i);","if(window.__new){const S=1+.05*Math.sin(t/180+i);g.save();g.translate(x,y);g.scale(S,1/S);__big.put(__big.pad(),0,0);g.restore();continue}const sq=1+.06*Math.sin(t/180+i);")
r("else{const S=cpSpr(p.k,p.v);","else if(window.__new)Ls.push([p.y,()=>{if(p.k==='grave')propDraw('cgrave',p.x,p.y,1.05,0);else __big.put(__big.cp(p.k,p.v),p.x,p.y)}]);else{const S=cpSpr(p.k,p.v);")
r("if(p.k==='candle')Ls.push([p.y,()=>{","if(p.k==='candle')Ls.push([p.y,()=>{if(window.__new){const n=3+p.v,P0=propSprite('candle',p.v,0);g.globalAlpha=.8+.15*Math.sin(t/170+p.x);prSt('glO',p.x,p.y-20,1.1,1);g.globalAlpha=1;g.drawImage(P0.c,p.x+P0.x,p.y+P0.y,P0.w,P0.h);for(let i=0;i<n;i++){const fl=1+.15*Math.sin(t/90+i*2+p.x);prSt('flameO',p.x+(i-(n-1)/2)*7,p.y-10-((i*37+p.v*11)%14)+15*.26*fl,.26,.26*fl)}return}")
r("else if(p.k==='cflame')Ls.push([p.y,()=>{","else if(p.k==='cflame')Ls.push([p.y,()=>{if(window.__new){const fl=1+.1*Math.sin(t/110+p.x);prSt('glP',p.x,p.y-26,1.1,1.1);prSt('cflame',p.x,p.y,1.1,1.1);prSt('flameP',p.x,p.y-11+15*fl,1,fl);return}")
r("Ls.push([f.y,()=>{const x=f.x,y=f.y;","Ls.push([f.y,()=>{const x=f.x,y=f.y;if(window.__new){__big.put(__big.cp('font',0),x,y);g.globalAlpha=.6+.2*Math.sin(t/300);g.drawImage(cpGlow('rgba(140,220,255,.85)'),x-44,y-60,88,88);g.globalAlpha=1;return}")
r("Ls.push([-1e9,()=>{const y0=","Ls.push([-1e9,()=>{if(window.__new){carpet();return}const y0=")
r("const k=i%6;g.globalAlpha=1;g.save();g.translate(x,y);","const k=i%6;g.globalAlpha=1;if(window.__new){if(k===5)prSt('glO',x,y-50,1.2,1.2);__big.put(__big.mf(k),x,y);continue}g.save();g.translate(x,y);")
r("g.globalAlpha=1;g.fillStyle='#2a2420';g.beginPath();g.ellipse(x,y,14,6,0,0,7);","if(window.__new)__big.put(__big.pv(),x,y);g.globalAlpha=window.__new?0:1;g.fillStyle='#2a2420';g.beginPath();g.ellipse(x,y,14,6,0,0,7);")
s=s.replace('xmSnowOn=()=>XMA===1&&','xmSnowOn=()=>!window.__ns&&XMA===1&&')
open('/tmp/srv/sc2.html','w').write(s);h.U='http://localhost:8765/sc2.html'
MP={'field':(1600,1690),'road':(1600,2150),'mushwood':(1200,1100),'canyon':(1200,1300),'abyss':(1300,1500),'dungeon':(1200,1200),'cathedral':(1300,1330),'cathedral2':(1300,1950),'tower':(700,700),'starfall':(1300,1500),'mfactory':(1130,1000)}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await EA("(gUser=true,me.tut=9,window.__duskT=0,window.__ns=1,me.gm=1,me.god=1,0)")
    await A.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden!important}')
    for k in (sys.argv[1:] or MP):
      x,y=MP[k];T=Image.new('RGB',(1580,1560),(255,255,255));mp={'road':'field','cathedral2':'cathedral'}.get(k,k)
      for i in(0,1):
        await A.evaluate("v=>{window.__new=v}",i);await EA("(DCACHE={},setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mp,x,y));await A.wait_for_timeout(1600);await A.screenshot(path='/tmp/s.png');T.paste(Image.open('/tmp/s.png').convert('RGB'),(i*800,0))
      T.save(D+k+'.png')
    print(errs[:3]);await b.close()
asyncio.run(m())
