# v0.99675 after a blow the nearest ready stance stays instead of a whole new picture; several looks; the right picture comes by itself
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:500])
SET=[('sword','kn',"0",1),('signature','kn',"(()=>{const k=Object.keys(SIGLG).find(k=>IT[k]&&wt0('kn',{ws:k})!=='none'&&IT[k].wt==='sword')||Object.keys(SIGLG).find(k=>IT[k]);addItem(k,1);const i=me.inv.find(x=>x.id===k);me.eq.wp=i.u;me._eb=null;return k})()",1),('walking','kn',"(window.WK=1,0)",1),('mage casting','mg',"(window.CS=1,0)",1)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[]
    for nm,c,pre,_ in SET:
      R={}
      for old in(1,0):
        ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3);A=await page(ctx,e,nm,sv('t',c,130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
        await E("(me.tut=9,me.god=1,hostTick=()=>{},addItem('sk_rbr',1),0)");k=await E(pre);await E("(warp('forest',1200,1200),0)");await A.wait_for_timeout(3500)
        await E(f"(window.__nonear={old},0)")
        await E(r"""(()=>{window.M=[];window.BADF=[];const h0=hRend0;hRend0=function(c,q,w){if(w>60)M.push(1);return h0.apply(this,arguments)};const n0=hNear;hNear=function(b,st){const r=n0(b,st);if(r){let k=null;for(const[a,f]of HFS)if(f===r)k=a;if(!k||!k.startsWith(b)||r.gone)BADF.push([st,k&&k.slice(-20)]);else{const z=k.slice(b.length),f=q=>q.replace(/\d+\/\d+$/,'');(window.USE=window.USE||new Set()).add(f(st)+'>'+f(z))}}return r};
          me.eq.skin=me.inv.find(x=>x.id==='sk_rbr').u;me._eb=null;let n=0;window.iv=setInterval(()=>{n++;if(window.CS){me.cast=null}me.atkA=now();if(window.WK){const d=n%2?'ArrowRight':'ArrowLeft';dispatchEvent(new KeyboardEvent('keyup',{key:window.LD||d,code:window.LD||d}));window.LD=d;setTimeout(()=>dispatchEvent(new KeyboardEvent('keydown',{key:d,code:d})),330)}},900);return 0})()""")
        await A.wait_for_timeout(11000);R[old]=await A.evaluate("M.length");bd=await A.evaluate("BADF");us=await A.evaluate("[...(window.USE||[])]")
        if not old:
          T(nm+': stays in the same look',not bd,bd[:5]);print('   ',k,'stood in:',us)
          await E("(clearInterval(window.iv),0)");await A.wait_for_timeout(500);await E("(dispatchEvent(new KeyboardEvent('keyup',{key:window.LD||'x',code:window.LD||'x'})),0)");await A.wait_for_timeout(9000)
          r=await E("(()=>{const q=[...HFS.keys()].map(k=>k.split('|').pop().replace(/^f[01h]/,'')).filter(k=>k[0]==='i');return[new Set(q).size,HMF&&!HMF.gone,HMK.slice(-1)]})()");T(nm+': the real pictures follow',r[0]>=8 and r[1],r)
        await ctx.close()
      print('   ',nm,'whole pictures in 11 s: old',R[1],'new',R[0]);T(nm+': fewer whole pictures',R[0]<=max(5,R[1]*.6),R)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
