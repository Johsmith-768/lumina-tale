# Rewrite of the remaining lost tests + v0.9.79 hit-3 pose fix:
# t234/t235 hotbar basic actions + square slots · t237 boss target frame · t243 full helmets · t247 LUK99 drops · t248/249 damage-number stacking
# t253 canyon map · t242 stat-99 bonuses · t233 summon branches · v0.9.79 h3P reaches drawPlayer (hit-3 body pose) + katar both-hands hit 3
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Lost2','kn',99,'roomL2',[],500000,jlv=50,sk={'basic':9,'aid':1,'bash':10}))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    # ---- t234/t235 hotbar
    r=await E("""()=>{const me=__g.me;me.hotV=0;me.hot=[];__g.hotMig();__g.renderBar();const H=me.hot;const sq=[...document.querySelectorAll('#bar #slotrow .sq')];const R=sq[0]&&sq[0].getBoundingClientRect();
      return [H.filter(h=>__g.isBA(h)),me.hotV,sq.length,R?Math.round(R.width):0,R?Math.round(R.height):0,getComputedStyle(sq[0]).borderRadius]}""")
    print('hotbar',r)
    ck('a:tgt' in r[0] and 'a:lf' in r[0] and r[1]==2,'hotbar migration adds basic actions (target, mech) '+str(r[0]))
    ck(r[2]==8 and r[3]==r[4]>=36 and r[5]=='50%','8 round slots per page '+str(r[2:]))
    r=await E("""()=>{const me=__g.me;let n=0;for(const m of __g.mobs.values()){if(!__g.MT[m.t].boss){me.x=me.tx=m.x-40;me.y=me.ty=m.y;break}}me.at=0;__g.baDo('tgt');return [!!me.at]}""")
    ck(r[0],'🎯 basic action picks a target')
    # ---- t237 boss target frame
    await E("()=>{const me=__g.me;me.x=me.tx=1200;me.y=me.ty=1000;const m=__g.spawnMob(__g.XBT,1500,1000,-1);m.tg=__g.my6();window.__bm=m;me.at=0}")
    r=None
    for i in range(15):
      await A.wait_for_timeout(250)
      r=await E("""()=>{const B=window.__bm,f=document.getElementById('tgF');return [!!f,!!f&&!f.hidden,f?f.querySelectorAll('.pm').length:0,!!f&&f.textContent.includes(__g.MT[B.t].n)]}""")
      if r[1] and r[3]:break
    print('boss frame',r)
    ck(r and r[0] and r[1] and r[2]>=2 and r[3],'boss frame shows the nearest boss with 60/30% phase marks')
    # ---- t243 full helmets (HMZ)
    r=await E("""()=>{const G=__g,me=G.me,ids=Object.keys(G.IT).filter(k=>/^xz_/.test(k));me.inv=[];me.eq={};me._eb=null;const out=[];for(const id of ids){G.addItem(id,1);me.eq.head=me.inv.find(i=>i.id===id).u;me._eb=null;
      out.push([id,G.lookHv(me),!!G.HMZ[G.lookHv(me)],G.HVS.includes(G.lookHv(me))])}return out}""")
    ck(len(r)>=10 and all(x[2] and x[3] for x in r),'%d full helmets: own look + network key'%len(r))
    # ---- t242 stat-99 bonuses
    r=await E("""()=>{const G=__g,me=G.me,st0=Object.assign({},me.st);me.st={str:98,agi:1,vit:1,int:1,dex:1,luk:1};me._eb=null;const a=G.der(me);me.st.str=99;const l0=me.lim;me.lim=[];G.limAuto({str:98});me._eb=null;const b=G.der(me);me.st=st0;me.lim=l0;me._eb=null;return [a.atk,b.atk,G.x99({st:{str:99}}).str]}""")
    ck(r[1]>r[0]*1.04 and r[2],'STR 99 gives the +5% ATK bonus '+str(r))
    # ---- t247 LUK 99 drop chance ×1.1
    r=await E("""()=>{const G=__g,me=G.me,st0=Object.assign({},me.st);let got=0,got99=0;const sv=G.dropItem;__g['(window.__dc=0,dropItem=function(){window.__dc++},1)'];const T={dr:[['red',.2]]};
      me.st=Object.assign({},st0,{luk:1});for(let i=0;i<40000;i++)G.rollDrops(T,0,0,false);got=window.__dc;window.__dc=0;me.st=Object.assign({},st0,{luk:99});for(let i=0;i<40000;i++)G.rollDrops(T,0,0,false);got99=window.__dc;me.st=st0;__g['(dropItem=window.__dropItem0||dropItem,1)'];return [got/40000,got99/40000]}""")
    print('drops',r)
    ck(abs(r[0]-.2)<.012 and abs(r[1]-.22)<.012,'LUK 99 drop chance ×1.1 (%.3f → %.3f)'%tuple(r))
    await E("()=>location.reload()");await A.wait_for_timeout(3500)
    await A.click('#sxTitle');await A.click('#bEnter');await A.click('[data-sx=lcode]');await A.fill('#lbCode','roomL2');await A.click('[data-sx=lcodego]');await A.wait_for_timeout(2500)
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    # ---- t248/249 damage numbers stack up instead of overlapping
    r=await E("""()=>{const G=__g,N=G.nums;N.length=0;for(let i=0;i<6;i++)G.num(200,300,String(100+i),'#fff',1);return N.map(n=>[n.offT||0,n.life])}""")
    print('nums',r)
    ck(r[0][0]>r[3][0] and r[5][0]==0,'older numbers are pushed up, the newest stays at the hit '+str([x[0] for x in r]))
    ck(r[0][1]<1000,'numbers pushed past 90 px fade early')
    # ---- t253 canyon map
    await E("()=>__g.warp('canyon',__g.MAPS.canyon.arrive.x,__g.MAPS.canyon.arrive.y)");await A.wait_for_timeout(2500)
    r=await E("()=>{const ks=new Set();for(const m of __g.mobs.values())ks.add(m.t);const CY=__g.CY;return [__g.MAP.id,[0,1,2,3].every(k=>ks.has(CY+k)||ks.size>=3),!!__g.MINI.canyon,!!__g.SONGS.canyon,__g.KWIDS.includes('canyon')]}")
    ck(r[0]=='canyon' and all(r[1:]),'canyon map: monsters, mini-boss, music, warp '+str(r))
    # ---- t233 summon branches (outside town, cooldowns)
    r=await E("""()=>{const G=__g,me=G.me;G.addItem('dbranch',3);me.smN=0;const n0=G.mobs.size;const a=G.smnUse('dbranch');const n1=G.mobs.size;const b=G.smnUse('dbranch');return [a,n1>=n0,b]}""")
    print('summon',r)
    ck(r[0] is True and r[2] is False,'dead branch summons, then waits for its cooldown')
    # ---- v0.9.79 hit-3 pose reaches drawPlayer
    r=await E("""()=>{const G=__g;const cv=document.createElement('canvas');cv.width=cv.height=160;const x=cv.getContext('2d'),sv=G.g;G.g=x;const t=G.now();const draw=h=>{x.clearRect(0,0,160,160);G.drawPlayer({c:'kn',f:1,mv:false,wt:'sword',ws:'',hair:G.HAIR[0],name:'',hv:'',sd:'',skn:'',h3P:h},80,140,t,false);return x.getImageData(0,0,160,160).data};
      const a=draw(null),b=draw({k:'mace',t:t-150});G.g=sv;let d=0;for(let i=3;i<a.length;i+=4)if(Math.abs(a[i]-b[i])>60)d++;
      const src=String(G.drawPlayer);return [d,/h3P:me\\.h3P/.test(document.documentElement.innerHTML),/h3P:o\\.h3P/.test(document.documentElement.innerHTML)]}""")
    print('h3',r)
    ck(r[0]>200 and r[1] and r[2],'hit-3 body pose drawn when the look carries h3P (own + remote pass it)')
    r=await E("""()=>{const G=__g,t=G.now();const P=G.poseOf({c:'as',f:1,mv:false,wt:'katar',ws:'wkatar',name:'K',atkA:t-80,h3P:{k:'katar',t:t-80}},t,'katar','as');return [P.st,P.wx>3,P.offX>3]}""")
    ck(r==['kat',True,True],'katar hit 3: both fists punch together '+str(r))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
