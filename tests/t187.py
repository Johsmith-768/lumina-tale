exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
# v0.8.27: 10 helmet + shield sets: items, set bonus, sync to others, shops, drawing without errors
HV=['abyss','coni','aseraph','waste','void','chrono','bone','valk','plague','shogun']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    inv=[{'u':'h'+str(i),'id':'xh_'+k,'q':1,'r':10 if i==0 else 0,'c':[]} for i,k in enumerate(HV)]+[{'u':'s'+str(i),'id':'xs_'+k,'q':1,'r':0,'c':[]} for i,k in enumerate(HV)]
    A=await page2(ctx,errs,'A',sv('Alice','kn',130,'roomX7',inv,1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bob','ab',99,'roomX7',[],1000,jlv=50),slot=1)
    await A.wait_for_timeout(2000)
    n=await A.evaluate("()=>Object.keys(__g.IT).filter(k=>/^x[hs]_/.test(k)).length");print('items',n);assert n==20
    for k in HV:
      r=await A.evaluate("""k=>{const me=__g.me;me.lv=Math.max(me.lv,130);__g.equip(me.inv.find(x=>x.id==='xh_'+k));__g.equip(me.inv.find(x=>x.id==='xs_'+k));me._eb=null;return [shOf(me),'',2,'']}""",k)
      assert r[2]==2,r
      await A.wait_for_timeout(700)
      o=await B.evaluate("()=>{const o=[...__g.others.values()][0];return o&&[o.p.hv,o.p.sd]}")
      print(k,r,o);assert o and o[0]==k and o[1]==r[0]
    eb=await A.evaluate("()=>{const me=__g.me;const b=eqBonus(me);const h=me.eq.head;me.eq.head=null;const b2=eqBonus(me);me.eq.head=h;return [b.atkP|0,b.crit|0,b2.atkP|0,b2.crit|0]}");print('shogun atkP,crit with/without helm',eb);assert eb[0]-eb[2]==6 and eb[1]-eb[3]==8
    await A.evaluate("()=>{__g.openNpc(__g.NPC.find(n=>n.k==='craft'));document.querySelector('[data-crt=prism]').click()}");await A.wait_for_timeout(300)
    nm=await A.evaluate("()=>[...document.querySelectorAll('[data-wcs]')].map(e=>e.getAttribute('aria-label')).filter(t=>/Helm|Shield|Mask|Crest|Bulwark|Aegis/.test(t))");print('prism tab',nm,await A.evaluate("()=>[...document.querySelectorAll('[data-wcs]')].map(e=>e.getAttribute('aria-label')).slice(0,30)"));assert len(nm)>=6
    await A.evaluate("()=>{__g.openNpc(__g.NPC.find(n=>n.k==='craft'));document.querySelector('[data-crt=coin]').click()}");await A.wait_for_timeout(300)
    nm=await A.evaluate("()=>[...document.querySelectorAll('[data-wcs]')].map(e=>e.getAttribute('aria-label')).filter(t=>/Helm|Shield|Mask|Crest|Bulwark|Aegis/.test(t))");print('coin tab',nm);assert len(nm)>=12
    await A.evaluate("()=>__g.closeDlg()")
    for i in range(4):await B.wait_for_timeout(400)
    await A.screenshot(path='/tmp/vx/t187_A.png')
    print('errs',errs);assert not errs
    await b.close();print('PASS t187')
asyncio.run(main())
