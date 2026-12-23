# v0.9.970 new storm hunter art: every pose picture draws uncut, bake time and memory, pose picked from what it does (run, roar once, crouch, leap, bite, frozen, fall), same attack numbers, store emptied after the hunt (arg = picture folder)
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    ctx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,errs,'A',sv('มะลิ','kn',90,'main',[],100));EA=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await EA("(gUser=true,me.tut=9,window.__duskT=0,me.gm=1,me.god=1,setMap('canyon'),me.x=me.tx=1130,me.y=me.ty=1480,0)");await A.wait_for_timeout(1500)
    r=await EA("(()=>{const o=[],ms=[];let mb=0,c=0;for(const k in AHF)AHF[k].forEach((_,i)=>{const a=performance.now(),s=ahMake(k,i);ms.push(performance.now()-a);mb+=s.c.width*s.c.height*4;c++;if(s.w<200||s.h<90||s.x<=-369.5||s.x+s.w>=409.5||s.y<=-489.5)o.push([k,i,s.x|0,s.y|0,s.w|0,s.h|0])});ms.sort((a,b)=>a-b);AHC.clear();return{o,c,mb:+(mb/1e6).toFixed(1),mid:Math.round(ms[c>>1]),max:Math.round(ms[c-1])}})()");print(r);chk(not r['o'],'all %d pictures draw, none cut'%r['c']);chk(r['mb']<45,'all together %s MB'%r['mb'])
    await EA("(ahWarn(),AH.t=now()+6500,0)");await A.wait_for_timeout(6200);k=await EA("AHC.size");chk(k>=25,'made ahead during the warning: %d'%k)
    await EA("(mobs.forEach((m,k)=>mobs.delete(k)),0)");seen={}
    await A.evaluate("()=>{window.__po={};const G=__g,o=G.ahPose;G.ahPose=(m,t)=>{const r=o(m,t);window.__po[r[0]]=(window.__po[r[0]]||0)+1;return r}}")
    shots={}
    for i in range(70):
      await A.wait_for_timeout(110);k=await EA("(()=>{const m=mobs.get(AHID);return m?ahPose({...m},now())[0]+(m.ro>now()?'!':''):''})()");
      if len(sys.argv)>1 and k and shots.get(k,0)<2:shots[k]=shots.get(k,0)+1;await A.screenshot(path='%s/as_%s%d.png'%(sys.argv[1],k.replace('!',''),shots[k]))
    r=await A.evaluate("window.__po");print(r);chk(all(r.get(x) for x in('run','roar','crouch','leap','bite')),'run, roar, crouch, leap and bite all shown');chk(await EA("AH.rd===1"),'one roar per hunt')
    r=await EA("(()=>{const m=mobs.get(AHID),t=now();m.fz=t+500;m.ro=0;m.pz=0;m._b=0;const a=ahPose(m,t)[0];m.fz=0;return a})()");chk(r=='idle','frozen = standing')
    hp=await EA("(me.god=0,me.gm=0,me.hp=der(me).mhp,me.ahInv=0,AH.gf=0,ahMe().gd=new Date().toDateString(),ahBite(AH.m),[me.hp,der(me).mhp])");chk(abs((hp[1]-hp[0])/hp[1]-.22)<.01,'bite is still 22%% of HP %s'%hp)
    f=await EA("(()=>{const f=[];for(let i=0;i<30;i++){const a=performance.now();draw0();g.getImageData(0,0,1,1);f.push(performance.now()-a)}f.sort((a,b)=>a-b);return +f[15].toFixed(1)})()");print('frame ms with the hunter',f)
    await EA("(me.god=1,me.gm=1,AH.m.x=AH.m.rx=me.x+110,AH.m.y=AH.m.ry=me.y-40,AH.m.hp=1,ahHit(AH.m,99),0)");await A.wait_for_timeout(1300);chk(await EA("!!AH.dd&&!mobs.get(AHID)&&AH.s===0"),'win: it falls and turns to dust')
    if len(sys.argv)>1:await A.screenshot(path='%s/as_fall1.png'%sys.argv[1])
    await A.wait_for_timeout(9500);chk(await EA("AHC.size===0&&!AH.dd"),'pictures dropped after the hunt')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
