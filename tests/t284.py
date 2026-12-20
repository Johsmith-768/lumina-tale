# v0.9.921 pets: outer-only black outline (polRender + drawPet override); draws for every species, rainbow egg still works, low GFX falls back, cost check, screenshot.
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
    A=await page(ctx,errs,'A',sv('ขอบ','kn',60,'main',[],100))
    E=lambda e:A.evaluate("e=>__g['('+e+')']",e)
    chk('VER 0.9.921+',await E("VER>='0.9.921'"))
    chk('drawPet uses outline renderer',await E("drawPet.toString().includes('polRender')"))
    r=await E("(()=>{let n=0;for(const d of Object.keys(PETS)){try{drawPet(200,200,d,1,'x',performance.now(),1,null,0);drawPet(200,200,d,-1,'x',performance.now(),0,null,1);n++}catch(e){return 'ERR '+d+' '+e.message}}return n})()")
    chk('all species draw (both facings, rainbow)',r==await E("Object.keys(PETS).length"))
    ms=await E("(()=>{const t0=performance.now();for(let i=0;i<60;i++)drawPet(200,200,'drake',1,'x',t0+i*16,1,null,0);return (performance.now()-t0)/60})()");print('ms per pet draw',ms)
    chk('cost per pet draw < 3 ms',ms<3)
    chk('low GFX falls back',await E("(()=>{const o=GFX;GFX=0;try{drawPet(200,200,'wolf',1,'x',performance.now(),0,null,0);return true}finally{GFX=o}})()"))
    await A.evaluate("()=>{const m=__g.me;m.pet={d:'drake',n:'มังกรน้อย',cl:600,hu:80};m.x=1265;m.y=1440;m.tx=m.x;m.ty=m.y;m._eb=null;for(const k of [...__g.mobs.keys()])__g.mobs.delete(k)}")
    await A.wait_for_timeout(1500);await A.screenshot(path='/tmp/t284a.png',clip={'x':95,'y':300,'width':200,'height':160})
    await A.evaluate("()=>{__g.me.pet={d:'slime',n:'กลูป',cl:600,hu:80,rb:1}}");await A.wait_for_timeout(800);await A.screenshot(path='/tmp/t284b.png',clip={'x':95,'y':300,'width':200,'height':160})
    chk('no page errors '+str(errs[:2]),not errs)
    await b.close()
  print(f'{ok}/{ok+bad}')
asyncio.run(main())
