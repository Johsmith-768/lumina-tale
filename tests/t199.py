exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.9.0 Christmas event: date gate + owner switch, santa NPC + exchange, sock drops, gift boxes, costumes sync, Giant Snowman spawn/loot, scene draw
import sys
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rk',99,'roomXM1',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',60,'roomXM1',[],1000,jlv=40),slot=1)
    await A.wait_for_timeout(2500)
    # ---- off by default on 4 Dec (unless the real date is in the window)
    st=await A.evaluate("()=>{const d=new Date(),m=d.getMonth(),dd=d.getDate();return [__g.XMA,__g.NPC.some(n=>n.k==='santa'),(m===11&&dd>=11)||(m===0&&dd<=7)]}")
    print('default',st);assert st[0]==(1 if st[2] else 0) and st[1]==st[2]
    for P in(A,B):await P.evaluate("()=>__g.xmOn('on')")
    st=await A.evaluate("()=>[__g.XMA,__g.NPC.filter(n=>n.k==='santa').length,__g.TP.filter(p=>p.k==='seat').length]")
    print('on',st);assert st==[1,1,1]
    await A.wait_for_timeout(600)
    # ---- every new item has an icon, looks registered
    r=await A.evaluate("()=>{const ids=['xsock','xbell','xcane','xglobe','xgift_r','xgift_b','xgift_g','xc_santa','xc_antler','xc_elf','xc_beard','xc_nose','xc_frost'].filter(k=>__g.IT[k]);return ids.map(id=>[id,(__ic(id)||'').length>200])}")
    print('icons',r);assert len(r)==13 and all(x[1] for x in r)
    # ---- sock drops from normal mobs (host kills, A is participant)
    n=await A.evaluate("""()=>{const me=__g.me;me.gm=1;me.god=1;let c0=__g.gi.filter(i=>i.id==='xsock').reduce((a,i)=>a+(i.q||1),0);
      for(let i=0;i<120;i++){const m=__g.spawnMob(0,me.x+40,me.y+20,-2);__g.killMob(m)}return __g.gi.filter(i=>i.id==='xsock').reduce((a,i)=>a+(i.q||1),0)-c0}""")
    print('socks dropped from 120 kills',n);assert 15<=n<=70
    # ---- santa exchange
    await A.evaluate("()=>{__g.addItem('xsock',1500);__g.addItem('xbell',12)}")
    got=await A.evaluate("""()=>{const S=__g.NPC.find(n=>n.k==='santa');__g.openNpc(S);const rows=document.querySelectorAll('#dB [data-xmr]').length;
      for(const i of [9,3,4,5,6,7,8,1,2,0,10]){const b=document.querySelector('#dB [data-xmr="'+i+'"]');if(b&&!b.disabled)b.click()}
      const inv={};for(const x of __g.me.inv)inv[x.id]=(inv[x.id]||0)+x.q;return [rows,inv]}""")
    print('santa',got[0],{k:v for k,v in got[1].items() if k.startswith('x')})
    inv=got[1];assert got[0]==11 and inv.get('xc_frost')==1 and inv.get('xc_santa')==1 and inv.get('xc_nose')==1 and inv.get('xcane')==5 and inv.get('xglobe')==1
    assert inv.get('xsock',0)==0 and not inv.get('xgift_r') and inv.get('xbell')==12-5-2-1, inv
    # ---- gift boxes + candy cane
    r=await A.evaluate("""()=>{__g.addItem('xgift_r',6);__g.addItem('xgift_b',6);__g.addItem('xgift_g',6);const me=__g.me;const out=[];
      for(const id of['xgift_r','xgift_b','xgift_g'])for(let i=0;i<6;i++){me.potCd=0;__g.useItem(id)}
      me.god=0;me.gm=0;const D=__g.der(me);me.hp=10;me.potCd=0;__g.useItem('xcane');out.push(me.hp>10);me.gm=1;me.god=1;
      for(const id of['xgift_r','xgift_b','xgift_g'])out.push(__g.me.inv.filter(x=>x.id===id).length);return out}""")
    print('boxes/cane',r);assert r[0] and r[2]==0 and r[3]==1
    # ---- costumes: equip and B sees them
    await A.evaluate("()=>{const f=id=>__g.me.inv.find(x=>x.id===id);__g.equip(f('xc_santa'));__g.equip(f('xc_nose'));__g.equip(f('xc_frost'))}")
    await A.wait_for_timeout(1800)
    lk=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&[o.p.hv,o.p.mo,o.p.ey]}");print('B sees',lk);assert lk==['xsanta','rn','wf']
    # ---- Giant Snowman: host spawns it, only hitters get loot, field boss timer untouched
    host=A if await A.evaluate("()=>__g.isHost()") else B
    other=B if host is A else A
    await host.evaluate("()=>{const me=__g.me;me.x=2300;me.y=1330;__g.setXBA(performance.now()-1)}")
    await host.wait_for_timeout(2500)
    s=await host.evaluate("()=>{const m=[...__g.mobs.values()].find(m=>__g.MT[m.t].xm);return m?[m.id,__g.MT[m.t].n,m.hp]:null}");print('snowman',s);assert s
    await other.wait_for_timeout(1500)
    seen=await other.evaluate("t=>[...__g.mobs.values()].some(m=>m.t===t)",await host.evaluate("()=>__g.XBT"))
    print('other sees snowman',seen);assert seen
    b0=await host.evaluate("()=>__g.me.inv.filter(x=>x.id==='xbell').reduce((a,x)=>a+x.q,0)")
    await host.evaluate("()=>{const m=[...__g.mobs.values()].find(m=>__g.MT[m.t].xm);m.x=__g.me.x+60;m.y=__g.me.y;__g.hostHit(m.id,9e4,__g.my6());__g.hostHit(m.id,9e4,__g.my6())}")
    await host.wait_for_timeout(800)
    b1=await host.evaluate("()=>[__g.me.inv.filter(x=>x.id==='xbell').reduce((a,x)=>a+x.q,0),[...__g.mobs.values()].some(m=>__g.MT[m.t].xm),__g.XBA-performance.now()]")
    print('host bells',b0,'->',b1);assert b1[0]>b0 and not b1[1] and b1[2]>30*60000
    # ---- scene draws (field outpost + tree + santa) without errors at dusk, gfx 0 too
    for gfx in['2','0']:
        await A.evaluate("g=>{localStorage.setItem('lumina-gfx',g);window.__duskT=1;const me=__g.me;me.x=1600;me.y=1640}",gfx)
        await A.wait_for_timeout(700)
    await A.evaluate("()=>{window.__duskT=undefined;localStorage.setItem('lumina-gfx','2')}")
    # ---- owner switch off: santa leaves, hats/tree off
    for P in(A,B):await P.evaluate("()=>__g.xmOn('off')")
    st=await A.evaluate("()=>[__g.XMA,__g.NPC.some(n=>n.k==='santa'),__g.TP.filter(p=>p.k==='seat').length]");print('off',st);assert st==[0,False,3]
    await A.wait_for_timeout(500)
    print('ERR',errs);assert not errs
    await b.close();print('PASS t199')
asyncio.run(main())
