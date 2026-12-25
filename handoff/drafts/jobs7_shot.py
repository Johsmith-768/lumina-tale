import asyncio,base64,sys,os,re
sys.path.insert(0,'/tmp')
import h
from h import page,sv
from playwright.async_api import async_playwright
h.U='http://localhost:8765/k7.html';D=os.path.dirname(os.path.abspath(__file__));P='/home/claude/src/proj/src/js/'
K=open(P+'25q_jobs5_look.js').read();HELP=K[K.index("{const hi=(w"):K.index("const D5={")]
L=open(P+'25r_jobs6_look.js').read();HELP+='\n'.join(l for l in L.split('\n') if l.startswith('const tilt='))
s=open('/tmp/srv/dbg.html').read()
a="if(!o.dead&&!SK)cExtra(c,o,t);";assert s.count(a)==1;s=s.replace(a,"if(!o.dead&&(!SK||SK.ext))cExtra(c,o,t);")
j=s.index("/* ---------- window ---------- */");open('/tmp/srv/k7.html','w').write(s[:j]+open(D+'/jobs7_draft.js').read().replace('/*HELP*/',HELP)+"\n"+s[j:])
T="""const bg=(x,X,Y,w,h,a,b)=>{const q=x.createLinearGradient(0,Y,0,Y+h);q.addColorStop(0,a);q.addColorStop(1,b);x.fillStyle=q;x.beginPath();x.roundRect(X,Y,w,h,34);x.fill()},tx=(x,s,X,Y,z,c,w)=>{x.font=`${w||600} ${z}px Mitr`;x.textAlign='center';x.fillStyle=c;x.fillText(s,X,Y)},sh=(x,X,Y,r)=>{x.fillStyle='rgba(30,30,70,.18)';x.beginPath();x.ellipse(X,Y,r,r*.2,0,0,7);x.fill()};"""
N="{nv:['มือใหม่','#b8d4e8','#f6ecd4',0,0],sw:['นักดาบ','#a8bce0','#f8e4d4',2,0],mg:['นักเวท','#b4a8e4','#f4e8f4',7,0],ar:['นักธนู','#a0d0ac','#f6f0d4',1,0],ac:['พระ','#f4c8c4','#fff4e4',3,1],th:['โจร','#a49cbc','#ecdce4',0,2],mc:['พ่อค้า','#e8c48c','#fdf2d8',2,3]}"
BIG="([title,ks])=>{"+T+"const N="+N+""";const c=document.createElement('canvas');c.width=1500;c.height=110+Math.ceil(ks.length/2)*800;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,9999);tx(x,title,750,76,48,'#ffe9b0');ks.forEach((k,i)=>{const[n,a,b,h,hs]=N[k],X=30+(i%2)*730,Y=104+(i>>1)*800;const w=i%2===0&&i===ks.length-1,cx=w?730:365;bg(x,X,Y,w?1440:710,780,a,b);__k5(c,k,k,X+cx-10+(w?80:0),Y+656,8.4,1400,{hair:HAIRX[h],hs});tx(x,n,X+cx-10,Y+752,44,'#1d1f3c')});return c.toDataURL()}"""
CMP="()=>{"+T+"const N="+N+""";const c=document.createElement('canvas');c.width=1500;c.height=80+7*340;const x=c.getContext('2d');x.fillStyle='#171a34';x.fillRect(0,0,1500,9999);['ตอนนี้','ใหม่','เดิน','ใส่หมวก','ใส่ปีก'].forEach((n,i)=>tx(x,n,[190,480,740,990,1290][i],56,36,'#ffe9b0'));Object.keys(N).forEach((k,j)=>{const[n,a,b,h]=N[k],Y=80+j*340;bg(x,16,Y,1468,328,a,b);x.save();x.translate(46,Y+164);x.rotate(-Math.PI/2);tx(x,n,0,8,32,'#1d1f3c');x.restore();const O={hair:HAIRX[h],hs:1};[[190,'',{}],[480,k,{}],[740,k,{mv:true,wk:1.2}],[990,k,{hv:'cap'}]].forEach(([X,s,o])=>{__k5(c,s,k,X,Y+288,3.7,1400,Object.assign({},O,o))});__own7(1);x.save();x.beginPath();x.rect(1110,Y,374,328);x.clip();__k5pl(c,k,1290,Y+288,3,1400,{ey:'ws'});x.restore();__own7(0)});return c.toDataURL()}"""
R=[('a','ชุดขั้นแรก (1/2)',['nv','sw','mg','ar']),('b','ชุดขั้นแรก (2/2)',['ac','th','mc'])]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('มะลิ','kn',90,'main',[],100));await A.wait_for_timeout(1000);await A.evaluate("Promise.all(['600 20px Mitr','400 20px Mitr'].map(f=>document.fonts.load(f,'ก')))")
    sav=lambda n,u:open('/tmp/o/j7_%s.png'%n,'wb').write(base64.b64decode(u.split(',')[1]))
    for n,t,r in R:sav(n,await A.evaluate(BIG,[t,r]))
    sav('cmp',await A.evaluate(CMP));print(e[:2]);await b.close()
asyncio.run(m())
