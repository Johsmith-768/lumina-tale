# v0.9.953 bats, star spark, merman guard, guard drone, two cores with their own look; no two monsters of data/mobs.json share art (tools/dup_art.py lists those made in js): art keys, who keeps the old knight, sprites (cost, loop, not cut off), cards, picture from the map.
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
    r=await EA("MT.filter(T=>['bat','shard','merman','rdrone','gcore'].includes(T.d)).map(T=>[T.n,T.dv||'',T.hue|0])");print(r);D={a[0]:a[1] for a in r}
    chk([D[k] for k in('ค้างคาวถ้ำ','ค้างคาวราตรี','ประกายดารา','มนุษย์เงือกองครักษ์','ดรอนคุ้มกัน','แกนปฏิกรณ์','แกนหินเรือง')]==['btcave','btnight','stspark','mrguard','drguard','crreact','crstone'],'seven keys');chk(len({D[k] for k in('เกล็ดน้ำแข็ง','ประกายดารา')})==2 and len({D[k] for k in('มนุษย์เงือกทหาร','มนุษย์เงือกองครักษ์')})==2 and len({D[k] for k in('ดรอนนักล่า','ดรอนคุ้มกัน')})==2,'the base monsters look different');chk(all(a[2]==0 for a in r),'no tint left')
    chk(await EA("MT[RB0+5].dv==='crreact'&&MT[RB0+5].core===1&&MT[BCORE].dv==='crstone'&&MT[BCORE].core===1&&MT[RB0+6].dv==='drguard'&&MT[petMT('bat')].dv==='btcave'&&MT[petMT('rdrone')].dv==='rsdrone'"),'boss parts and pets')
    r=await EA("(()=>{const M={};for(const k in MTJ)for(const T of [].concat(MTJ[k])){const a=T.dv||T.d;(M[a]=M[a]||[]).push(T.n)}return Object.entries(M).filter(e=>e[1].length>1)})()");chk(r==[],'no two monsters of mobs.json share art %s'%r)
    chk(await EA("MT.every((T,i)=>!T.dv||!!NMOB[T.dv]||T.dv==='ancient')"),'every key has art')
    r=await EA("(()=>{const o=[],x0=XMA;for(const xm of[0,1]){XMA=xm;MT.forEach((T,ti)=>{if(!BTA[T.dv])return;MSPR.clear();const ts=[],hs=[];for(let q=0;q<MFR;q++){SPB=1;const t=performance.now();const S=mobSprite(T,ti,q,0);ts.push(performance.now()-t);const d=S.c.getContext('2d').getImageData(0,0,S.c.width,S.c.height).data;let a=0;for(let i=0;i<d.length;i+=16)a=(a*31+d[i]+d[i+3])|0;hs.push(a)}const S=MSPR.get(ti*16),sc=T.sc||1,Wd=Math.ceil((T.r*1.7+24)*sc),Hd=Math.ceil(((T.h||40)*1.3+28)*(T.mini?1:sc)+(T.boss&&!T.minion?30:0));o.push([T.n,xm,Math.round(ts.sort((a,b)=>a-b)[5]),Math.round(S.w),Math.round(S.h),new Set(hs).size,S.x>-Wd+.5&&S.x+S.w<Wd-.5&&S.y>-Hd+.5])})}XMA=x0;MSPR.clear();return o})()");print(r)
    chk(all(a[5]>=8 for a in r),'every frame moves');chk(max(a[2] for a in r)<60,'one frame costs little: %d ms'%max(a[2] for a in r));chk(all(a[6] for a in r),'nothing is cut off at the sprite edge')
    chk(await EA("(()=>{const f=(k,ph)=>{const c=document.createElement('canvas');c.width=c.height=300;const s=g;g=c.getContext('2d');g.translate(150,220);BTA[k](0,ph);g=s;return c.getContext('2d').getImageData(0,0,300,300).data};return Object.keys(BTA).every(k=>{const a=f(k,0),b=f(k,6.28318);let n=0;for(let i=0;i<a.length;i++)if(Math.abs(a[i]-b[i])>40)n++;return n<60})})()"),'the motion loops without a jump')
    chk(await EA("(iconCardMob(),['c_bat','c_nbat'].map(c=>MT[cardMob[c]].dv).join())")=='btcave,btnight','cards show their own art')
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      u=await EA("(()=>{const c=document.createElement('canvas');c.width=710;c.height=550;const x=c.getContext('2d');x.fillStyle='#3a3870';x.fillRect(0,0,710,550);['c_bat','c_nbat'].forEach((k,i)=>mcCard(x,k,10+i*353,15,.68));return c.toDataURL()})()");open('/home/claude/mock/bats_game_cards.png','wb').write(base64.b64decode(u.split(',')[1]))
      await EA("(setMap('cathedral'),me.x=1300,me.y=2090,me.gm=1,me.god=1,GFX=2,0)");await W(1200)
      await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);me.x=1300;me.y=2090;me.tx=me.x;me.ty=me.y;for(const m of mobs.values()){m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.f=1;m.sn=null;m.bc={a:1e15,b:1e15,c:1e15,d:1e15}}bev.length=0;lev.length=0;zones.length=0;me.at=0;me.auto=0;return 0})()"),15);E("(['ค้างคาวถ้ำ','ค้างคาวราตรี','ประกายดารา','มนุษย์เงือกองครักษ์','ดรอนคุ้มกัน','แกนปฏิกรณ์','แกนหินเรือง'].forEach((k,i)=>{const ti=MT.findIndex(T=>T.n===k),m=spawnMob(ti,[1205,1305,1400,1215,1385,1215,1385][i],[1900,1900,1900,2045,2045,2190,2190][i],-2);m.zz=1;m.zx=m.x;m.zy=m.y}),0)")}""");await W(3000);await A.screenshot(path='/home/claude/mock/bt_map1.png')
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
