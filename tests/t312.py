# v0.9.951 three knights with their own look: art keys, who keeps the old knight, sprites (cost, loop, not cut off), cards, picture from the map.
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
    r=await EA("MT.filter(T=>T.d==='fknight').map(T=>[T.n,T.dv||'',T.hue|0])");print(r);D={a[0]:a[1] for a in r}
    chk([D[k] for k in('อัศวินน้ำแข็ง','อัศวินศพ','อัศวินดารา')]==['knice','kndead','knstar'],'three keys');chk(D['อัศวินผู้คุมหอคอย']=='rskeep','tower guard has its own look (0.9.961)');chk(D['นักล่าดาวตก']=='skhunt','the chief has its own look (0.9.952)');chk(all(a[2]==0 for a in r),'no tint left')
    chk(await EA("MT.every((T,i)=>!T.dv||!!NMOB[T.dv]||T.dv==='ancient')"),'every key has art')
    r=await EA("(()=>{const o=[],x0=XMA;for(const xm of[0,1]){XMA=xm;MT.forEach((T,ti)=>{if(!KNA[T.dv])return;MSPR.clear();const ts=[],hs=[];for(let q=0;q<MFR;q++){SPB=1;const t=performance.now();const S=mobSprite(T,ti,q,0);ts.push(performance.now()-t);const d=S.c.getContext('2d').getImageData(0,0,S.c.width,S.c.height).data;let a=0;for(let i=0;i<d.length;i+=16)a=(a*31+d[i]+d[i+3])|0;hs.push(a)}const S=MSPR.get(ti*16),sc=T.sc||1,Wd=Math.ceil((T.r*1.7+24)*sc),Hd=Math.ceil(((T.h||40)*1.3+28)*(T.mini?1:sc));o.push([T.n,xm,Math.round(ts.sort((a,b)=>a-b)[5]),Math.round(S.w),Math.round(S.h),new Set(hs).size,S.x>-Wd+.5&&S.x+S.w<Wd-.5&&S.y>-Hd+.5])})}XMA=x0;MSPR.clear();return o})()");print(r)
    chk(all(a[5]>=8 for a in r),'every frame moves');chk(max(a[2] for a in r)<60,'one frame costs little: %d ms'%max(a[2] for a in r));chk(all(a[6] for a in r),'nothing is cut off at the sprite edge')
    chk(await EA("(()=>{const f=(k,ph)=>{const c=document.createElement('canvas');c.width=c.height=180;const s=g;g=c.getContext('2d');g.translate(90,140);KNA[k](0,ph);g=s;return c.getContext('2d').getImageData(0,0,180,180).data};return Object.keys(KNA).every(k=>{const a=f(k,0),b=f(k,6.28318);let n=0;for(let i=0;i<a.length;i++)if(Math.abs(a[i]-b[i])>40)n++;return n<60})})()"),'the motion loops without a jump')
    chk(await EA("(iconCardMob(),['c_fknight','c_dkn','c_stk','c_shunt'].map(c=>MT[cardMob[c]].dv).join())")=='knice,kndead,knstar,skhunt','cards show their own knight')
    chk(not errs,'no page errors %s'%errs[:3])
    if len(sys.argv)>1:
      u=await EA("(()=>{const c=document.createElement('canvas');c.width=1420;c.height=550;const x=c.getContext('2d');x.fillStyle='#3a3870';x.fillRect(0,0,1420,550);['c_fknight','c_dkn','c_stk','c_shunt'].forEach((k,i)=>mcCard(x,k,10+i*353,15,.68));return c.toDataURL()})()");open('/home/claude/mock/knights_game_cards.png','wb').write(base64.b64decode(u.split(',')[1]))
      await EA("(setMap('cathedral'),me.x=1300,me.y=2050,me.gm=1,me.god=1,GFX=2,0)");await W(1200)
      await A.evaluate("""()=>{const E=s=>__g['(('+s+'))'];setInterval(()=>E("(()=>{for(const m of [...mobs.values()])if(!m.zz)mobs.delete(m.id);me.x=1300;me.y=2050;me.tx=me.x;me.ty=me.y;for(const m of mobs.values()){m.x=m.rx=m.zx;m.y=m.ry=m.zy;m.tg='';m.f=1;m.sn=null}return 0})()"),15);E("(['อัศวินน้ำแข็ง','อัศวินศพ','อัศวินดารา','นักล่าดาวตก'].forEach((k,i)=>{const ti=MT.findIndex(T=>T.n===k),m=spawnMob(ti,i<3?1300+(i-1)*105:1390,i<3?1950:2170,-2);m.zz=1;m.zx=m.x;m.zy=m.y}),0)")}""");await W(3000);await A.screenshot(path='/home/claude/mock/kn_map1.png')
    await ctx.close();print(f'{ok}/{n}');await b.close()
asyncio.run(m())
