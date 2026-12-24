# v0.9.983 trial tower: 4 levels, blessings, chests, own rooms, two players
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('มะลิ','kn',65,'twr',[],50000));ok=n=0;W=A.wait_for_timeout;EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    def T(nm,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm,x)
    await EA("(me.tut=0,me.qd=null,me.god=1,0)");await W(1500)
    op="(()=>{const n=NPC.find(x=>x.k==='tower');me.x=me.tx=n.x;me.y=me.ty=n.y+40;twSel=-1;openNpc(n)})()"
    await EA(op);await W(400);T('window opens on the level that fits Lv65',await EA("twSel")==1);await A.screenshot(path='/tmp/o/t344_win.png')
    await A.click('[data-twsel="3"]');await W(200);T('level 4 locked at Lv65',await A.locator('[data-twgo]').is_disabled());await A.click('[data-twsel="1"]');await W(200)
    T('own maps and art',await EA("TWT.every((T,i)=>MAPS[T.id].tt===i+1&&GNT[T.id]&&SONGS[T.id])"));T('all monsters and gear exist',await EA("TWT.every(T=>T.F.every(f=>f[1].every(w=>MT[w[0]]))&&T.eq.every(i=>IT[i])&&T.it.every(i=>IT[i[0]]))"),await EA("TWT.flatMap(T=>T.eq.filter(i=>!IT[i])).join()"))
    T('old monster numbers did not move',await EA("MT[27].n")=='อัศวินผู้คุมหอคอย' and await EA("MT[166].n")=='วิญญาณกระหายมนตร์')
    for k in range(4):
      await EA("(closeDlg(),me.lv=%d,me.twT=0,me._eb=null,me.hp=der(me).mhp,0)"%[35,65,95,120][k]);await EA("(warp(TWT[%d].id,700,1180),0)"%k);await W(2600)
      T('level %d map'%(k+1),await EA("MAP.tt")==k+1);await EA("(TW.t=0,0)");await W(1200);T('level %d floor 1 has its monsters'%(k+1),await EA("TW.f===1&&TW.s===2&&[...mobs.values()].every(m=>TWT[%d].F[0][1].some(w=>w[0]===m.t))&&mobs.size>3"%k),await EA("mobs.size"))
      await W(700);await A.screenshot(path='/tmp/o/t344_f%d.png'%(k+1))
      for f in range(1,5):
        await EA("(mobs.clear(),0)");await W(900);o=await EA("TB.o&&TB.o.slice()")
        if f==1:
          T('level %d: three different blessings'%(k+1),o and len(set(o))==3,o);await A.screenshot(path='/tmp/o/t344_b%d.png'%(k+1))
          if k==0:
            await A.click('[data-tbf]');await W(200);T('offer folds',await A.locator('#twB.fd').count()==1);await A.click('[data-tbf]');await W(200)
        await A.locator('[data-tbk]').first.click();await W(200)
        if f==4:T('level %d: four blessings held, offer gone'%(k+1),await EA("TB.l.length===4&&!TB.o&&!document.getElementById('twB')"),await EA("TB.l.join()"))
        await EA("(TW.t=0,0)");await W(500)
      T('level %d boss'%(k+1),await EA("[...mobs.values()].some(m=>m.t===TWT[%d].b)"%k));await W(1200);await A.screenshot(path='/tmp/o/t344_boss%d.png'%(k+1))
      z=await EA("me.z");await EA("(mobs.clear(),0)");await W(1000);T('level %d chest'%(k+1),await EA("me.z")>z and await EA("twDone(%d)"%k)==1 and await EA("dlgKind")=='twwin',await EA("me.z")-z)
      if k in(1,3):await A.screenshot(path='/tmp/o/t344_win%d.png'%(k+1))
      await EA("(closeDlg(),warp('field',1600,1710),0)");await W(1500);T('blessings end outside (%d)'%(k+1),await EA("TB.l.length===0&&!me._eb||TB.l.length===0"))
    # each blessing changes what it says
    await EA("(me.lv=120,me.god=0,warp('tower4',700,1180),0)");await W(2500);await EA("(TW.t=0,0)");await W(1000);await EA("(mobs.clear(),me.god=1,0)");await W(700)
    r=await EA("""(()=>{const o={},base=()=>{TB.l=[];me._eb=null;return JSON.parse(JSON.stringify(der(me)))},B=base();for(const k in TBL){TB.l=[k];me._eb=null;const D=der(me);o[k]=[D.atk/B.atk,D.mhp/B.mhp,D.def-B.def,(D.eb.ls||0)-(B.eb.ls||0),D.crit-B.crit,D.delay/B.delay,D.msp-B.msp,castK(D)/castK(B)].map(x=>+x.toFixed(2))}TB.l=[];me._eb=null;return o})()""")
    print(r);T('blessing numbers',r['might'][0]>1.1 and r['vital'][1]>1.15 and r['guard'][2]==25 and r['leech'][3]==3 and r['crit'][4]>=15 and r['haste'][5]<.9 and r['mana'][6]==200 and r['cast'][7]<.8)
    T('rise once',await EA("(()=>{TB.l=['rise'];TB.used=0;const sv=me.ln;me.ln=null;me.hp=0;const D=der(me),a=lnSave(D),h=me.hp;const b=lnSave(D);me.ln=sv;return a===true&&h>=Math.floor(D.mhp/2)&&!b})()"))
    T('keeper hunter +25% on bosses only',await EA("(()=>{const m={t:TWB4,rx:0,ry:0,id:1},q={t:0,rx:0,ry:0,id:2};TB.l=[];const a=uHitMod(m,1000),c=uHitMod(q,1000);TB.l=['hunt'];const b=uHitMod(m,1000),d=uHitMod(q,1000);TB.l=[];return b/a>1.24&&b/a<1.26&&c===d})()"))
    # two fresh players (the first one jumped levels, the cheat check would keep him apart): same level = same room
    await A.close();C=await page2(ctx,errs,'C',sv('ซีซี','kn',120,'twz',[],50000));B=await page2(ctx,errs,'B',sv('บีบี','wz',120,'twz',[],50000),slot=1);G=lambda P,q:P.evaluate("s=>__g['(('+s+'))']",q)
    for P in(C,B):await P.bring_to_front();await G(P,"(me.tut=0,me.god=1,warp('tower4',700,1180),0)");await P.wait_for_timeout(3000)
    for _ in range(10):
      for P in(C,B):await P.bring_to_front();await P.wait_for_timeout(1000)
      if await G(C,"TW.f")==1:break
    await B.wait_for_timeout(500);T('two players share level 4',await G(B,"others.size")==1);T('one host, same floor',await G(C,"TW.r+TW.f")==await G(B,"TW.r+TW.f") and await G(C,"isHost()")!=await G(B,"isHost()"))
    H=C if await G(C,"isHost()") else B
    await H.bring_to_front();await G(H,"(mobs.clear(),0)");await H.wait_for_timeout(1500)
    for P in(C,B,C,B):await P.bring_to_front();await P.wait_for_timeout(900)
    T('each player gets an own offer',await G(C,"!!TB.o") and await G(B,"!!TB.o"));await C.bring_to_front();await C.locator('[data-tbk]').first.click();T('a pick is personal',await G(C,"TB.l.length")==1 and await G(B,"TB.l.length")==0)
    await G(B,"(warp('tower3',700,1180),0)");await B.bring_to_front();await B.wait_for_timeout(3500);T('level 3 is another room',await G(B,"others.size")==0)
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(main())
