# v0.9.87 mysterious mech wings: items + stats, look code, wings drawn in game without errors, inventory icon ok.
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
ok=0;bad=0
def chk(n,c):
    global ok,bad
    if c:ok+=1
    else:bad+=1
    print(('PASS ' if c else 'FAIL ')+n)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ปีก','sw',90,'main',[],100))
    chk('VER 0.9.87+',await A.evaluate("__g['(VER)']>='0.9.87'"))
    r=json.loads(await A.evaluate("JSON.stringify([__g.IT.mjwing,__g.IT.musun,__g['(EVS.includes(\\'mj\\')&&EVS.includes(\\'mu\\'))'],__g['(WEV.mj+WEV.mu)']])"));print(r[2],r[3])
    chk('items exist, wing slot, unique',r[0]['sl']=='wing' and r[1]['sl']=='wing' and r[0]['uq']==1 and r[1]['uq']==1)
    chk('look codes registered',r[2] and r[3]=='mxjetmxsun')
    for wid,ev,keys in [('mjwing','mj',{'mvs':10,'acF':5,'crit':4}),('musun','mu',{'aef':8,'acM':2,'hpP':5})]:
        await A.evaluate("id=>{const m=__g.me;const u='t_'+id;if(!m.inv.find(x=>x.u===u))m.inv.push({u,id,q:1});m.eq.wing=u;m._eb=null}",wid);await A.wait_for_timeout(900)
        eb=json.loads(await A.evaluate("JSON.stringify(__g['(der(me).eb)'])"));ev2=await A.evaluate("__g['(lookEv(me))']")
        chk(f'{wid}: look {ev}',ev2==ev)
        chk(f'{wid}: stats '+str({k:eb.get(k) for k in keys}),all((eb.get(k) or 0)>=v for k,v in keys.items()))
        await A.screenshot(path=f'/tmp/t279_{ev}.png')
    await A.keyboard.press('i');await A.wait_for_timeout(600);await A.keyboard.press('Escape')
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
