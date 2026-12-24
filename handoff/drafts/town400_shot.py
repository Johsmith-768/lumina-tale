# town plan mock (radius 400): python3 mockups/town400_shot.py  -> /home/claude/mock/town_plan.png, town_phone.png
import asyncio,sys,json
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
P='/home/claude/src/proj/'
NP={'quest':[1706,1352],'guild':[1552,1318],'tower':[1776,1400],'shop':[1432,1424],'eqshop':[1306,1500],'craft':[1440,1704],'refine':[1318,1776],'job':[1436,1846],'heal':[1908,1521],'stor':[1823,1718],'hair':[1910,1676],'arena':[1226,1604],'santa':[1700,1524]}
T0=[{'k':'pole','x':1592,'y':1392,'fg':1},{'k':'dummy','x':1480,'y':1820},{'k':'dummy','x':1396,'y':1812},{'k':'crates','x':1944,'y':1770},
 *[{'k':'lamp','x':x,'y':y,'lt':1} for x,y in((1540,1470),(1660,1470),(1464,1560),(1740,1556),(1504,1716),(1716,1720),(1556,1975),(1644,1975),(330,1540),(330,1700),(700,1540),(1050,1540))],
 {'k':'sign','t':'ป่านิลวัน ↑','d':-1,'x':1556,'y':1128},{'k':'sign','t':'⚔ ลานประลอง ←','d':-1,'x':1130,'y':1700},{'k':'sign','t':'ทะเลทราย →','d':1,'x':1985,'y':1556},{'k':'seat','a':-.3,'x':1554,'y':1586},{'k':'seat','a':.3,'x':1646,'y':1586},{'k':'seat','a':0,'x':1600,'y':1644}]
