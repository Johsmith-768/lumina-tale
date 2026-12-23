# v0.9.968 moon gates and arena: every gate of every map draws, is made ahead, still warps; arena parts; floor dropped after leaving (arg = picture folder)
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
    A=await page(ctx,errs,'A',sv('มะลิ','kn',120,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.gm=1,me.god=1,0)")
    r=await EA("(()=>{const o=[],ds=new Set();for(const k in MAPS){setMap(k);for(const p of MAP.portals||[]){ds.add(p.to);const s=gateMake(p);if(!s||s.w<90||s.h<90||s.w>131||s.y<=-111.8)o.push([k,p.to,s&&s.w,s&&s.h])}}return[o,[...ds]]})()");print(r);chk(not r[0],'every gate of every map draws, none cut (%d places)'%len(r[1]))
    for mp in('field','desert','arena'):
      await EA("(setMap('%s'),me.x=me.tx=1000,me.y=me.ty=900,0)"%mp);await A.wait_for_timeout(900);[await A.wait_for_timeout(300) for _ in range(20) if await EA("PWQ.length")]
      chk(await EA("MAP.portals.every(p=>DCACHE['b:gate'+p.to+(p.cave?1:0)])"),mp+': gates are made ahead')
    r=await EA("({c:TP.filter(p=>p.k==='crowd').length,b:TP.filter(p=>p.k==='abanner').length,w:TP.filter(p=>p.k==='awall').length,empty:TP.filter(p=>!(tpSprite(p).w>4)).length,f:!!AGC,pil:propKind('pillar')})");print(r);chk(r['c']==6 and r['b']==12 and r['w']>20 and r['empty']==0 and r['f'] and r['pil']=='pillar_a','arena: stands, banners, walls, floor')
    if len(sys.argv)>1:
      for q in((1000,760),(250,1000)):
        await EA("(me.x=me.tx=%d,me.y=me.ty=%d,0)"%q);await A.wait_for_timeout(700);await A.screenshot(path='%s/ar_%d.png'%(sys.argv[1],q[0]))
    r=await EA("(()=>{const f=[];for(let i=0;i<30;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);f.push(performance.now()-a)}f.sort((a,b)=>a-b);return +f[15].toFixed(1)})()");print('arena frame ms',r)
    await EA("(setMap('field'),me.gm=0,me.god=0,0)");chk(await EA("!AGC"),'arena floor dropped after leaving')
    q=await EA("(()=>{const p=MAP.portals.find(p=>p.to==='forest');me.x=me.tx=p.x;me.y=p.y+90;me.ty=p.y;return 1})()");
    for _ in range(20):
      await A.wait_for_timeout(300)
      if await EA("MAP.id")=='forest':break
    chk(await EA("MAP.id")=='forest','walking into the gate still warps')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
