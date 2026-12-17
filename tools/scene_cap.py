# Mock-up capture for tools/scene_draft.js: side-by-side GIF (before | after) + one still, field and forest.
import asyncio,io
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
DRAFT=open('/home/claude/src/proj/tools/scene_draft.js').read()
FONT='/usr/share/fonts/opentype/tlwg/Loma-Bold.otf'
FIND="""(mid)=>{const ks=mid==='field'?['tree']:['ftree'];let best=null,bn=-1;
 for(const d of __g.deco){if(!ks.includes(d.k)||(__g.inTown&&__g.inTown(d.x,d.y))||d.x<300||d.y<300)continue;let n=0;for(const e of __g.deco)if(Math.abs(e.x-d.x)<260&&Math.abs(e.y-d.y)<380)n++;if(n>bn){bn=n;best=d}}return best?[best.x,best.y,best.s||1]:[1600,1600,1]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':700},device_scale_factor=1);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Lumi','lu',120,'roomSC',[],1000,jlv=50))
    await A.wait_for_timeout(2000);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.gm=1;me.god=1}")
    await E(DRAFT)
    f=ImageFont.truetype(FONT,22)
    for mid,name in [('field','ทุ่งหญ้า'),('forest','ป่า')]:
      await E(f"()=>__g.warp('{mid}',1200,1200)");await A.wait_for_timeout(3000)
      tx,ty,s=await E(FIND,mid)
      await E(f"()=>{{const me=__g.me;me.x=me.tx={tx};me.y=me.ty={ty-40*s};for(const m of [...__g.mobs.values()])if(Math.hypot(m.x-me.x,m.y-me.y)<260)__g.mobs.delete(m.id)}}")
      await A.wait_for_timeout(1500)
      frames=[]
      for i in range(22):
        pair=[]
        for on in [0,1]:
          await E(f"()=>{{window.__scOn={on}}}");await A.wait_for_timeout(45)
          pair.append(Image.open(io.BytesIO(await A.screenshot(clip={'x':0,'y':60,'width':390,'height':580}))).convert('RGB'))
        im=Image.new('RGB',(390*2+16,580+44),(22,24,34));im.paste(pair[0],(0,44));im.paste(pair[1],(406,44));d=ImageDraw.Draw(im)
        d.text((10,8),name+' · ก่อน',font=f,fill=(230,230,230));d.text((416,8),'หลัง: ลม หญ้า เงาเมฆ ใบไม้',font=f,fill=(255,220,140))
        frames.append(im);await A.wait_for_timeout(120)
      frames[0].save(f'/tmp/scene_{mid}.gif',save_all=True,append_images=frames[1:],duration=170,loop=0,optimize=False)
      frames[len(frames)//2].save(f'/tmp/scene_{mid}.jpg',quality=88)
    print('errs',errs[:3]);await b.close()
asyncio.run(main())
