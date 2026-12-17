exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import asyncio
from playwright.async_api import async_playwright
async def jc(P,sel):
  await P.evaluate('s=>{const e=document.querySelector(s);if(!e)throw new Error("no "+s);e.click()}',sel)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(locale='th-TH',viewport={'width':412,'height':735},device_scale_factor=2)
    P=await page2(ctx,errs,'A',sv('Alice','kn',90,'roomT',[],50000,jlv=50))
    r=await P.evaluate("""()=>{const IT=__g.IT;return ['tsword85','tsword105','c_mmoth','c_thirst'].map(k=>[k,!!IT[k],__g.MT.filter(m=>(m.dr||[]).some(d=>d[0]===k)).map(m=>m.n).join('/')])}""")
    print('items',r)
    # equip tsword105 as knight lv 105? lv90 -> 85 ok
    r=await P.evaluate("""()=>{const me=__g.me;const x=__g.addItem('tsword85',1,{r:9,c:['c_thirst']});const ok=__g.equip(x);const D=__g.der(me);me.sp=10;
      const m=__g.spawnMob(3,me.x+40,me.y,0);const before=me.sp;__g.exec&&0;return [ok,D.el,D.eb.sdr,before]}""")
    print('equip',r)
    # SP drain via cardProc
    r=await P.evaluate("""()=>{const me=__g.me;const m=[...__g.mobs.values()][0];const b=me.sp;cardProc(m,2000);return [b,me.sp]}""")
    print('sp drain',r)
    # icons
    await P.evaluate("()=>{const me=__g.me;for(const r of [7,8,9,10])__g.addItem('dagger',1,{r});__g.addItem('c_wind',1);__g.addItem('flame',1,{r:10})}")
    await P.evaluate("()=>{const b=document.querySelector('[data-act=inv]');if(b)b.click()}");await P.wait_for_timeout(700)
    await P.evaluate("()=>{const b=document.querySelector('[data-itab=equip],[data-itab=eq]');if(b)b.click()}");await P.wait_for_timeout(500)
    await P.screenshot(path='/tmp/t172_inv.png')
    await P.evaluate("()=>__g.closeDlg()")
    # rename
    await P.evaluate("()=>{const n=__g.NPC.find(n=>n.k==='hair');const m=__g.me;m.x=n.x;m.y=n.y+40;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}");await P.wait_for_timeout(500)
    await P.fill('#rnIn','ราตรีทมิฬ');await jc(P,'[data-hrn]');await P.wait_for_timeout(200)
    await P.screenshot(path='/tmp/t172_rn.png')
    await jc(P,'[data-hrn]');await P.wait_for_timeout(300)
    print('renamed',await P.evaluate("[__g.me.n,__g.me.z,__g.me.rnFree,JSON.parse(localStorage.getItem('lumina-online-v2')).slots[0].n]"))
    await P.fill('#rnIn','x');await jc(P,'[data-hrn]');await P.wait_for_timeout(200)
    print('short msg',await P.evaluate("document.querySelector('#dB').innerText.includes('2–14')"))
    await P.fill('#rnIn','[GM] boss');await jc(P,'[data-hrn]');await P.wait_for_timeout(200)
    print('gm msg',await P.evaluate("document.querySelector('#dB').innerText.includes('ใช้ชื่อนี้ไม่ได้')"))
    await P.fill('#rnIn','ชื่อสอง');await jc(P,'[data-hrn]');await jc(P,'[data-hrn]');await P.wait_for_timeout(300)
    print('2nd rename cost',await P.evaluate("[__g.me.n,__g.me.z]"))
    print('skill names',await P.evaluate("Object.values(__g.SKL).filter(s=>/[A-Za-z]/.test(s.n)).map(s=>s.n)"))
    print('errs',errs);await b.close()
asyncio.run(main())
