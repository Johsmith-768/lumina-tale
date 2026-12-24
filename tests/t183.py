exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.18: wings (equip, float, sync to others) + unique rainbow monsters (spawn, minions, shield, loot, sync) + prism items
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rk',99,'roomU1',[{'u':'w1','id':'wdragon','q':1,'r':0,'c':[]},{'u':'w2','id':'uprism','q':1,'r':0,'c':[]},{'u':'w3','id':'ucloak','q':1,'r':0,'c':[]},{'u':'w4','id':'uegg','q':1,'r':0,'c':[]}],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',99,'roomU1',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2500)
    info=await A.evaluate("()=>{const M=__g.MT;return [M.length,M.filter(T=>T.un).length,M.filter(T=>T.umn).length,Object.keys(__g.IT).filter(k=>k.startsWith('pc_')).length]}")
    print('MT,un,umn,prism cards',info);assert info[1]>=20 and info[1]==info[2] and info[3]>=15
    # ---- wings: equip, others see them
    await A.evaluate("()=>{__g.me.gm=1;__g.me.god=1;__g.equip(__g.me.inv.find(x=>x.id==='wdragon'))}")
    await A.wait_for_timeout(1500)
    ey=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&o.p.ey}");print('B sees A eye',ey);assert ey=='wd'
    # ---- unique: make one from a nearby normal field mob, host = whoever
    host=await A.evaluate("()=>__g.isHost()");H,O=(A,B) if host else (B,A)
    r=await H.evaluate("""()=>{const me=__g.me;let m=null;for(const o of __g.mobs.values()){const T=__g.MT[o.t];if(!T.boss&&!T.mini&&!T.minion&&!o.ex&&!o.sm){m=o;break}}if(!m)m=__g.spawnMob(0,me.x+200,me.y,-2);uniqMake(m);window.__U=m;
      const mins=[...__g.mobs.values()].filter(o=>__g.MT[o.t].umn).length;return [__g.MT[m.t].n,__g.MT[m.t].un,mins,m.hp]}""")
    print('unique',r);assert r[1]==1 and r[2]==4
    await O.wait_for_timeout(3000)
    seen=await O.evaluate("()=>[...__g.mobs.values()].filter(o=>__g.MT[o.t].un||__g.MT[o.t].umn).map(o=>[o.id,__g.MT[o.t].un?'U':'m'])");hs=await H.evaluate("()=>[...__g.mobs.values()].filter(o=>__g.MT[o.t].un||__g.MT[o.t].umn).map(o=>[o.id,__g.MT[o.t].un?'U':'m',o.x|0,o.y|0])");print('other sees',seen,'host',hs,await H.evaluate("()=>__g.mobs.size"));assert len(seen)==5
    # shield: hit while minions alive -> 20%
    d=await H.evaluate("()=>{const m=__U,h0=m.hp;hostHit(m.id,10000,'zz');return h0-m.hp}");print('shielded dmg',d);assert 1900<=d<=2100
    # passive: unique has no target before being hit by someone? (it now has one)
    # kill minions, then full damage
    await H.evaluate("()=>{for(const o of [...__g.mobs.values()])if(__g.MT[o.t].umn)hostHit(o.id,1e5,'zz')}")
    d2=await H.evaluate("()=>{const m=__U,h0=m.hp;hostHit(m.id,10000,'zz');return h0-m.hp}");print('unshielded',d2);assert d2==10000
    # kill by A (A must be within participants & have dealt damage)
    await A.evaluate("()=>{const m=[...__g.mobs.values()].find(o=>__g.MT[o.t].un);__g.me.x=m.rx;__g.me.y=m.ry+60;dealt(m,10)}");await A.wait_for_timeout(800)
    await H.evaluate("()=>{const m=__U;m.hp=5;hostHit(m.id,99999,'zz')}");await A.wait_for_timeout(2500)
    inv=await A.evaluate("()=>[(__g.me.inv.find(x=>x.id==='pshard')||{}).q|0,JSON.stringify(__g.me.uk),__g.me.lud]");print('A loot',inv);assert inv[0]>=5 and inv[1]!='[]'
    # prism card recipe unlocked
    rc=await A.evaluate("()=>{const k=__g.me.uk[0];return [crOpen(['x',1,[],0,'prism','uk:'+k]),crOpen(['x',1,[],0,'prism','uk:999'])]}");print('prism recipe open',rc);assert rc==[True,False]
    await A.evaluate("()=>{__g.openNpc(__g.NPC.find(n=>n.k==='craft'))}");await A.wait_for_timeout(300);print('crt',await A.evaluate("()=>[...document.querySelectorAll('[data-crt]')].map(e=>e.dataset.crt+':'+e.offsetWidth)"));await A.evaluate("()=>document.querySelector('[data-crt=prism]').click()");await A.wait_for_timeout(300)
    rows=await A.evaluate("()=>[...document.querySelectorAll('[data-wcs]')].map(e=>e.getAttribute('aria-label'))");print('prism tab',rows);assert len(rows)>=7
    await A.screenshot(path='/tmp/vx/t183_craft.png');await A.evaluate("()=>__g.closeDlg()")
    # egg -> rainbow pet, B sees rb flag
    await A.evaluate("()=>window.__ui('uegg')");await A.wait_for_timeout(1500)
    pet=await A.evaluate("()=>__g.me.pet");print('pet',pet);assert pet and pet['rb']==1
    pt=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o.p.pt}");print('B sees pet',pt);assert pt and pt[2]==1
    # cloak: drop below 25% -> hidden
    await A.evaluate("()=>{const me=__g.me;me.god=0;me.gm=0;__g.equip(me.inv.find(x=>x.id==='ucloak'));me._eb=null;const D=__g.der(me);me.hp=Math.floor(D.mhp*.3);hurtMe(Math.floor(D.mhp*.1),__g.MT[0],null)}")
    hid=await A.evaluate("()=>[__g.me.hid>performance.now()||__g.me.hid>0,__g.me.uclT>0]");print('cloak',hid);assert hid[1]
    # prism accessory: 6th hit bonus
    bon=await A.evaluate("()=>{const me=__g.me;me.gm=1;me.god=1;__g.equip(me.inv.find(x=>x.id==='uprism'));me._eb=null;const m=__g.spawnMob(0,me.x+50,me.y,-2);m.hp=1e9;const r=[];for(let i=0;i<6;i++)r.push(uHitMod(m,100));return r}")
    print('prism hits',bon);assert bon[5]>=125 and bon[0]==100
    # bound: cannot store / sell
    w=await A.evaluate("()=>storPut(__g.me.inv.find(x=>x.id==='pshard')?'none':'none')")
    s2=await A.evaluate("()=>{__g.me.gm=0;const x={u:'zz',id:'uegg',q:1};__g.me.inv.push(x);const r=storPut('zz');const y=__g.STOR2.inv.find(v=>v.id==='uegg');return [r,!!(y&&y.o&&y.o===__g.frId())]}");print('store bound (v0.9.3: allowed, tagged to this character)',s2);assert s2[1]
    print('ERR',errs[:5]);assert not errs;await b.close()
asyncio.run(main())
