# icon of the game: the three wolves before the moon (owner 1 Jan 2027, draft A) -> online/icons/wolf-*.png. New picture = new names (also manifest, build.py, sw.src.js, 38zv_app.js), so browsers see the change.
# needs the debug page: bash tools/up.sh; python3 tools/icon_shot.py
import sys,base64,io,math;sys.path.insert(0,'/tmp')
from PIL import Image,ImageDraw
import asyncio
from playwright.async_api import async_playwright
P='/home/claude/src/proj/';d=open(P+'handoff/drafts/icon3_draft.js').read();d=d[:d.index('const IC=[')]+r"""
const pack=()=>{W('tup',-15.5,37,1.16,1,'dream');W('tueng',-43.5,68.5,.98,1,'stern',2);W('tang',44,65,.98,-1,'chew',2)};
const IC={any(){sky('#2c2a78','#5b45a8','#a86fc4');full(0,-9,36);star4(-39,-37,4.2);star4(40,-34,4.8);g.save();g.translate(0,2);g.scale(.94,.94);pack();g.restore()},
 /* round crops keep a circle of about 43 */mask(){sky('#2c2a78','#5b45a8','#a86fc4');full(0,-5,33);star4(-32,-25,2.8);star4(32,-24,3.2);g.save();g.translate(0,1);g.scale(.74,.74);pack();g.restore()},
 /* the smallest: one face */fav(){sky('#2c2a78','#5b45a8','#a86fc4');full(0,0,45);W('tup',-26,66,1.95,1,'dream')}};
window.__ic=k=>{const c=document.createElement('canvas');c.width=c.height=1024;const o=g;g=c.getContext('2d');g.setTransform(10.24,0,0,10.24,512,512);g.lineCap=g.lineJoin='round';try{IC[k]()}finally{g=o}return c.toDataURL()};"""
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/icon3.html','w').write(s[:k]+"{"+d+"}\n"+s[k:])
def rnd(im,r):
    m=Image.new('L',(4096,4096),0);ImageDraw.Draw(m).rounded_rectangle([0,0,4095,4095],int(4096*r),fill=255);im=im.convert('RGBA');im.putalpha(m.resize(im.size,Image.LANCZOS));return im
def out(im,z,n,pal=0):im=im.resize((z,z),Image.LANCZOS);im.save(P+'online/icons/'+n,optimize=True)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();A=await b.new_page(viewport={'width':360,'height':748});await A.goto('http://localhost:8765/icon3.html');await A.wait_for_timeout(1500);I={}
    for k in('any','mask','fav'):I[k]=Image.open(io.BytesIO(base64.b64decode((await A.evaluate("k=>__ic(k)",k)).split(',')[1]))).convert('RGB')
    a=rnd(I['any'],.225);out(a,512,'wolf-512.png');out(a,192,'wolf-192.png');out(I['any'],180,'wolf-apple-180.png');out(I['mask'],512,'wolf-mask-512.png');out(rnd(I['fav'],.22),48,'wolf-fav-48.png');await b.close()
asyncio.run(main())
