import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("window.__nyForce=1;try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','kn',60,'roomNY2',[],1000,jlv=50))
    await A.wait_for_timeout(1500)
    B=await page2(ctx,errs,'B',sv('Aria','ab',50,'roomNY2',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2500);E=A.evaluate
    for P in (A,B):await P.evaluate("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1900;setInterval(()=>{for(const[k,m]of [...__g.mobs])if(__g.MT[m.t].wb)__g.mobs.delete(k);if(__g.me.dead){__g.me.dead=false}__g.me.hp=Math.max(__g.me.hp,1000)},200)}")
    await E("()=>__g.nyBar()")
    r=await E("()=>[!!document.getElementById('nyI'),document.getElementById('nyI')&&document.getElementById('nyI').textContent,__g.nyCan()]");print(r)
    ck(r[0] and 'รับได้' in r[1] and r[2],'calendar chip shows claimable')
    r=await E("()=>{const m=(__g.me.ml||[]).find(x=>x.id==='exp0915');return m?[m.it,m.t]:null}");print(r);ck(r and r[0][0][0]=='nyexp','EXP-change mail with tickets')
    await E("()=>__g.nyUI()");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/merc/n1.png')
    r=await E("()=>{const me=__g.me,c=id=>(me.inv.find(x=>x.id===id)||{q:0}).q,z0=me.z,r0=c('red');__g.nyClaim();const a=[c('red')-r0,__g.nyCan()];__g.nyClaim();return a.concat([c('red')-r0,__g.nySt().n])}");print(r)
    ck(r==[20,False,20,1],'day 1 claim, second claim same day blocked')
    r=await E("()=>{const me=__g.me;for(let i=0;i<13;i++){__g.nySt().d='';__g.nyClaim()}__g.achCheck();return [__g.nySt().n,!!(me.ach&&me.ach.ny27),!!me.inv.find(x=>x.id==='wfw'),(me.inv.find(x=>x.id==='nyfw')||{q:0}).q,(me.inv.find(x=>x.id==='nyexp')||{q:0}).q]}");print(r)
    ck(r[0]==14 and r[1] and r[2] and r[3]==20,'14 days: title unlocked, wings + firecrackers')
    await E("()=>{const me=__g.me,x=me.inv.find(y=>y.id==='wfw');__g.equip(x);me.ttl='ny27'}")
    await A.wait_for_timeout(500)
    r=await E("()=>[__g.lookEv?__g.lookEv(__g.me):'',Object.keys(__g.WST||{}).length]");print(r)
    nb0=await B.evaluate("()=>__g.bfq.length")
    await E("()=>__g.useItem('nyfw')");await A.wait_for_timeout(250)
    r=await E("()=>__g.bfq.length");ck(r>0,'firecracker queues bursts locally')
    got=0
    for i in range(40):
        await B.wait_for_timeout(100)
        if await B.evaluate("()=>__g.bfq.length")>0:got=1;break
    ck(got,'other player sees the fireworks')
    await A.wait_for_timeout(500);await E("()=>{document.querySelectorAll('#dlg').forEach(d=>d.hidden=true);__g.nySt().n=4;__g.nySt().d='';__g.nyUI()}");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/merc/n2.png')
    await E("()=>{const c=document.querySelector('#dlg');if(c)c.hidden=true;document.querySelectorAll('.win').forEach(w=>{if(w.id==='dlg')w.hidden=true})}");await E("()=>{__g.me.potCd=0;__g.useItem('nyfw')}");await A.wait_for_timeout(700);await A.screenshot(path='/tmp/merc/n3.png')
    r=await E("()=>{const me=__g.me;me.potCd=0;__g.useItem('nyexp');return [me.xpbU>Date.now(),Math.round((me.xpbU-Date.now())/60000)]}");print(r);ck(r[0] and 59<=r[1]<=60,'EXP x2 ticket active 60 min')
    await A.wait_for_timeout(400)
    r=await E("()=>{const me=__g.me;me.lv=60;me.exp=0;me.potCd=0;__g.gainExp(1000,100);return [me.exp,!!document.getElementById('xpI')]}");print(r);ck(r[0]==2000,'EXP doubled')
    r=await E("()=>{const d=__g.ser();return [d.nyc&&d.nyc.n===__g.nySt().n,d.xpbU>0]}");print(r);ck(r==[True,True],'saved')
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
