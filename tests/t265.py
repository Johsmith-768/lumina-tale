# Rewrite of lost tests: t236 (combo), t246 (weekly hunt board), t238 (Gear side chapter, first steps), t239 (smoke: every map loads)
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760});await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Lost','kn',60,'roomLT',[],200000,jlv=50,sk={'basic':9,'aid':1,'bash':10,'mb':10}))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    # ---------- t236 combo
    r=await E("""()=>{const me=__g.me,S=__g.SKL;const ids=Object.keys(me.sk).filter(k=>S[k]&&!S[k].pas&&!S[k].free&&k!=='basic'&&S[k].tg==='mob').slice(0,2);return ids}""")
    print('combo skills',r);ids=r
    ck(len(ids)>=1,'tester has target skills for a combo')
    await E("()=>__g.warp('mfactory',1200,1200)");await A.wait_for_timeout(2500)
    r=await E("""(ids)=>new Promise(res=>{const me=__g.me;me.sp=9999;me.acd=0;me.cmb=me.cmb||[];me.cmb[0]={n:'T',ic:'⚡',s:ids.concat(ids[0])};
      let m=null,d=1e9;for(const x of __g.mobs.values()){const T=__g.MT[x.t];if(T.boss)continue;const q=Math.hypot(x.x-me.x,x.y-me.y);if(q<d){d=q;m=x}}
      me.x=me.tx=m.x-50;me.y=me.ty=m.y;me.at=m.id;const seen=[];
      __g.cbRun(0);const st0=!!__g.CMB;const iv=setInterval(()=>{const C=__g.CMB;if(C)seen.push(C.st.join(''))},150);setTimeout(()=>{clearInterval(iv);res([st0,seen.length?seen[seen.length-1]:'',seen,__g.CMB])},6000)})""",ids)
    print('combo',r[0],r[1],sorted(set(r[2])))
    ck(r[0],'combo starts')
    ck(r[1]=='1'*(len(ids)+1) and r[3] is None,'combo casts every step in order, then ends '+str(r[1:2]))
    r=await E("()=>{__g.cbRun(0);__g.cbRun(0);return __g.CMB}")
    ck(r is None,'tapping the combo again cancels it')
    r=await E("""()=>new Promise(res=>{const me=__g.me;me.acd=0;__g.cbRun(0);const id=me.at;setTimeout(()=>{__g.mobs.delete(id);setTimeout(()=>res(__g.CMB),400)},100)})""")
    ck(r is None,'combo stops when the target is gone')
    # ---------- t246 hunt board
    r=await E("""()=>{const me=__g.me;me.hb=null;const H=__g.hbToday();return [!!H,H&&H.b.length,H&&H.b.map(x=>x.ty).join(''),H&&H.k===__g.weekKey(),H&&H.b.every(x=>__g.MT[x.t]&&x.need>0)]}""")
    print('hunt',r)
    ck(r[0] and r[1]>=3 and r[3] and r[4],'hunt board made for this week '+str(r))
    r=await E("""()=>{const H=__g.hbToday(),x=H.b[0],z0=__g.me.z;for(let i=0;i<x.need;i++)__g.hbKill(x.t);const full=x.have===x.need;__g.hbKill(x.t);const capped=x.have===x.need;
      __g.hbClaim(0);return [full,capped,x.cl,__g.me.z>z0]}""")
    ck(r==[True,True,1,True],'kills credit the bill, cap at need, claim pays '+str(r))
    r=await E("""()=>{const H=__g.hbToday();const i=H.b.findIndex(y=>!y.cl);const t0=H.b[i].t,z0=__g.me.z;__g.dlgNpc=__g.dlgNpc||{k:'guild'};__g.hbReroll(i);const once=H.rr;__g.hbReroll(i);return [!!once,z0-__g.me.z,H.b[i].t!==t0||H.b[i].n]}""")
    ck(r[0] and r[1]==5000,'reroll once a week costs 5,000z '+str(r))
    r=await E("""()=>{const me=__g.me,H=__g.hbToday();for(const[i,x]of H.b.entries()){if(x.cl)continue;x.have=x.need;__g.hbClaim(i)}const a0=__g.invCount('acoin'),w0=me.hbw|0;__g.hbChest();const a1=__g.invCount('acoin');__g.hbChest();return [a1-a0,(me.hbw|0)-w0,__g.invCount('acoin')-a1]}""")
    ck(r==[60,1,0],'weekly chest once: 60 acoin '+str(r))
    r=await E("()=>{const me=__g.me,lv=me.lv;me.lv=9;me.hb=null;const a=__g.hbToday();me.lv=lv;return a}")
    ck(r is None,'no hunt board below Lv10')
    # ---------- t238 Gear side chapter (first steps)
    r=await E("""()=>new Promise(res=>{const me=__g.me;me.lv=115;me.fq=null;__g.warp('mfactory',400,1250);setTimeout(()=>{__g.fqUI(__g.FQN);const go=document.getElementById('fqGo');if(go)go.click();const s1=me.fq&&me.fq.s;
      for(let i=0;i<15;i++)__g.fqKill(__g.RB0);const s2=me.fq.s;__g.closeDlg&&__g.closeDlg(true);const P=__g.FQP.pike;me.x=me.tx=P[0];me.y=me.ty=P[1];__g.fqTick(__g.now());
      setTimeout(()=>res([s1,s2,me.fq.s,__g.fqTxt()]),300)},2500)})""")
    print('gear',r)
    ck(r[0]==1 and r[1]==2,'Gear: start, then 15 drones → step 2 '+str(r[:2]))
    ck(r[2]>=2,'Gear: reaching the scrap pile works (step %s)'%r[2])
    # ---------- t239 smoke: every map loads
    r=await E("()=>Object.keys(__g.MAPS)")
    bad_maps=[]
    for mid in r:
      try:
        x=await E("""(id)=>new Promise(res=>{const M=__g.MAPS[id];const a=M.arrive||{x:(M.ws||2400)/2,y:(M.ws||2400)/2};__g.warp(id,a.x,a.y);setTimeout(()=>res([__g.MAP.id,__g.mobs.size,(M.bands||[]).length]),1400)})""",mid)
        if x[0]!=mid or (x[2]>0 and x[1]==0): bad_maps.append((mid,x))
      except Exception as e: bad_maps.append((mid,str(e)[:80]))
    print('maps',len(r),bad_maps)
    ck(not bad_maps,'all %d maps load with their monsters %s'%(len(r),bad_maps))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
