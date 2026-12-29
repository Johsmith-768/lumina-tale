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
    A=await page2(ctx,errs,'A',sv('Johstar','kn',90,'roomSKN',[],1000,jlv=50))
    B=await page2(ctx,errs,'B',sv('Bobby','sw',30,'roomSKN',[],1000,jlv=40))
    await A.wait_for_timeout(2500);E=A.evaluate
    r=await E("()=>{const ids=['sk_sol','sk_dragon','sk_seraph'];const mt=__g.MT;return ids.map(id=>mt.filter(T=>(T.mvp||[]).some(d=>d[0]===id)&&(T.dr||[]).some(d=>d[0]===id)).map(T=>T.n))}");print(r);ck(all(len(x)==1 for x in r),'each skin drops from exactly one boss')
    r=await E("()=>{const me=__g.me;for(const id of ['sk_sol','sk_dragon','sk_seraph'])__g.addItem(id,1);const x=me.inv.find(v=>v.id==='sk_dragon');const a=__g.equip(x);return [a,me.eq.skin===x.u,__g.sknOf(me),me.lv]}");print(r);ck(r[0] and r[1] and r[2]=='dragon','equip dragon skin into skin slot')
    r=await E("()=>{const d=__g.der(__g.me);return [d.atk,d.def]}");r2=await E("()=>{const me=__g.me,u=me.eq.skin;me.eq.skin=null;me._eb=null;const d=__g.der(me);me.eq.skin=u;me._eb=null;return [d.atk,d.def]}");ck(r==r2,'skin gives no stats')
    await A.wait_for_timeout(1500)
    r=await B.evaluate("()=>{const o=[...__g.others.values()].find(o=>o.p&&o.p.n==='Johstar');return o&&o.p.skn}");print('B sees',r);ck(r=='dragon','other player sees the skin')
    # inventory UI
    await E("()=>{__g.bgTab='wear';__g.invUI()}");await A.wait_for_timeout(400)
    r=await E("()=>{const b=document.querySelector('#dB .pch .skc');const h=document.querySelector('#dB .pch .skh');return [!!b,b&&!b.disabled,!!h]}");ck(r==[True,True,True],'skin cell + hide button under portrait')
    await A.screenshot(path='/tmp/skn/inv_skin.png')
    await A.click('#dB .pch .skc');await A.wait_for_timeout(300)
    r=await E("()=>!!document.querySelector('[data-iuneq=skin]')");ck(r,'tap skin cell shows take-off')
    await A.click('#dB .pch .skh');await A.wait_for_timeout(300)
    r=await E("()=>[__g.me.skh,__g.sknOf(__g.me),__g.ser().skh]");print(r);ck(r==[1,'',1],'hide toggle hides skin + saved')
    await A.wait_for_timeout(1500)
    r=await B.evaluate("()=>{const o=[...__g.others.values()].find(o=>o.p&&o.p.n==='Johstar');return o&&o.p.skn}");ck(not r,'others stop seeing hidden skin')
    await A.click('#dB .pch .skh');await A.wait_for_timeout(200)
    # wings suppressed by dragon skin
    r=await E("()=>{const o={skn:'dragon',ey:Object.keys(window.__WEV||{})[0]||'wa'};return 1}")
    # boss bar hidden behind dialog
    r=await E("()=>{const e=document.getElementById('bhud');return e?getComputedStyle(e).zIndex:'none'}");print('bhud z',r)
    await E("()=>__g.warp('volcano',1300,1300)");await A.wait_for_timeout(2500)
    await E("()=>{document.querySelector('#dlg').hidden||document.querySelector('#dT')&&0}")
    for k in ['sk_sol','sk_seraph']:
      await E(f"()=>{{const me=__g.me,x=me.inv.find(v=>v.id==='{k}');__g.equip(x)}}");await A.wait_for_timeout(500)
      await A.screenshot(path=f'/tmp/skn/field_{k}.png',clip={'x':95,'y':280,'width':200,'height':220})
    await E("()=>{__g.bgTab='wear';__g.invUI()}");await A.wait_for_timeout(500);await A.screenshot(path='/tmp/skn/inv_skin2.png')
    # icon renders
    r=await E("()=>{const d=document.createElement('div');d.innerHTML=__g.ico({id:'sk_sol',q:1,u:'z'},'');const im=d.querySelector('img');return im&&im.src.length}");ck(r and r>500,'skin icon renders')
    # remove item while equipped clears slot
    r=await E("()=>{const me=__g.me;const x=me.inv.find(v=>v.u===me.eq.skin);me.inv.splice(me.inv.indexOf(x),1);const d=__g.ser();return d.eq.skin===x.u}")
    print('errs',errs[:3]);ck(not errs,'no errors');await b.close()
  print(f'{len(ok)} pass {len(bad)} fail');sys.exit(1 if bad else 0)
asyncio.run(main())
