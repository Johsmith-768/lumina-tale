# v0.99611 clear view: the hero and near monsters are never hidden, props come back, names and speech in town are readable, cost of a frame
import asyncio,sys
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ok=n=0
    def T(t,c,x=''):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK  ' if c else 'FAIL',t,'' if c else x)
    ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=2,locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page(ctx,e,'A',sv('l','kn',60,'main',[],900,42));await A.wait_for_timeout(1000);E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,0)");T('no beginner hint for Lv 60',await E("!document.getElementById('mhint')"))
    await E("(me.x=me.tx=1700,me.y=me.ty=1560,0)");await A.wait_for_timeout(900)
    r=await E("(()=>{const P=cvPlaces(),L=NPCS.filter(n=>!n.fk&&!n._wk).map(n=>P.get(n).r);let c=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(cvOv(L[i],L[j])>0)c.push(NPCS[i].n+'/'+NPCS[j].n);return c})()");T('no two names in town touch',not r,r)
    r=await E("(()=>{const P=cvPlaces();return NPCS.filter(n=>!n.fk&&Math.abs(P.get(n).dx)>44||!n.fk&&P.get(n).dy>24).length})()");T('every name stays near its owner',r==0,r)
    for u in(0,2):
      await E(f"(uzSet({u}),0)");r=await E("(()=>{const P=cvPlaces(),L=NPCS.filter(n=>!n.fk&&!n._wk).map(n=>P.get(n).r);let c=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(cvOv(L[i],L[j])>30)c++;return c})()");T(f'text size {u}: names apart',r==0,r)
    await E("(uzSet(1),0)")
    await E("(NPCS.forEach(n=>{if(n.k==='tower'||n.k==='santa'||n.k==='quest'){n._b='แวะมาคุยกันก่อนนะ วันนี้อากาศดีจัง';n._bt=now()}}),0)");await A.wait_for_timeout(600);await A.screenshot(path='/tmp/o/t410_town.png')
    pos=await E("JSON.stringify(NPCS.filter(n=>!n.fk&&!n._wk).map(n=>[n.x,n.y]))");await A.wait_for_timeout(300);T('people do not move from drawing their speech',pos==await E("JSON.stringify(NPCS.filter(n=>!n.fk&&!n._wk).map(n=>[n.x,n.y]))"))
    r=await E("(()=>{const n=NPCS.find(n=>n.k==='tower'),q=cvPlaces().get(n).r;me.x=me.tx=(q[0]+q[2])/2;me.y=me.ty=q[3]+30;return 1})()");await A.wait_for_timeout(900);r=await E("NPCS.find(n=>n.k==='tower')._ta");T('a name over the hero fades',r is not None and r<.6,r)
    for mp in('forest','mushwood','starfall','field','desert','icecastle','volcano','abyss','canyon','cathedral','dungeon','mfactory'):
      await E(f"(me.lv=120,warping=false,MAP.id==='{mp}'||warp('{mp}',1300,1300),0)");await A.wait_for_timeout(1500);await E("(closeDlg(),0)")
      # stand behind the thing with the most others around it
      r=await E("(()=>{const V=deco.filter(d=>d.x>300&&d.y>300&&d.x<WS-300&&d.y<WS-300&&(!TOWN||dist(d.x,d.y,TOWN.x,TOWN.y)>500)&&cvBox(d));let b=0,B=null;for(const d of V){const x=d.x,y=d.y-14,k=V.filter(o=>cvHid(cvBox(o),o,x,y,14,62)).length;if(k>b){b=k;B=[x,y]}}if(!B)return 0;window.T410P=B;return b})()")
      if not r:T(mp+': nothing tall here',True);continue
      for _ in range(12):
        await E("(me.x=me.tx=T410P[0],me.y=me.ty=T410P[1],me.hp=9e9,me.dead=0,0)");await A.wait_for_timeout(110)
      v=await E("(()=>{let v=1;for(const d of deco)if(cvBox(d)&&cvHid(cvBox(d),d,me.x,me.y,14,62))v*=1-(d._al==null?1:d._al);return v})()");T(f'{mp}: hero shows {v:.2f} behind {r} things',v>.6,v)
      if mp in('forest','mushwood','starfall'):await A.screenshot(path=f'/tmp/o/t410_{mp}.png')
      if mp=='forest':
        await E("(me.x=me.tx=T410P[0]+500,0)");await A.wait_for_timeout(1500);await E("(me.x=me.tx=T410P[0]+120,0)");await A.wait_for_timeout(1800);r=await E("deco.filter(d=>Math.abs(d.x-T410P[0])<30&&d._al!=null&&d._al<1&&!cvHid(cvBox(d),d,me.x,me.y,14,62)&&!CVW.t.some(m=>cvHid(cvBox(d),d,m.rx,m.ry,16,60))).length");T('trees come back after the hero leaves',r==0,r)
        r=await E("(()=>{const vis=(x,y)=>Math.abs(x-cam.x)<400&&Math.abs(y-cam.y)<700,a=performance.now();for(let i=0;i<200;i++){cvFrame(vis);for(const d of deco)if(vis(d.x,d.y))cvDeco(d)}return (performance.now()-a)/200})()");T('the check costs under 0.3 ms a frame',r<.3,r);print('     ms',round(r,3))
    T('no page errors',not e,e[:2]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
