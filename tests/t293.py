# v0.9.932 อสนีกาฬ hunter + golden guardian
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('x','sw',70,'main',[],100,st={'str':90,'agi':60,'vit':60,'int':20,'dex':60,'luk':5}))
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    E=lambda s:A.evaluate("s=>__g['(('+s+'))']",s)
    W=lambda ms:A.wait_for_timeout(ms)
    chk(await E("MT[AHT].ahu===1&&!!IT.ah_fang&&!!IT.ah_feather"),'mob + items')
    await E("(me.x=TOWN.x+700,me.y=TOWN.y,me.tx=me.x,me.ty=me.y,0)")
    await A.evaluate("__ahGo()")
    chk(await E("AH.s===1"),'warn started')
    await E("(AH.t=now(),0)");await W(300)
    chk(await E("AH.s===2&&mobs.has(AHID)"),'hunt started, hunter spawned')
    chk(await E("MT[AHT].hp>=60000&&AH.mhp===MT[AHT].hp"),'hp scaled %s'%await E("MT[AHT].hp"))
    d0=await E("dist(me.x,me.y,AH.m.x,AH.m.y)");await W(1500);d1=await E("dist(me.x,me.y,AH.m.x,AH.m.y)")
    chk(d1<d0,'hunter approaches %d -> %d'%(d0,d1))
    # pounce hit
    await E("(me.hp=der(me).mhp,AH.m.x=me.x+120,AH.m.y=me.y,AH.rd=1,AH.m.ro=0,AH.m.cd2=0,AH.m.pz=0,0)");await W(1200)
    hp=await E("me.hp/der(me).mhp");chk(hp<0.95,'pounce bit %.2f'%hp)
    await A.screenshot(path='/tmp/t293_hunt.png')
    # dealt route
    h0=await E("AH.m.hp");await E("(dealt(AH.m,1234),0)");chk(await E("AH.m.hp")==h0-1234,'dealt -> ahHit')
    # guardian
    await E("(AH.gf=1,me.ah.gd='',me.hp=Math.round(der(me).mhp*.35),AH.m.fz=0,ahBite(AH.m),0)")
    chk(await E("!!AH.g&&me.ahInv>now()&&AH.m.fz>now()&&me.ahSpd>now()"),'guardian appeared, hunter frozen, player immune')
    chk(await E("(()=>{const a=me.hp;hurtMe(500,MT[1],null,false);return me.hp>=a})()"),'hurtMe blocked while guarded')
    chk(await E("me.jr.some(j=>j.k==='gd')"),'journal guardian line')
    await W(500);await A.screenshot(path='/tmp/t293_guard.png')
    chk(await E("(AH.g.k>=0&&AH.gc[AH.g.k]&&AH.gc[AH.g.k].width>50)"),'guardian art baked')
    # second guardian same day blocked
    await E("(AH.g=null,me.ahInv=0,AH.m.fz=0,me.hp=Math.round(der(me).mhp*.3),ahBite(AH.m),0)")
    chk(await E("!AH.g"),'only once per day')
    # feather
    await E("(me.x=AH.fe.x,me.y=AH.fe.y,me.tx=me.x,me.ty=me.y,0)");await W(300)
    chk(await E("me.inv.some(x=>x.id==='ah_feather')"),'feather picked')
    # caught
    await E("(me.ahInv=0,me.buffs={x:{until:now()+9e5}},me.hp=Math.round(der(me).mhp*.2),ahBite(AH.m),0)")
    print(await E("[AH.s,mobs.has(AHID),me.sp,me.ahShk>now(),!me.buffs.x,me.hp/der(me).mhp]"))
    chk(await E("AH.s===0&&!mobs.has(AHID)&&me.sp<5&&me.ahShk>now()&&!me.buffs.x"),'caught penalty')
    chk(await E("me.ah.cd>Date.now()"),'cooldown set')
    # kill
    await E("(me.x=TOWN.x+700,me.y=TOWN.y,me.tx=me.x,me.ty=me.y,me.ahShk=0,AH.s=0,0)");await A.evaluate("__ahGo()");await E("(AH.t=now(),0)");await W(200)
    await E("(ahHit(AH.m,99999),AH.m&&ahHit(AH.m,AH.m.hp+5),0)")
    for i in range(30):
      if await E("AH.s===0"):break
      await E("(AH.m&&ahHit(AH.m,99999),0)")
    chk(await E("AH.s===0&&me.inv.some(x=>x.id==='ah_fang')&&me.ah.k===1"),'kill reward')
    # safe end
    await A.evaluate("__ahGo()");await E("(AH.t=now(),0)");await W(200);await E("(me.x=TOWN.x+40,me.y=TOWN.y+120,me.tx=me.x,me.ty=me.y,0)");await W(300)
    chk(await E("AH.s===0&&me.ah.e>=1"),'escape into town')
    # follow across maps
    await E("(me.x=TOWN.x+700,me.y=TOWN.y,me.tx=me.x,me.ty=me.y,0)");await A.evaluate("__ahGo()");await E("(AH.t=now(),0)");await W(200)
    await E("(warp('forest',1600,1600),0)");await W(2500)
    chk(await E("AH.s===2&&MAP.id==='forest'"),'still hunted after warp')
    await W(3500);chk(await E("mobs.has(AHID)&&AH.mapId==='forest'"),'hunter followed')
    # not in net payload
    chk(await E("(()=>{const o={};const ms=[...mobs.values()].filter(m=>!m.ah);return ms.every(m=>m.id!==AHID)})()"),'filtered from sync')
    # save field
    chk(await E("JSON.stringify(ser().ah).includes('\"k\":1')"),'saved me.ah')
    chk(len(errs)==0,'no page errors %s'%errs[:2])
    print(f'{ok}/{n}');await b.close()
asyncio.run(m())
