import asyncio,sys,base64,io
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
h.U='http://localhost:8765/w6.html'
# draw big on transparent, crop to the wings, fit into 256 with a small margin
JS="""k=>__g['(((k)=>{const c=document.createElement("canvas");c.width=c.height=1600;const x=c.getContext("2d"),o=g;g=x;x.translate(800,900);x.scale(6,6);try{for(const s of[-1,1]){x.save();x.translate(s*3,-30);x.scale(s,1);x.shadowColor="rgba("+WNG[k].au+",.8)";x.shadowBlur=26;const q=document.createElement("canvas");q.width=q.height=1600;const y=q.getContext("2d");y.translate(400,800);y.scale(6,6);g=y;WNG[k].draw(400,false);g=x;x.drawImage(q,-400/6,-800/6,1600/6,1600/6);x.restore()}}finally{g=o}return c.toDataURL()})('+JSON.stringify(k)+'))']"""
N=['seraph6','celestial_armor','astral_light','obsidian_valkyrie','shadow_jet','abyss_plasma']
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('ก','kn',90,'main',[],100));await A.wait_for_timeout(800);S=Image.new('RGB',(256*3+40,256*2+30),'#dfe6ef');d=ImageDraw.Draw(S)
    for i,k in enumerate('abcdef'):
      im=Image.open(io.BytesIO(base64.b64decode((await A.evaluate(JS,'w6'+k)).split(',')[1]))).convert('RGBA');bb=im.getchannel('A').point(lambda v:255 if v>24 else 0).getbbox();print(k,bb,im.size)
      im=im.crop(bb);z=244/max(im.size);im=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS);o=Image.new('RGBA',(256,256),(0,0,0,0));o.alpha_composite(im,((256-im.width)//2,(256-im.height)//2));o.save(f'/home/claude/mock/wing_{i+1}_{N[i]}_256.png')
      X,Y=10+i%3*266,10+i//3*266;d.rectangle((X,Y,X+255,Y+255),fill='#2b3558' if i>2 else '#9cc4dc');S.paste(o,(X,Y),o)
    S.save('/home/claude/mock/wings6_256_preview.png');print(errs[:2]);await b.close()
asyncio.run(m())
