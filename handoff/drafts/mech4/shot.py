import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/mock/mech4/'
s=open('/tmp/srv/dbg.html').read();k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,"const MF=(()=>{const{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,ic,flake,snow,dots,tube,cap}=(()=>{"+open('/home/claude/mock/rest/lib.js').read()+"return{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,ic,flake,snow,dots,tube,cap}})();\n"+open(D+'m.js').read()+"})();window.__kn={MF,fOut};\n"+k)
open('/tmp/srv/mf.html','w').write(s);h.U='http://localhost:8765/mf.html'
PRE="""const og=__g['g'];const T=(x,s,X,Y,z,c)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=c||'#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=900;o.height=900;const q=o.getContext('2d');__g['g']=q;q.translate(450,780);q.scale(S,S);if(sw){q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw,sw/3.4,0,0,7);q.fill()}try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-450,Y-780)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};const K=[['knight','อัศวินอีเธอร์',34],['strider','สไตรเดอร์หนัก',46],['rig','ไททันกู้ภัย',44],['valk','วาลคิรีเวหา',26]];"""
MAP="()=>{"+PRE+"""const[c,x]=C(1080,2140);x.fillStyle='#4a4a78';x.fillRect(0,0,1080,2140);for(let i=0;i<80;i++){x.fillStyle=`rgba(200,215,255,${.02+i%3*.014})`;x.beginPath();x.ellipse((i*137)%1080,(i*311)%2140,50+i%4*18,13+i%3*5,0,0,7);x.fill()}T(x,'จักรกลจันทรา · ซ้ายเดิม ขวาใหม่',540,40,36);K.forEach(([k,n,sw],i)=>{const Y=510+i*515;D(x,()=>__g.RBF[k](1300),260,Y,3.1,0,0);D(x,()=>__kn.MF[k](.7),765,Y,3.1,.6,sw);T(x,n,540,Y+36,30)});return[c.toDataURL(),window.__e]}"""
GIF="i=>{"+PRE+"""const[c,x]=C(1240,440);x.fillStyle='#4a4a78';x.fillRect(0,0,1240,440);K.forEach(([k,n,sw],j)=>D(x,()=>__kn.MF[k](i/16*6.2832),[165,480,790,1080][j],385,2.55,.6,sw));return c.toDataURL()}"""
wr=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(700);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    u,e=await A.evaluate(MAP);print(e);wr(D+'compare.png',u)
    if len(sys.argv)>1:
      from PIL import Image
      F=[]
      for i in range(16):wr(f'/tmp/mf{i:02d}.png',await A.evaluate(GIF,i));F.append(Image.open(f'/tmp/mf{i:02d}.png').convert('RGB'))
      q=F[4].quantize(255);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(D+'move.gif',save_all=True,append_images=Q[1:],duration=95,loop=0)
    if 1:
      EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await EA("(gUser=true,me.tut=9,setMap('field'),me.x=1300,me.y=2090,me.gm=1,me.god=1,0)");await A.wait_for_timeout(900)
      await A.evaluate("()=>{const G=__g;for(const k of['knight','strider','rig','valk'])G.RBF[k]=t=>{const g=G['g'];g.fillStyle='rgba(0,0,0,.24)';g.beginPath();g.ellipse(0,0,30,8,0,0,7);g.fill();__kn.fOut(()=>__kn.MF[k](t/1000*3.1),0,.6)}}")
      from PIL import Image
      T=Image.new('RGB',(1560,1300))
      for i,k in enumerate(['knight','strider','rig','valk']):
        await EA("(me.lfE=null,me.lfk={k:'%s',t0:now()-9000,end:now()+30000,hp:9e5,mhp:9e5,cd:[0,0,0],sh:0,inv:9e15,fly:0,jam:0,aa:9e15,php:me.hp,dir:'front'},me.at=0,me.auto=0,me.tx=me.x,me.ty=me.y,0)"%k)
        await EA("(mobs.forEach((m,i)=>{}),0)");await A.wait_for_timeout(1300);await A.screenshot(path='/tmp/mg.png')
        im=Image.open('/tmp/mg.png').convert('RGB');w,hh=im.size;im=im.crop((0,int(hh*.2),w,int(hh*.2)+int(w*650/780))).resize((780,650));T.paste(im,(i%2*780,i//2*650))
      T.save(D+'scene.png')
    print(errs[:3]);await b.close()
asyncio.run(m())
