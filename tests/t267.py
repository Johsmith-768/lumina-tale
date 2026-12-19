# v0.9.75 gear tiers: Lv65 weapons + Wind Canyon set + Glowcap set + dragon weapon buff; drops, set bonuses, hat art, screenshots
import asyncio
from playwright.async_api import async_playwright
exec(open('/tmp/t16.py').read().split('async def main')[0])
T=open('/tmp/t80.py').read();exec(T[T.find('async def page2'):T.find('async def main():')])
ok=[];bad=[]
def ck(c,m):(ok if c else bad).append(m);print(('PASS ' if c else 'FAIL ')+m)
W=['cg_sword','cg_mace','cg_staff','cg_dag','cg_bow','cg_kat']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();errs=[]
    ctx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2);await ctx.add_init_script(path='/tmp/fake3.js')
    await ctx.add_init_script("try{localStorage.setItem('lumina-lang','th');localStorage.setItem('lumina-gfx','2')}catch(e){}")
    A=await page2(ctx,errs,'A',sv('Gear','kn',70,'roomG7',[],1000,jlv=50))
    await A.wait_for_timeout(2500);E=A.evaluate
    await E("()=>{__g.me.tut=0;__g.me.god=1}")
    r=await E("(W)=>W.map(id=>{const I=__g.IT[id];return I&&[I.wt,I.lv,I.jobs,I.atk]})",W)
    ck(all(x and x[1]==65 for x in r) and sorted(x[0] for x in r)==sorted(['sword','mace','staff','dagger','bow','katar']),'6 Lv65 weapons, one per type '+str(r))
    # each new weapon sits between the Lv60 and the Lv85 pieces of its type
    r=await E("""()=>{const I=__g.IT,P=[['cg_sword','frostblade','wsabre'],['cg_mace','tmace','wmace'],['cg_staff','bstaff','wstaff'],['cg_dag','shdag','wdag'],['cg_bow','fbow','wbow'],['cg_kat','skatar','wkatar']];
      return P.map(([n,lo,hi])=>[n,I[lo].atk+(I[lo].matkP||0),I[n].atk+(I[n].matkP||0),I[hi].atk+(I[hi].matkP||0)])}""")
    ck(all(lo<n<=hi for _,lo,n,hi in r),'new weapons fill the Lv60 → Lv85 gap '+str(r))
    r=await E("""()=>{const I=__g.IT;return [['dsword','wsabre'],['dbow','wbow'],['ddag','wdag'],['dkatar','wkatar'],['lmace','wmace'],['istaff','wstaff']].map(([d,w])=>[d,I[d].atk+(I[d].matkP||0),I[w].atk+(I[w].matkP||0)])}""")
    ck(all(dv>wv for _,dv,wv in r),'dragon-scale weapons now beat the abyss set '+str(r))
    # drops
    r=await E("""(W)=>{const has=(T,id)=>!!(T&&(T.dr||[]).some(d=>d[0]===id));const CY=__g.CY,MC=__g.MT[__g.MINI.canyon.t],SQ=__g.MT.find(T=>T.n==='ราชินีหิมะ'&&T.boss),MM=__g.MT[__g.MINI.mushwood.t];
      const all=Object.keys(__g.ITJ.crag_gear),src={};for(const id of all){src[id]=0;for(const T of __g.MT)if(has(T,id))src[id]++}
      return {src,mini:all.every(id=>has(MC,id)),sq:W.every(id=>has(SQ,id)),mw:['mwhat','mwcape','mwboots','mwshield'].map((id,k)=>has(__g.MT[__g.MW0+k],id)&&has(MM,id)),sal:has(__g.MT[21],'cg_sword'),imp:has(__g.MT[22],'cg_kat')}}""",W)
    print(r)
    ck(all(v>=2 for v in r['src'].values()),'every Wind Canyon piece drops from 2+ monsters')
    ck(r['mini'] and r['sq'] and r['sal'] and r['imp'],'canyon mini-boss, Snow Queen, Salamander, Fire Imp drop the tier')
    ck(all(r['mw']),'each Glowcap piece drops from its monster + the mini-boss')
    # set bonuses through der()
    r=await E("""()=>{const me=__g.me;me.inv=[];me.eq={};const base=__g.der(me);const put=id=>{__g.addItem(id,1);const x=me.inv.find(i=>i.id===id);me.eq[__g.IT[id].sl]=x.u;me._eb=null};
      put('cg_armor');put('cg_cape');const d2=__g.der(me);put('cg_boots');const d3=__g.der(me);
      return [base.mhp,d2.mhp,base.flee,d2.flee,d3.atk,d2.atk,__g.setCnt(me,__g.SETOF.cg_armor)]}""")
    print('set',r)
    ck(r[6]==3 and r[1]>r[0] and r[3]>=r[2]+5+6 and r[4]>r[5],'Wind Canyon set bonus 2 + 3 pieces apply')
    r=await E("""()=>{const me=__g.me;me.inv=[];me.eq={};const put=id=>{__g.addItem(id,1);const x=me.inv.find(i=>i.id===id);me.eq[__g.IT[id].sl]=x.u;me._eb=null};for(const id of['mwhat','mwcape','mwboots','mwshield'])put(id);
      return [__g.setCnt(me,__g.SETOF.mwhat),__g.lookHv(me),__g.HVS.includes('mwhat'),__g.shOf(me)]}""")
    ck(r[0]==4 and r[1]=='mwhat' and r[2] and r[3].startswith('N'),'Glowcap set: 4 pieces, hat look + shield look '+str(r))
    await E("()=>__g.warp('mushwood',1200,1500)");await A.wait_for_timeout(3000)
    await A.screenshot(path='/tmp/t267_mw.png')
    r=await E("""()=>{const c=document.createElement('canvas');c.width=200;c.height=200;const x=c.getContext('2d'),sv=__g.g;__g.g=x;let e='';try{x.translate(100,180);x.scale(2,2);__g.drawHeadNew('mwhat',__g.now())}catch(er){e=er.message}__g.g=sv;return e}""")
    ck(r=='','hat art draws ('+r+')')
    # item tooltips open without errors
    r=await E("""()=>{let e=[];for(const id of Object.keys(__g.ITJ.crag_gear).concat(Object.keys(__g.ITJ.mushwood_gear))){try{__g.addItem(id,1);const x=__g.me.inv.find(i=>i.id===id);__g.itemInfo?__g.itemInfo(x):__g.openInv&&__g.openInv()}catch(er){e.push(id+':'+er.message)}}return e}""")
    ck(not r,'item info for every new piece '+str(r[:2]))
    ck(not errs,'page errors: %d %s'%(len(errs),errs[:2]))
    await b.close()
  print('pass %d/%d'%(len(ok),len(ok)+len(bad)))
asyncio.run(main())
