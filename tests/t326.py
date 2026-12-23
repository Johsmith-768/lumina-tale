# v0.9.965 new scenery: every prop kind and shape draws, ground tile seamless, warm-up empties, moving parts, snow, no errors, frame cost (arg shot = picture folder)
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));E=A.evaluate;EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.gm=1,me.god=1,0)")
    r=await EA("(()=>{const bad=[];let n=0;setMap('field');for(const k in SCART)if(Array.isArray(SCART[k]))SCART[k].forEach((_,v)=>{for(const X of[0,1]){n++;const s=propSprite(k,v,X);if(!s||s.w<3||s.h<3)bad.push(k+v);if(s.w>=123.5||s.y<=-123.8)bad.push('cut '+k+v)}});return{n,bad}})()");print(r);chk(not r['bad'],'all %d pictures draw and none is cut'%r['n'])
    for th in('grass','forest','sand','ice','lava'):
      r=await EA("(()=>{const c=grdTile('%s',512),d=c.getContext('2d').getImageData(0,0,512,512).data,D=(a,b)=>{let s=0;for(let k=0;k<3;k++)s+=Math.abs(d[a+k]-d[b+k]);return s};let e=0,m=0,op=1;for(let i=0;i<512;i++){e+=D(i*2048,i*2048+511*4)+D(i*4,511*2048+i*4);m+=D(i*2048+800,i*2048+804)+D(200*2048+i*4,201*2048+i*4);if(d[i*2048+3]<255)op=0}return[e/1024,m/1024,op]})()"%th);chk(r[0]<r[1]*2.5+6 and r[2],'%s tile has no seam (edge %.1f, inside %.1f)'%(th,r[0],r[1]))
    for mp,x,y in(('field',1000,2300),('field',1600,1850),('forest',1100,1700),('desert',1500,1600),('icecastle',900,1500),('volcano',1400,1500),('mushwood',1200,1200),('canyon',1200,1300),('peak',900,900),('arena',1000,1000),('starfall',1300,1300),('abyss',1300,1300)):
      await EA("(setMap('%s'),me.x=me.tx=%d,me.y=me.ty=%d,0)"%(mp,x,y));await A.wait_for_timeout(1200);[await A.wait_for_timeout(300) for _ in range(20) if await EA("PWQ.length")]
      r=await EA("({q:PWQ.length,ms:(()=>{const f=[];for(let i=0;i<12;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);f.push(performance.now()-a)}f.sort((a,b)=>a-b);return +f[6].toFixed(1)})(),kinds:[...new Set(deco.map(d=>d.k))].filter(k=>NTH[MAP.theme]&&!SCART[propKind(k)])})");chk(r['q']==0,'%s: pictures ready, frame %s ms, still old art: %s'%(mp,r['ms'],r['kinds']))
      if len(sys.argv)>1:await A.screenshot(path='%s/%s_%d.png'%(sys.argv[1],mp,x))
    r=await EA("(()=>{setMap('icecastle');const cv=document.createElement('canvas');cv.width=cv.height=200;const q=cv.getContext('2d'),og=g,t0=Date.now;const sum=()=>{const d=q.getImageData(0,0,200,200).data;let s=0;for(let i=0;i<d.length;i++)s+=d[i]*(i%97);return s};const o={};g=q;try{for(const k of['bluefire','crystal']){const a=[];for(let i=0;i<4;i++){q.clearRect(0,0,200,200);FTL=1;FT=(FT||now())+137*(i+1);propPut({k,x:100,y:150,s:1});a.push(sum())}o[k]=new Set(a).size}}finally{g=og;FTL=0}return o})()");print(r);chk(all(v>1 for v in r.values()),'fire and crystal are alive')
    r=await EA("(()=>{const a=mobs.size;setGfx(0);const p=grdPat('grass'),T=GRDP.T;setGfx(2);grdPat('grass');return[T,GRDP.T]})()");chk(r==[512,1024],'low graphics use the small ground tile %s'%r)
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
