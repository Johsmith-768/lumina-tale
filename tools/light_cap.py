# Mock-up capture: before/after of tools/light_draft.js on a few maps. Run from /tmp after the usual debug setup.
import asyncio,io,sys
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
DRAFT=open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/src/proj/tools/light_draft.js').read()
MAPS=[('field','ทุ่งหญ้า (เมือง)'),('icecastle','ปราสาทน้ำแข็ง'),('volcano','ภูเขาไฟ')]
FONT='/usr/share/fonts/opentype/tlwg/Loma-Bold.otf'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Lumi','lu',120,'roomLX',[],1000,jlv=50))
    await A.wait_for_timeout(2000);E=A.evaluate
    await E("()=>{const me=__g.me;me.tut=0;me.gm=1;me.god=1}")
    await E(DRAFT)
    out=[]
    for mid,name in MAPS:
      pos=await E(f"""()=>{{const M=__g.MAPS['{mid}'],p=(M.portals||[])[0];return p?[p.x+150,p.y+120]:[1600,1600]}}""")
      if mid=='field':pos=[1720,1700]
      if mid=='icecastle':pos=[1500,1300]
      await E(f"()=>__g.warp('{mid}',{pos[0]},{pos[1]})");await A.wait_for_timeout(3500)
      await E(f"()=>{{const me=__g.me;me.x=me.tx={pos[0]};me.y=me.ty={pos[1]}}}");await A.wait_for_timeout(1200)
      shots=[]
      for on in [0,1]:
        await E(f"()=>{{window.__lfxOn={on}}}");await A.wait_for_timeout(500)
        shots.append(Image.open(io.BytesIO(await A.screenshot())).convert('RGB'))
      out.append((name,shots))
    print('lfxErr',await E("()=>window.__lfxErr||''"),'errs',errs[:3])
    await b.close()
  f=ImageFont.truetype(FONT,34);fs=ImageFont.truetype(FONT,26)
  for i,(name,(a,c)) in enumerate(out):
    w,h=a.size;im=Image.new('RGB',(w*2+30,h+80),(22,24,34));im.paste(a,(0,80));im.paste(c,(w+30,80));d=ImageDraw.Draw(im)
    d.text((14,18),name+' · ก่อน',font=f,fill=(230,230,230));d.text((w+44,18),'หลัง (แสง + โทนสี)',font=f,fill=(255,220,140))
    im.save(f'/tmp/light_{i}.jpg',quality=88)
asyncio.run(main())
