import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>drawMob({t:ti";assert s.count(a)==1
s=s.replace(a,"const DM=BTA[T.n]?()=>BTA[T.n](0,.6):()=>drawMob({t:ti");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/bats4_draft.js').read()+"\nwindow.__kn={nm:k=>MT[cardMob[k]]&&MT[cardMob[k]].n,card:mcCard,BTA,fOut,old:(n,h)=>{const ti=MT.findIndex(T=>T.n===n);return()=>drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open('/tmp/srv/bt.html','w').write(s);h.U='http://localhost:8765/bt.html'
PRE="""const og=__g['g'],K=Object.keys(__kn.BTA),N=K,H=[0,220,60,0];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=560;o.height=640;const q=o.getContext('2d');__g['g']=q;q.translate(280,560);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw||18,(sw||18)/3,0,0,7);q.fill();try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-280,Y-560)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const[c,x]=C(1080,1330);x.fillStyle='#343746';x.fillRect(0,0,1080,300);x.fillStyle='#55605e';x.fillRect(0,300,1080,1030);for(let i=0;i<144;i++){x.fillStyle=`rgba(255,255,255,${.02+(i%4)*.012})`;x.fillRect((i%12)*92+(i/12|0)%2*46,(i/12|0)*118,86,112)}T(x,'ตอนนี้',540,36,30);N.forEach((n,i)=>{x.filter=`hue-rotate(${H[i]}deg)`;D(x,__kn.old(n),140+i*266,270,2.7,0,18);x.filter='none'});T(x,'แบบใหม่',540,336,34);K.forEach((k,i)=>{const X=290+i%2*500,Y=i<2?730:1240;D(x,()=>__kn.BTA[k](0,.6),X,Y,i==3?4.2:5.2,.6,i==3?22:16);T(x,N[i],X,Y+50,28)});return[c.toDataURL(),window.__e]}"""
CARD="()=>{"+PRE+"""const M={};for(const k in cardMob){const n=__kn.nm(k);if(__kn.BTA[n]&&!M[n])M[n]=k}const L=Object.values(M),[c,x]=C(20+L.length*356,560);x.fillStyle='#3a3870';x.fillRect(0,0,c.width,560);L.forEach((k,i)=>__kn.card(x,k,18+i*356,20,.68));window.__L=L;return c.toDataURL()}"""
GIF="i=>{"+PRE+"""const[c,x]=C(760,660);x.fillStyle='#4a5270';x.fillRect(0,0,760,660);K.forEach((k,j)=>D(x,()=>__kn.BTA[k](0,i/14*6.2832),j%2?560:190,j<2?290:630,j==3?3:3.7,.7,j==3?22:16));return c.toDataURL()}"""
O='/home/claude/mock/bats4_';sv_=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);sv_(O+'map.png',u);sv_(O+'cards.png',await A.evaluate('()=>{const cardMob=__g.cardMob;return('+CARD+')()}'));print(await A.evaluate('window.__L'))
    if len(sys.argv)>1:
      from PIL import Image
      for i in range(14):sv_(f'/tmp/bt{i:02d}.png',await A.evaluate(GIF,i))
      F=[Image.open(f'/tmp/bt{i:02d}.png').convert('RGB') for i in range(14)];q=F[4].quantize(250);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
