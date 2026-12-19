exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
import io
REC=[]
from PIL import Image
CLOCK="window.__FT=null;{const _pn=performance.now.bind(performance);performance.now=()=>window.__FT!=null?window.__FT:_pn()}"
async def run(b,page,errs):
    globals()['U']='http://localhost:8765/'+page
    ctx=await b.new_context(viewport={'width':390,'height':700},device_scale_factor=3);await ctx.add_init_script(CLOCK);await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2')}catch(e){}");await ctx.add_init_script(path='/tmp/fake3.js')
    P=await page2(ctx,errs,page,sv('Johstar','wz',99,'roomF'+page[:5],[{'u':'w1','id':'wprism','q':1,'r':0,'c':[]}],1000,jlv=50))
    await P.evaluate("()=>{const me=__g.me;window.__duskT=0;me.gm=1;me.god=1;__g.equip(me.inv.find(x=>x.u==='w1'));me.x=1600;me.y=2300;window.__FT=performance.now();for(const k of[...__g.mobs.keys()])__g.mobs.delete(k)}")
    for i in range(10):await P.evaluate("()=>{window.__FT+=50}");await P.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
    await P.evaluate("()=>{for(const el of document.querySelectorAll('body *')){const cs=getComputedStyle(el);if((cs.position==='fixed'||cs.position==='absolute')&&el.tagName!=='CANVAS'&&!el.contains(document.querySelector('canvas'))&&el.offsetWidth>20)el.style.visibility='hidden'}}")
    fr=[]
    for i in range(72):
        mv=(i//12)%2==0
        await P.evaluate("mv=>{const me=__g.me;for(const k of[...__g.mobs.keys()])__g.mobs.delete(k);if(mv){me.tx=me.x+200;me.ty=me.y}else{me.tx=0;me.ty=0;me.mv=false}window.__FT+=33}",mv)
        await P.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
        box=await P.evaluate("()=>{const c=document.querySelector('canvas').getBoundingClientRect();return [c.left+c.width/2,c.top+c.height/2]}")
        if page.startswith('dbg_new'):
            REC.append(await P.evaluate("()=>{const s=Object.values(__g.WST)[0];return s?[s.fl,s.k]:null}"))
        bb=await P.screenshot(clip={'x':box[0]-55,'y':box[1]-95,'width':110,'height':105})
        fr.append(Image.open(io.BytesIO(bb)).convert('RGB'))
    await ctx.close();return fr
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    A=await run(b,'dbg_old.html',errs);B=await run(b,'dbg_new.html',errs)
    w,h=A[0].size;out=[]
    for a,c in zip(A,B):
        im=Image.new('RGB',(w*2+6,h),'#222');im.paste(a,(0,0));im.paste(c,(w+6,0));out.append(im.resize((im.width//2*1,im.height//2*1)) if False else im)
    out[0].save('/tmp/xm/fly_ba.gif',save_all=True,append_images=out[1:],duration=33,loop=0)
    strip=Image.new('RGB',(w,h))
    pass
    d=[abs(REC[i+1][0]-REC[i][0]) for i in range(len(REC)-1) if REC[i] and REC[i+1]];print('max flap step new',max(d),'samples',len(d));print('errs',errs[:3]);await b.close()
asyncio.run(main())
