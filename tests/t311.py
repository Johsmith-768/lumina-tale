# v0.9.950 six ghosts with their own look + rare SP-draining monster: art keys, who keeps the old ghost, sprites (cost, thin edge, loop), hats, cards, spawn rules, drain, pets, English names.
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
    A=await page(ctx,errs,'A',sv('มะลิ','kn',60,'gh',[],100));EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,0)")
    r=await EA("MT.filter(T=>T.d==='ghost').map(T=>[T.n,T.dv||'',T.hue|0])");D={a[0]:a[1:] for a in r};print(r)
    chk([D[k][0] for k in('วิญญาณหลงทาง','ดวงวิญญาณสวดมนต์','แม่ชีวิญญาณ','ภูตแสงดาว','บิชอปไร้วิญญาณ','วิญญาณกระหายมนตร์')]==['ghlost','ghpray','ghnun','ghstar','ghbishop','ghthirst'],'six keys');chk(all(a[2]==0 for a in r),'no tint left');chk(D['วิญญาณไล่ล่า'][0]=='rschase','boss minion has its own look (0.9.961)');chk(D['แม่ชีวิญญาณสายรุ้ง'][0]=='ghnun','rainbow copy follows')
    chk(await EA("GTHI===MT.length-1&&MT[AHT].n!==MT[GTHI].n"),'new monster is the last entry')
    # sprites
    r=await EA("(()=>{const o=[],x0=XMA;for(const xm of[0,1]){XMA=xm;for(const k in GHA){const ti=MT.findIndex(T=>T.dv===k&&!T.un&&!T.umn);MSPR.clear();const ts=[],hs=[];for(let q=0;q<MFR;q++){SPB=1;const t=performance.now();const S=mobSprite(MT[ti],ti,q,0);ts.push(performance.now()-t);const d=S.c.getContext('2d').getImageData(0,0,S.c.width,S.c.height).data;let a=0;for(let i=0;i<d.length;i+=16)a=(a*31+d[i]+d[i+3])|0;hs.push(a)}const S=MSPR.get(ti*16);o.push([k,xm,Math.round(ts.sort((a,b)=>a-b)[5]),Math.round(S.w),Math.round(S.h),new Set(hs).size])}}XMA=x0;MSPR.clear();return o})()");print(r)
    chk(all(a[5]>=8 for a in r),'every frame moves');chk(max(a[2] for a in r)<60,'one frame costs little: %d ms'%max(a[2] for a in r));chk(all(45<a[4]<150 for a in r),'sizes')
    chk(await EA("(()=>{const f=(k,ph)=>{const c=document.createElement('canvas');c.width=c.height=160;const s=g;g=c.getContext('2d');g.translate(80,120);GHA[k](0,ph,Math.sin(ph));g=s;const d=c.getContext('2d').getImageData(0,0,160,160).data;return d};return Object.keys(GHA).every(k=>{const a=f(k,0),b=f(k,6.28318);let n=0;for(let i=0;i<a.length;i++)if(Math.abs(a[i]-b[i])>40)n++;return n<60})})()"),'the motion loops without a jump')
    # cards
    chk(await EA("(iconCardMob(),['c_ghost','c_pray','c_nun','c_thirst','c_sspirit','c_bishop'].map(c=>MT[cardMob[c]].dv).join())")=='ghlost,ghpray,ghnun,ghthirst,ghstar,ghbishop','each card shows its own ghost')
    # spawn rules
    await EA("(setMap('cathedral'),me.x=1300,me.y=2300,me.tx=me.x,me.ty=me.y,me.god=0,0)");await W(1500)
    chk(await EA("filled&&rarAt-now()>200000&&rarAt-now()<430000"),'timer starts 4–7 min out');n0=await EA("mobs.size");await EA("(rarAt=now()-1,0)");await W(700)
    r=await EA("[[...mobs.values()].filter(m=>m.t===GTHI).length,rarAt,[...mobs.values()].find(m=>m.t===GTHI)?.b]");chk(r==[1,0,-2],'one appears, outside the bands %s'%r)
    await EA("(filled=true,0)");await W(1500);chk(await EA("rarAt===0&&[...mobs.values()].filter(m=>m.t===GTHI).length===1"),'never two');chk(await EA("(()=>{const m=[...mobs.values()].find(m=>m.t===GTHI);m.b=null;adoptMob(m);return m.b})()")==-2,'a new host leaves it alone')
    # drain
    await EA("(me.hp=99999,me.sp=der(me).msp,window.__m=[...mobs.values()].find(m=>m.t===GTHI),0)");r=await EA("(()=>{const D=der(me);me.hp=D.mhp;me.sp=D.msp;const a=me.sp;hurtMe(5,MT[GTHI],window.__m);const b=me.sp;me.sp=3;hurtMe(5,MT[GTHI],window.__m);const c=me.sp;hurtMe(5,MT[GTHI],window.__m);const e=me.sp;me.sp=50;hurtMe(5,MT[0],window.__m);return[a,a-b,c,e,me.sp]})()");print(r);chk(r[1]==max(8,min(120,round(r[0]*.07))) or abs(r[1]-r[0]*.07)<=1,'drains 7% of MaxSP');chk(r[2]==0 and r[3]==0,'never below 0');chk(r[4]==50,'others do not drain')
    r=await EA("(()=>{me.gm=1;me.god=1;me.sp=50;hurtMe(5,MT[GTHI],window.__m);const r=me.sp;me.gm=0;me.god=0;return r})()");chk(r==50,'a blocked hit drains nothing')
    chk(await EA("MT[petMT('ghost')].dv==='ghlost'&&!PETS[MT[GTHI].pk]"),'ghost pet = lost soul, the rare one cannot be a pet')
    chk(await EA("!smnPool(false,200).includes(GTHI)&&!hbSpawn().some(o=>o.i===GTHI)"),'not from dead branches, not in hunts')
    # kill → timer restarts, card can drop
    await EA("(hostHit(window.__m.id,99999,my6(),1),0)");await W(400);chk(await EA("rarAt>now()+200000"),'next one 4–7 min after the kill')
    await EA("(setMap('field'),0)");await W(800);chk(await EA("rarAt===0"),'other maps have none')
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      # picture from the real map
      await EA("(setMap('cathedral'),me.x=1300,me.y=2050,me.tx=me.x,me.ty=me.y,me.gm=1,me.god=1,GFX=2,0)");await W(1200)
      await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];window.__k=setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);me.x=1300;me.y=2050;me.tx=me.x;me.ty=me.y;for(const m of mobs.values()){m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.f=1;m.sn=null}return 0})()"),15);E("(['ghlost','ghpray','ghnun','ghthirst','ghstar','ghbishop'].forEach((k,i)=>{const ti=MT.findIndex(T=>T.dv===k&&!T.un&&!T.umn),m=spawnMob(ti,1300+(i%3-1)*105,1945+(i/3|0)*205,-2);m.zz=1;m.zx=m.x;m.zy=m.y}),0)")}""");await W(2500);await A.screenshot(path='/home/claude/mock/gh_map1.png')
      await EA("(XMA=0,MSPR.clear(),0)");await W(2500);await A.screenshot(path='/home/claude/mock/gh_map0.png')
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
