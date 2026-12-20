# v0.9.927 ยอดเขาสายลม: field south portal → peak, no monsters, player kept on the plateau, Lumi rest point + warp entry, journal first visit, draw cost, screenshots.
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
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ยอดเขา','sw',30,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    await A.wait_for_timeout(1500)
    chk('VER 0.9.927+',await E("VER>='0.9.927'"))
    chk('field has a south portal to the peak',await E("MAPS.field.portals.some(p=>p.to==='peak'&&p.y>3000)"))
    await A.evaluate("()=>{const m=__g.me;m.x=1600;m.y=3080;m.tx=1600;m.ty=3115}");await A.wait_for_timeout(3500)
    chk('walking into the south portal goes to the peak',await E("MAP.id")=='peak')
    await A.wait_for_timeout(2500)
    chk('no monsters on the peak',await E("mobs.size")==0)
    chk('Lumi rest point is on the peak',await E("NPCS.some(n=>n.k==='kout')"))
    chk('Lumi warp lists the peak',await E("KW.some(k=>k[0]==='peak')&&KWIDS.includes('peak')"))
    await A.screenshot(path='/tmp/t290a.png')
    await A.evaluate("()=>{const m=__g.me;m.tx=100;m.ty=100}");await A.wait_for_timeout(5000)
    k=await E("pkKm(me.x,me.y)");print('edge k',k)
    chk('player stays on the plateau',k<=0.93)
    await A.screenshot(path='/tmp/t290b.png')
    await A.evaluate("()=>{const m=__g.me;m.x=760;m.y=820;m.tx=m.x;m.ty=m.y;m.pet={d:'mmoth',n:'แสงจันทร์',cl:500,hu:80}}");await A.wait_for_timeout(2500);await A.screenshot(path='/tmp/t290c.png')
    ms=await E("(()=>{const t0=performance.now();for(let i=0;i<60;i++){pkGround(t0+i*16);pkOver(t0+i*16)}return (performance.now()-t0)/60})()");print('peak draw ms',ms)
    chk('peak dressing cost < 3 ms per frame',ms<3)
    chk('ridge is jagged, not a smooth oval',await E("(()=>{let mn=9,mx=0;for(let i=0;i<360;i++){const f=pkF(i/360*6.2832);mn=Math.min(mn,f);mx=Math.max(mx,f)}return mx-mn>.08})()"))
    chk('meadow tiles bake lazily',await E("PKM.T.size")>0 and await E("PKM.T.size")<=16)
    chk('butterflies drawn',await E("PKV.toString().includes('i<22')"))
    chk('deco is only nature (tree/bush/rock)',await E("deco.every(d=>['tree','bush','rock'].includes(d.k))"))
    chk('journal notes the first visit',await E("(me.jr||[]).some(e=>e.s.includes('ยอดเขาสายลม'))"))
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
