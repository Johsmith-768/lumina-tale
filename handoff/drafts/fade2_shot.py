import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
D='/home/claude/src/proj/handoff/drafts/';s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/fade.html','w').write(s[:k]+open(D+'fade2_draft.js').read()+"\n"+s[k:]);h.U='http://localhost:8765/fade.html'
B={'ink':(100,110,50,96,28),'fox':(120,100,64,86,32),'knight':(110,110,50,94,26),'tome':(120,116,58,100,40),'eraser':(250,206,116,184,60)}
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('m','rk',110,'main',[],3000));await A.wait_for_timeout(1300)
    for k,(w,hh,ox,oy,sh) in B.items():
        u=await A.evaluate("a=>__fd2(...a)",[k,8,w,hh,ox,oy,.6,sh]);open('/tmp/o/f2_%s.png'%k,'wb').write(base64.b64decode(u.split(',')[1]))
    print(e[:2],await A.evaluate("()=>window.__fe||''"));await b.close()
asyncio.run(m())
o=Image.new('RGB',(2000,1500),'#9ac070')
for k,(x,y,s) in {'eraser':(-20,60,.64),'ink':(1230,-10,.6),'fox':(1400,440,.62),'knight':(1600,-20,.6),'tome':(1370,900,.7)}.items():
    q=Image.open('/tmp/o/f2_%s.png'%k);q=q.resize((int(q.width*s),int(q.height*s)),Image.LANCZOS);o.paste(q,(x,y),q)
o.save('/tmp/o/f2_all.png')
