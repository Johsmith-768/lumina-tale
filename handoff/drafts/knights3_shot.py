import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>drawMob({t:ti";assert s.count(a)==1
s=s.replace(a,"const DM=KNA[id]?()=>KNA[id](0,.9):()=>drawMob({t:ti");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/knights3_draft.js').read()+"\nwindow.__kn={card:mcCard,KNA,fOut,ks:h=>{const T=MT[cardMob.c_fknight];return()=>drawMob({t:cardMob.c_fknight,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open('/tmp/srv/kn.html','w').write(s);h.U='http://localhost:8765/kn.html'
PRE="""const og=__g['g'],K=['c_fknight','c_dkn','c_stk'],N=['อัศวินน้ำแข็ง','อัศวินศพ','อัศวินดารา'];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim)=>{const o=document.createElement('canvas');o.width=440;o.height=560;const q=o.getContext('2d');__g['g']=q;q.translate(220,470);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,18,6,0,0,7);q.fill();try{rim?__kn.fOut(f,0,.6):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-220,Y-470)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const[c,x]=C(1080,940);x.fillStyle='#343746';x.fillRect(0,0,1080,360);x.fillStyle='#55605e';x.fillRect(0,360,1080,580);for(let i=0;i<96;i++){x.fillStyle=`rgba(255,255,255,${.02+(i%4)*.012})`;x.fillRect((i%12)*92+(i/12|0)%2*46,(i/12|0)*118,86,112)}T(x,'ตอนนี้: อัศวินตัวเดียวกัน ต่างแค่สี',540,40,32);[0,250,60].forEach((h,i)=>{x.filter=`hue-rotate(${h}deg)`;D(x,__kn.ks(),190+i*350,318,3.4,0);x.filter='none'});T(x,'แบบใหม่',540,400,34);K.forEach((k,i)=>{D(x,()=>__kn.KNA[k](0,.9),190+i*350,835,5,1);T(x,N[i],190+i*350,892,28)});return[c.toDataURL(),window.__e]}"""
CARD="()=>{"+PRE+"""const[c,x]=C(1080,620);x.fillStyle='#3a3870';x.fillRect(0,0,1080,620);K.forEach((k,i)=>__kn.card(x,k,14+i*356,40,.68));return c.toDataURL()}"""
GIF="i=>{"+PRE+"""const[c,x]=C(810,400);x.fillStyle='#4a5270';x.fillRect(0,0,810,400);K.forEach((k,j)=>D(x,()=>__kn.KNA[k](0,i/14*6.2832),145+j*265,350,3.9,1));return c.toDataURL()}"""
O='/home/claude/mock/knights3_';sv_=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);sv_(O+'map.png',u);sv_(O+'cards.png',await A.evaluate(CARD))
    if len(sys.argv)>1:
      from PIL import Image
      for i in range(14):sv_(f'/tmp/kn{i:02d}.png',await A.evaluate(GIF,i))
      F=[Image.open(f'/tmp/kn{i:02d}.png').convert('RGB') for i in range(14)];q=F[4].quantize(250);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
