import asyncio,sys,base64,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/mock/rest/';G=sys.argv[1];CF=json.load(open(D+'cfg.json'))[G]
js="const F8B=(()=>{\n"+open(D+'lib.js').read()+open(D+G+'.js').read()+"})();\n"
s=open('/tmp/srv/dbg.html').read();a="const DM=()=>cardDM(id,ti)";assert s.count(a)==1
s=s.replace(a,"const DM=F8B[T.n]?()=>F8B[T.n](0,.6):()=>cardDM(id,ti)");k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,js+"window.__kn={nm:k=>MT[cardMob[k]]&&MT[cardMob[k]].n,card:mcCard,F8A:F8B,fOut,old:n=>{const ti=MT.findIndex(T=>T.n===n);return()=>drawMob({t:ti,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)},nx:()=>{if(!cardMob)iconCardMob();XMA=0}};\n"+k)
open(f'/tmp/srv/r{G}.html','w').write(s);h.U=f'http://localhost:8765/r{G}.html'
PRE="const CF="+json.dumps(CF,ensure_ascii=False)+""";const og=__g['g'];__kn.nx();const T=(x,s,X,Y,z)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=900;o.height=900;const q=o.getContext('2d');__g['g']=q;q.translate(450,800);q.scale(S,S);q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw,sw/3,0,0,7);q.fill();try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-450,Y-800)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};"""
MAP="()=>{"+PRE+"""const[c,x]=C(1080,CF.H);x.fillStyle=CF.bg;x.fillRect(0,0,1080,CF.H);for(let i=0;i<90;i++){x.fillStyle=`rgba(255,255,255,${.02+i%3*.012})`;x.beginPath();x.ellipse((i*137)%1080,(i*211)%CF.H,40+i%4*16,12+i%3*5,0,0,7);x.fill()}T(x,CF.t+' · ซ้ายเดิม ขวาใหม่',540,40,34);for(const[k,X,Y,S,dx,sw,sz]of CF.m){D(x,__kn.old(k),X-dx,Y,S,0,1);D(x,()=>__kn.F8A[k](0,.6),X+dx,Y,S,.6,sw);T(x,k,X,Y+46,27)}return[c.toDataURL(),window.__e]}"""
CARD="()=>{"+PRE+"""const M={};for(const k in cardMob){const n=__kn.nm(k);if(__kn.F8A[n]&&!M[n]&&!/^(ec|pc)_/.test(k))M[n]=k}const L=CF.m.map(a=>M[a[0]]).filter(Boolean);const n=Math.min(4,L.length),r=Math.ceil(L.length/4),[c,x]=C(n*356+20,r*535+25);x.fillStyle='#3a3870';x.fillRect(0,0,c.width,c.height);L.forEach((k,i)=>__kn.card(x,k,18+i%4*356,20+(i/4|0)*535,.68));return[c.toDataURL(),L]}"""
GIF="i=>{"+PRE+"""const W=CF.g.reduce((a,b)=>a+b[1],0),[c,x]=C(W,CF.gh);x.fillStyle=CF.bg;x.fillRect(0,0,W,CF.gh);let X=0;CF.g.forEach(([k,w,S],j)=>{const m=CF.m.find(a=>a[0]===k);D(x,()=>__kn.F8A[k](0,i/14*6.2832),X+w/2,CF.gh-50,S,.6,m[5]);X+=w});return c.toDataURL()}"""
O=D+G+'_';wr=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(700);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);wr(O+'map.png',u);u,l=await A.evaluate('()=>{const cardMob=__g.cardMob;return('+CARD+')()}');print(l);wr(O+'cards.png',u)
    if len(sys.argv)>2:
      from PIL import Image
      F=[]
      for i in range(14):wr(f'/tmp/r{G}{i:02d}.png',await A.evaluate(GIF,i));F.append(Image.open(f'/tmp/r{G}{i:02d}.png').convert('RGB'))
      n=Image.new('RGB',(F[0].width,F[0].height*2));n.paste(F[0],(0,0));n.paste(F[7],(0,F[0].height));q=n.quantize(255);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=100,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
