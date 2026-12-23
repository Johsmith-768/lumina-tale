# v09961 monsters redrawn (RS1).
import asyncio,sys,base64
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH',device_scale_factor=2);await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'kn',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500);await EA("(gUser=true,me.tut=9,window.__duskT=0,0)")
    r=await EA("MT.filter(T=>T.dv&&RS1[T.dv]).map(T=>[T.n,T.dv,T.mini|0])");print(r);D={a[0]:a[1] for a in r}
    W0=[['มนุษย์หิมะยักษ์', 'rsnowm'], ['อัศวินผู้คุมหอคอย', 'rskeep'], ['ผีดวงเทียน', 'rscndl'], ['วิญญาณไล่ล่า', 'rschase'], ['กองกระดูกราชา', 'rsbones'], ['ไข่มังกรอัคนี', 'rsegg'], ['เห็ดกระโดด', 'rshop'], ['ผีเสื้อสปอร์', 'rssmoth'], ['ทากเรืองแสง', 'rsslug'], ['หมีเห็ด', 'rscub'], ['ผีเสื้อแสงจันทร์', 'rsmmoth'], ['ซาลาแมนเดอร์', 'rssalam'], ['มังกรเพลิงน้อย', 'rsdrake'], ['แพะหินผา', 'rsram'], ['ภูตลมพ่นใบมีด', 'rsblade'], ['ตัวนิ่มหินกลิ้ง', 'rsdillo'], ['อินทรีพายุ', 'rseagle']]
    chk(all(D.get(k)==w for k,w in W0) and not any(a[2] for a in r),'every monster has its key, no mini boss touched')
    r=await EA("(()=>{const M={};MT.forEach(T=>{if(T.un||T.umn||T.bmin&&!T.core||T.d==='pvp')return;const a=T.dv||T.d;(M[a]=M[a]||[]).push(T.n)});return Object.entries(M).filter(e=>e[1].length>1)})()");chk(r==[],'no two monsters share art %s'%r)
    r=await EA("Object.keys(PETS).map(k=>[k,(MT[petMT(k)]||{}).dv||'']).filter(a=>RS1[a[1]])");print('pets',r)
    chk(await EA("MT.filter(T=>RS1[T.dv]&&T.hue&&!T.un&&!T.umn).length===0"),'no colour filter left')
    chk(await EA("MT.every((T,i)=>!T.dv||!!NMOB[T.dv]||T.dv==='ancient')"),'every key has art')
    r=await EA("(()=>{const o=[],x0=XMA;for(const xm of[0,1]){XMA=xm;MT.forEach((T,ti)=>{if(!RS1[T.dv])return;MSPR.clear();const ts=[],hs=[];for(let q=0;q<MFR;q++){SPB=1;const t=performance.now();const S=mobSprite(T,ti,q,0);ts.push(performance.now()-t);const d=S.c.getContext('2d').getImageData(0,0,S.c.width,S.c.height).data;let a=0;for(let i=0;i<d.length;i+=16)a=(a*31+d[i]+d[i+3])|0;hs.push(a)}const S=MSPR.get(ti*16),sc=T.sc||1,Wd=Math.ceil((T.r*1.7+24+(T.bx||0))*sc),Hd=Math.ceil(((T.h||40)*1.3+28)*(T.mini?1:sc)+(T.boss&&!T.minion?30:0));o.push([T.n,xm,Math.round(ts.sort((a,b)=>a-b)[5]),Math.round(S.w),Math.round(S.h),new Set(hs).size,S.x>-Wd+.5&&S.x+S.w<Wd-.5&&S.y>-Hd+.5])})}XMA=x0;MSPR.clear();return o})()");print(r)
    chk(all(a[5]>=8 for a in r),'every frame moves');chk(max(a[2] for a in r)<60,'one frame costs little: %d ms'%max(a[2] for a in r));chk(all(a[6] for a in r),'nothing is cut off at the sprite edge')
    chk(await EA("(()=>{const f=(k,ph)=>{const c=document.createElement('canvas');c.width=c.height=420;const s=g;g=c.getContext('2d');g.translate(210,320);RS1[k](0,ph);g=s;return c.getContext('2d').getImageData(0,0,420,420).data};return Object.keys(RS1).filter(k=>k!=='rskeep').every(k=>{const a=f(k,0),b=f(k,6.28318);let n=0;for(let i=0;i<a.length;i++)if(Math.abs(a[i]-b[i])>40)n++;return n<60})})()"),'the motion loops without a jump')
    chk(await EA("(iconCardMob(),Object.keys(RS1).filter(k=>k!=='rskeep').every(k=>MT.filter(T=>T.dv===k&&!T.un&&!T.umn).every(T=>(T.dr||[]).every(e=>!IT[e[0]]||IT[e[0]].k!=='card'||!MT[cardMob[e[0]]]||e[0]==='c_mmoth'||MT[cardMob[e[0]]].dv===k||MT[cardMob[e[0]]].mini))))"),'cards show their own art')
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      u=await EA("(()=>{const c=document.createElement('canvas');c.width=1066;c.height=550;const x=c.getContext('2d');x.fillStyle='#3a3870';x.fillRect(0,0,1066,550);['c_sbear','c_drake','c_teagle'].forEach((k,i)=>mcCard(x,k,10+i%3*353,15+(i/3|0)*535,.68));return c.toDataURL()})()");open('/home/claude/mock/r1_game_cards.png','wb').write(base64.b64decode(u.split(',')[1]))
      await EA("(setMap('mushwood'),me.x=1300,me.y=2090,me.gm=1,me.god=1,GFX=2,0)");await W(1200)
      await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);me.x=1300;me.y=2090;me.tx=me.x;me.ty=me.y;for(const m of mobs.values()){m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.f=1;m.sn=null;m.bc={a:1e15,b:1e15,c:1e15,d:1e15}}bev.length=0;lev.length=0;zones.length=0;me.at=0;me.auto=0;return 0})()"),15);E("((window.__set||['เห็ดกระโดด','ผีเสื้อสปอร์','ผีดวงเทียน','หมีเห็ด','ทากเรืองแสง','ผีเสื้อแสงจันทร์']).forEach((k,i)=>{const ti=MT.findIndex(T=>T.n===k),m=spawnMob(ti,[1225,1300,1385,1220,1300,1390][i],[2000,1990,2000,2110,2190,2120][i],-2);m.zz=1;m.zx=m.x;m.zy=m.y}),0)")}""");await W(3000);await A.screenshot(path='/home/claude/mock/r1_map1.png')
      await EA("(mobs.clear(),window.__set=['อัศวินผู้คุมหอคอย','ซาลาแมนเดอร์','อินทรีพายุ','แพะหินผา','ตัวนิ่มหินกลิ้ง','มนุษย์หิมะยักษ์'],0)")
      await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);me.x=1300;me.y=2090;me.tx=me.x;me.ty=me.y;for(const m of mobs.values()){m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.f=1;m.sn=null;m.bc={a:1e15,b:1e15,c:1e15,d:1e15}}bev.length=0;lev.length=0;zones.length=0;me.at=0;me.auto=0;return 0})()"),15);E("((window.__set||['เห็ดกระโดด','ผีเสื้อสปอร์','ผีดวงเทียน','หมีเห็ด','ทากเรืองแสง','ผีเสื้อแสงจันทร์']).forEach((k,i)=>{const ti=MT.findIndex(T=>T.n===k),m=spawnMob(ti,[1225,1300,1385,1220,1300,1390][i],[2000,1990,2000,2110,2190,2120][i],-2);m.zz=1;m.zx=m.x;m.zy=m.y}),0)")}""");await W(3000);await A.screenshot(path='/home/claude/mock/r1_map2.png')
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
