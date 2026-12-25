# phone view of the fading land: the real game picture, one part turned into a pale drawing, the new creatures on top
import asyncio,sys,base64,io
sys.path.insert(0,'/tmp')
import h,numpy as np,cv2
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image
h.U='http://localhost:8765/fade.html'
X,Y=int(sys.argv[1]) if len(sys.argv)>1 else 900,int(sys.argv[2]) if len(sys.argv)>2 else 900
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js');await ctx.add_init_script("(()=>{const D=Date,o=60*864e5,F=function(...a){return a.length?new D(...a):new D(D.now()+o)};F.prototype=D.prototype;F.now=()=>D.now()+o;F.parse=D.parse;F.UTC=D.UTC;window.Date=F})()")
    A=await page(ctx,e,'A',sv('มะลิ','rk',110,'main',[],3000));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(MAPS.field.n='ทุ่งที่ถูกลืม',updNet(),window.__g0=drawPlayer,isHost=()=>false,DRS=1,lightK=()=>0,0)")
    async def shot(n,x,y):
        await E("(me.x=me.tx=%d,me.y=me.ty=%d,me.hid=0,0)"%(x,y));await A.wait_for_timeout(1500);await E("(mobs.clear(),fxs.length=0,0)");await A.evaluate("()=>{for(const d of document.querySelectorAll('div,button,span'))if(/^\\s*📬 จดหมาย/.test(d.textContent)&&d.textContent.length<24)d.style.visibility='hidden';else if(!d.children.length&&/บท 1:|คุยกับลูมิ/.test(d.textContent))d.textContent='🌙 บท 9: คืนสีให้ทุ่ง (3/8)';for(const s of['#toast','#log','#ncTb','#mlchip','#bossI','#mhint','#wb'])for(const e of document.querySelectorAll(s))e.style.visibility='hidden'}");await E("(mobs.clear(),0)")
        await A.evaluate("()=>{const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];window.__cv=c;document.body.dataset.h=1;const st=document.createElement('style');st.id='hh';st.textContent='body *{visibility:hidden!important}canvas.keepme{visibility:visible!important}';document.querySelectorAll('canvas').forEach(q=>{if(q.clientWidth>=340)q.classList.add('keepme')});document.head.appendChild(st)}");await A.wait_for_timeout(120);await A.screenshot(path='/tmp/o/fs_world.png')
        await A.evaluate("()=>{document.getElementById('hh').remove();document.querySelectorAll('canvas').forEach(c=>{if(c.clientWidth>=340)c.style.visibility='hidden'});document.documentElement.style.background=document.body.style.background='transparent'}");await A.wait_for_timeout(120);await A.screenshot(path='/tmp/o/fs_hud.png',omit_background=True);await A.evaluate("()=>{__cv.style.visibility=''}")
    await shot('a',X,Y);print(e[:3]);await b.close()
asyncio.run(m())
W=cv2.imread('/tmp/o/fs_world.png')[:,:,:3];H,Wd=W.shape[:2];print(W.shape)
g=cv2.cvtColor(W,cv2.COLOR_BGR2GRAY);gb=cv2.GaussianBlur(g,(0,0),1.4)
# pencil: dodge blend + pale paper with a little of the old colour
inv=255-gb;bl=cv2.GaussianBlur(inv,(0,0),13);pen=cv2.divide(gb,255-bl,scale=248)
pen=np.clip(pen.astype(np.float32)*1.0,0,255);tone=(gb.astype(np.float32)-120)*.16+232;pp=np.minimum(pen,255)/255*tone
paper=np.stack([pp*1.0+6,pp*.985+2,pp*.965],-1);w=W.astype(np.float32);paper=paper*.90+w*.06+12
r=np.random.default_rng(4);n=cv2.resize(r.random((14,7)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(r.random((90,43)).astype(np.float32),(Wd,H),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32);cx,cy=Wd*.5,H*.5+20
d1=np.hypot((xx-cx)/330,(yy-cy)/300)            # light of the player gives the colour back
d2=(yy*.62-xx*.55)/900+.02                      # the part already saved, lower left
f=np.maximum(1.18-d1,(d2-.72)*1.6+.0)+(n-.5)*.42+(n2-.5)*.10
a=np.clip((f-.08)*7,0,1)[...,None];out=paper*(1-a)+w*1.03*a
edge=np.exp(-((f-.08)/.045)**2)[...,None];out=out*(1-edge*.75)+np.array([168,92,86],np.float32)*edge*.75   # wet ink line where the colour ends
out=np.clip(out,0,255).astype(np.uint8);im=Image.fromarray(out[:,:,::-1]).convert('RGBA')
S=lambda k,s:(lambda q:q.resize((int(q.width*s),int(q.height*s)),Image.LANCZOS))(Image.open('/tmp/o/f2_%s.png'%k))
AN={'ink':(50,96),'fox':(64,86),'knight':(50,94),'tome':(58,100),'eraser':(116,184)}
def put(k,x,y,u,fl=0): # u = picture points for one unit of the monster (the player is drawn at about 2.6)
    s=u/8;q=S(k,s);ax,ay=AN[k];ax*=u;ay*=u
    if fl:q=q.transpose(Image.FLIP_LEFT_RIGHT);ax=q.width-ax
    im.alpha_composite(q,(max(0,int(x-ax)),max(0,int(y-ay))))
put('eraser',530,900,3.5);put('knight',180,1120,3.3);put('ink',250,1440,3.2);put('fox',850,1330,3.3,1);put('ink',900,1660,2.9,1);put('tome',300,1880,3.4);put('fox',760,1960,3.1,1)
im.alpha_composite(Image.open('/tmp/o/fs_hud.png').convert('RGBA'));im.convert('RGB').save('/tmp/o/fade_phone.png')
