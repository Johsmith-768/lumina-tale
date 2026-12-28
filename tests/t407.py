# v0.99608 old paintings and the finale: golden hair everywhere, Lumi of the storage unchanged; Thai and English text of chapter 7
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    for lang in('th','en'):
      ctx=await b.new_context(viewport={'width':360,'height':748},locale='th-TH');await ctx.add_init_script(f"localStorage.setItem('lumina-lang','{lang}')");await ctx.add_init_script(path='/tmp/fake3.js')
      A=await page(ctx,e,'A',sv('l','rk',120,'main',[],900,42));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await E("(me.tut=9,sqMural(SQC[7].steps.find(s=>s.k==='mural')),0)");await A.wait_for_timeout(1500);t=await A.inner_text('#dB');T(lang+': the painting',('ผมทอง' in t and 'ผมแดง' not in t) if lang=='th' else ('golden-haired' in t and 'red' not in t.lower().split('painting')[-1][:60]),t[:200]);await A.screenshot(path=f'/tmp/o/t407_{lang}.png')
      if lang=='th':
        T('all paintings share the golden hair',await A.evaluate("fetch(location.href).then(r=>r.text()).then(t=>t.includes(\"hair:'#f0c040',white\")&&!t.includes(\"hair:'#7a2e3a',white\"))"))
        r=await E("NPC.find(n=>n.k==='stor').hair");T('Lumi herself: reddish brown',r=='#8a4232',r);T('goddess form is golden',await E("SKN.lumina_g.ir==='#8462d6'&&drawGoddessLumi.toString().includes('hair:HA')"))
        await E("(closeDlg(),me.x=me.tx=1792,me.y=me.ty=1746,sqFinaleGo(),0)");await A.wait_for_timeout(2500);await E("(closeDlg(),0)");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/o/t407_fin.png')
      await ctx.close()
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
