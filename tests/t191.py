exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.31: Astral legendary weapons per class line: craft gate (endless floor 100), class lock, look sync, meteor proc stat, bound
L=[('lg_great','rk'),('lg_staff','wl'),('lg_bow','rg'),('lg_scep','ab'),('lg_katar','gx'),('lg_dag','sc'),('lg_ham','mt')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Alice','rk',130,'roomT91',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',99,'roomT91',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(1500)
    OPEN="""()=>{const me=__g.me;me.lv=130;me.tx=me.x;me.ty=me.y;__g.addItem('astcore',40);__g.addItem('pshard',5700);me.str=200;me._eb=null;me.z=9e6;__g.openNpc(__g.NPC.find(n=>n.k==='craft'));document.querySelector('[data-crt=prism]').click();
      return [...document.querySelectorAll('[data-wcs]')].filter(r=>/Cosmic|Nebula|Constellation|Scepter|Eclipse|Meteor Dagger|Neutron/.test(r.getAttribute('aria-label'))).map(r=>{document.querySelector('[data-wcs="'+r.dataset.wcs+'"]').click();const b=document.querySelector('[data-crm]');return b?!b.disabled:null})}"""
    r=await A.evaluate(OPEN);print('floor<100 rows',r);assert len(r)==7 and not any(r)
    await A.evaluate("()=>{__g.me.cn=__g.me.cn||{};__g.me.cn.etb=100;__g.closeDlg()}")
    r=await A.evaluate(OPEN);print('floor 100 rows',r);assert len(r)==7 and all(r)
    r=await A.evaluate("""()=>{__g.closeDlg();const me=__g.me;__g.openNpc(__g.NPC.find(n=>n.k==='craft'));document.querySelector('[data-crt=prism]').click();for(let i=0;i<7;i++){const row=[...document.querySelectorAll('[data-wcs]')].filter(r=>/Cosmic|Nebula|Constellation|Scepter|Eclipse|Meteor Dagger|Neutron/.test(r.getAttribute('aria-label')))[i];row.click();document.querySelector('[data-crm]').click()}
      return ['lg_great','lg_staff','lg_bow','lg_scep','lg_katar','lg_dag','lg_ham'].map(i=>__g.invCount(i))}""");print('crafted',r,await A.evaluate("()=>[__g.invCount('astcore'),__g.invCount('pshard'),document.querySelector('#dB .kmsg')&&document.querySelector('#dB .kmsg').textContent,document.querySelector('#toast').textContent]"));assert all(x==1 for x in r)
    for it,c in L:
      r=await A.evaluate(f"""()=>{{const me=__g.me;me.c='{c}';me._eb=null;const ok=__g.equip(me.inv.find(x=>x.id==='{it}'));return [ok,'{it}',eqBonus(me).acM|0]}}""")
      await A.wait_for_timeout(700)
      o=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&[o.p.ws,o.p.c]}")
      print(it,c,r,o);assert r[0] and r[1]==it and r[2]>=8 and o[0]==it
    wrong=await A.evaluate("()=>{const me=__g.me;me.c='wl';return __g.equip(me.inv.find(x=>x.id==='lg_great'))}");print('wizard equips greatsword',wrong);assert wrong==False
    nt=await A.evaluate("()=>__g.IT.lg_great.nt");assert nt==1
    await A.evaluate("()=>{const me=__g.me;me.c='rk';__g.equip(me.inv.find(x=>x.id==='lg_great'))}");await A.wait_for_timeout(1500)
    await A.screenshot(path='/tmp/vx/t191.png')
    print('errs',errs);assert not errs
    await b.close();print('PASS t191')
asyncio.run(main())
