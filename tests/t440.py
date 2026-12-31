# v0.99645 the town's buildings are made before you get there (38zzm): same pictures as before, ready after a while elsewhere, or behind the cover
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    async def start():
      ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','gx',120,'main',[],1000,50));return ctx,A,lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    ctx,A,E=await start()
    await E("(me.tut=9,window.__noent=0,TSS.clear(),TSP.clear(),0)")
    r=await E("""(()=>{const out=[];const L=tnList();for(const j of L){j.m.delete(j.k);let q=null;if(j.m===TSS){const p=+j.k.slice(-1),k=j.k.slice(0,-1);TSN=99;q=tsSpr(k,p)}else{TSN=99;const S=TNA.S;tsBake(j.k,j.x,j.y,j.w,j.h,j.d);q=TSP.get(j.k)}j.m.delete(j.k);let n=0;while(!tnMake(j,0)&&n<99999)n++;const o=j.m.get(j.k);
      const P=c=>c.getContext('2d').getImageData(0,0,c.width,c.height).data;let d=0,mx=0;if(!o||o.c.width!==q.c.width||o.c.height!==q.c.height||o.x!==q.x||o.y!==q.y)d=-1;else{const a=P(o.c),b=P(q.c);for(let i=0;i<a.length;i++){const v=Math.abs(a[i]-b[i]);if(v>mx)mx=v;if(v>6)d++}}out.push([j.k,d,mx,n])}return out})()""")
    print('  ',r);T('15 pictures or more',len(r)>=15,len(r));T('painted in steps they look the same',all(0<=x[1]<20 for x in r),[x for x in r if x[1]])
    T('they come in several steps',sum(x[3]>2 for x in r)>9)
    # waiting in another map
    await E("(TSS.clear(),TSP.clear(),setMap('dungeon'),0)");await A.wait_for_timeout(1000);n0=await E("tnList().filter(tnHas).length")
    for i in range(40):
      await A.wait_for_timeout(1000)
      if not await E("!!tnNext()"):break
    T('ready after a while elsewhere',not await E("!!tnNext()"),i);print('   after',i+2,'s, at first',n0)
    await E("(window.__R=[],(()=>{const f=entEnd;entEnd=function(){if(ENT.on)window.__R.push([Math.round(performance.now()-ENT.t0),tnLeft(),BWQ.filter(j=>j[0]==='b'&&!j[2]).length]);return f.apply(null,arguments)}})(),warp('field',1560,1720),0)");await A.wait_for_timeout(5000);R=await A.evaluate("window.__R");T('then the cover is short',len(R)==1 and R[0][0]<1700 and not R[0][1],R)
    await A.screenshot(path='/tmp/o/town.png')
    # straight to the town, nothing made
    await E("(setMap('dungeon'),0)");await A.wait_for_timeout(600);await E("(TSS.clear(),TSP.clear(),window.__R.length=0,warp('field',1560,1720),0)");await A.wait_for_timeout(6500);R=await A.evaluate("window.__R");T('nothing ready: made behind the cover, at most 2.6 s after the first frame',len(R)==1 and R[0][0]<2900 and not R[0][1],R)
    T('a kind that is not here waits, the gate\'s kinds do not',await E("bigFar(['b',-5,1,0])&&!bigFar(['b',-5,1,0,1])"))
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
