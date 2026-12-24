# v0.9.985 statue in the middle of the town: tap opens the right window, story ch.1 spots, no pop-up when passing, walking around it, town tidy-up
exec(open('/tmp/t80.py').read().split('\nasync def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ctx=await b.new_context(viewport={'width':360,'height':648},device_scale_factor=2,locale='th-TH');await ctx.add_init_script("window.__duskT=0;localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')");await ctx.add_init_script(path='/tmp/fake3.js')
    A=await page2(ctx,errs,'A',sv('มะลิ','kn',60,'stc',[],50000));ok=n=0
    E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    def T(nm,c):
      nonlocal ok,n;n+=1;ok+=bool(c);print('ok  ' if c else 'FAIL',nm)
    async def go(x,y):await E("(closeDlg(),me.npc=null,me.at=0,me.x=me.tx=%g,me.y=me.ty=%g,0)"%(x,y));await A.wait_for_timeout(900)
    async def tap(wx,wy):
      q=await E("(()=>{const r=cv.getBoundingClientRect();return[(%g-cam.x)*Z+W/2+r.left,(%g-cam.y)*Z+H/2+r.top]})()"%(wx,wy));await A.mouse.click(*q)
    await E("(me.tut=0,me.qd=null,0)")
    T('statue at the centre',await E("SQS.x===1600&&Math.abs(SQS.y-1600)<10&&inTown(SQS.x,SQS.y)"))
    T('old statue and garden gone',await E("typeof stgProps==='undefined'&&typeof drawStatue0==='undefined'&&!MAPS.field.stg"))
    T('no fire, logs; 3 lamp pairs',await E("!TP.some(p=>p.k==='seat')&&(()=>{const L=TP.filter(p=>p.k==='lamp'&&inTown(p.x,p.y));return L.length===6&&L.every(a=>L.some(b=>b!==a&&b.y===a.y&&a.x+b.x===3200))})()"))
    gap=await E("(()=>{const A=TP.filter(p=>['post','fence','pal','log','tower','gpost'].includes(p.k)||/pal|fence|post|tower/.test(p.k)).filter(p=>dist(p.x,p.y,1600,1600)>340&&dist(p.x,p.y,1600,1600)<460).map(p=>(Math.atan2(p.y-1600,p.x-1600)*180/Math.PI+360)%360).sort((a,b)=>a-b);const G=[];A.forEach((a,i)=>{const b=i+1<A.length?A[i+1]:A[0]+360;if(b-a>9)G.push([Math.round(a),Math.round(b)])});return G})()");print('gaps',gap)
    T('fence has only the gate gaps',len(gap)<=4 and all(any(a-3<=g%360<=b+3 or a-3<=g<=b+3 for g in(0,90,180,270,360)) for a,b in gap))
    # passing by never opens a window
    await go(1500,1660);await E("(me.c='sw',me.jlv=45,me.skp=0,me.tx=1700,me.ty=1652,0)");await A.wait_for_timeout(2500);T('walking past: no window',await E("$('#dlg').hidden"))
    await E("(me.c='kn',0)");await go(1600,1700);await tap(1600,1500);await A.wait_for_timeout(1800);T('tap: lore window for a knight',await E("!$('#dlg').hidden&&dlgKind==='lstat'"));await A.screenshot(path='/tmp/o/t346_lore.png');await A.wait_for_timeout(1200);T('window stays open',await E("!$('#dlg').hidden"))
    await E("(me.c='sw',0)");await go(1600,1700);await tap(1600,1560);await A.wait_for_timeout(1800);T('tap: oath window for a swordsman',await E("!$('#dlg').hidden&&dlgKind==='job'&&dlgNpc.k==='tpst'"));await A.screenshot(path='/tmp/o/t346_oath.png')
    await E("(me.c='tp',0)");await go(1500,1560);await tap(1600,1560);await A.wait_for_timeout(2500);T('tap: moon set for a templar',await E("!$('#dlg').hidden&&dlgKind==='mst'"));await A.screenshot(path='/tmp/o/t346_set.png')
    await E("(me.c='sw',closeDlg(),0)")
    # the oath itself
    await E("(()=>{const q=sqS();q.c=3;q.s=0;q.g=0;me.jlv=45;me.skp=0;for(const s of Object.keys(SKL)){}})()");print('ready',await E("tpReady()"))
    # walk around: from north to south and from west to east
    await E("(me.c='kn',0)")
    for a,c in(((1600,1540),(1600,1700)),((1480,1606),(1720,1606)),((1600,1700),(1600,1530))):
      await go(*a);await E("(me.tx=%d,me.ty=%d,0)"%c);await A.wait_for_timeout(4200);T('walk %s to %s'%(a,c),await E("dist(me.x,me.y,%d,%d)<6"%c))
    await go(1600,1700);await E("(me.tx=1600,me.ty=1600,0)");await A.wait_for_timeout(1800);T('cannot stand inside, stops at the edge',await E("stIn(me.x,me.y)>=1&&me.y>1630&&!me.mv"))
    # story chapter 1
    await go(1500,1720);await E("(()=>{const q=sqS();q.c=1;q.s=1;q.n=0;q.g=0;q.nv=1})()");await A.wait_for_timeout(300);await A.screenshot(path='/tmp/o/t346_spot.png');T('arrow leads to the statue',await E("(()=>{const t=sqTarget();return t.x===1600&&t.y===SQS.y+56})()"));await E("(me.tx=1600,me.ty=1662,0)");await A.wait_for_timeout(2200);T('spot -> kill step',await E("sqS().c===1&&sqS().s===2"))
    await go(1500,1740);await E("(sqS().s=3,sqS().g=0,0)");await A.wait_for_timeout(300);await E("(me.tx=1600,me.ty=1662,0)");await A.wait_for_timeout(2200);T('back to the statue -> talk',await E("sqS().s===4"))
    # face, map, after christmas
    T('face blank, then carved: two pictures',await E("(()=>{const h=[...TSP.keys()].filter(k=>/^lst/.test(k));return h.length>=2})()"))
    c=await E("(()=>{let n=0;const P=CanvasRenderingContext2D.prototype,f=P.fill,s=P.stroke;me.x=me.tx=1600;me.y=me.ty=1690;cam.x=1600;cam.y=1664;for(let i=0;i<120;i++)draw0();P.fill=function(){n++;return f.apply(this,arguments)};P.stroke=function(){n++;return s.apply(this,arguments)};for(let i=0;i<30;i++)draw0();P.fill=f;P.stroke=s;return n/30})()");print('shapes per frame',c);T('town still light (<260)',c<260)
    await E("(mapHopTest=0,0)") if False else None
    await E("(()=>{GMS.xm='off';xmApply()})()");await A.wait_for_timeout(600);T('no tree after Christmas, no fire',await E("XMA===0&&!NPC.some(n=>n.k==='santa')"));await A.screenshot(path='/tmp/o/t346_after.png')
    T('no page errors',not errs);print(errs[:3]);print('%d/%d'%(ok,n));await b.close()
asyncio.run(main())
