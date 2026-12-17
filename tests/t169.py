exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import asyncio,json
from playwright.async_api import async_playwright
async def jc(P,sel):
  await P.evaluate('s=>{const e=document.querySelector(s);if(!e)throw new Error("no "+s);e.click()}',sel)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':412,'height':735},device_scale_factor=2);errs=[]
    P=await page2(ctx,errs,'A',sv('Alice','as',83,'roomT',[{'u':'s1','id':'dagger','q':1,'r':5,'c':[]},{'u':'p1','id':'red','q':50,'r':0,'c':[]}],50000,jlv=50))
    st=lambda: P.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('lumina-storage')||'{}').inv)")
    await P.evaluate("()=>{const n=__g.NPC.find(n=>n.k==='stor');const m=__g.me;m.x=n.x;m.y=n.y+40;m.tx=m.x;m.ty=m.y;__g.openNpc(n)}")
    await P.wait_for_timeout(700)
    print(await P.evaluate("[0,[...document.querySelectorAll('#dB button')].slice(0,10).map(e=>e.outerHTML.slice(0,90))]"));await jc(P,'#dB [data-kv=stor]');await P.wait_for_timeout(1500);print(await P.evaluate("document.querySelector('#dB').innerText.slice(0,300)"))
    await jc(P,'[data-kside="bag"]');await P.wait_for_timeout(200)
    for u in ['s1','p1']:
      await jc(P,f'[data-ksel="{u}"]');await P.wait_for_timeout(150);await jc(P,'#kMove');await P.wait_for_timeout(600)
    print('after put stor',await st(),'bag',await P.evaluate("__g.me.inv.map(i=>i.id+':'+i.q).join(',')"))
    await jc(P,'[data-kside="stor"]');await P.wait_for_timeout(300)
    us=await P.evaluate("[...document.querySelectorAll('[data-ksel]')].map(e=>e.dataset.ksel)");print('stor cells',us)
    for u in us:
      await jc(P,f'[data-ksel="{u}"]');await P.wait_for_timeout(150);await jc(P,'#kMove');await P.wait_for_timeout(600)
      print(' cells now',await P.evaluate("[...document.querySelectorAll('[data-ksel]')].map(e=>e.dataset.ksel)"),'msg',await P.evaluate("(document.querySelector('.kmsg,.note.ok,#dB .msg')||{}).textContent"))
    print('after get stor',await st(),'bag',await P.evaluate("__g.me.inv.map(i=>i.id+':'+i.q).join(',')"))
    await P.screenshot(path='/tmp/t169.png')
    print('errs',errs);await b.close()
asyncio.run(main())
