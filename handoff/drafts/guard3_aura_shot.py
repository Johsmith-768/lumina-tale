import asyncio,sys,base64,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
P='/home/claude/src/proj/handoff/drafts/'
W='''
{const o0=ahOver,C={};window.__gs=null;/* the picture of the scene: replaces the guardian of the game */
ahOver=function(t){const G=AH.g;if(!G||!window.__gs)return o0(t);AH.g=null;const fe=AH.fe;AH.fe=null;o0(t);AH.g=G;AH.fe=fe;const S=window.__gs,k=S.k,z=.7,q=4;if(!C[k]){const c=C[k]=document.createElement('canvas');c.width=230*q;c.height=190*q;const o=g;g=c.getContext('2d');g.setTransform(q,0,0,q,115*q,165*q);fOut(()=>GD3.draw(k,300),0,.9);g=o}
 g.save();g.translate(G.x,G.y);g.scale(z,z);GD3.auraBack(k,t,S.hit,S);g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(0,2,44,9,0,0,7);g.fill();g.drawImage(C[k],-115,-165,230,190);GD3.auraFront(k,t,S.hit,S);g.restore();
 if(S.hit){const m=AH.m,s=S.side;g.save();g.globalAlpha=.95;const x1=G.x+s*(k==='c'?46:54)*z,y1=G.y-52*z;GD3.bolt(m.x-s*18,m.y-96,x1,y1,777,2.4);GD3.bolt(m.x-s*24,m.y-40,x1,y1+16,4242,1.6);for(let i=0;i<14;i++){const a=i*.45,r=8+(i*37%26);g.fillStyle=i%2?'#ffffff':'#ffe9a0';g.fillRect(x1+s*Math.abs(Math.cos(a))*r,y1+Math.sin(a)*r*1.4,2.4,2.4)}g.restore()}}}
'''
s=open('/tmp/srv/dbg.html').read();k=s.rindex("sxFit();renderSlots();");open('/tmp/srv/g3a.html','w').write(s[:k]+open(P+'guard3_draft.js').read()+W+"\n"+s[k:]);h.U='http://localhost:8765/g3a.html'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':500,'height':640},device_scale_factor=3,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],90000));await A.wait_for_timeout(1500);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q);U={}
    await E("(me.tut=9,0)")
    for k,mp,side in(('a','field',-1),('b','forest',1),('c','desert',-1)):
      await E(f"(async()=>{{const a=MAPS['{mp}'].arrive;if(MAP.id!=='{mp}')await warp('{mp}',a.x+500,a.y+260);else{{me.x=TOWN.x+700;me.y=TOWN.y+640}};me.tx=me.x;me.ty=me.y;AH.s=0;}})()");await A.wait_for_timeout(1800)
      await A.evaluate("__ahGo()");await E("(AH.t=now(),0)");await A.wait_for_timeout(300)
      await E(f"(()=>{{for(const[i,q]of mobs)if(q&&!q.ah)mobs.delete(i);const s={side},t=now();AH.ef=0;const X=me.x,Y=me.y;AH.g={{x:X+s*78,y:Y-4,t0:t-5000,until:t+9e5,k:0,say:'',out:0}};Object.assign(AH.m,{{x:X+s*196,y:Y+2,rx:X+s*196,ry:Y+2,pz:0,fz:t+9e5,f:-s}});me.ahInv=t+9e5;me.f=s;AH.fr.length=0;ahEdge(0);AH.end=t+9e5}})()")
      await A.evaluate("()=>{document.querySelectorAll('body>*:not(canvas):not(#cv)').forEach(x=>{if(!x.querySelector('#cv'))x.style.visibility='hidden'});document.querySelectorAll('#hud,#ahHud,#ahEdge').forEach(x=>x.style.visibility='hidden')}")
      for n,hit in(('0',0),('1',1)):
        await A.evaluate("o=>{window.__gs=o}",{'k':k,'hit':hit,'side':side,'safe':0.35 if k=='c' else 0});await A.wait_for_timeout(420)
        r=await E("(()=>{const r=cv.getBoundingClientRect(),q=r.width/cv.width,m=g.getTransform();return[me.x-cam.x,me.y-cam.y,Z]})()")
        f=f'/tmp/o/g3a_{k}{n}.png';await A.screenshot(path=f);U[k+n]=r
    from PIL import Image
    css=await A.evaluate("()=>[...document.querySelectorAll('style')].map(s=>s.textContent).filter(t=>t.includes('@font-face')).join('')");css=re.sub(r'url\(["\']?fonts/','url(http://localhost:8765/fonts/',css);I={}
    for k in('a','b','c'):
      for n in'01':
        m=Image.open(f'/tmp/o/g3a_{k}{n}.png').convert('RGB');w,h_=m.size;cx=w//2+(150 if k=='b' else -150);cy=h_//2-10;m.crop((cx-420,cy-290,cx+420,cy+270)).save(f'/tmp/o/_c{k}{n}.png');I[k+n]='data:image/png;base64,'+base64.b64encode(open(f'/tmp/o/_c{k}{n}.png','rb').read()).decode()
    row=lambda k,n,d,c:f"<div style='text-align:left;margin:26px 4px 10px'><span style='font:600 42px Mitr;color:{c}'>{n}</span><span style='font:400 27px Mitr;color:#ddd4f2;margin-left:16px'>{d}</span></div><div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'><img src='{I[k+'0']}' style='width:100%;border-radius:22px'><img src='{I[k+'1']}' style='width:100%;border-radius:22px'></div>"
    H=f"""<div id=o style='width:1200px;box-sizing:border-box;background:#1a1536;padding:30px 26px 34px;color:#fff;text-align:center'><div style='font:600 52px Mitr;color:#ffe49a'>ออร่าผู้พิทักษ์ทองคำ</div><div style='display:grid;grid-template-columns:1fr 1fr;font:500 30px Mitr;color:#d5ccee;margin-top:8px'><div>ตอนยืนกัน</div><div>ตอนสายฟ้าโดนโล่</div></div>{row('a','ป้อมสุริยัน','วงรัศมีดวงอาทิตย์หลังหมวก','#ffd266')}{row('b','อัศวินปีกทอง','เส้นลมกับขนนกแสง','#bfe4ff')}{row('c','ผู้พิทักษ์ดาวรุ่ง','ดาวบนพื้นชี้ทางไปที่ปลอดภัย','#ffdcb8')}</div>"""
    q=await ctx.new_page();await q.set_viewport_size({'width':1200,'height':900});await q.goto('http://localhost:8765/fonts/');await q.set_content('<style>'+css+'body{margin:0}</style>'+H);await q.wait_for_timeout(1500);await (await q.query_selector('#o')).screenshot(path='/tmp/o/guardians_aura.png',scale='css')
    print(e[:3]);await b.close()
asyncio.run(m())
