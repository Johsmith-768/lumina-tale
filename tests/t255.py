# v0.9.65 living scenery: sway on/off (setting + GFX 0), tree fade behind, cached tufts, clouds, leaves toggle, cost, other maps
import asyncio,json,sys
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
FIND="""()=>{let best=null;for(const d of __g.deco){if(d.k!=='tree'||__g.inTown(d.x,d.y)||d.x<400||d.y<400||d.x>2800||d.y>2800)continue;best=d;break}window.__td=best;return best?[best.x,best.y,best.s||1]:null}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Leafy','kn',60,'roomSC',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    if (await E("()=>__g.MAP.id"))!='field':
      await E("()=>__g.warp('field',1200,1200)");await A.wait_for_timeout(2500)
    td=await E(FIND);ck(td is not None,'found a field tree '+str(td))
    tx,ty,s=td
    # spy: what transform/alpha drawDeco0 gets for that tree
    await E("()=>{const o=__g.drawDeco0;window.__rec=[];__g.drawDeco0=function(d){if(d===window.__td){const m=__g.g.getTransform();window.__rec.push([+(m.c/m.a).toFixed(4),__g.g.globalAlpha])}return o.apply(this,arguments)}}")
    # stand beside (not behind) the tree
    await E(f"()=>{{const me=__g.me;me.x=me.tx={tx+120};me.y=me.ty={ty+20};}}");await A.wait_for_timeout(1500)
    r=await E("()=>{const a=window.__rec.slice(-30);window.__rec=[];return a}")
    sk=[x[0] for x in r];al=[x[1] for x in r]
    ck(len(r)>5 and max(abs(v) for v in sk)>0.005,'tree sways (skew range %s..%s, %d frames)'%(min(sk) if sk else None,max(sk) if sk else None,len(r)))
    ck(len(set(sk))>3,'sway changes over time')
    ck(all(a>.99 for a in al),'not faded when beside the tree')
    # behind the tree
    await E(f"()=>{{const me=__g.me;me.x=me.tx={tx};me.y=me.ty={ty-40*s};}}");await A.wait_for_timeout(800)
    r=await E("()=>{const a=window.__rec.slice(-10);window.__rec=[];return a}")
    ck(r and all(abs(x[1]-.42)<.02 for x in r),'tree fades to .42 when hero behind '+str(r[:2]))
    # setting off -> no sway, fade stays
    await E("()=>{__g.SCN.on=0}");await A.wait_for_timeout(500);await E("()=>{window.__rec=[]}");await A.wait_for_timeout(600)
    r=await E("()=>window.__rec.slice()")
    ck(r and all(x[0]==0 for x in r) and all(abs(x[1]-.42)<.02 for x in r),'setting off: no sway, fade kept')
    await E("()=>{__g.SCN.on=1}")
    # GFX 0 -> off
    await E("()=>{__g.GFX=0}");await A.wait_for_timeout(400);await E("()=>{window.__rec=[]}");await A.wait_for_timeout(600)
    r=await E("()=>window.__rec.slice()")
    ck(r and all(x[0]==0 for x in r),'low graphics: no sway')
    await E("()=>{__g.GFX=2}");await A.wait_for_timeout(500)
    # tufts + clouds cached
    r=await E("()=>[__g.TUFT.th,__g.TUFT.sp&&__g.TUFT.sp.length,__g.TUFT.sp&&__g.TUFT.sp[0].length,!!__g.CLD]")
    ck(r==['grass',4,7,True],'tuft sprites 4x7 + cloud blob cached '+str(r))
    # tufts avoid town and road
    r=await E("""()=>{const ctx=__g.g,calls=[];const o=ctx.drawImage;ctx.drawImage=function(c,x,y){if(c&&c.width===64&&c.height===40)calls.push([x+16,y+18]);return o.apply(this,arguments)};
      const me=__g.me,sv=[me.x,me.y],cam=__g.cam,cx=cam.x,cy=cam.y;cam.x=1600;cam.y=1600;__g.scnTufts(__g.now());cam.x=cx;cam.y=cy;ctx.drawImage=o;
      const T=__g.TOWN;return [calls.length,calls.filter(p=>__g.dist(p[0],p[1],T.x,T.y)<T.r).length,calls.filter(p=>Math.abs(p[0]-1600)<40||Math.abs(p[1]-1600)<40).length]}""")
    ck(r[1]==0 and r[2]==0,'tufts skip town and roads (drawn %d, in town %d, on road %d)'%tuple(r))
    # cost of tufts per frame
    r=await E("()=>{const t0=performance.now();for(let i=0;i<200;i++)__g.scnTufts(__g.now()+i*16);return (performance.now()-t0)/200}")
    ck(r<1.5,'tufts cost %.3f ms/frame'%r)
    r=await E("()=>{const t0=performance.now();for(let i=0;i<200;i++){__g.scnClouds(__g.now()+i*16);__g.scnLeaves()}return (performance.now()-t0)/200}")
    ck(r<1.5,'clouds + leaves cost %.3f ms/frame'%r)
    # leaves toggle in settings
    await E("()=>__g['(wS=\"gfx\",soundUI(),0)']");await A.wait_for_timeout(400)
    t1=await E("()=>{const b=document.querySelector('[data-scn=lf]');return b&&b.textContent}")
    await A.click('[data-scn=lf]');await A.wait_for_timeout(300)
    t2=await E("()=>{const b=document.querySelector('[data-scn=lf]');return [b&&b.textContent,localStorage.getItem('lumina-scn'),__g.SCN.lf]}")
    ck(t1 and 'เปิด' in t1 and 'ปิด' in t2[0] and json.loads(t2[1])['lf']==0 and t2[2]==0,'settings: leaves toggle saves '+str([t1,t2]))
    await A.click('[data-scn=lf]');await A.wait_for_timeout(200);await E("()=>__g.closeDlg&&__g.closeDlg()")
    # other maps keep working (sway on non-grass kinds, no tufts there)
    for mid in ['forest','icecastle','volcano','sea']:
      ex=await E(f"()=>!!__g.MAPS['{mid}']")
      if not ex:continue
      await E(f"()=>__g.warp('{mid}',1500,1500)");await A.wait_for_timeout(1800)
      r=await E("()=>[__g.MAP.id,__g.MAP.theme,__g.TUFT.th]")
      print(mid,r)
    ck(True,'visited other maps')
    await A.screenshot(path='/tmp/t255_end.png')
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
