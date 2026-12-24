import asyncio,base64,sys,os
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
h.U='http://localhost:8765/k5.html';D=os.path.dirname(os.path.abspath(__file__))
K=open('/home/claude/src/proj/src/js/25q_jobs5_look.js').read();HELP=K[K.index("{const hi=(w"):K.index("const D5={")]
import re;HELP=re.sub(r"^const SL=.*$","",HELP,flags=re.M)
s=open('/tmp/srv/dbg.html').read();a="mask=c==='th'||c==='as'||c==='gx'";assert s.count(a)==2;s=s.replace(a,"mask=(c==='th'||c==='as'||c==='gx')&&!skOf(o,c)");b="&&c!=='as'&&c!=='gx'){cFace(c,o,t)}";assert s.count(b)==1;s=s.replace(b,"&&(SK||c!=='as'&&c!=='gx')){cFace(c,o,t)}");j=s.index("/* ---------- window ---------- */");open('/tmp/srv/k5.html','w').write(s[:j]+open(D+'/jobs6_draft.js').read().replace('/*HELP*/',HELP)+"\n"+s[j:])
T="""const bg=(x,X,Y,w,h,a,b)=>{const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.beginPath();x.roundRect(X,Y,w,h,34);x.fill()},tx=(x,s,X,Y,z,c,w)=>{x.font=`${w||600} ${z}px Mitr`;x.textAlign='center';x.fillStyle=c;x.fillText(s,X,Y)};"""
BIG="([title,rows])=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=116+rows.length*880;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,9999);tx(x,title,750,78,50,'#ffe9b0');
rows.forEach(([k,n,a,b,h,hs],i)=>{const Y=110+i*880;bg(x,30,Y,1440,856,a,b);tx(x,n,750,Y+64,46,'#1d1f3c');for(const[cl,X,l]of k){x.fillStyle='rgba(30,30,70,.2)';x.beginPath();x.ellipse(X,Y+730,170,34,0,0,7);x.fill();__k5(c,cl[1],cl[0],X,Y+728,8.5,1400,{hair:HAIRX[h],hs});tx(x,l,X,Y+826,38,'#1d1f3c')}});return c.toDataURL()}"""
CMP="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=2480;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,2480);['ตอนนี้','ก','ข'].forEach((n,i)=>tx(x,n,[270,740,1200][i],70,48,'#ffe9b0'));
[['as','gx','#a89ac8','#ece2f4','นักฆ่า → เพชฌฆาตเงา',7],['ro','sc','#c89ab4','#f8e8d0','นักเลงเงา → จอมโจรมายา',1],['bs','mt','#a8b8c0','#f4dcc0','ช่างตีเหล็ก → วิศวกรกลเกราะ',2]].forEach(([p,q,a,b,n,h],j)=>{const Y=96+j*792;bg(x,24,Y,1452,776,a,b);tx(x,n,750,Y+752,36,'#1d1f3c');[0,1,2].forEach(i=>{const X=[270,730,1180][i],L=['','A','B'][i];[[p,-118,3.9,350],[q,96,4.2,650]].forEach(([cl,dx,S,dy])=>{x.fillStyle='rgba(30,30,70,.16)';x.beginPath();x.ellipse(X+dx*.75,Y+dy,72,14,0,0,7);x.fill();__k5(c,L?cl+L:'',cl,X+dx*.75,Y+dy,S,1400,{hair:HAIRX[h],hs:1})})})});return c.toDataURL()}"""
HW="()=>{"+T+"""const c=document.createElement('canvas');c.width=1500;c.height=2420;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,2420);['หมวกแก๊ป','หมวก Lv 100','เดิน','ใส่ปีกจริง'].forEach((n,i)=>tx(x,n,[180,480,790,1210][i],60,36,'#ffe9b0'));let j=0;
for(const L of['A','B'])for(const cl of['gx','sc','mt']){__own6(L);const Y=80+j*388;j++;bg(x,20,Y,1460,376,{gx:'#a89ac8',sc:'#c89ab4',mt:'#a8b8c0'}[cl],{gx:'#ece2f4',sc:'#f8e8d0',mt:'#f4dcc0'}[cl]);[{hv:'cap'},{hv:'hz_sol'},{mv:true,wk:1.2}].forEach((o,i)=>__k5(c,'',cl,[180,480,790][i],Y+330,3.7,1400,Object.assign({hair:HAIRX[2],hs:1},o)));x.save();x.beginPath();x.rect(960,Y,520,376);x.clip();__k5pl(c,cl,1210,Y+320,3,1400,{ey:'ws'});x.restore()}__own6('');return c.toDataURL()}"""
def row(a,b,k,n,c1,c2,hr,hs):
    N={'as':'นักฆ่า','gx':'เพชฌฆาตเงา','ro':'นักเลงเงา','sc':'จอมโจรมายา','bs':'ช่างตีเหล็ก','mt':'วิศวกรกลเกราะ'}
    return[[[[a,a+k],400,N[a]],[[b,b+k],1070,N[b]]],n,c1,c2,hr,hs]
R=[('assassin','ชุดนักฆ่าใหม่',[row('as','gx','A','ก  แมงป่องราตรี','#a89ac8','#ece2f4',7,0),row('as','gx','B','ข  ใยจันทร์','#8c94b4','#f0dce4',1,2)]),
('rogue','ชุดนักเลงเงาใหม่',[row('ro','sc','A','ก  ไพ่มายา','#c89ab4','#f8e8d0',2,0),row('ro','sc','B','ข  สลัดลมฟ้า','#7ab4e0','#f4f0e0',0,1)]),
('smith','ชุดช่างใหม่',[row('bs','mt','A','ก  เตาหลอมทองแดง','#a8a0b0','#f4dcc0',1,3),row('bs','mt','B','ข  ร้านขนมหวาน','#a8dcd0','#ffe8ee',0,4)])]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("Promise.all(['600 20px Mitr','400 20px Mitr'].map(f=>document.fonts.load(f,'ก')))")
    sav=lambda n,u:open('/tmp/o/j6_%s.png'%n,'wb').write(base64.b64decode(u.split(',')[1]))
    for n,t,r in R:sav(n,await A.evaluate(BIG,[t,[list(q) for q in r]]))
    sav('cmp',await A.evaluate(CMP));sav('hw',await A.evaluate(HW));print(e[:2]);await b.close()
asyncio.run(m())
