import asyncio,base64,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();er=[];c=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await c.add_init_script("localStorage.setItem('lumina-gfx','2')");await c.add_init_script(path='/tmp/fake3.js');A=await page(c,er,'A',sv('มะลิ','kn',60,'gh',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);await A.wait_for_timeout(1200);await A.evaluate("document.fonts.load('600 20px Mitr','กA★')")
    print(await EA("(()=>{const s=new Set(),n=new Set();MT.forEach(T=>{if(T.un||T.umn||T.d==='pvp')return;(GHK.has(T.dv)?s:n).add(T.n)});return[s.size,n.size,[...n]]})()"))
    u=await EA("""(()=>{XMA=0;const N=[],seen=new Set();MT.forEach((T,i)=>{const k=T.dv||T.d;if(T.un||T.umn||T.minion||T.wb||T.xm||T.d==='pvp'||GHK.has(T.dv)||seen.has(k)||T.h>130)return;seen.add(k);N.push(i)});const L=N.slice(0,12),c=document.createElement('canvas');c.width=1080;c.height=1880;const x=c.getContext('2d');x.fillStyle='#5f8f5a';x.fillRect(0,0,1080,1880);x.textAlign='center';x.font='600 30px Mitr';
      const dr=(i,X,Y,ms)=>{SPB=1;const S=mobSprite(MT[i],i,0,0),k=Math.min(2.6,190/S.h,150/S.w);x.fillStyle='rgba(0,0,0,.22)';x.beginPath();x.ellipse(X,Y,MT[i].r*1.05*k,MT[i].r*.35*k,0,0,7);x.fill();x.drawImage(S.c,X+S.x*k,Y+S.y*k,S.w*k,S.h*k)};const t0=[];
      for(const st of[0,1]){MSPR.clear();L.forEach((i,j)=>{const T=MT[i],k=T.dv||T.d,X=j%3*360+(st?265:95),Y=(j/3|0)*450+330,had=T.dv;if(st){GHK.add(k);T.dv=k}const t=performance.now();dr(i,X,Y);if(st)t0.push(performance.now()-t);if(st){GHK.delete(k);if(had===undefined)delete T.dv;else T.dv=had}if(!st){x.fillStyle='rgba(30,50,40,.35)';x.beginPath();x.roundRect(j%3*360+10,Y-250,340,330,20);x.globalCompositeOperation='destination-over';x.globalCompositeOperation='source-over';x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=2;x.stroke();x.fillStyle='#fff';x.font='600 25px Mitr';x.fillText(T.n,j%3*360+180,Y+62)}x.fillStyle=st?'#fff2a8':'#dfeee0';x.font='600 22px Mitr';x.fillText(st?'แบบการ์ด':'ตอนนี้',X,Y-222)})}
      x.fillStyle='#fff';x.font='600 34px Mitr';x.fillText('มอนในแมพ: ตอนนี้ กับ ลายเส้นแบบการ์ด',540,48);MSPR.clear();return[c.toDataURL(),Math.max(...t0)]})()""")
    print('ms',u[1],er[:2]);open('/home/claude/mock/cardlook.png','wb').write(base64.b64decode(u[0].split(',')[1]));await b.close()
asyncio.run(m())
