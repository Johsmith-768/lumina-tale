# v0.9.71 map ป่าเห็ดเรืองแสง (mushwood): old monster indexes unchanged, monsters/mini/cards, portals both ways,
# warp + visit unlock lists, music, album, props cost, screenshots
import asyncio,json
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Shroomer','kn',38,'roomMW',[],1000,jlv=40))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    r=await E("()=>[__g.MW0,__g.MT.length,__g.MT[157]&&__g.MT[157].n,__g.MT[__g.MW0].n,__g.MT[__g.MW0+4].n,__g.MT[__g.MW0+4].mini,__g.MINI.mushwood&&__g.MINI.mushwood.t]")
    ck(r[0]==158 and r[1]>=163 and r[2]=='ราชันตัวนิ่มหินผา','old monster indexes unchanged; new ones appended '+str(r[:3]))
    ck(r[3]=='เห็ดกระโดด' and r[4]=='ราชาหมีเห็ดเรืองแสง' and r[5]==1 and r[6]==162,'4 monsters + mini-boss registered '+str(r[3:]))
    r=await E("()=>['mwcap','mwdust','mwslime','mwfur','c_hopshr','c_smoth','c_gslug','c_sbear','c_mbear'].map(k=>!!__g.IT[k]).concat([__g.IT.c_smoth.r_plant,__g.IT.c_mbear.for])")
    ck(all(r[:9]) and r[9]==20 and r[10]=='garment','items + cards exist '+str(r[9:]))
    # portals both ways
    r=await E("""()=>{const M=__g.MAPS,f=(a,b2)=>(M[a].portals||[]).find(p=>p.to===b2);const P=[f('dungeon','mushwood'),f('mushwood','dungeon'),f('cathedral','mushwood'),f('mushwood','cathedral')];
      return P.map((p,i)=>p?[p.x,p.y,p.ax,p.ay,M[['dungeon','mushwood','cathedral','mushwood'][i]].ws,M[p.to].ws]:null)}""")
    ck(all(r),'portals dungeon⇄mushwood⇄cathedral '+str(r))
    ck(all(0<x[0]<x[4] and 0<x[1]<x[4] and 0<x[2]<x[5] and 0<x[3]<x[5] for x in r if x),'portal and arrival points inside both maps')
    # arrival points are not on top of the return portal (no bounce)
    ck(all(abs(r[i][2]-r[j][0])+abs(r[i][3]-r[j][1])>100 for i,j in [(0,1),(1,0),(2,3),(3,2)]),'arrival points are away from the return portals')
    # lists
    r=await E("()=>[__g.KWIDS.includes('mushwood'),__g.KWMIN.mushwood,!!__g.KW.find(w=>w[0]==='mushwood'),__g.VSMAPS.includes('mushwood'),__g.ALBM.includes('mushwood'),!!__g.ALBB.mushwood,!!__g.SONGS.mushwood]")
    ck(all(r[:1]) and r[1]==34 and all(r[2:]),'warp/visit/album/music lists '+str(r))
    # enter the map
    await E("()=>__g.warp('mushwood',1200,1200)");await A.wait_for_timeout(4000)
    r=await E("()=>{const ks=new Set();for(const m of __g.mobs.values())ks.add(__g.MT[m.t].n);return [__g.MAP.id,__g.mobs.size,[...ks],(__g.me.vis||[]).includes('mushwood')]}")
    print(r)
    ck(r[0]=='mushwood' and r[1]>=10 and len(r[2])>=3,'map loads with its monsters')
    ck(r[3],'entering unlocks the Lumi warp')
    # every sprite draws without errors (live, no cache)
    r=await E("""()=>{const out=[];const M=__g.main,sv=__g.g;for(let k=0;k<5;k++){const T=__g.MT[__g.MW0+k];try{__g.g=M;M.save();M.setTransform(2,0,0,2,100+k*60,300);__g.NMOB[T.d](1000,1,T.sc||1);M.restore();out.push(T.d)}catch(e){out.push('ERR '+T.d+' '+e.message)}finally{__g.g=sv}}return out}""")
    ck(all('ERR' not in x for x in r),'all 5 sprites draw '+str(r))
    # props cost
    r=await E("()=>{const t0=performance.now();for(let i=0;i<100;i++){__g.g.save();__g.mwProps(__g.now()+i*16);__g.g.restore()}return (performance.now()-t0)/100}")
    ck(r<4,'map dressing %.2f ms/frame (software render)'%r)
    await E("()=>{const me=__g.me;me.x=me.tx=900;me.y=me.ty=900}");await A.wait_for_timeout(1500)
    await A.screenshot(path='/tmp/t261_map.png')
    # mini-boss spawns via the shared mini system
    r=await E("()=>{const id=__g.MINI.mushwood.t;let found=false;for(const m of __g.mobs.values())if(m.t===id)found=true;return [found,typeof __g.miniSpawn]}")
    print('mini',r)
    # walk into the cathedral portal -> cathedral
    await E("()=>{const p=__g.MAP.portals.find(p=>p.to==='cathedral');const me=__g.me;me.x=me.tx=p.x+40;me.y=me.ty=p.y;me.tx=p.x;me.ty=p.y}");await A.wait_for_timeout(3500)
    r=await E("()=>[__g.MAP.id,Math.round(__g.me.x),Math.round(__g.me.y)]")
    ck(r[0]=='cathedral','walking into the west portal leads to the cathedral '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