PL=[[1534,1786],[1534,1874],[1534,1956],[1470,1914],[1666,1786],[1666,1874],[1666,1956],[1738,1922]]
s=open('/tmp/srv/dbg.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
k=s.index("const NEWS=[");k=s.rfind('\n',0,k)+1
s=s[:k]+open(P+'mockups/market_npc.js').read()+open(P+'mockups/shop_stalls.js').read()+open(P+'mockups/vault_clinic.js').read()+"""
MKN.x=1768;MKN.y=1868;const PLT=%s,PLN=[['ร้านก้องภพ','wz','#5a7fe0',3],['การ์ดถูก ๆ','pr','#e8c05a',16],['ฟ้าใสช็อป','ht','#8a4b2a',7],0,['ยาราคาส่ง','bs','#d8604a',5],0,['ของแต่งน่ารัก','ab','#e88ab0',14],0];
function drawPlot(i){const[x,y]=PLT[i];g.save();g.translate(x,y);g.fillStyle='rgba(60,40,30,.22)';el(0,4,29,11);g.beginPath();g.roundRect(-27,-12,54,22,5);g.fillStyle=['#c85a6a','#4a7ab8','#5a9a6a','#c8923a'][i%%4];g.fill();g.strokeStyle='#fff3dc';g.lineWidth=1.6;g.beginPath();g.roundRect(-23.4,-8.8,46.8,15.6,3);g.stroke();g.restore()}
function drawSeller(i,t){const e=PLN[i];if(!e)return;const[x,y]=PLT[i];g.save();g.translate(x,y-1);drawChar(e[1],{f:1,wk:0,mv:false,sit:true,dead:false,hair:e[2],hs:e[3],wt:'none',wr:0,hv:'',we:'',atkA:-1e9},t);g.restore();g.save();g.font='600 10px Mitr,sans-serif';const w=g.measureText(e[0]).width+14;g.beginPath();g.roundRect(x-w/2,y-72,w,17,8);g.fillStyle='#fff6dc';g.fill();g.strokeStyle='#d8902a';g.lineWidth=1.4;g.stroke();g.fillStyle='#6a4a05';g.textAlign='center';g.fillText(e[0],x,y-60);g.restore()}
"""%json.dumps(PL)+s[k:]
R("town:{x:1600,y:1600,r:290}","town:{x:1600,y:1600,r:400}");R("bands:[{a:400,b:760,q:16","bands:[{a:480,b:800,q:16")
R("const cx=TOWN.x,cy=TOWN.y,R=306","const cx=TOWN.x,cy=TOWN.y,R=418");R("for(let a=0;a<360;a+=4.6)","for(let a=0;a<360;a+=3.4)")
i=s.index("TP.push({k:'wagon',c:'#e9e2cc',x:1452");j=s.index("if(XMA)TP=TP.filter",i);s=s[:i]+"TP.push(..."+json.dumps(T0,ensure_ascii=False)+");"+s[j:]
R("if([45,135,225,315].some(q=>Math.abs(a-q)<5))continue;","if([45,125,315].some(q=>Math.abs(a-q)<4)||Math.abs(a-207)<4||Math.abs(a-226)<9)continue;")
R("for(const a of[45,135,225,315]){const r=a*Math.PI/180;TP.push({k:'tower'","for(const a of[45,125,207,315]){const r=a*Math.PI/180;TP.push({k:'tower'")
R("LFO=[[-120,-205],[120,-205]","LFO=[[-62,-322],[62,-322]")
R("[-255,45],[255,45]]","[-255,45],[250,6]]")
R("npcTag(n);if(n.k==='quest'","if(!SHD[n.k]||n.k==='refine'||MAP.id!=='field')npcTag(n);if(n.k==='quest'")
R("ncMark(n,t);drawNpcBub(n,t)}])}","ncMark(n,t);if(!SHD[n.k]||n.k==='refine'||MAP.id!=='field')drawNpcBub(n,t)}])}")
R("function tpLights(){const L=[[TOWN.x,TOWN.y-20,150]];","function tpLights(){const L=[[TOWN.x,TOWN.y-20,150]];for(const n of NPCS){if(!SHD[n.k])continue;if(n.k==='refine')L.push([n.x-34,n.y-42,105],[n.x+44,n.y-84,60]);else L.push([n.x-30,n.y-58,78],[n.x+30,n.y-58,78])}for(const[k,x,y]of[[window.__vc?'vaultB':'vaultA',1790,1706],[window.__vc?'clinicB':'clinicA',1872,1508]])for(const[a,b,r]of VCD[k].lamp)L.push([x+a,y+b,r]);L.push([MKN.x-30,MKN.y-66,78],[MKN.x+30,MKN.y-66,78]);")
R("x,y-r+72,'#fff8dc',14","x,y-r+30,'#fff8dc',14")
R("CAMPF=rcv(660*K,630*K)","CAMPF=rcv(900*K,860*K)");R("g.setTransform(K,0,0,K,330*K,315*K)","g.setTransform(K,0,0,K,450*K,430*K)");R("g.drawImage(CAMPF,x-330,y-315,660,630)","g.drawImage(CAMPF,x-450,y-430,900,860)")
a="for(const n of NPCS)if(vis(n.x,n.y)){if((n.k===";R(a,"if(MAP.id==='field'){for(const[k,x,y]of[[window.__vc?'vaultB':'vaultA',1790,1706],[window.__vc?'clinicB':'clinicA',1872,1508]])Ls.push([y,()=>{g.save();g.translate(x,y);g.fillStyle='rgba(30,20,40,.25)';el(0,3,64,10);vcDraw(k,t);g.restore()}]);for(const n of NPCS){if(!SHD[n.k])continue;const B=n.k==='refine'?[n.x-4,n.y-20]:[n.x,n.y+9];Ls.push([n.y-(n.k==='refine'?18:1),()=>{g.save();g.translate(B[0],B[1]);g.fillStyle='rgba(30,20,40,.25)';el(0,2,58,9);shStall(n.k,0,t);g.restore()}]);if(n.k==='refine')Ls.push([n.y-1,()=>{g.save();g.translate(n.x-36,n.y);g.scale(-1,1);shAnvil(t);g.restore()}]);else Ls.push([n.y+1,()=>{g.save();g.translate(B[0],B[1]);shStall(n.k,1,t);g.restore();npcTag({n:n.n,k:n.k,x:n.x,y:n.y+16});drawNpcBub({_b:n._b,_bt:n._bt,x:n.x,y:n.y-34},t)}])}Ls.push([MKN.y,()=>{g.save();g.translate(MKN.x,MKN.y);mkAll(0,t);g.restore();npcTag({n:MKN.n,k:'mktx',x:MKN.x,y:MKN.y+8})}]);PLT.forEach((q,i)=>{Ls.push([q[1]-14,()=>drawPlot(i)]);Ls.push([q[1],()=>drawSeller(i,t)])})}"+a)
open('/tmp/srv/town.html','w').write(s)
LB=[('🛡️ เหนือ · กิลด์และภารกิจ',1800,1200,'#3a5ac8'),('🛒 ตะวันตก · ร้านและช่าง',1140,1476,'#b8602a'),('💗 ตะวันออก · บริการ',2070,1450,'#c8406a'),('🏪 ใต้ · ลานตลาด 8 ที่',1600,2046,'#6a3fb0'),('⭐ กลาง · จุดเกิด อีเวนต์',1600,1452,'#2f8a4e'),('🎯 ลานฝึกอาชีพ',1262,1975,'#2f7f88'),('🌙 สวนรูปปั้น',1130,1270,'#5a5a9a')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def mk(u,vw,vh,dp):
      h.U='http://localhost:8765/'+u;errs=[];ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=dp,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2');localStorage.setItem('lumina-hint-menu','1')");await ctx.add_init_script(path='/tmp/fake3.js');A=await page(ctx,errs,'A',sv('มะลิ','rk',120,'main',[],3000000));await A.set_viewport_size({'width':vw,'height':vh});await A.wait_for_timeout(800)
      if u=='town.html':await A.evaluate("n=>{for(const x of __g.NPC)if(n[x.k]){x.x=n[x.k][0];x.y=n[x.k][1]}}",NP)
      await A.evaluate("()=>{__g.me.tut=0}");return A,errs
    HID="()=>{for(const e of document.body.children)if(e.id!=='cv'&&!e.classList.contains('lb'))e.style.visibility='hidden'}"
    for u,nm in(('dbg.html','old'),('town.html','new')):
      A,errs=await mk(u,1500,1500,1);await A.evaluate("()=>{__g.me.gi=0;__g.me.x=__g.me.tx=1600;__g.me.y=__g.me.ty=1708;setTimeout(()=>{__g.me.x=__g.me.tx=1600;__g.me.y=__g.me.ty=1690},2100)}");await A.wait_for_timeout(2150);await A.evaluate("()=>{for(const[k,m]of __g.mobs)if(__g.MT[m.t].boss)__g.mobs.delete(k)}");await A.wait_for_timeout(120);await A.evaluate(HID)
      q=await A.evaluate("()=>[__g.Z,__g.cam.x,__g.cam.y,__g.W,__g.H]");print(nm,q,errs[:2])
      if nm=='new':
        await A.screenshot(path='/tmp/o/town_new_raw.png')
        await A.evaluate("([L,q])=>{for(const[t,x,y,c]of L){const d=document.createElement('div');d.className='lb';d.textContent=t;d.style.cssText=`position:fixed;z-index:99;transform:translate(-50%,-50%);left:${(x-q[1])*q[0]+q[3]/2}px;top:${(y-q[2])*q[0]+q[4]/2}px;background:${c};color:#fff;font:600 21px Mitr,sans-serif;padding:5px 16px;border-radius:20px;border:2.5px solid #fff;box-shadow:0 3px 10px rgba(0,0,0,.4);white-space:nowrap`;document.body.appendChild(d)}}",[LB,q])
      await A.screenshot(path='/tmp/o/town_%s.png'%nm)
    A,errs=await mk('town.html',360,648,3)
    for i,(x,y) in enumerate(((1600,1710),(1600,1850),(1370,1590))):
      await A.evaluate("([x,y])=>{__g.me.x=__g.me.tx=x;__g.me.y=__g.me.ty=y}",[x,y]);await A.wait_for_timeout(1300);await A.evaluate("()=>{for(const[k,m]of __g.mobs)if(__g.MT[m.t].boss)__g.mobs.delete(k)}");await A.wait_for_timeout(100);await A.evaluate("()=>{document.getElementById('toast').style.visibility='hidden'}");await A.screenshot(path='/tmp/o/tp%d.png'%i)
    for i,(x,y) in enumerate(((1600,1850),(1370,1640),(1700,1690))):
      await A.evaluate("([x,y])=>{window.__duskT=1;__g.me.x=__g.me.tx=x;__g.me.y=__g.me.ty=y}",[x,y]);await A.wait_for_timeout(1500);await A.evaluate("()=>{for(const[k,m]of __g.mobs)if(__g.MT[m.t].boss)__g.mobs.delete(k)}");await A.wait_for_timeout(100);await A.screenshot(path='/tmp/o/tn%d.png'%i)
    for j,(v,d) in enumerate(((0,0),(1,0),(0,1),(1,1))):
      await A.evaluate("([v,d])=>{window.__duskT=d;window.__vc=v;__g.me.x=__g.me.tx=1760;__g.me.y=__g.me.ty=1614;for(const n of __g.NPC){if(n.k==='stor'){n.x=v?1831:1823;n.y=v?1720:1718}if(n.k==='heal'){n.x=v?1910:1908;n.y=v?1522:1521}}}",[v,d]);await A.wait_for_timeout(1600);await A.evaluate("()=>{for(const[k,m]of __g.mobs)if(__g.MT[m.t].boss)__g.mobs.delete(k)}");await A.wait_for_timeout(100);await A.screenshot(path='/tmp/o/tv%d.png'%j)
    print(errs[:2]);await b.close()
asyncio.run(m())
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',n)

a=Image.open('/tmp/o/town_old.png').convert('RGB');n=Image.open('/tmp/o/town_new_raw.png').convert('RGB');L=Image.open('/tmp/o/town_new.png').convert('RGB');M='/home/claude/mock/'
L.crop((0,0,1500,1340)).save(M+'town_plan.png')
o=Image.new('RGB',(1640,880),'#f6f2fa');d=ImageDraw.Draw(o)
for i,(im,t) in enumerate(((a,'ตอนนี้ (รัศมี 290)'),(n,'ใหม่ (รัศมี 400)'))):o.paste(im.crop((60,30,1440,1410)).resize((800,800)),(10+i*820,70));d.text((20+i*820,12),t,font=F(38),fill='#8a1f3d')
o.save(M+'town_before_after.png')
o=Image.new('RGB',(3*560+10,1050),'#f6f2fa');d=ImageDraw.Draw(o)
for i,t in enumerate(('จุดเกิด','ลานตลาด','ย่านร้านและช่าง')):o.paste(Image.open('/tmp/o/tp%d.png'%i).convert('RGB').resize((540,972)),(15+i*560,64));d.text((20+i*560,10),t,font=F(36),fill='#8a1f3d')
o.save(M+'town_phone.png')

o=Image.new('RGB',(3*560+10,1050),'#1c1a34');d=ImageDraw.Draw(o)
for i,t in enumerate(('ลานตลาด','โรงตีเหล็ก','ย่านบริการ')):o.paste(Image.open('/tmp/o/tn%d.png'%i).convert('RGB').resize((540,972)),(15+i*560,64));d.text((20+i*560,10),t+' ตอนกลางคืน',font=F(36),fill='#ffd9a0')
o.save(M+'town_night.png')

o=Image.new('RGB',(4*560+10,1050),'#f6f2fa');d=ImageDraw.Draw(o)
for i,t in enumerate(('แบบ 1 กลางวัน','แบบ 2 กลางวัน','แบบ 1 กลางคืน','แบบ 2 กลางคืน')):o.paste(Image.open('/tmp/o/tv%d.png'%i).convert('RGB').resize((540,972)),(15+i*560,64));d.text((20+i*560,10),t,font=F(36),fill='#8a1f3d')
o.save(M+'vault_clinic_town.png')
