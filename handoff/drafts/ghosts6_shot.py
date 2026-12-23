import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read()
a="const DM=()=>drawMob({t:ti"
assert s.count(a)==1
s=s.replace(a,"const DM=GHA[id]?()=>GHA[id](1400):()=>drawMob({t:ti")
k="/* ---------- card back ---------- */";assert s.count(k)==1
s=s.replace(k,open('/home/claude/mock/ghosts6_draft.js').read()+"\nwindow.__gh={card:mcCard,GHA,fOut,old:()=>drawMob({t:cardMob.c_ghost,rx:0,ry:0,fl:-1e9,atkA:-1e9,f:1,ph:0,hp:1,st:0},0,true)};\n"+k)
open('/tmp/srv/gh.html','w').write(s);h.U='http://localhost:8765/gh.html'
CARD="""()=>{const K=Object.keys(__gh.GHA),c=document.createElement('canvas');c.width=1080;c.height=110+3*794;const x=c.getContext('2d');const q=x.createLinearGradient(0,0,0,c.height);q.addColorStop(0,'#2b2f63');q.addColorStop(1,'#6a5a9e');x.fillStyle=q;x.fillRect(0,0,1080,c.height);x.fillStyle='#fff';x.font='600 38px Mitr';x.textAlign='center';x.textBaseline='middle';x.fillText('ผี 6 ตัว หน้าตาของตัวเอง',540,56);K.forEach((k,i)=>__gh.card(x,k,27+i%2*526,104+(i/2|0)*794,1));return c.toDataURL()}"""
MAP="""()=>{const N={c_ghost:'วิญญาณหลงทาง',c_pray:'ดวงวิญญาณสวดมนต์',c_nun:'แม่ชีวิญญาณ',c_thirst:'วิญญาณกระหายมนตร์',c_sspirit:'ภูตแสงดาว',c_bishop:'บิชอปไร้วิญญาณ'};const c=document.createElement('canvas');c.width=1080;c.height=1180;const x=c.getContext('2d');const G=(y,h,a,b)=>{const q=x.createLinearGradient(0,y,0,y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.fillRect(0,y,1080,h)};G(0,330,'#3a3d4a','#2a2c38');G(330,850,'#5a6458','#3a443c');for(let i=0;i<120;i++){x.fillStyle=`rgba(255,255,255,${.02+(i%4)*.012})`;x.fillRect((i%12)*92+(i/12|0)%2*46,(i/12|0)*118,86,112)}
const T=(s,X,Y,z,k)=>{x.font=`600 ${z}px Mitr`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=k||'#fff';x.fillText(s,X,Y)};const og=__g['g'];const D=(f,X,Y,S,rim)=>{const o=document.createElement('canvas');o.width=440;o.height=560;__g['g']=o.getContext('2d');__g['g'].translate(220,470);__g['g'].scale(S,S);__g['g'].fillStyle='rgba(0,0,0,.28)';__g['g'].beginPath();__g['g'].ellipse(0,0,17,5.5,0,0,7);__g['g'].fill();try{rim?__gh.fOut(f,0,.6):f()}catch(e){window.__e=''+e}__g['g']=og;x.drawImage(o,X-220,Y-470)};
T('ตอนนี้: ผีตัวเดียวกัน ต่างแค่สี',540,42,32);const H=[0,40,280,170];for(let i=0;i<4;i++){x.filter=`hue-rotate(${H[i]}deg)`;D(()=>__gh.old(),170+i*247,290,3.3,0);x.filter='none'}
T('แบบใหม่: ขนาดในแมพ ขยายดู',540,374,32);Object.keys(__gh.GHA).forEach((k,i)=>{const X=190+i%3*350,Y=690+(i/3|0)*400;D(()=>__gh.GHA[k](1400),X,Y,4.1,1);T(N[k],X,Y+44,26)});return [c.toDataURL(),window.__e]}"""
GIF="""i=>{const c=document.createElement('canvas');c.width=720;c.height=600;const x=c.getContext('2d');const q=x.createLinearGradient(0,0,0,600);q.addColorStop(0,'#3b4466');q.addColorStop(1,'#59607e');x.fillStyle=q;x.fillRect(0,0,720,600);const og=__g['g'];Object.keys(__gh.GHA).forEach((k,j)=>{const o=document.createElement('canvas');o.width=240;o.height=300;__g['g']=o.getContext('2d');__g['g'].translate(120,250);__g['g'].scale(3,3);__g['g'].fillStyle='rgba(0,0,0,.25)';__g['g'].beginPath();__g['g'].ellipse(0,0,17,5.5,0,0,7);__g['g'].fill();try{__gh.fOut(()=>__gh.GHA[k](1000+i*90),0,.6)}catch(e){}__g['g']=og;x.drawImage(o,j%3*240,(j/3|0)*300)});return c.toDataURL()}"""
O='/home/claude/mock/ghosts6_'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(900)
    await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    open(O+'cards.png','wb').write(base64.b64decode((await A.evaluate(CARD)).split(',')[1]));u,e=await A.evaluate(MAP);print(e);open(O+'map.png','wb').write(base64.b64decode(u.split(',')[1]))
    if len(sys.argv)>1:
      for i in range(36):open(f'/tmp/gh{i:02d}.png','wb').write(base64.b64decode((await A.evaluate(GIF,i)).split(',')[1]))
    print(errs[:3]);await b.close()
asyncio.run(m())
if len(sys.argv)>1:
  from PIL import Image
  F=[Image.open(f'/tmp/gh{i:02d}.png').convert('RGB') for i in range(36)];P=F[10].quantize(250);Q=[f.quantize(palette=P,dither=0) for f in F];Q[0].save(O+'move.gif',save_all=True,append_images=Q[1:],duration=90,loop=0)
