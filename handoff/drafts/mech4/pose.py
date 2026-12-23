import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
D='/home/claude/mock/mech4/'
s=open('/tmp/srv/dbg.html').read();k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,"const MF=(()=>{const{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,ic,flake,snow,dots,tube,cap}=(()=>{"+open('/home/claude/mock/rest/lib.js').read()+"return{O,P,F,L,G,E,f,S,at,leaf,flower,eye,flame,claws,emb,ic,flake,snow,dots,tube,cap}})();\n"+open(D+'m.js').read().replace('//SIDE',open(D+'s.js').read())+"})();window.__kn={MF,fOut};\n"+k)
open('/tmp/srv/mp.html','w').write(s);h.U='http://localhost:8765/mp.html'
PRE="""const og=__g['g'];const T=(x,s,X,Y,z,c)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=c||'#fff';x.fillText(s,X,Y)};const D=(x,f,X,Y,S,rim,sw)=>{const o=document.createElement('canvas');o.width=900;o.height=900;const q=o.getContext('2d');__g['g']=q;q.translate(450,780);q.scale(S,S);if(sw){q.fillStyle='rgba(0,0,0,.28)';q.beginPath();q.ellipse(0,0,sw,sw/3.4,0,0,7);q.fill()}try{rim?__kn.fOut(f,0,rim):f()}catch(e){window.__e=''+e+e.stack}__g['g']=og;x.drawImage(o,X-450,Y-780)};const C=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};const K=[['knight','อัศวินอีเธอร์',34],['strider','สไตรเดอร์หนัก',46],['rig','ไททันกู้ภัย',44],['valk','วาลคิรีเวหา',26]];"""
POSE="k=>{"+PRE+"""const N={knight:['ดาบแสง','โล่อีเธอร์','แสงฟื้นฟู'],strider:['ปืนกลหมุน','จรวด 6 ลูก','ปืนใหญ่'],rig:['ก้ามเหวี่ยง','ฮีลกู้ภัย','คลื่นกระแทก'],valk:['ไรเฟิลเจาะเกราะ','พุ่งเจ็ต','บินหลบ']}[k],PP={knight:[.46,.5,.5],strider:[.416,.55,.36],rig:[.5,.5,.55],valk:[.34,.45,.5]}[k];const W=K.find(a=>a[0]===k),sw=W[2]*.8,[c,x]=C(1200,1000);x.fillStyle='#4a4a78';x.fillRect(0,0,1200,1000);for(let i=0;i<60;i++){x.fillStyle=`rgba(200,215,255,${.02+i%3*.014})`;x.beginPath();x.ellipse((i*137)%1200,(i*311)%1000,50+i%4*18,13+i%3*5,0,0,7);x.fill()}T(x,W[1],600,34,34);const M=__kn.MF;[['ด้านข้าง',()=>M.SD[k]({ph:.7})],['เดิน',()=>M.SD[k]({ph:.7,mv:1,wk:1.1})],['ด้านหลัง',()=>M[k](.7,1)],[N[0],()=>M.SD[k]({ph:.7,atk:{i:0,p:PP[0]}})],[N[1],()=>M.SD[k]({ph:.7,atk:{i:1,p:PP[1]}})],[N[2],()=>M.SD[k]({ph:.7,atk:{i:2,p:PP[2]}})]].forEach(([n,fn],i)=>{const X=200+i%3*400-(i>2?30:0),Y=450+(i/3|0)*480;D(x,fn,X,Y,2.45,.6,sw);T(x,n,200+i%3*400,Y+40,26)});return[c.toDataURL(),window.__e]}"""
GIF="i=>{"+PRE+"""const[c,x]=C(1000,820);x.fillStyle='#4a4a78';x.fillRect(0,0,1000,820);const M=__kn.MF,st=i<12?-1:((i-12)/12|0),A={ph:i/12*6.2832};if(st<0){A.mv=1;A.wk=i/12*6.2832*2/2}else A.atk={i:st,p:((i-12)%12)/11.01};K.forEach(([k,n,sw],j)=>D(x,()=>M.SD[k](A),215+j%2*490,370+(j/2|0)*410,2.1,.6,sw*.8));T(x,['เดิน','สกิล 1','สกิล 2','สกิล 3'][st+1],500,30,26);return c.toDataURL()}"""
wr=lambda f,u:open(f,'wb').write(base64.b64decode(u.split(',')[1]))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(700);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    for k in(sys.argv[2:] or['knight','strider','rig','valk']):
      u,e=await A.evaluate(POSE,k);print(k,e);wr(D+'pose_'+k+'.png',u)
    if sys.argv[1]=='gif':
      from PIL import Image
      F=[]
      for i in range(48):wr(f'/tmp/mp{i:02d}.png',await A.evaluate(GIF,i));F.append(Image.open(f'/tmp/mp{i:02d}.png').convert('RGB'))
      n=Image.new('RGB',(1000,1640));n.paste(F[17],(0,0));n.paste(F[42],(0,820));q=n.quantize(255);Q=[f.quantize(palette=q,dither=0) for f in F];Q[0].save(D+'poses.gif',save_all=True,append_images=Q[1:],duration=85,loop=0)
    print(errs[:3]);await b.close()
asyncio.run(m())
