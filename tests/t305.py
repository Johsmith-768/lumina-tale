# v0.9.944 bug hunt: arena (two real players) + story maps (all chapters walked to the end, arrow on every map).
import asyncio,sys,json
sys.path.insert(0,'/tmp')
from h import page,sv
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[];ok=0;n=0
    ctx=await b.new_context(viewport={'width':390,'height':780},locale='th-TH');await ctx.add_init_script(path='/tmp/fake3.js')
    def chk(c,msg):
      nonlocal ok,n;n+=1;ok+=bool(c);print('OK ' if c else 'FAIL',msg)
    A=await page(ctx,errs,'A',sv('มะลิ','jm',110,'hx',[],999999,50,{'basic':9}))
    B=await page(ctx,errs,'B',sv('บี','kn',110,'hx',[],100))
    EA=lambda s:A.evaluate("s=>__g['(('+s+'))']",s);EB=lambda s:B.evaluate("s=>__g['(('+s+'))']",s);W=A.wait_for_timeout;await W(1500)
    for E in(EA,EB):await E("(gUser=true,me.tut=9,window.__duskT=0,me.st={str:60,agi:30,vit:60,int:40,dex:60,luk:1},me._eb=null,0)")
    # Pike is seen in the normal world
    await EA("(me.pike=1,me.pkOn=1,me.x=me.tx=1600,me.y=me.ty=2000,0)");await EB("(me.n='บีบี',me.pike=0,me.pkOn=0,me.x=me.tx=1660,me.y=me.ty=2000,window.__pk=[],0)");await W(1500)
    SEEN="(()=>{const o=[...others.values()][0];if(!o)return'none';let r='no';const _p=pkDraw;pkDraw=(q,...a)=>{if(q.name&&q.name.indexOf(o.p.n)>=0)r='yes';return _p(q,...a)};try{frame&&0}catch(e){}return new Promise(k=>setTimeout(()=>{pkDraw=_p;k(r)},500))})()"
    chk(await EB(SEEN)=='yes','a friend sees my follower Pike');chk(await EA(SEEN)=='no','and I see none on a friend who has none')
    for E in(EA,EB):await E("(warping=false,warp('arena',1000,900),0)")
    await W(3000);chk(await EA("MAP.id")=='arena' and await EB("MAP.id")=='arena','both in the arena')
    await EA("(()=>{const A=MAP.arena;me.x=me.tx=A.x-40;me.y=me.ty=A.y;return 1})()");await EB("(()=>{const A=MAP.arena;me.x=me.tx=A.x+40;me.y=me.ty=A.y;me.pike=0;return 1})()");await W(1500)
    P="[...mobs.values()].find(m=>m.pv)"
    chk(await EA("!!"+P) and await EB("!!"+P),'they can fight');chk(await EA(SEEN)=='no','no phantom Pike in the arena')
    # hurts, total per skill use capped at 30%, shown number = real number
    FULL="(me.hp=der(me).mhp,me.buffs={},me.jyDg=0,me.msbI=0,me.eq={},me._eb=null,0)"
    await EB(FULL);await EA("(me.sts={},0)");r=await EA("(()=>{const m=%s;let s=0;for(let i=0;i<15;i++)s+=pd(m,3000);return[s,m.mhp]})()"%P);chk(.25<r[0]/r[1]<=.31,f'one skill use never shows more than 30% of MaxHP {r}')
    await W(50);r=await EA("(()=>{const m=%s;const c=pd(m,300);return c>0})()"%P);chk(r,'the next one hits again')
    h0=await EB("me.hp");await EA("(pvHit(%s,500),0)"%P);await W(900);h1=await EB("me.hp");chk(h0-h1>=450,f'the hit arrives {h0-h1}')
    HIT="(pvHit(%s,800),0)"%P
    async def take(setup):
      await EB(FULL);await EB(setup);h=await EB("me.hp");await EA(HIT);await W(900);return h-await EB("me.hp")
    d0=await take("0");chk(d0>=700,f'plain {d0}')
    d=await take("(me.buffs.kyrie={v:5000,until:now()+9e4},0)");chk(d<=0,f'โล่ศรัทธา absorbs in the arena {d}')
    d=await take("(me.buffs.dvo={v:10,until:now()+9e4},0)");chk(d<d0*.85,f'คำสาบานพิทักษ์ cuts damage {d}')
    d=await take("(me.jyDg=now()+5000,me.c='jm',0)");chk(d<=0,f'dash dodge works {d}');await EB("(me.c='kn',me.jyDg=0,0)")
    d=await take("(me.msbI=now()+5000,0)");chk(d<=0,f'moon blessing works {d}');await EB("(me.msbI=0,0)")
    # no healing of the enemy
    await EB("(me.hp=1000,0)");await EA("(party('heal',3000,0),0)");await W(900);h=await EB("me.hp");chk(h<2500,f'healing skill does not heal the opponent {h}')
    # frozen look / aim bonus does not stick
    await EA("(%s.st=2,0)"%P);await W(300);chk(await EA("%s.st"%P)==0,'a trapped look does not stay on a player')
    # death during a dash: back at camp and staying there, kill counted once
    await EB(FULL);k0=await EA("me.pvk|0");await EB("(me.hp=100,me.c='jm',me.jyDs={x0:MAP.arena.x,y0:MAP.arena.y,x1:MAP.arena.x+100,y1:MAP.arena.y,t:now()+400},me.jyS=9,0)");await EA(HIT);await W(1300);r=await EB("[inArena(me.x,me.y),me.dead?1:0,me.hp>1000,me.jyS]");chk(r==[False,0,True,0],f'loser is back at camp {r}');chk(await EA("me.pvk|0")==k0+1,'winner gets one kill')
    await EB("(me.c='kn',0)")
    # ---- story: arrow to Lumi on every map, every chapter to the end
    await EA("(warping=false,warp('field',1700,1900),0)");await W(2500);await EA("(me.lv=120,me.sq={c:1,s:4,n:0,g:0,nv:1,nd:1},0)")
    bad=[]
    for mp in await EA("Object.keys(MAPS)"):
      await EA("(warping=false,warp('%s',900,900),0)"%mp);await W(900)
      r=await EA("(()=>{me.sq={c:1,s:4,n:0,g:0,nv:1,nd:1};const T=sqTarget(),L=NPCS.find(n=>n.k==='stor'||n.k==='kout');if(!T)return'none';if(L)return dist(T.x,T.y,L.x,L.y)<2?'ok':'wrong '+[T.x|0,T.y|0,L.x|0,L.y|0];return(MAP.portals||[]).some(p=>p.x===T.x&&p.y===T.y)?'ok':'wrong'})()")
      if await EA("MAP.id")!=mp:bad.append((mp,'warp?'))
      elif r!='ok':bad.append((mp,r))
    chk(not bad,f'"go back to Lumi" arrow is right on every map {bad}')
    bad=[]
    for c in range(1,9):
      for mp in('field','desert','starfall','dungeon'):
        r=await EA("mapHop('%s',SQC[%d].map)"%(mp,c))
        if not r and mp!=await EA("SQC[%d].map"%c):bad.append((c,mp))
    chk(not bad,f'a way to every chapter map {bad}')
    r=await EA("(()=>{const q=[];for(let c=1;c<SQC.length;c++)for(const s of SQC[c].steps)if(s.P)for(const[x,y]of s.P)if(x<60||y<60||x>MAPS[s.map].ws-60||y>MAPS[s.map].ws-60)q.push([c,x,y]);return q})()");chk(not r,f'all spots inside their maps {r}')
    await EA("(me.sq={c:1,s:0,n:0,g:0,nv:1,nd:1},me.inv=[],0)");log=[]
    for c in range(1,9):
      for s in range(await EA("SQC[%d].steps.length"%c)):
        S=await EA("(()=>{const s=SQC[%d].steps[%d];return{k:s.k,map:s.map||'',P:s.P||[],n:s.n||0,mini:s.mini||0}})()"%(c,s))
        q=await EA("[me.sq.c,me.sq.s]")
        if q!=[c,s]:log.append(('step',c,s,q));await EA("(me.sq={c:%d,s:%d,n:0,g:0,nv:1,nd:1},0)"%(c,s))
        if S['map'] and await EA("MAP.id")!=S['map']:await EA("(closeDlg(),warping=false,warp('%s',900,900),0)"%S['map']);await W(1500)
        await EA("(closeDlg(),me.dead=false,me.hp=99999,me.at=0,0)")
        if S['k']=='talk':await EA("(sqTalk(),0)")
        elif S['k'] in('spot','order','mural','finale'):
          for x,y in S['P']:await EA("(me.x=me.tx=%d,me.y=me.ty=%d,me.hp=99999,0)"%(x,y));await W(260)
        elif S['k']=='kill':await EA("(me.x=me.tx=900,me.y=me.ty=900,0)");await W(120);await EA("(()=>{const t=MAP.bands.flatMap(b=>b.t).map(q=>Array.isArray(q)?q[0]:q).find(t=>!MT[t].boss&&!MT[t].minion);for(let i=0;i<%d;i++)sqKill(MT[t]);return 1})()"%S['n'])
        elif S['k']=='boss':
          r=await EA("(()=>{const b=MAPS['%s'].boss;if(!b)return'no boss';sqKill(MT[b.t]);return'ok'})()"%S['map'])
          if r!='ok':log.append((c,s,r))
    chk(not log and await EA("sqDone()"),f'all 8 chapters can be finished {log[:4]}');chk(await EA("me.inv.some(x=>x.id==='sk_dawn')"),'final reward arrives')
    chk(await EA("(()=>{const q=me.sq;me.sq={c:8,s:5,n:0,g:0,nv:1,nd:1};const r=sqMark();me.sq=q;return r==='?'})()"),'last step: ? over Lumi')
    chk(await EA("(()=>{const s={sq:{c:2,s:9,n:0,g:0}};sqSane(s);return s.sq.s<SQC[2].steps.length})()"),'a broken step number in a save cannot block the story')
    chk(not errs,'no page errors %s'%errs[:3]);print(f'{ok}/{n}');await b.close()
asyncio.run(m())
