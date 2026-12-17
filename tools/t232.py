import asyncio,json,base64,io
from PIL import Image,ImageChops
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('Johstar','kn',99,'roomPR',[],100,jlv=50))
    await A.wait_for_timeout(1500)
    C=['sw','kn','rk','wz','wl','ht','rg','pr','ab','as','gx','ro','sc','mc','mt']
    ims=[]
    for mv in [0,1]:
      for off in [0,1]:
        d=await A.evaluate("([C,o,m])=>__g.parity(C,o,m)",[C,off,mv])
        ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').crop((0,0,780,780)))
    for k in [0,2]:
      df=ImageChops.difference(ims[k],ims[k+1]).convert('L');print('diff mean',sum(df.getdata())/ (df.width*df.height))
    o=Image.new('RGB',(1560,1560));o.paste(ims[0],(0,0));o.paste(ims[1],(780,0));o.paste(ims[2],(0,780));o.paste(ims[3],(780,780));o.resize((780,780)).save('/tmp/parity.png')
    print(errs[:2]);await b.close()
asyncio.run(main())
