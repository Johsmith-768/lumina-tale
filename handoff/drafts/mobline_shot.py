import asyncio,sys,base64,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();j=s.index("/* ---------- window ---------- */",s.index('friendship cards (NPC')) if "/* ---------- window ---------- */" in s[s.index('friendship cards (NPC'):] else s.index("/* ---------- start screens")
open('/tmp/srv/mc.html','w').write(s[:j]+open('/home/claude/mock/mobline_draft.js').read()+"\n"+s[j:])
h.U='http://localhost:8765/mc.html'
SH="""async([K,t,cols,S,cmp])=>{const w=500*S+26,hh=760*S+34,R=Math.ceil(K.length/cols),c=document.createElement('canvas');c.width=cols*w+28;c.height=100+R*hh;const x=c.getContext('2d');const q=x.createLinearGradient(0,0,0,c.height);q.addColorStop(0,'#2b2f63');q.addColorStop(1,'#6a5a9e');x.fillStyle=q;x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.font='600 38px Mitr';x.textAlign='center';x.textBaseline='middle';x.fillText(t,c.width/2,52);
for(let i=0;i<K.length;i++){const X=27+i%cols*w,Y=100+(i/cols|0)*hh;if(K[i][0]==='-'){const im=new Image();im.src=__mc.old(K[i].slice(1));await im.decode();x.drawImage(im,X,Y+60*S,500*S,625*S)}else __mc.card(x,K[i],X,Y,S)}return c.toDataURL('image/png')}"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900)
    for w in(400,500,600):await A.evaluate(f"document.fonts.load('{w} 20px Mitr','กA★')")
    CMP="""async K=>{const S=.98,c=document.createElement('canvas');c.width=1080;c.height=110+K.length*400;const x=c.getContext('2d');const q=x.createLinearGradient(0,0,0,c.height);q.addColorStop(0,'#2b2f63');q.addColorStop(1,'#6a5a9e');x.fillStyle=q;x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.font='600 34px Mitr';x.textAlign='center';x.textBaseline='middle';x.fillText('ตอนนี้: เส้นดำทั้งตัว',276,58);x.fillText('แบบใหม่: ดำแค่ขอบนอก',806,58);
for(let i=0;i<K.length;i++)for(const v of[0,1]){__mc.ln(v);const t=document.createElement('canvas');t.width=500;t.height=760;__mc.card(t.getContext('2d'),K[i],0,0,1);x.drawImage(t,32,84,436,372,v?572:42,104+i*400,466,390)}return c.toDataURL()}"""
    open('/home/claude/mock/mobline_compare.png','wb').write(base64.b64decode((await A.evaluate(CMP,['c_golem','c_salam','c_skking','c_crab','c_fdragon','c_bear'])).split(',')[1]))
    await A.evaluate("__mc.ln(1)")
    open('/home/claude/mock/mobline_all.png','wb').write(base64.b64decode((await A.evaluate(SH,[(await A.evaluate("__mc.all()"))[:72],'all',9,.42,0])).split(',')[1]))
    print(await A.evaluate("window.__er"))
    print(await A.evaluate("()=>{const t=performance.now();const c=document.createElement('canvas');c.width=500;c.height=760;const K=__mc.all().slice(0,12);for(const k of K){__mc.card(c.getContext('2d'),k,0,0,1);c.getContext('2d').getImageData(0,0,1,1)}return (performance.now()-t)/12}"),errs[:3]);await b.close()
asyncio.run(m())
