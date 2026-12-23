import asyncio
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await c.add_init_script("localStorage.setItem('lumina-gfx','2');(()=>{const r=window.requestAnimationFrame.bind(window);window.__js=[];window.requestAnimationFrame=f=>r(t=>{const s=performance.now();f(t);window.__js.push(performance.now()-s)})})()");await c.add_init_script(path='/tmp/fake3.js');A=await page(c,[],'A',sv('มะลิ','kn',60,'fr',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    await EA("(setMap('field'),me.x=MAP.ws/2,me.y=MAP.ws/2+500,me.tx=me.x,me.ty=me.y,me.gm=1,me.god=1,0)");await A.wait_for_timeout(3000)
    await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];E("(()=>{mobs.clear();const T=MAP.bands[0].t.concat(MAP.bands[1].t).map(e=>e[0]);for(let i=0;i<10;i++){const m=spawnMob(T[i%T.length],me.x-140+(i%5)*70,me.y-160+(i/5|0)*260,-2);m.zx=m.x;m.zy=m.y;m.zz=1}return 0})()");setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);else{m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.sn=null}return 0})()"),50)}""")
    R={0:[],1:[]};Q={0:[],1:[]}
    J="ms=>new Promise(r=>{window.__js.length=0;const a=[];let l=performance.now(),s=l;const k=()=>{const n=performance.now();a.push(n-l);l=n;if(n-s<ms)requestAnimationFrame(k);else{a.sort((x,y)=>x-y);const j=window.__js.filter(x=>x>.3).sort((x,y)=>x-y);r([a[a.length>>1],j[j.length>>1],a.length])}};requestAnimationFrame(k)})"
    for old in(0,1,0,1,1,0,1,0,0,1,1,0):
      await EA(f"(window.__oldln={old},MSPR.clear(),BWS.clear(),BWQ.length=0,0)");await A.wait_for_timeout(2500);f=await A.evaluate(J,3000);R[old].append(f[0]);Q[old].append(f[1]);print('old' if old else 'new','frame %.1f js %.1f n %d'%tuple(f))
    for k in(1,0):print('old' if k else 'new','frame',sorted(round(x,1) for x in R[k]),'js',sorted(round(x,1) for x in Q[k]))
    await b.close()
asyncio.run(m())
