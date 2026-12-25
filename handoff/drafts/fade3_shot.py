import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/src/proj/handoff/drafts/';s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/fade3.html','w').write(s[:k]+open(D+'fade2_draft.js').read()+'\n'+open(D+'fade3_map_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/fade3.html'
B={'house':(180,130,82,116,0),'well':(110,110,55,88,0),'arch':(120,110,60,94,0),'tree':(100,120,50,106,1),'quill':(80,146,40,134,0),'books':(90,90,45,74,0),'statue':(80,110,40,96,0),'frame':(90,80,45,64,0)}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',110,'main',[],3000));await A.wait_for_timeout(1300);await A.evaluate("document.fonts.load('600 20px Mitr','ก')")
    await A.evaluate("()=>__g['((me.dir=0,0))']")
    X=[['me',342,398,.92],['fox',292,520,1.02,0],['ink',404,532,1,1],['knight',412,338,1,1],['tome',436,628,1.05]]
    W=lambda n,u:open('/tmp/o/'+n,'wb').write(base64.b64decode(u.split(',')[1]))
    for i in(0,1):
        W('f3_map%d.png'%i,await A.evaluate("a=>__fmap(...a)",[i,3]))
        W('f3_ph%d.png'%i,await A.evaluate("a=>__fmap(...a)",[i,3,X]))
        for n,(w,hh,ox,oy,v) in B.items():W('f3_%s%d.png'%(n,i),await A.evaluate("a=>__fprop(...a)",[n,i,5,w,hh,ox,oy,v]))
    print(e[:3]);await b.close()
asyncio.run(m())
