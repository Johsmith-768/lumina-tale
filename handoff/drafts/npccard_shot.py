import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */")
open('/tmp/srv/nc.html','w').write(s[:j]+open('/home/claude/mock/npccard_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/nc.html'
SH="""([K,t])=>{const R=Math.ceil(K.length/2),c=document.createElement('canvas');c.width=1080;c.height=110+R*800+10;const x=c.getContext('2d');const q=x.createLinearGradient(0,0,0,c.height);q.addColorStop(0,'#2b2f63');q.addColorStop(1,'#6a5a9e');x.fillStyle=q;x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.font='600 40px Mitr';x.textAlign='center';x.textBaseline='middle';x.fillText(t,540,58);K.forEach((k,i)=>__nc.card(x,k,27+i%2*526,110+(i/2|0)*800,1));return c.toDataURL()}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=3);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000)
    for w in(400,500,600):await A.evaluate(f"document.fonts.load('{w} 20px Mitr','กA')")
    await A.evaluate("DPRX=0");await A.evaluate("__g['warp']('field',1600,1650)");await A.wait_for_timeout(600)
    for n,K,t in((1,['stor','heal','shop','refine','job','eqshop'],'การ์ดมิตรภาพ 1/3 · คนในเมือง'),(2,['quest','guild','hair','tower','craft','arena'],'การ์ดมิตรภาพ 2/3 · คนในเมือง'),(3,['cpq','fq','mwq','santa'],'การ์ดมิตรภาพ 3/3 · แดนไกลและเทศกาล')):
      open(f'/home/claude/mock/npccard_{n}.png','wb').write(base64.b64decode((await A.evaluate(SH,[K,t])).split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())
