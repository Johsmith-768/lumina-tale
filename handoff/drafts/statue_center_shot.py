# statue 3b in the middle of town, tree on its left: -> /home/claude/mock/statue_center.png, statue_center_phone.png
import asyncio,sys
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/src/proj/';M='/home/claude/mock/'
s=open('/tmp/srv/dbg.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
TX,TY=1456,1590
R('XTK=.85','XTK=0.697')
R("k:'santa',x:1700,y:1524","k:'santa',x:1722,y:1530")
R("{k:'lamp',x:1740,y:1556,lt:1}","{k:'lamp',x:1766,y:1562,lt:1}")
R("Ls.push([XMA?TOWN.y-96:TOWN.y+2,()=>{if(XMA){xmTree(TOWN.x,TOWN.y,t,duskK());return}","{Ls.push([TOWN.y+10,()=>window.__stc&&__stc(t)]);{const TOWN={x:%d,y:%d};Ls.push([TOWN.y+(XMA?-20:2),()=>{if(XMA){xmTree(TOWN.x,TOWN.y,t,duskK());return}"%(TX,TY))
i=s.index("Ls.push([TOWN.y+(XMA?-20:2)");j=s.index("}])}\nfunction tpOver",i);s=s[:j]+"}])}}}"+s[j+4:]
R("const k=XTK,X=TOWN.x,Y=TOWN.y;","const k=XTK,X=%d,Y=%d;"%(TX,TY))
R("{k:'lamp',x:1464,y:1560,lt:1}","{k:'lamp',x:1376,y:1588,lt:1}");R("{k:'seat',a:-0.3,x:1554,y:1586},{k:'seat',a:0.3,x:1646,y:1586},{k:'seat',a:0,x:1600,y:1644}","{k:'seat',a:0,x:%d,y:%d}"%(TX,TY+36))
R("SQS={x:1265,y:1265}","SQS={x:1265,y:1265}")
k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
W="""{let c=null;window.__stc=t=>{const S=3,K=1.02;if(!c){c=document.createElement('canvas');c.width=760;c.height=960;STM.draw(c.getContext('2d'),3,380,850,S*K,700,true)}g.drawImage(c,TOWN.x-380/S,TOWN.y+4-850/S,760/S,960/S)};const L=tpLights;tpLights=()=>{const a=L();a.push([TOWN.x,TOWN.y-120,170]);return a}}
"""
s=s[:k]+'{'+open(P+'mockups/statue3.js').read()+W+'}\n'+s[k:]
open('/tmp/srv/statuec.html','w').write(s)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    async def mk(u,vw,vh,dp):
      h.U='http://localhost:8765/'+u;ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=dp,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('มะลิ','rk',120,'bp',[],100));await A.set_viewport_size({'width':vw,'height':vh});await A.evaluate("()=>{__g.me.tut=0;__g.me.god=1;__g.me.x=__g.me.tx=1600;__g.me.y=__g.me.ty=1716}");await A.wait_for_timeout(8500);return A
    B="()=>{for(const[k,m]of __g.mobs)if(__g.MT[m.t].boss)__g.mobs.delete(k)}"
    A=await mk('statuec.html',1400,1300,1);await A.evaluate("()=>{for(const x of document.body.children)if(x.id!=='cv')x.style.visibility='hidden'}");await A.evaluate(B);await A.wait_for_timeout(200);await A.screenshot(path='/tmp/o/sc.png')
    for n,u in enumerate(('dbg.html','statuec.html')):
      A=await mk(u,360,648,3)
      for d in(0,1):
        await A.evaluate("d=>{window.__duskT=d}",d);await A.wait_for_timeout(900);await A.evaluate(B);await A.wait_for_timeout(120);await A.screenshot(path='/tmp/o/sc%d_%d.png'%(n,d))
    print(e[:2]);await b.close()
asyncio.run(m())
Image.open('/tmp/o/sc.png').convert('RGB').save(M+'statue_center.png')
o=Image.new('RGB',(4*550+10,1050),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(f,t) in enumerate((('sc0_0','ตอนนี้'),('sc1_0','รูปปั้นกลางเมือง'),('sc0_1','ตอนนี้ (คืน)'),('sc1_1','รูปปั้นกลางเมือง (คืน)'))):o.paste(Image.open('/tmp/o/%s.png'%f).convert('RGB').resize((540,972)),(10+i*550,68));d.text((18+i*550,12),t,font=F(36),fill='#8a1f3d')
o.save(M+'statue_center_phone.png')
