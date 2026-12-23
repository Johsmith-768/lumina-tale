import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>drawMob({t:ti";assert s.count(a)==1
s=s.replace(a,"const DM=SKA[id]?()=>SKA[id](0,.9):()=>drawMob({t:ti");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/skel6_draft.js').read()+"\nwindow.__kn={card:mcCard,SKA,fOut,old:(n,h)=>{const ti=MT.findIndex(T=>T.n===n);return()=>drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open('/tmp/srv/sk.html','w').write(s);h.U='http://localhost:8765/sk.html'
PRE="""const og=__g['g'],K=['c_skel','c_pilg','_guard','c_skking','c_ckng','c_shunt'],N=['ทหารโครงกระดูก','โครงกระดูกผู้แสวงบุญ','ทหารองครักษ์ศพ','ราชาโครงกระดูก','ราชันย์ศพ','นักล่าดาวตก'],SC=[1,1,1,1,1,1.35],H=[0,30,260,0,260,0];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=560;o.height=640;const q=o.getContext('2d');__g['g']=q;q.translate(280,560);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw||18,(sw||18)/3,0,0,7);q.fill();try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-280,Y-560)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const[c,x]=C(1080,1330);x.fillStyle='#343746';x.fillRect(0,0,1080,300);x.fillStyle='#55605e';x.fillRect(0,300,1080,1030);for(let i=0;i<144;i++){x.fillStyle=`rgba(255,255,255,${.02+(i%4)*.012})`;x.fillRect((i%12)*92+(i/12|0)%2*46,(i/12|0)*118,86,112)}T(x,'ตอนนี้: ใช้ภาพซ้ำกัน ต่างแค่สี',540,36,30);N.forEach((n,i)=>{x.filter=`hue-rotate(${H[i]}deg)`;D(x,__kn.old(n),95+i*178,270,i==3||i==4?1.65:i==5?1.7:2.6,0,i==3||i==4?34:18);x.filter='none'});T(x,'แบบใหม่',540,336,34);K.forEach((k,i)=>{const X=185+i%3*355,Y=i<3?730:1240,S=i==3||i==4?3.15:4.7;D(x,()=>__kn.SKA[k](0,.9),i==5?X-28:X,Y,i==5?4.1:S,.6,i==3||i==4?36:18);T(x,N[i],X,Y+48,26)});return[c.toDataURL(),window.__e]}"""
CARD="()=>{"+PRE+"""const[c,x]=C(1080,1100);x.fillStyle='#3a3870';x.fillRect(0,0,1080,1100);['c_skel','c_pilg','c_skking','c_ckng','c_shunt'].forEach((k,i)=>__kn.card(x,k,i<3?14+i*356:190+(i-3)*356,i<3?20:560,.68));return c.toDataURL()}"""
GIF="i=>{"+PRE+"""const[c,x]=C(810,640);x.fillStyle='#4a5270';x.fillRect(0,0,810,640);K.forEach((k,j)=>D(x,()=>__kn.SKA[k](0,i/14*6.2832),j==5?655:140+j%3*265,j<3?275:610,j==3||j==4?2.15:j==5?3:3.4,.7,j==3||j==4?36:18));return c.toDataURL()}"""
O='/home/claude/mock/skel6_';sv_=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);sv_(O+'map.png',u);sv_(O+'cards.png',await A.evaluate(CARD))
    if len(sys.argv)>1:
      from PIL import Image
      for i in range(14):sv_(f'/tmp/sk{i:02d}.png',await A.evaluate(GIF,i))
      F=[Image.open(f'/tmp/sk{i:02d}.png').convert('RGB') for i in range(14)];q=F[4].quantize(250);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
