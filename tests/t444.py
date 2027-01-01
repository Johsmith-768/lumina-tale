# v0.99650 spinning swings use the kept pictures; monsters painted in steps look the same; the steps are short
import sys;sys.path.insert(0,'/tmp')
import h
from h import *
ok=bad=0
def T(n,c,x=''):
    global ok,bad
    ok+=bool(c);bad+=not c;print('ok ' if c else 'BAD',n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();e=[];ctx=await b.new_context(viewport={'width':360,'height':748},device_scale_factor=3,has_touch=True,is_mobile=True);A=await page(ctx,e,'x',sv('t','kn',130,'main',[],1000,50));E=lambda q:A.evaluate("s=>__g['(('+s+'))']",q)
    await E("(me.tut=9,me.god=1,['sword',Object.keys(IT).find(k=>IT[k].ev==='mj')].forEach(k=>{addItem(k,1);const x=me.inv.find(x=>x.id===k);me.eq[IT[k].sl]=x.u}),me._eb=null,warp('forest',1200,1200),0)")
    await A.wait_for_timeout(9000)
    r=await E(r"""(()=>{try{const out=[],P=c=>c.getContext('2d').getImageData(0,0,c.width,c.height).data;let mx=0,n=0;for(let ti=0;ti<MT.length;ti+=3){const T=MT[ti];if(!T)continue;const go=()=>{const it=mobMake(T,ti,1,0,'t444',1);let r,a=performance.now(),k=0;do{r=it.next();const d=performance.now()-a;if(!window.__nojob&&k++&&d>mx)mx=d;if(!window.__nojob)n++;a=performance.now()}while(!r.done);MSPR.delete('t444');return r.value};window.__nojob=1;const a=go();window.__nojob=0;const b=go();if(a.c.width!==b.c.width||a.c.height!==b.c.height){out.push([T.n,'size',a.c.width,b.c.width]);continue}const p=P(a.c),q=P(b.c);let d=0,m=0;for(let i=0;i<p.length;i++){const v=Math.abs(p[i]-q[i]);if(v>m)m=v;if(v>12)d++}if(d>30)out.push([T.n,d,m])}return{out,mx,n,left:g===main}}catch(q){return q.stack}})()""")
    T('monsters in steps: the same pictures',isinstance(r,dict) and not r['out'] and r['left'],r);print('   longest step',r.get('mx') if isinstance(r,dict) else r)
    r=await E(r"""(()=>{try{const t0=5e6,S0=new Set(HFS.keys());let n=0;const k0=HFN,c=document.createElement('canvas');const sc=new Set();for(const sx of[1,.8,.5,.3,.15,-.2,-.6,-1]){const og=g;main.save();main.translate(200,300);main.scale(Z*sx,Z);g=main;try{const o=meO(t0);o.atkA=-1e9;o.n=me.n;o.x=0;holdDraw(me.c,o,t0,me.n)}finally{g=og;main.restore()}}for(const k of HFS.keys())sc.add(k.split('|').slice(-3)[0]);return[...sc]}catch(q){return q.stack}})()""");print('  ',r)
    await E(r"""(()=>{window.__iv=setInterval(()=>{const L=[...mobs.values()].filter(m=>!MT[m.t].boss);me.hp=9e9;if(!L.length)return;const m=L.sort((a,b)=>dist(a.x,a.y,me.x,me.y)-dist(b.x,b.y,me.x,me.y))[0];if(!me.at||!mobs.get(me.at))me.at=m.id},400)})()""");await A.wait_for_timeout(20000)
    r=await E("[...new Set([...HFS.keys()].map(k=>k.split('|').slice(-3)[0]))]");T('a spinning swing keeps to one scale',len(r)==1,r)
    await A.evaluate("clearInterval(window.__iv)");await E("(me.at=0,lfUI(),0)");await A.wait_for_timeout(900)
    r=await A.evaluate("()=>[...document.querySelectorAll('[data-lft]')].map(c=>c.getContext('2d').getImageData(0,0,140,150).data.some(v=>v>0))");T('all portraits are there',len(r)>3 and all(r),r)
    T('no page errors',not e,e[:2]);print(f'{ok}/{ok+bad}');await b.close()
asyncio.run(main())
