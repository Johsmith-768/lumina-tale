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
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Johstar','rk',60,'roomB',[],1000,jlv=50))
    await A.wait_for_timeout(2500)
    E=A.evaluate
    print(await E("()=>[__g.isHost(),__g.MAP.id,__g.BCORE,__g.BSNM,__g.XBT,__g.MT[__g.XBT].bk]"))
    # pure checks: shapes
    r=await E("""()=>{const v={k:'sball',x:1000,y:1000,r:46,a:0,L:560},w={k:'quake',x:0,y:0,r:165,L:340},c={k:'stomp',x:0,y:0,r:170};
      return [__g.bIn(v,1300,1000),__g.bIn(v,1300,1000+80),__g.bIn(v,900,1000),__g.bIn(w,0,0),__g.bIn(w,250,0),__g.bIn(w,0,250*.42),__g.bIn(w,500,0),__g.bIn(c,0,60),__g.bIn(c,0,90)]}""")
    ck(r==[True,False,False,False,True,True,False,True,False],'shape hit tests '+str(r))
    # snowman
    await E("()=>{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;const m=__g.spawnMob(__g.XBT,1350,1000,-1);m.tg=__g.my6();window.__sm=m}")
    sb=None
    for i in range(30):
        await A.wait_for_timeout(200)
        sb=await E("()=>{const v=__g.lev.find(v=>v.k==='sball');return v?[v.a,v.L,v.mid,v.r]:null}")
        if sb:break
    await A.wait_for_timeout(300)
    r=await E("()=>[__g.lev.map(v=>v.k),0,(()=>{const f=document.getElementById('tgF');return f&&!f.hidden?f.textContent:''})(),__g.bBanEl&&__g.bBanEl.textContent]")
    tg=r[2]
    for i in range(10):  # #tgF refreshes on a throttle; under load it can lag a few hundred ms
        if 'มนุษย์หิมะยักษ์' in tg:break
        await A.wait_for_timeout(200);tg=await E("()=>{const f=document.getElementById('tgF');return f&&!f.hidden?f.textContent:''}")
    print(r);ck('sball' in r[0],'snowman throws snowball line');ck('มนุษย์หิมะยักษ์' in tg,'boss frame (#tgF) shows');ck('มนุษย์หิมะยักษ์' in (r[3] or ''),'intro banner')
    ck(sb and sb[1]==560 and sb[2]>0,'event carries angle/length/id '+str(sb))
    await A.screenshot(path='/tmp/merc/b1.png')
    hp0=await E("()=>__g.me.hp")
    # phase 2
    await E("()=>{const m=window.__sm;m.hp=__g.MT[m.t].hp*.55;__g.me.hp=99999}")
    await A.wait_for_timeout(600)
    r=await E("()=>{const m=window.__sm;let n=0;for(const o of __g.mobs.values())if(o.t===__g.BSNM)n++;return [__g.bPh(m),(__g.BST.get(m.id)||{}).ph,n,__g.bBanEl.textContent]}")
    print(r);ck(r[0]==2 and r[1]==2,'phase 2 reached');ck(r[2]==3,'3 snow minions');ck('กลิ้ง' in r[3],'phase banner')
    await A.wait_for_timeout(3200)
    r=await E("()=>[__g.lev.map(v=>v.k),!!window.__sm.chg]");print(r)
    await A.screenshot(path='/tmp/merc/b2.png')
    ck('roll' in r[0] or r[1],'roll charge telegraphed')
    stg=0
    for i in range(30):
        await A.wait_for_timeout(250)
        s=await E("()=>{const S=__g.BST.get(window.__sm.id);return S&&S.stag>Date.now()-1e12&&S.stag>performance.timeOrigin*0+0?S.stag:0}")
        st=await E("()=>{const S=__g.BST.get(window.__sm.id);return !!(S&&S.stag>0)}")
        if st:stg=1;break
    ck(stg,'dizzy after roll')
    await A.screenshot(path='/tmp/merc/b3.png')
    r=await E("()=>{const m=window.__sm;return [__g.bHitMod(m,100),(()=>{const f=document.getElementById('tgF');return f&&!f.hidden?f.textContent:''})()]}");print(r)
    ck(r[0]==150 and 'เปิดช่อง' in r[1],'stagger: +50% dmg + #tgF tag')
    # kill -> minions cleaned, victory banner
    await E("()=>__g.killMob(window.__sm)")
    await A.wait_for_timeout(500)
    r=await E("()=>{let n=0;for(const o of __g.mobs.values())if(o.t===__g.BSNM)n++;return [n,__g.bBanEl.textContent]}");print(r)
    ck(r[0]==0,'minions removed on death');ck('พิชิต' in r[1],'victory banner')
    # golem
    gi=await E("()=>__g.MT.findIndex(x=>x.bk==='golem')");ck(gi>=0,'golem tagged')
    await E(f"()=>{{const me=__g.me;me.x=me.tx=2600;me.y=me.ty=1000;const m=__g.spawnMob({gi},2700,1000,-1);m.tg=__g.my6();window.__gm=m;__g.me.hp=99999}}")
    await A.wait_for_timeout(4000)
    r=await E("()=>__g.lev.map(v=>v.k)");print(r);ck('stomp' in r or 'rock' in r,'golem stomp/rock')
    # stomp damage on me
    await E("()=>{const me=__g.me;me.x=me.tx=1600;me.y=me.ty=1600;me.hp=__g.der(me).mhp;window.__h0=me.hp;__g.bossEvent('stomp',__g.me.x,__g.me.y,170,300,window.__gm.t,0,0,window.__gm.id)}")
    await A.wait_for_timeout(700)
    hp=await E("()=>window.__h0-__g.me.hp");ck(hp>0,'stomp hurts player inside '+str(hp))
    await E("()=>{const me=__g.me;me.hp=__g.der(me).mhp;window.__h0=me.hp;__g.bossEvent('stomp',__g.me.x+400,__g.me.y,170,300,window.__gm.t,0,0,window.__gm.id)}")
    await A.wait_for_timeout(700)
    hp=await E("()=>window.__h0-__g.me.hp");ck(hp<=0,'stomp misses player outside '+str(hp))
    await E("()=>{const me=__g.me;me.x=me.tx=2600;me.y=me.ty=1000;me.hp=99999;const m=window.__gm;m.hp=__g.MT[m.t].hp*.55}")
    await A.wait_for_timeout(700)
    r=await E("()=>{const m=window.__gm,S=__g.BST.get(m.id)||{};let c=null;for(const o of __g.mobs.values())if(o.t===__g.BCORE)c=o.id;return [S.arm>0,c,__g.bHitMod(m,100),(()=>{const f=document.getElementById('tgF');return f&&!f.hidden?f.textContent:''})()]}");print(r)
    ck(r[0] and r[1] and r[2]==20,'armor phase: core spawned, -80% dmg');ck('เกราะหิน' in r[3],'#tgF armor tag')
    await A.screenshot(path='/tmp/merc/b4.png')
    await E("()=>{for(const o of [...__g.mobs.values()])if(o.t===__g.BCORE)__g.killMob(o)}")
    await A.wait_for_timeout(700)
    r=await E("()=>{const m=window.__gm,S=__g.BST.get(m.id)||{};return [S.arm,__g.bHitMod(m,100)]}");print(r)
    ck(r[0]==0 and r[1]==150,'core broken: armor off + dizzy')
    await A.wait_for_timeout(3600)
    # earlier steps move the player around; the golem may chase past its 650px leash and drop its target
    # (it is passive, so it never re-aggros). Put it back at its spawn with a target before phase 3.
    await E("()=>{const m=window.__gm,me=__g.me;m.x=m.sx;m.y=m.sy;me.x=me.tx=m.sx-60;me.y=me.ty=m.sy;me.hp=99999;m.tg=__g.my6();m.hp=__g.MT[m.t].hp*.25;m.bc.a=0}")
    # the Lv60 tester kills a 25%-HP golem in ~3 s, sometimes just before the queued quake (1.6 s after the stomp):
    # drop the player's target and keep the golem at 25% while waiting.
    found=0
    for i in range(24):
        await E("()=>{const m=window.__gm,me=__g.me;me.at=0;me.tx=me.x;me.ty=me.y;if(m.hp>0)m.hp=Math.max(m.hp,__g.MT[m.t].hp*.25)}")
        await A.wait_for_timeout(250)
        if 'quake' in await E("()=>__g.lev.map(v=>v.k)"):found=1;break
    ck(found,'phase 3: stomp + quake ring')
    await A.screenshot(path='/tmp/merc/b5.png')
    print('errs',errs[:5]);ck(not errs,'no page errors')
    await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
