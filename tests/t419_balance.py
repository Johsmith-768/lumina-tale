import sys,asyncio;sys.path.insert(0,'/tmp')
from h import *
JS="""()=>{const G=__g,me=G.me,S0=Math.random;const id0=G.MT.findIndex(T=>T.d==='golem'&&T.boss),w=G.MT.findIndex(T=>T.d==='wolf');
 G.warp;const X=1600,Y=2500;me.x=me.tx=X;me.y=me.ty=Y;me.c='mt';me.sk=Object.assign(me.sk,{crv:10,hmf:5,acn:10});me._eb=null;
 const out={};const LT=[];const st=window.setTimeout;
 const run=(sk,way,arena)=>{me.fk={};if(way)me.fk[sk]=way;let tot=0;const N=160;for(let k=0;k<N;k++){G.mobs.clear();const T=[];const put=(t,x,y)=>{const m=G.spawnMob(t,x,y,-2);m.rx=x;m.ry=y;m.x=x;m.y=y;m.hp=1e9;m.ex=0;T.push(m)};
   if(arena==='boss')put(id0,X+60,Y);else if(arena==='tight')for(let i=0;i<5;i++){const a=i*1.2566+Math.random();put(w,X+Math.cos(a)*46,Y+Math.sin(a)*46)}
   else for(let i=0;i<5;i++){const a=Math.random()*6.283,r=Math.sqrt(Math.random())*(arena==='far'?170:150);put(w,X+(arena==='far'?220:0)+Math.cos(a)*r,Y+Math.sin(a)*r)}
   let tg=T[0],b=1e9;for(const m of T){const d=Math.hypot(m.rx-X-(arena==='far'?220:0),m.ry-Y);if(d<b){b=d;tg=m}}
   const q=[];G.fkLater=(ms,f)=>q.push(f);G.exec(sk,sk==='hmf'?null:tg,sk==='hmf'?5:10);for(const f of q)f();for(const m of T)tot+=1e9-m.hp}
  const cd=G.fkAcd(sk),ct=G.fkCast(sk,10)*G.castK(G.der(me));return tot/N/Math.max(cd,ct+30)*1000};
 for(const sk of['crv','hmf','acn']){const A=sk==='acn'?['boss','tight','far']:['boss','tight','spread'];out[sk]=A.map(a=>{const b=run(sk,0,a);return[a,...[1,2].map(w=>+(run(sk,w,a)/b).toFixed(2))]})}return out}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':390,'height':780})
        P=await page(ctx,errs,'x',sv('ทดสอบ','mt',110,'main',[],1000000,50,{'basic':9,'aid':1}))
        await P.wait_for_timeout(1500)
        r=await P.evaluate(JS)
        for k,v in r.items():print(k,v)
        print(errs[:3]);await b.close()
asyncio.run(main())
