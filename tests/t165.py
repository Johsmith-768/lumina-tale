exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import asyncio,json
from playwright.async_api import async_playwright
SK='lumina-online-v2'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(locale='th-TH',viewport={'width':412,'height':735});await ctx.add_init_script(path='/tmp/fake3.js');errs=[]
    P=await ctx.new_page();P.on('pageerror',lambda e:errs.append(str(e)))
    data=json.loads(sv('Alice','as',83,'roomT',[{'u':'a1','id':'red','q':5,'r':0,'c':[]}],50000,jlv=50))
    await P.add_init_script("if(!sessionStorage.getItem('__ld')){sessionStorage.setItem('__ld','1');localStorage.setItem('%s',%s);localStorage.removeItem('lumina-dead')}"%(SK,json.dumps(json.dumps(data))))
    await P.goto(U);await P.wait_for_timeout(500);await P.click('#sxTitle');await P.wait_for_timeout(2500)
    async def code():
      await P.evaluate("bakUI(false)");await P.wait_for_timeout(200);c=await P.eval_on_selector('#bkOut','e=>e.value');await P.evaluate("document.getElementById('bakUI').remove()");return c
    async def restore(c,twice=False):
      await P.evaluate("bakUI(false)");await P.click('#bakUI [data-t=in]');await P.fill('#bkIn',c);await P.click('[data-bk=load]')
      if twice:
        try: await P.click('[data-bk=load]',timeout=500)
        except Exception: pass
      await P.wait_for_timeout(200)
      m=await P.evaluate("(document.getElementById('bkMsg2')||{}).textContent||'(closed)'")
      await P.evaluate("const o=document.getElementById('bakUI');if(o)o.remove()");return m
    c=await code();print('code len',len(c))
    print('1 restore existing:',await restore(c,True))
    sl=await P.evaluate(f"JSON.parse(localStorage.getItem('{SK}')).slots.map(s=>s&&s.n)");print('slots',sl)
    # simulate lost: wipe slot via storage and reload
    await P.evaluate(f"const d=JSON.parse(localStorage.getItem('{SK}'));d.slots[0]=null;localStorage.setItem('{SK}',JSON.stringify(d))")
    await P.reload();await P.wait_for_timeout(500);await P.click('#sxTitle');await P.wait_for_timeout(2500)
    print('2 restore lost:',await restore(c,True))
    sl=await P.evaluate(f"JSON.parse(localStorage.getItem('{SK}')).slots.map(s=>s&&s.n)");print('slots',sl)
    # delete then restore
    i=sl.index('Alice')
    await P.evaluate(f"selSlot={i}") if False else None
    await P.click('#sxMore');await P.click('#bDel');await P.click('#bDel');await P.wait_for_timeout(300)
    print('dead',await P.evaluate("localStorage.getItem('lumina-dead')"))
    print('3 restore deleted:',await restore(c,True))
    # other account code
    import base64,re
    m=re.match(r'LFO1\.([^.]+)\.',c);o=json.loads(base64.b64decode(m.group(1)).decode());print('has u?','u' in o)
    print('errs',errs);await b.close()
asyncio.run(main())
