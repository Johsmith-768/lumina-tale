import asyncio,sys,base64
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();")
open('/tmp/srv/g2.html','w').write(s[:k]+"window.__oi={};for(const i in IT)if(['armor','garment','shoes'].includes(IT[i].sl))window.__oi[i]=drawIcon(IT[i],i,6);\n"+open('/home/claude/mock/smith/gear2_draft.js').read()+"\n"+s[k:])
h.U='http://localhost:8765/g2.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':648},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1500)
    for sl,cols,T in(('armor',3,'เกราะ 12 ชิ้น'),('garment',3,'ผ้าคลุม 11 ชิ้น'),('shoes',3,'รองเท้า 9 ชิ้น')):
      u=await A.evaluate("""([sl,C,T])=>{const f=()=>0;const ids=__g['((Object.keys(IT)))'].filter(i=>__g.IT[i].sl===sl&&!['starmor','stcape','stboots','darmor','fcape','dboots'].includes(i));const W=440,H=420,c=document.createElement('canvas');c.width=C*W+20;c.height=100+Math.ceil(ids.length/C)*H;const x=c.getContext('2d');x.fillStyle='#20264a';x.fillRect(0,0,c.width,c.height);x.textAlign='center';x.fillStyle='#ffe9b0';x.font='600 46px Mitr';x.fillText(T,c.width/2,66);
       ids.forEach((i,n)=>{const X=10+(n%C)*W,Y=90+(n/C|0)*H;x.fillStyle='#f3f0e6';x.beginPath();x.roundRect(X+8,Y+8,W-16,H-16,28);x.fill();x.drawImage(__g['((drawIcon))'](__g.IT[i],i,7),X+70,Y+16,320,320);x.globalAlpha=1;x.fillStyle='#d9d4c4';x.beginPath();x.roundRect(X+20,Y+20,92,92,16);x.fill();x.drawImage(window.__oi[i],X+24,Y+24,84,84);x.fillStyle='#2a2440';x.font='600 30px Mitr';x.fillText(__g.IT[i].n,X+W/2,Y+H-32)});return c.toDataURL()}""",[sl,cols,T]);open('/tmp/o/g2_%s.png'%sl,'wb').write(base64.b64decode(u.split(',')[1]))
    bad=await A.evaluate("()=>{const o=[];const c=document.createElement('canvas').getContext('2d');return __g['((()=>{const b=[],og=g;for(const i in GA){try{g=document.createElement(\"canvas\").getContext(\"2d\");GA[i](0)}catch(e){b.push(i+\" \"+e.message)}}g=og;return b.concat(Object.keys(GA).length)})())']}");print(bad,e[:3]);await b.close()
asyncio.run(m())
