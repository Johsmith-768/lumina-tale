# v0.99649 a fight right after a change of outfit, townspeople made elsewhere, the cover of the town in small frames
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();R={}
    for nj in(1,0):
      e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','kn',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
      await A.evaluate("n=>{window.__nojob=n}",nj);await E("(me.tut=9,me.god=1,hostTick=()=>{},addItem('sk_rbr',1),addItem('sword',1),0)");await E("(warp('forest',1200,1200),0)");await A.wait_for_timeout(4000)
      await E(r"""(()=>{window.__M=[];const h0=hRend0;hRend0=function(c,q,w){const t=performance.now(),r=h0.apply(this,arguments);if(w>60)window.__M.push(performance.now()-t);return r};me.eq.skin=me.inv.find(x=>x.id==='sk_rbr').u;me._eb=null;window.__iv=setInterval(()=>{me.atkA=now()},700)})()""")
      await A.wait_for_timeout(10000);R[nj]=await A.evaluate("window.__M.length");await A.evaluate("clearInterval(window.__iv)")
      print('  ',{1:'old',0:'new'}[nj],'whole pictures drawn in 10 s of fighting in a new outfit',R[nj])
      if nj==0:
        T('few whole pictures while fighting',R[0]<=R[1]*.35,R)
        for i in range(60):
          await A.wait_for_timeout(1000);q=await E("[NPC.filter(n=>NPCC[n.k]&&NPCC[n.k].fr[0]).length,NPC.length,HWI,HWJ.length]")
          if q[0]>=q[1]-2 and q[0]:break
        T('townspeople are made while you are elsewhere',q[0]>=q[1]-2,q);print('   after',i+1,'s',q)
        await E("(()=>{for(const k in NPCC)delete NPCC[k];window.__C=[];window.__S=new Set();const f=npcFrame;npcFrame=function(n,i){window.__S.add(n.k);const r=f.apply(this,arguments);if(r===NPB)window.__C.push(ENT.n);return r}})()")
        await E("(warp('field',1560,1720),0)");await A.wait_for_timeout(5000)
        r=await E("[NPCS.filter(n=>window.__S.has(n.k)&&dist(n.x,n.y,me.x,me.y)<300).map(n=>NPCC[n.k]&&NPCC[n.k].fr[0]?1:0),ENT.on]");T('nobody is missing when the cover opens',r[0] and all(r[0]) and not r[1],r)
      T('no page errors',not e,e[:2]);await ctx.close()
    print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
