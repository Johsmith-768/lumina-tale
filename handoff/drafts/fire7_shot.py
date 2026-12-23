import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>drawMob({t:ti";assert s.count(a)==1
s=s.replace(a,"const DM=FRN[T.n]?()=>FRA[FRN[T.n]](0,.6):()=>drawMob({t:ti");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/fire7_draft.js').read()+"\nconst FRN={'อิมป์เพลิง':'imfire','วิญญาณเปลวเพลิง':'imflame','ปีศาจเงา':'imshade','โกเลมลาวา':'lgvolc','โกเลมอุกกาบาต':'lgmete','ราชามังกรอัคนี':'fdking','มังกรดาราอนันต์':'fdstar'};\nwindow.__kn={nm:k=>MT[cardMob[k]]&&MT[cardMob[k]].n,card:mcCard,FRA,fOut,old:(n,h)=>{const ti=MT.findIndex(T=>T.n===n);return()=>drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open('/tmp/srv/fr.html','w').write(s);h.U='http://localhost:8765/fr.html'
PRE="""const og=__g['g'],K=Object.keys(__kn.FRA),N=K,H=[0,220,60,0];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=560;o.height=640;const q=o.getContext('2d');__g['g']=q;q.translate(280,560);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw||18,(sw||18)/3,0,0,7);q.fill();try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-280,Y-560)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const n=['อิมป์เพลิง','วิญญาณเปลวเพลิง','ปีศาจเงา','โกเลมลาวา','โกเลมอุกกาบาต','ราชามังกรอัคนี','มังกรดาราอนันต์'];const[c,x]=C(1080,1560);x.fillStyle='#55605e';x.fillRect(0,0,1080,1560);n.forEach((q,i)=>{const X=i<3?190+i*350:i<5?280+(i-3)*520:280+(i-5)*520,Y=i<3?360:i<5?860:1480,S=i<3?4.6:i<5?3.5:2.55;D(x,()=>__kn.FRA[K[i]](0,.6),X,Y,S,.6,i<3?16:i<5?34:46);T(x,q,X,Y+50,28)});return[c.toDataURL(),window.__e]}"""
CARD="()=>{"+PRE+"""const M={};for(const k in cardMob){const n=__kn.nm(k);if(__kn.FRA[n]&&!M[n])M[n]=k}const L=Object.values(M),[c,x]=C(20+L.length*356,560);x.fillStyle='#3a3870';x.fillRect(0,0,c.width,560);L.forEach((k,i)=>__kn.card(x,k,18+i*356,20,.68));window.__L=L;return c.toDataURL()}"""
GIF="i=>{"+PRE+"""const[c,x]=C(760,660);x.fillStyle='#4a5270';x.fillRect(0,0,760,660);K.forEach((k,j)=>D(x,()=>__kn.FRA[k](0,i/14*6.2832),j%2?560:190,j<2?290:630,j==3?3:3.7,.7,j==3?22:16));return c.toDataURL()}"""
O='/home/claude/mock/fire7_';sv_=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);sv_(O+'map.png',u);sv_(O+'cards.png',await A.evaluate('()=>{const cardMob=__g.cardMob;return('+CARD+')()}'));print(await A.evaluate('window.__L'))
    if len(sys.argv)>1:
      from PIL import Image
      for i in range(14):sv_(f'/tmp/fr{i:02d}.png',await A.evaluate(GIF,i))
      F=[Image.open(f'/tmp/fr{i:02d}.png').convert('RGB') for i in range(14)];q=F[4].quantize(250);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
