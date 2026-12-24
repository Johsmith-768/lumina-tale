# three new statue ideas: python3 mockups/statue3_shot.py -> /home/claude/mock/statue3b.png, statue3b_game.png
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/src/proj/';M='/home/claude/mock/'
s=open('/tmp/srv/dbg.html').read();k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
# in the scene: the new statue (one picture per design) in place of the old one, with its own light at night
W="""{const o=drawStatue,C={};drawStatue=t=>{const i=window.__st;if(i==null||i<0){o(t);return}const S=3,K=1.12;let c=C[i];if(!c){c=C[i]=document.createElement('canvas');c.width=760;c.height=960;STM.draw(c.getContext('2d'),i,380,850,S*(i===3?1.02:K),700,true)}g.drawImage(c,SQS.x-380/S,SQS.y+4-850/S,760/S,960/S)};const sp=stgProps;stgProps=t=>{if(window.__st!==3){sp(t);return}if(!STG.cv)STG.cv=stgBake();const k=1.3;g.drawImage(STG.cv,SQS.x-100*k,SQS.y+4-40*k,200*k,136*k)};const L=tpLights;tpLights=()=>{const a=L();if(window.__st>=0)a.push([SQS.x,SQS.y-110,170],[SQS.x,SQS.y-40,120]);return a}}
"""
open('/tmp/srv/statueb.html','w').write(s[:k]+'{'+open(P+'mockups/statue3.js').read()+W+'}\n'+s[k:])
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();h.U='http://localhost:8765/statueb.html';e=[]
    async def mk(vw,vh,dp):
      ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=dp,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('มะลิ','rk',120,'bp',[],100));await A.set_viewport_size({'width':vw,'height':vh});return A
    A=await mk(390,780,1)
    r=await A.evaluate("""()=>{const c=document.createElement('canvas');c.width=1700;c.height=1240;const x=c.getContext('2d');for(let i=0;i<2;i++){const q=x.createRadialGradient(425+i*850,560,60,425+i*850,640,700);q.addColorStop(0,'#f2f6ff');q.addColorStop(.55,'#c9dfcd');q.addColorStop(1,'#8fb985');x.fillStyle=q;x.fillRect(i*850,0,850,1240);x.fillStyle='rgba(40,70,40,.25)';x.beginPath();x.ellipse(425+i*850,1110,i?395:330,i?72:60,0,0,7);x.fill();STM.draw(x,i+2,425+i*850,1080,4.5,700,true)}return[c.toDataURL('image/png'),window.STE||'']}""")
    print(r[1]);open('/tmp/o/st3.png','wb').write(base64.b64decode(r[0].split(',')[1]))
    A=await mk(360,560,3);await A.evaluate("()=>{__g.me.tut=0;__g.me.god=1}");await A.wait_for_timeout(7000)
    for d in(0,1):
      for i in(2,3):
        await A.evaluate("([d,i])=>{window.__duskT=d;window.__st=i;const m=__g.me;m.x=m.tx=1296;m.y=m.ty=1312}",[d,i]);await A.wait_for_timeout(1500);await A.evaluate("()=>{for(const x of document.body.children)if(x.id!=='cv')x.style.visibility='hidden';__g.me.x=__g.me.tx=1297;for(const[k,m]of __g.mobs)if(Math.hypot(m.x-1265,m.y-1230)<260)__g.mobs.delete(k)}");await A.wait_for_timeout(400);await A.screenshot(path='/tmp/o/sg%d_%d.png'%(d,i+1))
    print(e[:2]);await b.close()
asyncio.run(m())
T=['แบบ 3 เดิม','แบบ 3 ฐานสูง']
a=Image.open('/tmp/o/st3.png').convert('RGB');o=Image.new('RGB',(1700,1330),'#f6f2fa');o.paste(a,(0,90));d=ImageDraw.Draw(o)
for i,t in enumerate(T):d.text((i*850+425-d.textlength(t,font=F(48))/2,18),t,font=F(48),fill='#8a1f3d')
o.save(M+'statue3b.png')
w,hh=520,600;o=Image.new('RGB',(2*(w+12)+12,2*(hh+12)+74),'#f6f2fa');d=ImageDraw.Draw(o)
for i,t in enumerate(['แบบ 3 เดิม','แบบ 3 ฐานสูง']):
  d.text((24+i*(w+12),14),t,font=F(38),fill='#8a1f3d')
  for r in(0,1):
    im=Image.open('/tmp/o/sg%d_%d.png'%(r,i+3)).convert('RGB');W0,H0=im.size;cw=int(W0*.86);ch=int(cw*hh/w);x0=(W0-cw)//2-70;y0=max(0,H0//2-int(ch*.74));o.paste(im.crop((x0,y0,x0+cw,y0+ch)).resize((w,hh),Image.LANCZOS),(12+i*(w+12),68+r*(hh+12)))
o.save(M+'statue3b_game.png')
