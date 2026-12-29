# v0.9.9946 from the owner's phone log: map edges are ordinary canvases and look the same; no false "chip lost"; icons a few at a time and all there in the end; portrait kept per look; the log names the slow part of the ground
import asyncio,sys,json,os
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'FAIL',n,x)
GR="""(()=>{try{const out={};for(const[mp,x,y]of[['starfall',626,2500],['volcano',2500,2500],['abyss',80,80],['canyon',80,2500],['mfactory',80,2500],['peak',900,1300]]){if(!MAPS[mp])continue;setMap(mp);DPS=2;pxScale();const c=document.createElement('canvas');c.width=360;c.height=640;const Gx=c.getContext('2d',{willReadFrequently:true}),og=g,W0=W,H0=H,Z0=Z,cx=cam.x,cy=cam.y;W=360;H=640;Z=.72;cam.x=x;cam.y=y;g=Gx;try{Gx.setTransform(Z,0,0,Z,W/2-x*Z,H/2-y*Z);if(mp==='peak'){for(let i=0;i<20;i++)PKG(0);if(PKM.work)while(!PKM.work(50,x,y));g.save();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,360,640);g.restore();PKG(0)}else{if(!edgeBack()){g.fillStyle='#555';g.fillRect(Math.max(0,x-400),Math.max(0,y-600),Math.min(WS,x+400)-Math.max(0,x-400),Math.min(WS,y+600)-Math.max(0,y-600))}edgeRim()}}finally{g=og;W=W0;H=H0;Z=Z0;cam.x=cx;cam.y=cy}const d=Gx.getImageData(0,0,360,640).data,o=[];for(let i=0;i<d.length;i+=4*7)o.push(d[i],d[i+1],d[i+2]);out[mp]=o}return JSON.stringify(out)}catch(e){return "ERR"+e.stack.slice(0,600)}})()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];res={}
    for v in['dbg']+(['dbg_9945'] if os.path.exists('/tmp/srv/dbg_9945.html') else []):
      h.U='http://localhost:8765/%s.html'%v;ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,0)");r=await A.evaluate("s=>__g[s]",GR);print(r[:600]) if r.startswith('ERR') else None;res[v]=json.loads(r);await ctx.close()
    if len(res)==2:
      for mp in res['dbg']:
        A1,B1=res['dbg'][mp],res['dbg_9945'][mp];d=sum(abs(x-y) for x,y in zip(A1,B1))/len(A1);T(mp+' looks as before',d<(1.2 if mp!='peak' else 2.5),round(d,3))
    h.U='http://localhost:8765/dbg.html';ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('m','rk',120,'main',[],900000,70));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);await E("(me.tut=9,me.god=1,0)")
    r=await E("(()=>{setMap('starfall');for(const f of edgeMake())f();return Object.entries(DCACHE).filter(([k])=>/^[ve]:/.test(k)).map(([k,v])=>[k,v.c.width>0,!v.c.getContext('2d').getContextAttributes().willReadFrequently])})()");T('edge pictures are ordinary canvases',len(r)==5 and all(x[1] and x[2] for x in r),r)
    # false alarm: slow frames but quick plain steps
    r=await E("(()=>{GW.st=0;GW.test={fill:0,pat:0,cpu:0,gpu:0};GW.bad=2;GW.rec=1;GW.lt=-1e9;GW.n=40;GW.ms=40*60;GW.t0=performance.now()-3000;FPA.st=performance.now()-60000;GW.s=[1,45*40,9*40,1,1];const n=gwLog.length,G=GFX;gwFrame(60);return[GW.st,GFX===G,gwLog.length-n>=0,gwLog[gwLog.length-1].r,gwLine()]})()");T('quick chip: graphics not lowered, noted for the owner',r[0]==0 and r[1] and r[3]=='chip ok' and 'การ์ดจอปกติ' in r[4] or 'chip is fine' in r[4],r)
    r=await E("(()=>{GW.test={fill:0,pat:9,cpu:30,gpu:12};GW.bad=2;GW.lt=-1e9;GW.st=0;GW.n=40;GW.ms=40*60;GW.t0=performance.now()-3000;gwFrame(60);const s=GW.st;GW.st=0;return s})()");T('slow chip: acts as before',r==1,r)
    # log names the part
    r=await E("(()=>{SMOON=1;GNM.m={};gmk();const t=performance.now();while(performance.now()-t<30);gmk('ขอบแมพ');gmk('ถนน');const x=gmTop();SMOON=0;return x})()");T('part of the ground named',r.startswith('ขอบแมพ 3') or r.startswith('map edge 3'),r)
    # icons
    await E("(()=>{setMap('field');me.x=me.tx=TOWN.x;me.y=me.ty=TOWN.y+150;const o=Object.keys(IT);for(let i=0;i<80;i++){const id=o[(i*41)%o.length];if(IT[id])me.inv.push({u:'z'+i,id,q:1,r:0})}for(const k in iconU)delete iconU[k];for(const k in iconC)delete iconC[k];invUI();return 0})()")
    await A.evaluate("()=>document.querySelectorAll('#dB [data-itab]')[0].click()");n0=await A.evaluate("()=>[document.querySelectorAll('#dB img[src*=\"#ic=\"]').length,document.querySelectorAll('#dB img').length]");await A.wait_for_timeout(2500);n1=await A.evaluate("()=>[document.querySelectorAll('#dB img[src*=\"#ic=\"]').length,[...document.querySelectorAll('#dB img')].filter(i=>i.src.startsWith('data:image/png')&&i.naturalWidth===96).length]");T('icons: some wait, all there soon after',n0[0]>5 and n1[0]==0 and n1[1]>=n0[0],[n0,n1])
    await E("(closeDlg(),0)");await E("(()=>{for(const k in iconU)delete iconU[k];FPA.st=performance.now()-60000;setInterval(()=>{vPerf=16},20);return 0})()");await A.wait_for_timeout(6000);T('made ahead while quiet',await E("Object.keys(iconU).length")>0,await E("Object.keys(iconU).length"))
    # portrait
    PX="(()=>{const c=document.querySelector('#ivPor');const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=0,n=0;for(let i=0;i<d.length;i+=4){h=(h*31+d[i]+d[i+1]*3+d[i+3])|0;if(d[i+3])n++}return[h,n]})()"
    await E("(PORC.clear(),bgTab='wear',invUI(),0)");await A.wait_for_timeout(250);a=await E(PX);await E("(closeDlg(),invUI(),0)");await A.wait_for_timeout(250);c=await E(PX);await E("(me.hr=(me.hr+2)%6,invUI(),0)");await A.wait_for_timeout(250);d=await E(PX);T('portrait: same picture again, new one for a new look',a[1]>500 and a==c and d[0]!=a[0] and d[1]>500,[a,c,d])
    T('kept portraits stay few',await E("(()=>{for(let i=0;i<12;i++){me.hs=i;invUI()}return PORC.size})()")<=6)
    T('no errors',not e,e[:3]);await b.close()
  print('PASS' if not bad else 'FAILED',ok,'/',ok+bad)
asyncio.run(m())
