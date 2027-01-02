# v0.99674 arriving in the town: nothing is painted whole after the cover, pictures equal the old way, the water never stops, the cover is not longer
import sys;sys.path.insert(0,'/tmp')
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else str(x)[:400])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=1.5,locale='th-TH');await ctx.add_init_script("window.__noent=0;window.__duskT=0;localStorage.setItem('lumina-gfx','2')")
    A=await page(ctx,e,'A',sv('m','kn',99,'main',[],3000));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,me.cn={tw:1,tv:1},GRDN=8,0)");await A.wait_for_timeout(500)
    for stay in(1,14):
      await E("(warp('desert',1500,1950),0)");await A.wait_for_timeout(1800+stay*1000)
      if stay==1:await E("(TSP.clear(),VGC.length=0,ARR.k='',0)")
      await E("(window.B=[],window.W=0,(()=>{if(window.hk)return;window.hk=1;const r0=rcv;const t0=tsBake;tsBake=function(k,...a){const h=TSP.get(k),r=t0(k,...a);if(!ENT.on&&MAP.id==='field'&&!h&&r&&TSP.get(k)===r&&/^(lsw|lcan|xtree|xray|xstar|tl_|fkG)/.test(k))B.push(k);return r};const v0=vlBake;vlBake=i=>{if(!ENT.on)B.push('v'+i);return v0(i)}})(),0)")
      await E("(warp('field',1600,1830),0)");await A.wait_for_timeout(9000);r=await E("B");T(f'{stay} nothing painted whole after the cover',len(r)==0,r);c=await E("ENT.e-ENT.t0");T(f'{stay} cover at most 2.7 s',0<c<2750,c)
    for _ in range(60):
      if not await E("arNext(0)"):break
      await A.wait_for_timeout(500)
    T('in the end everything is there',await E("!arNext(0)&&VGC.filter(Boolean).length===vlPieces.length"),await E("arNext(0)"))
    r=await E("""(()=>{const px=c=>{const o=document.createElement('canvas');o.width=c.width;o.height=c.height;const q=o.getContext('2d',{willReadFrequently:true});q.drawImage(c,0,0);return q.getImageData(0,0,o.width,o.height).data},o=[];const L=[...ARR.H,...ARR.L];for(const j of L){let a,b;if(j.v!=null){a=VGC[j.v];VGC[j.v]=null;b=vlBake(j.v)}else{const e=TSP.get(j.k);a=e.c;const c=rcv(Math.ceil(j.w*ARR.S),Math.ceil(j.h*ARR.S)),q=c.getContext('2d'),og=g,sm=SHM;g=q;q.setTransform(ARR.S,0,0,ARR.S,-j.x*ARR.S,-j.y*ARR.S);if(!/^(lsw|lcan|fk)/.test(j.k))SHM=2;j.d();g=og;SHM=sm;b=trimCv(c).c}
      const n=j.k||'v'+j.v;if(Math.abs(a.width-b.width)>1||Math.abs(a.height-b.height)>1){o.push([n,'size',a.width,b.width,a.height,b.height]);continue}if(a.width!==b.width||a.height!==b.height)continue;const x=px(a),y=px(b);let d=0;for(let i=3;i<x.length;i+=4)if(Math.abs(x[i]-y[i])>24||x[i]>60&&Math.abs(x[i-1]-y[i-1])+Math.abs(x[i-2]-y[i-2])>50)d++;if(d>x.length/4*.01)o.push([n,d,x.length/4])}return[L.length,o]})()""");T('pictures equal the old way',r[0]>60 and not r[1],r)
    r=await E("(()=>{for(let i=0;i<32;i++)if(i%8)TSP.delete('lsw'+i+'1');const S=new Set();for(let i=0;i<32;i++){const e=tsBake('lsw'+i+'1',0,0,1,1,()=>{throw 1});S.add(!!e&&e.w>20)}return[...S]})()");T('water: a neighbour stands in',r==[True],r)
    await A.screenshot(path='/tmp/o/arr.png');T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
