import asyncio,json
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
NEW=['sdag','shdag','wdag','hammer','gmace','stham','wmace','bstaff','wstaff','fbow','wbow','skatar','wkatar','wsabre','larmor','sarmor','bcape','lboots','kshield','stshield','bring','stamulet']
USE={'sdag':'as','shdag':'gx','wdag':'sc','hammer':'mc','gmace':'bs','stham':'mt','wmace':'mt','bstaff':'wz','wstaff':'wl','fbow':'ht','wbow':'rg','skatar':'as','wkatar':'gx','wsabre':'rk','larmor':'th','sarmor':'pr','bcape':'ar','lboots':'mg','kshield':'kn','stshield':'rk','bring':'th','stamulet':'ab'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':412,'height':735},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-hint-menu','1')")
    for lang in ['th','en']:
      await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')")
      inv=[{'u':'n'+str(i),'id':k,'q':1} for i,k in enumerate(NEW)]
      P=await page2(ctx,errs,lang,sv('ทด','gx',110,'roomNI'+lang,inv,9999999,jlv=50));await P.wait_for_timeout(1800)
      r=await P.evaluate("""([NEW,USE])=>{const g=__g,out=[];const drops={};for(const T of g.MT)for(const [id,p] of (T.dr||[]))(drops[id]=drops[id]||[]).push(T.n);
        for(const id of NEW){const I=g.IT[id];if(!I){out.push([id,'MISSING']);continue}let ok='';try{const h=itemPanel(g.me.inv.find(x=>x.id===id));ok=h.length>50?'panel':'short'}catch(e){ok='ERR '+e.message}
         out.push([id,I.n,I.lv,(drops[id]||[]).length,ok])}return out}""",[NEW,USE])
      bad=[x for x in r if len(x)<5 or x[3]==0 or x[4]!='panel']
      print(lang,'items checked',len(r),'problems',bad)
      if lang=='th':
        # equip checks per class
        res=[]
        for k,c in USE.items():
          ok=await P.evaluate("([k,c])=>{const g=__g,me=g.me;me.c=c;me.lv=110;me._eb=null;const x=me.inv.find(q=>q.id===k);g.equip(x);const sl=g.IT[k].sl==='acc'?['acc1','acc2']:[g.IT[k].sl];return sl.some(s=>me.eq[s]===x.u)}",[k,c])
          if not ok:res.append((k,c))
        print('equip failures',res)
        # shop
        await P.evaluate("()=>{const me=__g.me;const n=__g.NPC.find(n=>n.k==='eqshop'||n.shop==='eqshop'||n.k==='weapon');if(n){me.x=n.x;me.y=n.y+40;__g.openNpc(n)}}");await P.wait_for_timeout(400)
        print('shop has new:',await P.evaluate("()=>['มีดทะเลทราย','ค้อนช่างเหล็ก','เสื้อหนัง','ผ้าคลุมหนังหมี','รองเท้าหนัง'].map(n=>document.getElementById('dB').innerText.includes(n))"))
        await P.screenshot(path='/tmp/el/ni_shop.png')
        await P.evaluate("()=>{__g.closeDlg();openDlg('x',itemPanel(__g.me.inv.find(x=>x.id==='wbow')))}");await P.wait_for_timeout(300);await P.screenshot(path='/tmp/el/ni_wbow.png')
      await P.close()
    print('ERR',errs[:4]);await b.close()
asyncio.run(main())
