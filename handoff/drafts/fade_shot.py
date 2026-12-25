import asyncio,sys,base64,io
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/src/proj/handoff/drafts/'
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/fade.html','w').write(s[:k]+open(D+'fade_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/fade.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','rk',110,'main',[],3000));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    for k in('drop','fox','sketch','book','boss'):
        u=await A.evaluate("k=>__fda.png(k,3)",k);open('/tmp/o/fd_%s.png'%k,'wb').write(base64.b64decode(u.split(',')[1]))
    print(e[:3]);await b.close()
asyncio.run(m())
o=Image.new('RGB',(2000,1500),'#c9cbe4');im={k:Image.open('/tmp/o/fd_%s.png'%k) for k in('drop','fox','sketch','book','boss')};o.paste(im['boss'],(20,60),im['boss'])
for i,k in enumerate(('drop','fox','sketch','book')):o.paste(im[k],(1330,i*370) if k!='book' else (900,960),im[k])
o.save('/tmp/o/fd_all.png')
