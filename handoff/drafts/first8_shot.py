import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>drawMob({t:ti";assert s.count(a)==1
s=s.replace(a,"const DM=F8A[T.n]?()=>F8A[T.n](0,.6):()=>drawMob({t:ti");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/first8_draft.js').read()+"\nwindow.__kn={nm:k=>MT[cardMob[k]]&&MT[cardMob[k]].n,card:mcCard,F8A,fOut,old:(n,h)=>{const ti=MT.findIndex(T=>T.n===n);return()=>drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open('/tmp/srv/f8.html','w').write(s);h.U='http://localhost:8765/f8.html'
PRE="""const og=__g['g'],K=Object.keys(__kn.F8A),N=K,H=[0,220,60,0];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=560;o.height=640;const q=o.getContext('2d');__g['g']=q;q.translate(280,560);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw||18,(sw||18)/3,0,0,7);q.fill();try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-280,Y-560)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const mk=(A,H,hd,gr)=>{const[c,x]=C(1080,H);x.fillStyle=gr;x.fillRect(0,0,1080,H);for(let i=0;i<90;i++){x.fillStyle=`rgba(255,255,255,${.02+i%3*.012})`;x.beginPath();x.ellipse((i*137)%1080,(i*211)%H,40+i%4*16,12+i%3*5,0,0,7);x.fill()}T(x,hd,540,40,34);let n=0;for(const k of A){const big=k==='ราชาโกเลม',X=big?540:280+n%2*520,Y=big?H-90:(n/2|0)*340+360,S=big?2.9:k==='ภูตต้นไม้'?2.6:k==='หมีป่า'||k==='หมาป่าเพลิง'?2.6:3,dx=big?200:k==='หมีป่า'||k==='หมาป่าเพลิง'?126:112;if(!big)n++;D(x,__kn.old(k),X-dx,Y,S,0,1);D(x,()=>__kn.F8A[k](0,.6),X+dx,Y,S,.6,big?40:k==='ภูตต้นไม้'?26:20);T(x,k,X,Y+44,27)}return c.toDataURL()};return[[mk(K.slice(0,5),1330,'ทุ่งลูมินา · ซ้ายเดิม ขวาใหม่','#5f9a58'),mk(K.slice(5),780,'ป่านิลวัน · ซ้ายเดิม ขวาใหม่','#4a7a54')],window.__e]}"""
CARD="()=>{"+PRE+"""const M={};for(const k in cardMob){const n=__kn.nm(k);if(__kn.F8A[n]&&!M[n])M[n]=k}const L=K.map(n=>M[n]).filter(Boolean),[c,x]=C(4*356+20,1100);x.fillStyle='#3a3870';x.fillRect(0,0,c.width,1100);L.forEach((k,i)=>__kn.card(x,k,18+i%4*356,20+(i/4|0)*535,.68));window.__L=L;return c.toDataURL()}"""
GIF="i=>{"+PRE+"""const[c,x]=C(1000,620);x.fillStyle='#5a9058';x.fillRect(0,0,1000,620);K.forEach((k,j)=>{const g4=j===4;D(x,()=>__kn.F8A[k](0,i/14*6.2832),g4?880:j<4?110+j*195:150+(j-5)*250,g4?590:j<4?270:590,g4?1.85:2.35,.7,g4?40:20)});return c.toDataURL()}"""
O='/home/claude/mock/first8_';sv_=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);sv_(O+'map1.png',u[0]);sv_(O+'map2.png',u[1]);sv_(O+'cards.png',await A.evaluate('()=>{const cardMob=__g.cardMob;return('+CARD+')()}'));print(await A.evaluate('window.__L'))
    if len(sys.argv)>1:
      from PIL import Image
      for i in range(14):sv_(f'/tmp/f8{i:02d}.png',await A.evaluate(GIF,i))
      F=[Image.open(f'/tmp/f8{i:02d}.png').convert('RGB') for i in range(14)];q=F[4].quantize(250);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
